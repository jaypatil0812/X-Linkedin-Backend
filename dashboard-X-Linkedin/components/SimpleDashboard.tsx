import React, { useState, useEffect } from 'react';
import { fetchDashboardData } from '../services/backendService';
import { ContentItem } from '../types';
import RecentFeed from './RecentFeed';
import { Twitter, Linkedin } from 'lucide-react';

interface SimpleDashboardProps {
    isDarkMode: boolean;
}

const SimpleDashboard: React.FC<SimpleDashboardProps> = ({ isDarkMode }) => {
    const [posts, setPosts] = useState<ContentItem[]>([]);
    const [isLoading, setIsLoading] = useState(true);
    const [metrics, setMetrics] = useState({
        totalPosts: 0,
        totalEngagements: 0,
        totalLikes: 0,
        totalComments: 0,
        postsGrowth: '',
        engagementsGrowth: '',
        avgPostsPerWeek: 0,
        efficiency: 'HIGH'
    });
    const [topics, setTopics] = useState<Array<{ name: string; score: number; volume: number; sentiment: string }>>([]);
    const [lastSynced, setLastSynced] = useState<string>('');

    useEffect(() => {
        const loadData = async () => {
            try {
                const data = await fetchDashboardData();
                setPosts(data.posts);
                setMetrics(data.metrics);
                setTopics(data.topics);
                setLastSynced(data.lastSynced);
            } catch (err) {
                console.error('Failed to load data:', err);
            } finally {
                setIsLoading(false);
            }
        };
        loadData();
    }, []);

    if (isLoading) {
        return <div className="flex items-center justify-center h-full text-gray-400">Loading...</div>;
    }

    return (
        <div className="flex flex-col h-full gap-6 p-6 bg-black">
            {/* Header */}
            <div className="flex items-center justify-between">
                <h1 className="text-2xl font-bold text-white flex items-center gap-3">
                    <div className="w-2 h-2 bg-white rounded-full"></div>
                    Dashboard
                    {lastSynced && (
                        <span className="text-xs text-gray-500 font-normal ml-2">
                            Last updated: {new Date(lastSynced).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                        </span>
                    )}
                </h1>
                <div className="flex gap-2">
                    <button className="px-4 py-2 bg-white text-black rounded-lg text-sm font-medium hover:bg-gray-100 transition-colors">
                        <span className="mr-2">⊞</span> ALL
                    </button>
                    <button className="px-4 py-2 bg-zinc-900 text-gray-400 rounded-lg text-sm font-medium hover:bg-zinc-800 transition-colors flex items-center gap-2">
                        <Twitter size={14} /> 𝕏
                    </button>
                    <button className="px-4 py-2 bg-zinc-900 text-gray-400 rounded-lg text-sm font-medium hover:bg-zinc-800 transition-colors flex items-center gap-2">
                        <Linkedin size={14} /> LINKEDIN
                    </button>
                </div>
            </div>

            {/* Stats Cards */}
            <div className="grid grid-cols-2 gap-6">
                {/* Posts Output Card */}
                <div className="bg-black rounded-2xl p-8 border border-zinc-800 hover:border-white transition-all duration-300 group cursor-pointer">
                    <div className="text-gray-500 text-xs font-medium tracking-wider mb-4">POSTS OUTPUT</div>
                    <div className="flex items-baseline gap-3 mb-6">
                        <div className="text-6xl font-bold text-white">{metrics.totalPosts}</div>
                        <div className="text-sm font-medium px-2 py-1 bg-zinc-900 text-white rounded">↗ {metrics.postsGrowth}</div>
                    </div>
                    <div className="grid grid-cols-2 gap-6 pt-4 border-t border-zinc-900">
                        <div>
                            <div className="text-gray-600 text-xs font-medium mb-1">AVG / WEEK</div>
                            <div className="text-white text-lg font-bold">{metrics.avgPostsPerWeek}</div>
                        </div>
                        <div>
                            <div className="text-gray-600 text-xs font-medium mb-1">EFFICIENCY</div>
                            <div className="text-white text-lg font-bold">{metrics.efficiency}</div>
                        </div>
                    </div>
                </div>

                {/* Total Impact Card */}
                <div className="bg-black rounded-2xl p-8 border border-zinc-800 hover:border-white transition-all duration-300 group cursor-pointer">
                    <div className="text-gray-500 text-xs font-medium tracking-wider mb-4">TOTAL IMPACT</div>
                    <div className="flex items-baseline gap-3 mb-6">
                        <div className="text-6xl font-bold text-white">{metrics.totalEngagements.toLocaleString()}</div>
                        <div className="text-sm font-medium px-2 py-1 bg-zinc-900 text-white rounded">↗ {metrics.engagementsGrowth}</div>
                    </div>
                    <div className="grid grid-cols-2 gap-6 pt-4 border-t border-zinc-900">
                        <div>
                            <div className="text-gray-600 text-xs font-medium mb-1">LIKES</div>
                            <div className="text-white text-lg font-bold">{metrics.totalLikes.toLocaleString()}</div>
                        </div>
                        <div>
                            <div className="text-gray-600 text-xs font-medium mb-1">COMMS</div>
                            <div className="text-white text-lg font-bold">{metrics.totalComments.toLocaleString()}</div>
                        </div>
                    </div>
                </div>
            </div>

            {/* Content Area: Table + Heatmap */}
            <div className="flex gap-6 h-[calc(100%-180px)]">
                {/* Posts Table */}
                <div className="w-2/3 bg-black rounded-2xl border border-zinc-900 overflow-hidden flex flex-col">
                    <div className="flex items-center justify-between p-5 border-b border-zinc-900">
                        <h2 className="text-white font-bold text-sm tracking-wider">YOUR POSTS</h2>
                        <div className="text-gray-600 text-xs">{posts.length} RECORDS</div>
                    </div>

                    <div className="overflow-auto flex-1 custom-scrollbar">
                        <RecentFeed items={posts} />
                    </div>
                </div>

                {/* Topic Heatmap */}
                <div className="w-1/3 bg-black rounded-2xl border border-zinc-900 flex flex-col overflow-hidden">
                    <div className="flex items-center justify-between p-5 border-b border-zinc-900">
                        <h2 className="text-white font-bold text-sm tracking-wider">TOPIC HEATMAP</h2>
                        <button className="text-gray-600 hover:text-white transition-colors">•••</button>
                    </div>

                    <div className="p-5 flex-1 overflow-y-auto custom-scrollbar">
                        <div className="space-y-4">
                            {topics.map((topic, i) => (
                                <div key={i} className="group cursor-pointer">
                                    <div className="flex justify-between items-center mb-2">
                                        <div className="flex items-center gap-2">
                                            <span className="text-gray-300 font-medium text-sm">#{topic.name}</span>
                                            <span className={`text-[10px] px-1.5 py-0.5 rounded ${topic.sentiment === 'positive' ? 'bg-green-500/20 text-green-400' : 'bg-zinc-800 text-gray-400'
                                                }`}>
                                                {topic.volume} posts
                                            </span>
                                        </div>
                                        <span className="text-white font-bold text-sm">{topic.score}/100</span>
                                    </div>
                                    <div className="h-2 bg-zinc-900 rounded-full overflow-hidden">
                                        <div
                                            className={`h-full rounded-full transition-all duration-500 ${i === 0 ? 'bg-gradient-to-r from-purple-500 to-indigo-500' :
                                                i === 1 ? 'bg-zinc-600' : 'bg-zinc-800'
                                                }`}
                                            style={{ width: `${topic.score}%` }}
                                        />
                                    </div>
                                </div>
                            ))}
                            {topics.length === 0 && (
                                <div className="text-center text-gray-500 py-10">
                                    No topics analyzed yet
                                </div>
                            )}
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
};

// Internal Import for RecentFeed (since we can't easily import the component we just modified if it's default export)
// Ideally we import it. For now, we assume RecentFeed is imported or defined.
// Wait, SimpleDashboard calls existing RecentFeed? No, it implements the table inline in the previous code!
// I need to REPLACE the inline table with the RecentFeed component logic or copy it over?
// The previous code had the table INLINE. 
// User wants me to modify RecentFeed.tsx (which implies RecentFeed is used).
// But SimpleDashboard.tsx viewed in step 478 *implements the table inline* (lines 120-177). 
// It DOES NOT use <RecentFeed />.
// Ah, the user might be using `DeepDiveDashboard` or `RecentFeed` is used elsewhere?
// Or maybe I should refactor `SimpleDashboard` to USE `RecentFeed`?
// Time check: Refactoring might break things. I should UPDATE the inline table in `SimpleDashboard` to match the "Reactions" request 
// AND/OR update `RecentFeed.tsx` if it's used elsewhere.
// The user's active document is `RecentFeed.tsx`.
// But the screenshot they showed looks like `SimpleDashboard` (based on "Posts Output" card).
// Use CAUTION. I will update the table inside `SimpleDashboard` to match the request as well.

// RE-READING SimpleDashboard.tsx:
// It has the table hardcoded.
// I will update the table headers and logic here too.


export default SimpleDashboard;
