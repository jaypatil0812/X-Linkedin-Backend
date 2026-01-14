/**
 * Backend Service - Connects to Helixar Engine API
 * =================================================
 * Fetches real data from the Python backend and transforms it to match frontend types.
 */

import { ContentItem, DailyStat, Platform } from '../types';

const BACKEND_URL = import.meta.env.VITE_BACKEND_URL || 'http://localhost:5000';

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
        content: string;
        date: string;
        likes: number;
        comments: number;
        shares: number;
        engagement: number;
        virality_score: number;
        impressions: number;
        grade: string;
    }>;
    metrics: {
        total_impressions: number;
        total_engagement: number;
        top_platform: string;
        post_freq: number;
    };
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

        const engagementRate = item.impressions > 0
            ? ((item.engagement / item.impressions) * 100).toFixed(1)
            : '0.0';

        return {
            id: `post-${index}`,
            platform,
            snippet: item.content,
            date: item.date,
            impressions: item.impressions,
            engagementRate: parseFloat(engagementRate),
            grade: (item.grade || 'C') as 'S' | 'A' | 'B' | 'C' | 'D'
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
export async function fetchDashboardData(
    twitterUser: string = 'vedantbuilds',
    linkedinUser: string = 'vedantswami'
): Promise<{
    dailyStats: DailyStat[];
    recentContent: ContentItem[];
    totalImpressions: string;
    totalEngagement: string;
    impressionsGrowth: number;
    engagementGrowth: number;
    userName: string;
}> {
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

        return {
            dailyStats,
            recentContent,
            totalImpressions: formatNumber(data.metrics.total_impressions),
            totalEngagement: formatNumber(data.metrics.total_engagement),
            impressionsGrowth: 0, // TODO: Calculate from historical data
            engagementGrowth: 0,  // TODO: Calculate from historical data
            userName: data.user.name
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
