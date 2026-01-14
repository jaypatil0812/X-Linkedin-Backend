import React from 'react';
import ViralGauge from './ViralGauge';
import TopicGapChart from './TopicGapChart';
import AlertFeed from './AlertFeed';
import HookLab from './HookLab';
import ObjectionRadar from './ObjectionRadar';
import ViralTimeline from './ViralTimeline';
import { 
    ALERTS, 
    HOOK_COMPARISON, 
    SENTIMENT_DATA, 
    TOPIC_GAPS, 
    UNANSWERED_QUESTIONS, 
    VIRAL_TIMELINE 
} from '../constants';

const CommandCenterDashboard: React.FC = () => {
  return (
    <div className="flex flex-col h-full gap-4">
        {/* Row 1: Viral Pulse (25%) */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 h-[25%] min-h-[180px]">
            <div className="md:col-span-1 h-full min-h-0">
                <ViralGauge />
            </div>
            <div className="md:col-span-1 h-full min-h-0">
                <TopicGapChart data={TOPIC_GAPS} />
            </div>
            <div className="md:col-span-1 h-full min-h-0">
                <AlertFeed alerts={ALERTS} />
            </div>
        </div>

        {/* Row 2: Intelligence Engine (45%) */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 h-[45%] min-h-[300px]">
            <div className="h-full min-h-0">
                <HookLab data={HOOK_COMPARISON} />
            </div>
            <div className="h-full min-h-0">
                <ObjectionRadar data={SENTIMENT_DATA} questions={UNANSWERED_QUESTIONS} />
            </div>
        </div>

        {/* Row 3: Blueprint Timeline (30%) */}
        <div className="h-[30%] min-h-[160px]">
            <ViralTimeline posts={VIRAL_TIMELINE} />
        </div>
    </div>
  );
};

export default CommandCenterDashboard;