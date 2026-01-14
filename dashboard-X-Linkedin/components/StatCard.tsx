import React from 'react';
import { TrendingUp, TrendingDown } from 'lucide-react';

interface StatCardProps {
  title: string;
  value: string;
  growth: number;
}

const StatCard: React.FC<StatCardProps> = ({ title, value, growth }) => {
  const isPositive = growth >= 0;
  return (
    <div className="bg-white dark:bg-slate-900 p-5 rounded-2xl border border-gray-200/60 dark:border-slate-800 shadow-sm flex flex-col justify-center h-full min-h-0 relative overflow-hidden group hover:border-indigo-200 dark:hover:border-slate-700 transition-colors duration-300">
      <div className="absolute right-0 top-0 p-3 opacity-5 group-hover:opacity-10 transition-opacity">
         {/* Decorative Icon Background */}
         <div className={`w-16 h-16 rounded-full ${isPositive ? 'bg-green-500' : 'bg-red-500'}`} />
      </div>
      
      <h3 className="text-gray-500 dark:text-gray-400 font-medium text-sm mb-1">{title}</h3>
      <div className="flex items-end gap-2">
        <span className="text-3xl font-bold text-gray-900 dark:text-white tracking-tight">{value}</span>
      </div>
      
      <div className={`flex items-center gap-1 mt-2 text-xs font-bold ${isPositive ? 'text-green-600 dark:text-green-400' : 'text-red-500 dark:text-red-400'}`}>
         {isPositive ? <TrendingUp size={14} /> : <TrendingDown size={14} />}
         <span>{Math.abs(growth)}% vs last month</span>
      </div>
    </div>
  );
};

export default StatCard;