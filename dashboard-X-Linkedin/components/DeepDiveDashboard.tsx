import React, { useState, useEffect } from 'react';
import { Sparkles, Loader2, X, AlertCircle } from 'lucide-react';
import AttentionChart from './AttentionChart';
import RecentFeed from './RecentFeed';
import StatCard from './StatCard';
import TopicBubbles from './TopicBubbles';
import { analyzePerformance } from '../services/geminiService';
import { fetchDashboardData, formatNumber } from '../services/backendService';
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
  const [topics, setTopics] = useState<any[]>([]);

  // Fetch data on mount
  useEffect(() => {
    const loadData = async () => {
      try {
        setIsLoading(true);
        setError(null);

        const data = await fetchDashboardData();

        setDailyStats(data.dailyStats);
        setRecentContent(data.posts); // Corrected: use data.posts

        // Update metrics mapping
        setTotalImpressions(formatNumber(data.metrics.totalImpressions));
        setTotalEngagement(formatNumber(data.metrics.totalEngagements));

        // Parse growth strings to numbers (removing % and +)
        const impGrowth = parseFloat((data.metrics.impressionsGrowth || "0").replace(/[^0-9.-]/g, ''));
        const engGrowth = parseFloat((data.metrics.engagementsGrowth || "0").replace(/[^0-9.-]/g, ''));

        setImpressionsGrowth(impGrowth);
        setEngagementGrowth(engGrowth);
        setTopics(data.topics || []);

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
            <AttentionChart data={dailyStats} isDarkMode={isDarkMode} />
          </div>

          {/* KPI Cards Stack */}
          <div className="lg:col-span-1 flex flex-col gap-4 h-full">
            <StatCard title="Impressions" value={totalImpressions} growth={impressionsGrowth} />
            <StatCard title="Engagements" value={totalEngagement} growth={engagementGrowth} />
          </div>
        </div>

        {/* Bottom Row: Feed (Left) + Topics (Right) */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-4 h-full min-h-0">
          {/* Feed - Takes up 2 columns */}
          <div className="lg:col-span-2 h-full min-h-0">
            <RecentFeed items={recentContent} />
          </div>

          {/* Topics - Takes up 1 column */}
          <div className="lg:col-span-1 h-full min-h-0">
            <TopicBubbles topics={topics} />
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
                className="text-gray-400 hover:text-gray-600 dark:hover:text-gray-200 transition-colors"
              >
                <X size={20} />
              </button>
            </div>

            <div className="flex-1 overflow-y-auto p-5 text-gray-700 dark:text-gray-300">
              {aiInsights ? (
                <div className="prose prose-sm dark:prose-invert max-w-none whitespace-pre-wrap">
                  {aiInsights}
                </div>
              ) : (
                <div className="flex flex-col items-center justify-center py-12">
                  <Loader2 className="animate-spin text-indigo-500 mb-4" size={32} />
                  <p className="text-sm text-gray-500 dark:text-gray-400">Analyzing your content performance...</p>
                </div>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default DeepDiveDashboard;