import React, { useState } from 'react';
import { BarChart, Bar, XAxis, Tooltip, ResponsiveContainer, Legend } from 'recharts';
import { SentimentData, CommentQuestion } from '../types';
import { MessageSquare, PenTool, Loader2 } from 'lucide-react';
import { generateScript } from '../services/geminiService';

interface ObjectionRadarProps {
  data: SentimentData[];
  questions: CommentQuestion[];
}

const ObjectionRadar: React.FC<ObjectionRadarProps> = ({ data, questions }) => {
  const [scriptState, setScriptState] = useState<{ id: string, text: string } | null>(null);
  const [loadingId, setLoadingId] = useState<string | null>(null);

  const handleGenerate = async (q: CommentQuestion) => {
    setLoadingId(q.id);
    const result = await generateScript(q.question);
    setScriptState({ id: q.id, text: result });
    setLoadingId(null);
  };

  return (
    <div className="h-full w-full bg-white dark:bg-slate-900 border border-gray-200 dark:border-slate-800 rounded-xl p-4 flex flex-col overflow-hidden">
        <h3 className="font-bold text-gray-700 dark:text-gray-200 text-sm mb-2 flex items-center gap-2">
            <MessageSquare size={16} className="text-blue-500" />
            Objection Radar (Sentiment)
        </h3>

        {/* Stacked Chart */}
        <div className="h-32 w-full mb-4 flex-shrink-0">
            <ResponsiveContainer width="100%" height="100%">
                <BarChart data={data} layout="vertical" margin={{ left: -20, top: 0, bottom: 0, right: 10 }}>
                    <XAxis type="number" hide />
                    <Tooltip 
                        contentStyle={{ backgroundColor: '#0f172a', borderColor: '#334155', color: '#f8fafc', fontSize: '10px' }}
                        itemStyle={{ padding: 0 }}
                    />
                    <Bar dataKey="praise" stackId="a" fill="#10b981" />
                    <Bar dataKey="questions" stackId="a" fill="#f59e0b" />
                    <Bar dataKey="objections" stackId="a" fill="#ef4444" />
                </BarChart>
            </ResponsiveContainer>
            <div className="flex justify-center gap-4 text-[9px] font-bold uppercase text-gray-500 mt-1">
                <span className="flex items-center gap-1"><div className="w-2 h-2 bg-emerald-500 rounded-full"/> Praise</span>
                <span className="flex items-center gap-1"><div className="w-2 h-2 bg-amber-500 rounded-full"/> Questions</span>
                <span className="flex items-center gap-1"><div className="w-2 h-2 bg-red-500 rounded-full"/> Objections</span>
            </div>
        </div>

        {/* Unanswered Questions List */}
        <div className="flex-1 overflow-y-auto custom-scrollbar">
            <h4 className="text-[10px] font-bold uppercase text-gray-400 mb-2 sticky top-0 bg-white dark:bg-slate-900 pb-1">The Gold Mine (Unanswered Questions)</h4>
            <div className="space-y-2">
                {questions.map(q => (
                    <div key={q.id} className="bg-gray-50 dark:bg-slate-800/50 p-2 rounded-lg border border-gray-100 dark:border-slate-700/50">
                        <p className="text-xs text-gray-800 dark:text-gray-200 font-medium mb-2">
                            <span className="text-blue-500">@{q.user}:</span> "{q.question}"
                        </p>
                        
                        {scriptState?.id === q.id ? (
                            <div className="bg-blue-50 dark:bg-blue-900/20 p-2 rounded text-[10px] text-blue-900 dark:text-blue-100 whitespace-pre-wrap animate-in fade-in">
                                <strong>Video Script:</strong> {scriptState.text}
                                <button onClick={() => setScriptState(null)} className="block mt-1 underline opacity-60">Close</button>
                            </div>
                        ) : (
                            <button 
                                onClick={() => handleGenerate(q)}
                                disabled={loadingId === q.id}
                                className="flex items-center gap-1.5 text-[10px] font-bold text-blue-600 dark:text-blue-400 hover:text-blue-700 dark:hover:text-blue-300 transition-colors"
                            >
                                {loadingId === q.id ? <Loader2 size={10} className="animate-spin" /> : <PenTool size={10} />}
                                Generate Answer Script
                            </button>
                        )}
                    </div>
                ))}
            </div>
        </div>
    </div>
  );
};

export default ObjectionRadar;