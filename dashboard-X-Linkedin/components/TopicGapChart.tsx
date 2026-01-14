import React from 'react';
import { BarChart, Bar, XAxis, Tooltip, ResponsiveContainer, Cell } from 'recharts';
import { TopicGap } from '../types';
import { Lock } from 'lucide-react';

interface TopicGapChartProps {
  data: TopicGap[];
}

const TopicGapChart: React.FC<TopicGapChartProps> = ({ data }) => {
  return (
    <div className="h-full w-full bg-white dark:bg-slate-900 border border-gray-200 dark:border-slate-800 rounded-xl p-4 flex flex-col relative">
       <div className="flex justify-between items-center mb-2">
         <h3 className="font-bold text-gray-700 dark:text-gray-200 text-sm">Topic Opportunity Gap</h3>
         <div className="flex gap-3 text-[10px] font-bold uppercase">
            <div className="flex items-center gap-1">
                <div className="w-2 h-2 rounded-sm bg-purple-500"></div>
                <span className="text-gray-500 dark:text-gray-400">Competitors</span>
            </div>
            <div className="flex items-center gap-1">
                <div className="w-2 h-2 rounded-sm bg-pink-500"></div>
                <span className="text-gray-500 dark:text-gray-400">You</span>
            </div>
         </div>
       </div>

       <div className="flex-1 min-h-0 w-full relative">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={data} barGap={4}>
               <Tooltip 
                 cursor={{fill: 'rgba(255,255,255,0.05)'}}
                 contentStyle={{ backgroundColor: '#0f172a', borderColor: '#334155', color: '#f8fafc', fontSize: '12px' }}
               />
               <XAxis 
                 dataKey="topic" 
                 axisLine={false} 
                 tickLine={false} 
                 tick={{fill: '#94a3b8', fontSize: 10}} 
               />
               <Bar dataKey="competitorHits" fill="#a855f7" radius={[4, 4, 0, 0]} />
               <Bar dataKey="myHits" fill="#ec4899" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
          
          {/* Paywall Overlay */}
          <div className="absolute top-0 right-0 w-1/2 h-full bg-gradient-to-l from-white/90 via-white/60 to-transparent dark:from-slate-900/95 dark:via-slate-900/80 dark:to-transparent flex items-center justify-center z-10 pointer-events-none">
             <button className="flex items-center gap-2 bg-gray-900 dark:bg-white text-white dark:text-gray-900 px-4 py-2 rounded-lg text-xs font-bold shadow-xl pointer-events-auto hover:scale-105 transition-transform">
                <Lock size={12} />
                Unlock Insights
             </button>
          </div>
       </div>
    </div>
  );
};

export default TopicGapChart;