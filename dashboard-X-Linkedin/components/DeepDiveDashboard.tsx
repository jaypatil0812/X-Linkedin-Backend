import React, { useState, useEffect } from 'react';
import { Sparkles, Loader2, X, AlertCircle } from 'lucide-react';
import AttentionChart from './AttentionChart';
import RecentFeed from './RecentFeed';
import StatCard from './StatCard';
import TopicBubbles from './TopicBubbles';
import { TOPICS } from '../constants';  // Keep TOPICS as mock for now
import { analyzePerformance } from '../services/geminiService';
import { fetchDashboardData } from '../services/backendService';
import { DailyStat, ContentItem } from '../types';

interface DeepDiveDashboardProps {
  isDarkMode: boolean;
}

const DeepDiveDashboard: React.FC<DeepDiveDashboardProps> = ({ isDarkMode }) => {
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [aiInsights, setAiInsights] = useState<string | null>(null);
  const [showInsightsModal, setShowInsightsModal] = useState(false);

  // Real data state
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [dailyStats, setDailyStats] = useState<DailyStat[]>([]);
  const [recentContent, setRecentContent] = useState<ContentItem[]>([]);
  const [totalImpressions, setTotalImpressions] = useState('0');
  const [totalEngagement, setTotalEngagement] = useState('0');
  const [impressionsGrowth, setImpressionsGrowth] = useState(0);
  const [engagementGrowth, setEngagementGrowth] = useState(0);

  // Fetch data on mount
  useEffect(() => {
    const loadData = async () => {
      try {
        setIsLoading(true);
        setError(null);

        const data = await fetchDashboardData();

        setDailyStats(data.dailyStats);
        setRecentContent(data.recentContent);
        setTotalImpressions(data.totalImpressions);
        setTotalEngagement(data.totalEngagement);
        setImpressionsGrowth(data.impressionsGrowth);
        setEngagementGrowth(data.engagementGrowth);

      } catch (err) {
        console.error('Failed to load dashboard data:', err);
        setError('Failed to load dashboard data. Make sure the backend server is running.');
      } finally {
        setIsLoading(false);
      }
    };

    loadData();
  }, []);

  const handleGenerateInsights = async () => {
    setIsAnalyzing(true);
    setShowInsightsModal(true);
    setAiInsights(null);
    const result = await analyzePerformance(recentContent, dailyStats);
    setAiInsights(result);
    setIsAnalyzing(false);
  };

  // Show loading state
  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-full">
        <div className="text-center">
          <Loader2 className="animate-spin mx-auto mb-4 text-indigo-500" size={40} />
          <p className="text-gray-500 dark:text-gray-400">Loading dashboard data...</p>
        </div>
      </div>
    );
  }

  // Show error state
  if (error) {
    return (
      <div className="flex items-center justify-center h-full">
        <div className="text-center max-w-md">
          <AlertCircle className="mx-auto mb-4 text-red-500" size={48} />
          <h3 className="text-lg font-bold text-gray-800 dark:text-white mb-2">Connection Error</h3>
          <p className="text-gray-600 dark:text-gray-400 mb-4">{error}</p>
          <p className="text-sm text-gray-500 dark:text-gray-500">
            Start the backend server with: <code className="bg-gray-100 dark:bg-slate-800 px-2 py-1 rounded">python backend_service.py</code>
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className="flex flex-col h-full gap-4 relative">
      {/* Toolbar */}
      <div className="flex justify-between items-center bg-white dark:bg-slate-900 p-3 rounded-xl border border-gray-200 dark:border-slate-800 shadow-sm flex-none">
        <div className="flex items-center gap-2">
          <h2 className="text-sm font-bold text-gray-700 dark:text-gray-200">Cross-Platform Analytics</h2>
        </div>
        <button
          onClick={handleGenerateInsights}
          disabled={isAnalyzing}
          className="flex items-center gap-2 bg-gradient-to-r from-indigo-600 to-violet-600 hover:from-indigo-700 hover:to-violet-700 text-white px-3 py-1.5 rounded-full text-xs font-medium shadow-md transition-all disabled:opacity-70 disabled:cursor-not-allowed"
        >
          {isAnalyzing ? <Loader2 className="animate-spin" size={12} /> : <Sparkles size={12} />}
          <span>{isAnalyzing ? "Thinking..." : "Generate Report"}</span>
        </button>
      </div>

      <div className="flex-1 min-h-0 grid grid-rows-[45%_1fr] gap-4">

        {/* Top Row: Chart (Left) + Stats (Right) */}
        <div className="grid grid-cols-1 lg:grid-cols-4 gap-4 h-full min-h-0">
          {/* Chart Area */}
          <div className="lg:col-span-3 bg-white dark:bg-slate-900 rounded-2xl border border-gray-200/60 dark:border-slate-800 shadow-sm p-1 flex flex-col h-full overflow-hidden transition-colors duration-300">
            <AttentionChart data={DAILY_STATS} isDarkMode={isDarkMode} />
          </div>

          {/* KPI Cards Stack */}
          <div className="lg:col-span-1 flex flex-col gap-4 h-full">
            <StatCard title="Impressions" value="1.2M" growth={15} />
            <StatCard title="Engagements" value="350K" growth={8} />
          </div>
        </div>

        {/* Bottom Row: Feed (Left) + Topics (Right) */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-4 h-full min-h-0">
          {/* Feed - Takes up 2 columns */}
          <div className="lg:col-span-2 h-full min-h-0">
            <RecentFeed items={RECENT_CONTENT} />
          </div>

          {/* Topics - Takes up 1 column */}
          <div className="lg:col-span-1 h-full min-h-0">
            <TopicBubbles topics={TOPICS} />
          </div>
        </div>
      </div>

      {/* AI Insights Modal Overlay */}
      {showInsightsModal && (
        <div className="absolute inset-0 z-50 flex items-center justify-center p-4 bg-black/40 backdrop-blur-sm animate-in fade-in duration-200 rounded-2xl">
          <div className="bg-white dark:bg-slate-900 rounded-2xl shadow-2xl w-full max-w-2xl max-h-[90%] flex flex-col animate-in zoom-in-95 duration-200 border border-gray-100 dark:border-slate-800">
            <div className="flex items-center justify-between p-5 border-b border-gray-100 dark:border-slate-800">
              <div className="flex items-center gap-2 text-indigo-700 dark:text-indigo-400">
                <Sparkles size={20} />
                <h3 className="font-bold text-lg text-gray-900 dark:text-white">Strategic Analysis</h3>
              </div>
              <button
                onClick={() => setShowInsightsModal(false)}
                className="p-1 rounded-full hover:bg-gray-100 dark:hover:bg-slate-800 text-gray-400 hover:text-gray-600 dark:hover:text-gray-200 transition-colors"
              >
                <X size={20} />
              </button>
            </div>

            <div className="p-6 overflow-y-auto custom-scrollbar">
              {isAnalyzing ? (
                <div className="flex flex-col items-center justify-center py-12 text-gray-400 dark:text-gray-500">
                  <Loader2 size={40} className="animate-spin mb-4 text-indigo-500" />
                  <p className="text-sm font-medium">Analyzing cross-platform performance patterns...</p>
                </div>
              ) : (
                <div className="prose prose-indigo dark:prose-invert max-w-none">
                  <div className="whitespace-pre-wrap text-gray-700 dark:text-gray-300 leading-relaxed text-sm">
                    {aiInsights}
                  </div>
                </div>
              )}
            </div>

            {!isAnalyzing && (
              <div className="p-4 bg-gray-50 dark:bg-slate-800/50 rounded-b-2xl border-t border-gray-100 dark:border-slate-800 flex justify-end">
                <button
                  onClick={() => setShowInsightsModal(false)}
                  className="px-4 py-2 bg-white dark:bg-slate-800 border border-gray-300 dark:border-slate-600 rounded-lg text-sm font-medium text-gray-700 dark:text-gray-200 hover:bg-gray-50 dark:hover:bg-slate-700 transition-colors"
                >
                  Close Report
                </button>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
};

export default DeepDiveDashboard;