import React, { useMemo } from 'react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { DailyStat } from '../types';
import { Twitter, Linkedin, Youtube } from 'lucide-react';
import { formatNumber } from '../services/backendService';

interface AttentionChartProps {
  data: DailyStat[];
  isDarkMode?: boolean;
}

const AttentionChart: React.FC<AttentionChartProps> = ({ data, isDarkMode = false }) => {
  const chartData = data.map(d => ({
    ...d,
    total: d.twitter + d.linkedin + d.youtube
  }));

  // Calculate total and growth dynamically
  const { totalValue, growthPercent } = useMemo(() => {
    if (chartData.length === 0) {
      return { totalValue: '0', growthPercent: 0 };
    }

    // Sum all impressions
    const total = chartData.reduce((sum, item) => sum + item.total, 0);

    // Calculate growth (compare last week vs previous week if we have enough data)
    let growth = 0;
    if (chartData.length >= 14) {
      const lastWeekTotal = chartData.slice(-7).reduce((sum, item) => sum + item.total, 0);
      const previousWeekTotal = chartData.slice(-14, -7).reduce((sum, item) => sum + item.total, 0);
      if (previousWeekTotal > 0) {
        growth = ((lastWeekTotal - previousWeekTotal) / previousWeekTotal) * 100;
      }
    }

    return {
      totalValue: formatNumber(total),
      growthPercent: Math.round(growth * 10) / 10  // Round to 1 decimal
    };
  }, [chartData]);

  const axisColor = isDarkMode ? '#64748b' : '#94a3b8';
  const gridColor = isDarkMode ? '#1e293b' : '#f1f5f9';
  const tooltipBg = isDarkMode ? '#0f172a' : '#ffffff';
  const tooltipBorder = isDarkMode ? '#334155' : '#e2e8f0';
  const tooltipText = isDarkMode ? '#f1f5f9' : '#1e293b';

  return (
    <div className="w-full h-full flex flex-col p-5">
      <div className="flex justify-between items-start mb-4 flex-none">
        <div>
          <h2 className="text-lg font-bold text-gray-800 dark:text-white">Total Attention Score</h2>
          <div className="flex items-center gap-2 mt-1">
            <span className="text-2xl font-bold text-gray-900 dark:text-gray-100">{totalValue}</span>
            {growthPercent !== 0 && (
              <span className={`text-xs font-semibold px-2 py-0.5 rounded-full ${growthPercent > 0
                  ? 'text-green-500 bg-green-50 dark:bg-green-900/30'
                  : 'text-red-500 bg-red-50 dark:bg-red-900/30'
                }`}>
                {growthPercent > 0 ? '+' : ''}{growthPercent}%
              </span>
            )}
          </div>
        </div>

        <div className="flex items-center gap-3 text-xs font-medium text-gray-500 dark:text-gray-400 bg-gray-50 dark:bg-slate-800 p-1.5 rounded-lg border border-gray-100 dark:border-slate-700">
          <div className="flex items-center gap-1.5 px-2">
            <div className="w-2 h-2 rounded-full bg-[#3b82f6]"></div>
            <span>Aggregate</span>
          </div>
          <div className="w-px h-3 bg-gray-300 dark:bg-slate-600"></div>
          <div className="flex items-center gap-1.5 px-2 opacity-50">
            <Twitter size={12} />
          </div>
          <div className="flex items-center gap-1.5 px-2 opacity-50">
            <Linkedin size={12} />
          </div>
          <div className="flex items-center gap-1.5 px-2 opacity-50">
            <Youtube size={12} />
          </div>
        </div>
      </div>

      <div className="flex-1 w-full min-h-0">
        <ResponsiveContainer width="100%" height="100%">
          <AreaChart
            data={chartData}
            margin={{ top: 5, right: 0, left: -20, bottom: 0 }}
          >
            <defs>
              <linearGradient id="colorTotal" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#4f46e5" stopOpacity={0.2} />
                <stop offset="95%" stopColor="#4f46e5" stopOpacity={0} />
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" vertical={false} stroke={gridColor} />
            <XAxis
              dataKey="date"
              axisLine={false}
              tickLine={false}
              tick={{ fill: axisColor, fontSize: 11 }}
              dy={10}
            />
            <YAxis
              axisLine={false}
              tickLine={false}
              tick={{ fill: axisColor, fontSize: 11 }}
              tickFormatter={(value) => `${value / 1000}K`}
            />
            <Tooltip
              contentStyle={{
                borderRadius: '8px',
                border: `1px solid ${tooltipBorder}`,
                backgroundColor: tooltipBg,
                boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)',
                fontSize: '12px',
                padding: '8px 12px',
                color: tooltipText
              }}
              itemStyle={{ color: tooltipText }}
              formatter={(value: number) => [value.toLocaleString(), 'Views']}
            />
            <Area
              type="monotone"
              dataKey="total"
              stroke="#4f46e5"
              strokeWidth={2.5}
              fillOpacity={1}
              fill="url(#colorTotal)"
            />
          </AreaChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};

export default AttentionChart;