import { Alert, ConnectionStatus, ContentItem, DailyStat, HookComparison, Platform, SentimentData, TopicGap, ViralPost, CommentQuestion, Topic } from "./types";

/**
 * DATA SOURCE STATUS (After Backend Integration)
 * 
 * ✅ REAL DATA (from backend API):
 *    - Deep Dive Dashboard: DAILY_STATS, RECENT_CONTENT (see DeepDiveDashboard.tsx)
 *    - These are now fetched from backend_service.py and are NOT used from here
 * 
 * ⚠️  MOCK DATA (still static, awaiting backend features):
 *    - TOPICS: Requires NLP/keyword extraction
 *    - ALERTS: Requires trend detection logic
 *    - TOPIC_GAPS: Requires competitor tracking
 *    - HOOK_COMPARISON: Requires AI analysis
 *    - SENTIMENT_DATA: Requires comment analysis  
 *    - UNANSWERED_QUESTIONS: Requires comment fetching
 *    - VIRAL_TIMELINE: Partial - can be derived from backend feed
 *    - CONNECTIONS: Static configuration
 */

export const CONNECTIONS: ConnectionStatus[] = [
  { platform: Platform.TWITTER, connected: true, lastSynced: '2 mins ago' },
  { platform: Platform.LINKEDIN, connected: true, lastSynced: '2 mins ago' },
  { platform: Platform.YOUTUBE, connected: false },
];

export const DAILY_STATS: DailyStat[] = [
  { date: 'Jan 4', twitter: 4000, linkedin: 2000, youtube: 1000 },
  { date: 'Jan 7', twitter: 12000, linkedin: 5000, youtube: 1500 },
  { date: 'Jan 10', twitter: 18000, linkedin: 8000, youtube: 2000 },
  { date: 'Jan 13', twitter: 28000, linkedin: 12000, youtube: 3500 },
  { date: 'Jan 16', twitter: 42000, linkedin: 18000, youtube: 5000 },
  { date: 'Jan 21', twitter: 55000, linkedin: 22000, youtube: 8000 },
  { date: 'Jan 28', twitter: 75000, linkedin: 35000, youtube: 12000 },
];

export const RECENT_CONTENT: ContentItem[] = [
  { id: '1', platform: Platform.TWITTER, snippet: 'Just launched the new feature...', date: 'Oct 28', impressions: 45000, engagementRate: 3.5, grade: 'A' },
  { id: '2', platform: Platform.LINKEDIN, snippet: 'Excited to share our results...', date: 'Oct 27', impressions: 120000, engagementRate: 5.2, grade: 'S' },
  { id: '3', platform: Platform.TWITTER, snippet: 'Quick thought on AI agents...', date: 'Oct 25', impressions: 15000, engagementRate: 2.1, grade: 'C' },
  { id: '4', platform: Platform.LINKEDIN, snippet: 'Networking tip #4: Be genuine...', date: 'Oct 23', impressions: 80000, engagementRate: 4.0, grade: 'B' },
  { id: '5', platform: Platform.YOUTUBE, snippet: 'Full tutorial: Agency Scaling', date: 'Oct 20', impressions: 25000, engagementRate: 8.5, grade: 'S' },
];

export const TOPICS: Topic[] = [
  { name: 'AI Agents', score: 92, volume: 80, sentiment: 'positive' },
  { name: 'SaaS Growth', score: 85, volume: 60, sentiment: 'positive' },
  { name: 'Cold Email', score: 45, volume: 40, sentiment: 'negative' },
  { name: 'Personal Branding', score: 78, volume: 70, sentiment: 'neutral' },
  { name: 'No-Code Tools', score: 65, volume: 50, sentiment: 'positive' },
  { name: 'Founder Health', score: 30, volume: 20, sentiment: 'neutral' },
];

// --- Growth Command Center Data ---

export const ALERTS: Alert[] = [
  { id: '1', type: 'trend', message: "🔥 'SaaS Pricing' is trending up 400%", timestamp: '10m ago' },
  { id: '2', type: 'competitor', message: "⚠️ Competitor X just posted on 'AI Agents'", timestamp: '1h ago' },
  { id: '3', type: 'system', message: "🚀 Your latest post hit the Green Zone (>1k/hr)", timestamp: '2h ago' },
];

export const TOPIC_GAPS: TopicGap[] = [
  { topic: 'AI Agents', competitorHits: 85, myHits: 45, locked: false },
  { topic: 'No-Code', competitorHits: 60, myHits: 55, locked: false },
  { topic: 'SaaS Sales', competitorHits: 90, myHits: 20, locked: true },
  { topic: 'Cold Email', competitorHits: 75, myHits: 10, locked: true },
  { topic: 'Branding', competitorHits: 50, myHits: 5, locked: true },
];

export const HOOK_COMPARISON: HookComparison = {
  id: 'h1',
  winner: {
    text: "Stop trying to sell your agency services like it's 2015. The 'Full Service' model is dead. Here is the new arbitrage...",
    grade: 'S-Tier (Top 1%)',
    metrics: '2.4M Views'
  },
  loser: {
    text: "Here is my product update for the month. We added 3 new features that I think you will like. Check it out below.",
    grade: 'C-Tier (Below Avg)',
    metrics: '1.2K Views'
  },
  aiAnalysis: "The Winner created a 'Negative Curiosity Gap' by declaring a common belief dead. The Loser was transactional and self-serving."
};

export const SENTIMENT_DATA: SentimentData[] = [
  { post: 'Post 1', praise: 65, questions: 20, objections: 15 },
  { post: 'Post 2', praise: 40, questions: 45, objections: 15 },
  { post: 'Post 3', praise: 80, questions: 10, objections: 10 },
  { post: 'Post 4', praise: 30, questions: 30, objections: 40 },
  { post: 'Post 5', praise: 55, questions: 35, objections: 10 },
];

export const UNANSWERED_QUESTIONS: CommentQuestion[] = [
  { id: 'q1', user: 'DesignGuru99', question: "Does this workflow apply to B2B enterprise sales?" },
  { id: 'q2', user: 'StartupMike', question: "What tech stack do I need to implement this agent?" },
  { id: 'q3', user: 'SarahJ', question: "Is this compliant with GDPR regulations?" },
];

export const VIRAL_TIMELINE: ViralPost[] = [
  { id: 'vp1', platform: Platform.LINKEDIN, title: "The Death of SaaS", views: "1.2M", multiplier: 15, date: "Oct 12", topic: "SaaS" },
  { id: 'vp2', platform: Platform.TWITTER, title: "How I built this Agent", views: "850K", multiplier: 12, date: "Oct 15", topic: "AI" },
  { id: 'vp3', platform: Platform.YOUTUBE, title: "Agency Scaling Guide", views: "400K", multiplier: 8, date: "Oct 18", topic: "Growth" },
  { id: 'vp4', platform: Platform.LINKEDIN, title: "Hiring A-Players", views: "2.1M", multiplier: 22, date: "Oct 22", topic: "Hiring" },
  { id: 'vp5', platform: Platform.TWITTER, title: "No-Code Automations", views: "600K", multiplier: 9, date: "Oct 25", topic: "No-Code" },
];