import React from 'react';
import { Topic } from '../types';

interface TopicBubblesProps {
  topics: Topic[];
}

const TopicBubbles: React.FC<TopicBubblesProps> = ({ topics }) => {
  
  const getBubbleStyle = (topic: Topic, index: number) => {
    // Relative percentages for positioning to maintain layout across sizes
    const positions = [
      { top: '40%', left: '40%', size: '35%' }, // Center Big
      { top: '15%', left: '65%', size: '25%' }, // Top Right
      { top: '65%', left: '60%', size: '28%' }, // Bottom Right
      { top: '35%', left: '80%', size: '20%' }, // Far Right
      { top: '60%', left: '20%', size: '25%' }, // Bottom Left
      { top: '25%', left: '15%', size: '22%' }, // Top Left
    ];

    const pos = positions[index] || { top: '50%', left: '50%', size: '20%' };
    
    let colorClass = 'bg-gray-100 dark:bg-slate-800 text-gray-600 dark:text-gray-300 border border-gray-200 dark:border-slate-700';
    if (topic.score > 80) colorClass = 'bg-indigo-600 dark:bg-indigo-600 text-white shadow-lg shadow-indigo-200 dark:shadow-none border-none';
    else if (topic.score > 60) colorClass = 'bg-indigo-400 dark:bg-indigo-500 text-white shadow-md border-none';
    else if (topic.score > 40) colorClass = 'bg-white dark:bg-slate-700 text-gray-700 dark:text-gray-200 border border-indigo-100 dark:border-slate-600 shadow-sm';
    
    // Controversy/Hotness override
    if (topic.sentiment === 'negative') {
        colorClass = 'bg-rose-500 dark:bg-rose-600 text-white shadow-lg shadow-rose-200 dark:shadow-none border-none';
    }

    return {
      style: {
        top: pos.top,
        left: pos.left,
        width: pos.size,
        height: '0', // Hack for aspect ratio in absolute
        paddingBottom: pos.size, // Creates a circle based on width
        transform: 'translate(-50%, -50%)'
      },
      className: `${colorClass} absolute rounded-full flex flex-col items-center justify-center text-center transition-all hover:scale-110 cursor-pointer hover:z-10`
    };
  };

  return (
    <div className="w-full h-full bg-white dark:bg-slate-900 rounded-2xl border border-gray-200/60 dark:border-slate-800 shadow-sm relative overflow-hidden flex flex-col transition-colors duration-300">
      <div className="absolute top-0 left-0 w-full p-4 z-10 bg-gradient-to-b from-white dark:from-slate-900 to-transparent h-16 pointer-events-none">
          <h3 className="text-base font-bold text-gray-800 dark:text-white">Topic Heatmap</h3>
      </div>
      
      <div className="relative w-full h-full mt-2">
        {topics.map((topic, index) => {
          const { style, className } = getBubbleStyle(topic, index);
          return (
            <div key={topic.name} style={style} className={className}>
              <div className="absolute inset-0 flex flex-col items-center justify-center p-2">
                 <span className="text-[10px] md:text-xs font-bold leading-tight line-clamp-2">{topic.name}</span>
                 {topic.score > 80 && <span className="text-[9px] opacity-80 mt-0.5">{topic.score}</span>}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

export default TopicBubbles;