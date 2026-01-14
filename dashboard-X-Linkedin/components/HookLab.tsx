import React, { useState } from 'react';
import { HookComparison } from '../types';
import { Wand2, Loader2, Trophy, ThumbsDown, Info } from 'lucide-react';
import { remixHook } from '../services/geminiService';

interface HookLabProps {
  data: HookComparison;
}

const HookLab: React.FC<HookLabProps> = ({ data }) => {
  const [isGenerating, setIsGenerating] = useState(false);
  const [remixResult, setRemixResult] = useState<string | null>(null);

  const handleRemix = async () => {
    setIsGenerating(true);
    const result = await remixHook(data.winner.text, data.aiAnalysis);
    setRemixResult(result);
    setIsGenerating(false);
  };

  return (
    <div className="h-full w-full bg-white dark:bg-slate-900 border border-gray-200 dark:border-slate-800 rounded-xl p-4 flex flex-col">
        <div className="flex justify-between items-center mb-4">
             <h3 className="font-bold text-gray-700 dark:text-gray-200 text-sm flex items-center gap-2">
                <Wand2 size={16} className="text-purple-500" />
                Hook Lab: Winner vs Loser
             </h3>
        </div>

        <div className="flex-1 grid grid-cols-2 gap-4 min-h-0 mb-4">
            {/* Winner Card */}
            <div className="border border-green-500/30 bg-green-50/5 dark:bg-green-900/10 rounded-lg p-3 relative flex flex-col">
                <div className="absolute -top-2.5 left-3 bg-green-500 text-white text-[10px] font-bold px-2 py-0.5 rounded-full flex items-center gap-1 shadow-sm">
                    <Trophy size={10} />
                    {data.winner.grade}
                </div>
                <p className="text-xs text-gray-800 dark:text-gray-200 font-medium leading-relaxed mt-2 flex-grow">
                    "{data.winner.text}"
                </p>
                <div className="mt-2 text-[10px] font-bold text-green-600 dark:text-green-400">
                    {data.winner.metrics}
                </div>
            </div>

            {/* Loser Card */}
            <div className="border border-red-500/30 bg-red-50/5 dark:bg-red-900/10 rounded-lg p-3 relative flex flex-col">
                <div className="absolute -top-2.5 left-3 bg-red-500 text-white text-[10px] font-bold px-2 py-0.5 rounded-full flex items-center gap-1 shadow-sm">
                    <ThumbsDown size={10} />
                    {data.loser.grade}
                </div>
                <p className="text-xs text-gray-500 dark:text-gray-400 font-medium leading-relaxed mt-2 flex-grow italic">
                    "{data.loser.text}"
                </p>
                <div className="mt-2 text-[10px] font-bold text-red-500 dark:text-red-400">
                    {data.loser.metrics}
                </div>
            </div>
        </div>

        {/* Insight Footer */}
        <div className="bg-gray-50 dark:bg-slate-800/50 rounded-lg p-3 border border-gray-100 dark:border-slate-700">
            <div className="flex gap-2 items-start mb-3">
                 <Info size={14} className="text-indigo-500 mt-0.5 flex-shrink-0" />
                 <p className="text-xs text-gray-600 dark:text-gray-300 leading-snug">
                    <span className="font-bold text-indigo-600 dark:text-indigo-400">AI Insight: </span>
                    {data.aiAnalysis}
                 </p>
            </div>
            
            {remixResult ? (
                 <div className="mt-2 p-2 bg-indigo-50 dark:bg-indigo-900/20 border border-indigo-100 dark:border-indigo-800 rounded text-xs text-indigo-800 dark:text-indigo-200 whitespace-pre-line animate-in fade-in">
                    <strong>Generated Hooks:</strong>
                    {remixResult}
                    <button onClick={() => setRemixResult(null)} className="block mt-2 text-[10px] underline opacity-70">Clear</button>
                 </div>
            ) : (
                <button 
                    onClick={handleRemix}
                    disabled={isGenerating}
                    className="w-full bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-700 hover:to-indigo-700 text-white text-xs font-bold py-2 rounded shadow-md transition-all flex items-center justify-center gap-2"
                >
                    {isGenerating ? <Loader2 size={14} className="animate-spin" /> : <Wand2 size={14} />}
                    ✨ Remix This Hook Strategy
                </button>
            )}
        </div>
    </div>
  );
};

export default HookLab;