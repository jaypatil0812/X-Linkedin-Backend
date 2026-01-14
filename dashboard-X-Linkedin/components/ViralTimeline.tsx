import React from 'react';
import { ViralPost, Platform } from '../types';
import { Twitter, Linkedin, Youtube, Zap } from 'lucide-react';

interface ViralTimelineProps {
  posts: ViralPost[];
}

const PlatformIcon = ({ platform }: { platform: Platform }) => {
    switch (platform) {
      case Platform.TWITTER: return <Twitter size={12} fill="currentColor" className="text-sky-500" />;
      case Platform.LINKEDIN: return <Linkedin size={12} fill="currentColor" className="text-blue-700" />;
      case Platform.YOUTUBE: return <Youtube size={12} fill="currentColor" className="text-red-600" />;
      default: return null;
    }
};

const ViralTimeline: React.FC<ViralTimelineProps> = ({ posts }) => {
  return (
    <div className="h-full w-full bg-white dark:bg-slate-900 border border-gray-200 dark:border-slate-800 rounded-xl p-4 flex flex-col relative">
        <div className="flex justify-between items-center mb-3">
             <h3 className="font-bold text-gray-700 dark:text-gray-200 text-sm">Blueprint Timeline (S-Tier Only)</h3>
             <span className="text-[10px] bg-purple-100 dark:bg-purple-900/30 text-purple-700 dark:text-purple-300 px-2 py-0.5 rounded-full font-bold">
                Filtered: Top 1%
             </span>
        </div>

        <div className="flex-1 overflow-x-auto custom-scrollbar flex items-center gap-4 pb-2">
            {posts.map(post => (
                <div key={post.id} className="flex-shrink-0 w-48 h-full bg-gray-50 dark:bg-slate-800 rounded-lg border border-gray-200 dark:border-slate-700 p-3 flex flex-col justify-between group hover:border-purple-500/50 transition-colors cursor-pointer">
                    <div className="flex justify-between items-start">
                        <div className="w-8 h-8 rounded bg-gradient-to-br from-gray-200 to-gray-300 dark:from-slate-700 dark:to-slate-600 mb-2" />
                        <div className="bg-purple-500 text-white text-[10px] font-bold px-1.5 py-0.5 rounded flex items-center gap-1">
                            <Zap size={8} fill="currentColor" />
                            {post.multiplier}x
                        </div>
                    </div>
                    
                    <div>
                        <h4 className="font-bold text-sm text-gray-800 dark:text-gray-100 line-clamp-2 leading-tight mb-1">
                            {post.title}
                        </h4>
                        <div className="flex items-center gap-2 text-[10px] text-gray-500">
                            <PlatformIcon platform={post.platform} />
                            <span>{post.views} Views</span>
                        </div>
                    </div>

                    <div className="mt-2 pt-2 border-t border-gray-200 dark:border-slate-700 flex justify-between items-center">
                        <span className="text-[10px] text-gray-400">{post.date}</span>
                        <span className="text-[10px] font-medium text-gray-600 dark:text-gray-300 bg-gray-200 dark:bg-slate-700 px-1.5 py-0.5 rounded">
                            {post.topic}
                        </span>
                    </div>
                </div>
            ))}
        </div>
    </div>
  );
};

export default ViralTimeline;