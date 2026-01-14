import React from 'react';
import { Alert } from '../types';
import { BellRing, Flame, TriangleAlert, Rocket } from 'lucide-react';

interface AlertFeedProps {
  alerts: Alert[];
}

const AlertFeed: React.FC<AlertFeedProps> = ({ alerts }) => {
  const getIcon = (type: string) => {
    switch (type) {
        case 'trend': return <Flame className="text-orange-500" size={16} />;
        case 'competitor': return <TriangleAlert className="text-yellow-500" size={16} />;
        case 'system': return <Rocket className="text-green-500" size={16} />;
        default: return <BellRing size={16} />;
    }
  };

  return (
    <div className="h-full w-full bg-white dark:bg-slate-900 border border-gray-200 dark:border-slate-800 rounded-xl p-4 flex flex-col">
       <h3 className="font-bold text-gray-700 dark:text-gray-200 text-sm mb-3 flex items-center gap-2">
         <div className="w-2 h-2 rounded-full bg-red-500 animate-pulse" />
         Live Intel Feed
       </h3>
       
       <div className="flex-1 overflow-y-auto custom-scrollbar space-y-3 pr-2">
         {alerts.map(alert => (
            <div key={alert.id} className="flex gap-3 items-start p-2 rounded-lg hover:bg-gray-50 dark:hover:bg-slate-800/50 transition-colors">
                <div className="mt-0.5 flex-shrink-0">
                    {getIcon(alert.type)}
                </div>
                <div>
                    <p className="text-xs font-medium text-gray-800 dark:text-gray-200 leading-snug">
                        {alert.message}
                    </p>
                    <span className="text-[10px] text-gray-400 font-mono mt-1 block">
                        {alert.timestamp}
                    </span>
                </div>
            </div>
         ))}
       </div>
    </div>
  );
};

export default AlertFeed;