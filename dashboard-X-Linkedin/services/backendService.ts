/**
 * Backend Service - Connects to Helixar Engine API
 * =================================================
 * Fetches real data from the Python backend and transforms it to match frontend types.
 */

import { ContentItem, DailyStat, Platform } from '../types';

const BACKEND_URL = import.meta.env.VITE_BACKEND_URL || 'http://127.0.0.1:5000';

interface BackendResponse<T> {
    success: boolean;
    data?: T;
    error?: string;
    details?: string;
}

interface BackendDashboardData {
    user: {
        name: string;
        total_audience: number;
        profile_pic: string;
    };
    pulse_data: Array<{
        Date: string;
        Platform: string;
        Impressions: number;
        Engagement: number;
    }>;
    recent_feed: Array<{
        platform: string;
        snippet: string;
        fullText?: string;
        url?: string;
        date: string;
        likes: number;
        comments: number;
        shares: number;
        engagement: number;
        viralityScore: number; // Changed from virality_score
        engagementRate: number; // New field
        impressions: number;
        grade: string;
    }>;
    metrics: {
        total_impressions: number;
        total_engagement: number;
        top_platform: string;
        post_freq: number;
    };
    topics?: Array<{
        name: string;
        score: number;
        volume: number;
        sentiment: string;
    }>;
    last_synced?: string;
}

/**
 * Transform backend pulse data to DailyStat[] format
 */
function transformPulseData(backendPulse: BackendDashboardData['pulse_data']): DailyStat[] {
    if (!backendPulse || backendPulse.length === 0) {
        return [];
    }

    // Group by date
    const dateMap = new Map<string, DailyStat>();

    backendPulse.forEach(item => {
        const date = formatDate(item.Date);

        if (!dateMap.has(date)) {
            dateMap.set(date, {
                date,
                twitter: 0,
                linkedin: 0,
                youtube: 0
            });
        }

        const stat = dateMap.get(date)!;
        const impressions = item.Impressions || 0;

        if (item.Platform === 'Twitter') {
            stat.twitter += impressions;
        } else if (item.Platform === 'LinkedIn') {
            stat.linkedin += impressions;
        } else if (item.Platform === 'YouTube') {
            stat.youtube += impressions;
        }
    });

    return Array.from(dateMap.values()).sort((a, b) =>
        new Date(a.date).getTime() - new Date(b.date).getTime()
    );
}

/**
 * Transform backend feed to ContentItem[] format
 */
function transformFeedData(backendFeed: BackendDashboardData['recent_feed']): ContentItem[] {
    if (!backendFeed || backendFeed.length === 0) {
        return [];
    }

    return backendFeed.map((item, index) => {
        const platform = item.platform === 'twitter'
            ? Platform.TWITTER
            : item.platform === 'linkedin'
                ? Platform.LINKEDIN
                : Platform.YOUTUBE;

        return {
            id: `post-${index}`,
            platform,
            snippet: item.snippet, // Direct map
            date: item.date,
            impressions: item.impressions,
            engagementRate: item.engagementRate, // Direct map
            grade: (item.grade || 'C') as 'S' | 'A' | 'B' | 'C' | 'D',
            likes: item.likes,
            comments: item.comments,
            shares: item.shares,
            viralityScore: item.viralityScore,
            fullText: item.fullText,
            url: item.url
        };
    });
}

/**
 * Format large numbers with K/M suffixes
 */
export function formatNumber(num: number): string {
    if (num >= 1000000) {
        return (num / 1000000).toFixed(1) + 'M';
    } else if (num >= 1000) {
        return (num / 1000).toFixed(1) + 'K';
    }
    return num.toString();
}

/**
 * Format date to short month-day format
 */
function formatDate(dateStr: string): string {
    try {
        const date = new Date(dateStr);
        const month = date.toLocaleString('en-US', { month: 'short' });
        const day = date.getDate();
        return `${month} ${day}`;
    } catch {
        return dateStr;
    }
}

/**
 * Fetch dashboard data from backend
 */
export interface DashboardData {
    posts: ContentItem[];
    dailyStats: DailyStat[];
    topics: { name: string; score: number; volume: number; sentiment: string }[];
    metrics: {
        totalPosts: number;
        totalImpressions: number;
        totalEngagements: number;
        totalLikes: number;
        totalComments: number;
        postsGrowth?: string;
        impressionsGrowth?: string;
        engagementsGrowth?: string;
        avgPostsPerWeek?: number;
        efficiency?: string;
    };
    lastSynced: string;
}

/**
 * Fetch dashboard data from backend
 */
export async function fetchDashboardData(
    twitterUser: string = 'vedantbuilds',
    linkedinUser: string = 'vedantswami'
): Promise<DashboardData> {
    try {
        const url = `${BACKEND_URL}/api/dashboard/${twitterUser}?linkedin_user=${linkedinUser}`;
        const response = await fetch(url);

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const result: BackendResponse<BackendDashboardData> = await response.json();

        if (!result.success || !result.data) {
            throw new Error(result.error || 'Failed to fetch data');
        }

        const data = result.data;

        // Transform data
        const dailyStats = transformPulseData(data.pulse_data);
        const recentContent = transformFeedData(data.recent_feed);

        // Calculate real metrics from the feed data
        const totalLikes = data.recent_feed.reduce((sum, item) => sum + (item.likes || 0), 0);
        const totalComments = data.recent_feed.reduce((sum, item) => sum + (item.comments || 0), 0);
        const totalPosts = data.recent_feed.length;

        // Calculate efficiency/avg (simple logic for now)
        const avgPostsPerWeek = Math.round(totalPosts / 4 * 10) / 10;

        return {
            posts: recentContent,
            dailyStats,
            topics: data.topics || [],
            metrics: {
                totalPosts: totalPosts,
                totalImpressions: data.metrics.total_impressions,
                totalEngagements: data.metrics.total_engagement,
                totalLikes: totalLikes,
                totalComments: totalComments,
                postsGrowth: "+12%", // Placeholder until historical data available
                impressionsGrowth: "+15%", // Placeholder
                engagementsGrowth: "+8.4%", // Placeholder
                avgPostsPerWeek: avgPostsPerWeek,
                efficiency: "HIGH"
            },
            lastSynced: data.last_synced || new Date().toISOString()
        };

    } catch (error) {
        console.error('Error fetching dashboard data:', error);
        throw error;
    }
}

/**
 * Health check endpoint
 */
export async function checkBackendHealth(): Promise<boolean> {
    try {
        const response = await fetch(`${BACKEND_URL}/api/health`);
        const result = await response.json();
        return result.status === 'healthy';
    } catch {
        return false;
    }
}
