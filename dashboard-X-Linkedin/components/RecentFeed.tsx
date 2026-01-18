import React from 'react';
import { ContentItem, Platform } from '../types';
import { Twitter, Linkedin, Youtube, MoreHorizontal } from 'lucide-react';

interface RecentFeedProps {
  items: ContentItem[];
}

const PlatformIcon = ({ platform }: { platform: Platform }) => {
  switch (platform) {
    case Platform.TWITTER:
      return <div className="bg-black dark:bg-slate-700 text-white p-1 rounded-md flex items-center justify-center w-6 h-6"><Twitter size={12} fill="white" /></div>;
    case Platform.LINKEDIN:
      return <div className="bg-[#0077b5] text-white p-1 rounded-md flex items-center justify-center w-6 h-6"><Linkedin size={12} fill="white" /></div>;
    case Platform.YOUTUBE:
      return <div className="bg-[#ff0000] text-white p-1 rounded-md flex items-center justify-center w-6 h-6"><Youtube size={12} fill="white" /></div>;
    default:
      return null;
  }
};

const GradeBadge = ({ grade }: { grade: string }) => {
  let colors = '';
  switch (grade) {
    case 'S': colors = 'bg-gradient-to-r from-violet-500 to-purple-500 text-white shadow-sm shadow-purple-200 dark:shadow-none'; break;
    case 'A': colors = 'bg-emerald-100 dark:bg-emerald-900/30 text-emerald-700 dark:text-emerald-400 border border-emerald-200 dark:border-emerald-800'; break;
    case 'B': colors = 'bg-blue-50 dark:bg-blue-900/30 text-blue-700 dark:text-blue-400 border border-blue-100 dark:border-blue-800'; break;
    case 'C': colors = 'bg-orange-50 dark:bg-orange-900/30 text-orange-700 dark:text-orange-400 border border-orange-100 dark:border-orange-800'; break;
    default: colors = 'bg-gray-100 dark:bg-slate-800 text-gray-600 dark:text-gray-400 border border-gray-200 dark:border-slate-700';
  }

  return (
    <span className={`font-bold w-6 h-6 flex items-center justify-center rounded-md text-xs ${colors}`}>
      {grade}
    </span>
  );
};

const RecentFeed: React.FC<RecentFeedProps> = ({ items }) => {
  const [selectedItem, setSelectedItem] = React.useState<ContentItem | null>(null);

  const handleRowClick = (item: ContentItem) => {
    setSelectedItem(item);
  };

  const closeModal = () => {
    setSelectedItem(null);
  }

  return (
    <>
      <div className="bg-white dark:bg-slate-900 rounded-2xl border border-gray-200/60 dark:border-slate-800 shadow-sm flex flex-col h-full overflow-hidden transition-colors duration-300">
        <div className="px-5 py-4 border-b border-gray-100 dark:border-slate-800 flex justify-between items-center flex-none">
          <h2 className="text-base font-bold text-gray-800 dark:text-white">Recent Output</h2>
          <button className="text-gray-400 hover:text-gray-600 dark:hover:text-gray-200">
            <MoreHorizontal size={18} />
          </button>
        </div>

        {/* Scrollable Table Area */}
        <div className="flex-1 overflow-y-auto custom-scrollbar">
          <table className="w-full text-left border-collapse">
            <thead className="sticky top-0 bg-gray-50/95 dark:bg-slate-900/95 backdrop-blur-sm z-10 transition-colors duration-300">
              <tr className="text-gray-500 dark:text-gray-400 text-[10px] uppercase font-semibold tracking-wider">
                <th className="px-5 py-3">Source</th>
                <th className="px-5 py-3 w-2/5">Snippet</th>
                <th className="px-5 py-3">Date</th>
                <th className="px-5 py-3 text-right">Reactions</th>
                <th className="px-5 py-3 text-right">Eng.</th>
                <th className="px-5 py-3 text-center">Tier</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-50 dark:divide-slate-800">
              {items.map((item) => (
                <tr
                  key={item.id}
                  className="group hover:bg-indigo-50/30 dark:hover:bg-slate-800/50 transition-colors cursor-pointer"
                  onClick={() => handleRowClick(item)}
                >
                  <td className="px-5 py-3">
                    <PlatformIcon platform={item.platform} />
                  </td>
                  <td className="px-5 py-3">
                    <p className="font-medium text-gray-800 dark:text-gray-200 text-sm truncate max-w-[200px]" title={item.snippet}>
                      {item.snippet}
                    </p>
                  </td>
                  <td className="px-5 py-3 text-gray-500 dark:text-gray-400 text-xs font-medium whitespace-nowrap">
                    {item.date}
                  </td>
                  <td className="px-5 py-3 text-gray-700 dark:text-gray-300 text-xs font-semibold text-right">
                    {(item.likes + item.comments + item.shares).toLocaleString()}
                  </td>
                  <td className="px-5 py-3 text-gray-600 dark:text-gray-400 text-xs text-right">
                    {item.engagementRate}%
                  </td>
                  <td className="px-5 py-3">
                    <div className="flex justify-center">
                      <GradeBadge grade={item.grade} />
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Post Detail Modal */}
      {selectedItem && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-sm animate-in fade-in duration-200">
          <div className="bg-zinc-950 border border-zinc-800 rounded-2xl shadow-2xl w-full max-w-lg overflow-hidden animate-in zoom-in-95 duration-200">
            <div className="flex items-center justify-between p-4 border-b border-zinc-800">
              <div className="flex items-center gap-2 text-white font-bold">
                <PlatformIcon platform={selectedItem.platform} />
                <span>POST DETAIL</span>
              </div>
              <button onClick={closeModal} className="text-gray-400 hover:text-white transition-colors">
                <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
              </button>
            </div>

            <div className="p-6">
              <p className="text-gray-200 text-lg leading-relaxed whitespace-pre-wrap max-h-[60vh] overflow-y-auto custom-scrollbar">
                {selectedItem.fullText || selectedItem.snippet}
              </p>

              <div className="grid grid-cols-3 gap-4 mt-8 pt-6 border-t border-zinc-900">
                <div>
                  <div className="text-gray-500 text-xs font-bold uppercase tracking-wider mb-1">Views</div>
                  <div className="text-white font-bold text-lg">{selectedItem.impressions?.toLocaleString() || 0}</div>
                </div>
                <div>
                  <div className="text-gray-500 text-xs font-bold uppercase tracking-wider mb-1">Likes</div>
                  <div className="text-white font-bold text-lg">{selectedItem.likes?.toLocaleString() || 0}</div>
                </div>
                <div>
                  <div className="text-gray-500 text-xs font-bold uppercase tracking-wider mb-1">Comments</div>
                  <div className="text-white font-bold text-lg">{selectedItem.comments?.toLocaleString() || 0}</div>
                </div>
              </div>
            </div>

            <div className="p-4 bg-zinc-900/50 border-t border-zinc-800 flex justify-end gap-3">
              <button
                onClick={closeModal}
                className="px-4 py-2 text-sm font-medium text-gray-400 hover:text-white transition-colors"
              >
                CLOSE
              </button>
              <a
                href={selectedItem.url || '#'}
                target="_blank"
                rel="noopener noreferrer"
                className="px-4 py-2 bg-white text-black text-sm font-bold rounded-lg hover:bg-gray-200 transition-colors flex items-center gap-2"
              >
                <span>OPEN IN {selectedItem.platform === 'LinkedIn' ? 'LINKEDIN' : selectedItem.platform === 'Twitter' ? 'X' : 'PLATFORM'}</span>
                <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
              </a>
            </div>
          </div>
        </div>
      )}
    </>
  );
};

export default RecentFeed;