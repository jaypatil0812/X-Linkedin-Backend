import React from 'react';
import { PieChart, Pie, Cell, ResponsiveContainer } from 'recharts';
import { Zap } from 'lucide-react';

const ViralGauge = () => {
  const value = 4500;
  const max = 6000;
  
  // Gauge Data: Value segment and Remaining segment
  const data = [
    { name: 'Value', value: value },
    { name: 'Remaining', value: max - value },
  ];

  // Colors: Green for high velocity
  const COLORS = ['#10b981', '#374151']; 

  return (
    <div className="h-full w-full bg-white dark:bg-slate-900 border border-gray-200 dark:border-slate-800 rounded-xl p-4 flex flex-col relative overflow-hidden">
        <div className="flex items-center gap-2 mb-2 z-10">
            <Zap className="text-yellow-500" size={18} fill="currentColor" />
            <h3 className="font-bold text-gray-700 dark:text-gray-200 text-sm">Viral Velocity</h3>
        </div>
        
        <div className="absolute top-4 right-4 flex flex-col items-end z-10">
             <span className="text-3xl font-black text-gray-900 dark:text-white tracking-tighter">
                {value.toLocaleString()}
             </span>
             <span className="text-[10px] uppercase font-bold text-gray-400">Views / Hour</span>
        </div>

        <div className="flex-1 min-h-0 relative flex items-end justify-center pb-2">
            <ResponsiveContainer width="100%" height="150%">
                <PieChart>
                    <Pie
                        data={data}
                        cx="50%"
                        cy="70%"
                        startAngle={180}
                        endAngle={0}
                        innerRadius="60%"
                        outerRadius="90%"
                        paddingAngle={0}
                        dataKey="value"
                        stroke="none"
                    >
                        {data.map((entry, index) => (
                            <Cell key={`cell-${index}`} fill={COLORS[index]} />
                        ))}
                    </Pie>
                </PieChart>
            </ResponsiveContainer>
            
            {/* Needle Center */}
            <div className="absolute bottom-4 flex flex-col items-center">
                 <div className="text-xs font-semibold text-emerald-500 bg-emerald-500/10 px-2 py-0.5 rounded-full mb-6">
                    🔥 Trending High
                 </div>
            </div>
        </div>
    </div>
  );
};

export default ViralGauge;