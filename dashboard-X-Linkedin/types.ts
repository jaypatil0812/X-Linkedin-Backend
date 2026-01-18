export enum Platform {
  LINKEDIN = 'LinkedIn',
  TWITTER = 'Twitter',
  YOUTUBE = 'YouTube'
}

export interface ContentItem {
  id: string;
  platform: Platform;
  snippet: string;
  date: string;
  impressions: number;
  engagementRate: number;
  grade: 'S' | 'A' | 'B' | 'C' | 'D';
  likes?: number;
  comments?: number;
  shares?: number;
  viralityScore?: number;
  fullText?: string;
  url?: string;
}

export interface DailyStat {
  date: string;
  twitter: number;
  linkedin: number;
  youtube: number;
}

export interface Topic {
  name: string;
  score: number; // 0-100 impact
  volume: number; // Size of bubble
  sentiment: 'positive' | 'neutral' | 'negative';
}

export interface ConnectionStatus {
  platform: Platform;
  connected: boolean;
  lastSynced?: string;
}

// --- New Types for Growth Command Center ---

export interface Alert {
  id: string;
  type: 'trend' | 'competitor' | 'system';
  message: string;
  timestamp: string;
}

export interface HookComparison {
  id: string;
  winner: {
    text: string;
    grade: string;
    metrics: string;
  };
  loser: {
    text: string;
    grade: string;
    metrics: string;
  };
  aiAnalysis: string;
}

export interface SentimentData {
  post: string;
  praise: number;
  questions: number;
  objections: number;
}

export interface CommentQuestion {
  id: string;
  user: string;
  question: string;
}

export interface ViralPost {
  id: string;
  platform: Platform;
  thumbnail?: string; // Color placeholder for now
  title: string;
  views: string;
  multiplier: number; // e.g., 15x
  date: string;
  topic: string;
}

export interface TopicGap {
  topic: string;
  competitorHits: number;
  myHits: number;
  locked: boolean;
}