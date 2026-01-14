import React, { useState } from 'react';
import { 
  LayoutDashboard, 
  BarChart3, 
  Settings, 
  User, 
  Moon,
  Sun
} from 'lucide-react';

import CommandCenterDashboard from './components/CommandCenterDashboard';
import DeepDiveDashboard from './components/DeepDiveDashboard';

type View = 'command' | 'deep-dive' | 'audience' | 'settings';

const SidebarItem = ({ 
  icon: Icon, 
  label, 
  active = false, 
  onClick 
}: { 
  icon: any, 
  label: string, 
  active?: boolean,
  onClick: () => void
}) => (
  <button 
    onClick={onClick}
    className={`flex items-center gap-3 w-full p-2.5 rounded-lg transition-all ${active ? 'bg-indigo-600 text-white shadow-lg shadow-indigo-500/20' : 'text-gray-400 hover:bg-slate-800/50 hover:text-gray-200'}`}
  >
    <Icon size={18} />
    <span className="font-medium text-sm">{label}</span>
  </button>
);

function App() {
  const [isDarkMode, setIsDarkMode] = useState(true);
  const [currentView, setCurrentView] = useState<View>('command');

  const toggleDarkMode = () => setIsDarkMode(!isDarkMode);

  return (
    <div className={`${isDarkMode ? 'dark' : ''} h-full`}>
      <div className="flex h-screen w-full bg-[#f8fafc] dark:bg-[#020617] text-gray-900 dark:text-gray-100 font-sans overflow-hidden transition-colors duration-300">
        
        {/* Sidebar - Fixed Width */}
        <aside className="w-16 md:w-60 bg-white dark:bg-[#0f172a] border-r border-gray-200 dark:border-slate-800 flex flex-col z-20 shadow-xl transition-all duration-300">
          <div className="h-16 flex items-center justify-center md:justify-start md:px-6 border-b border-gray-100 dark:border-slate-800">
            <div className="w-8 h-8 bg-indigo-600 rounded-lg flex items-center justify-center text-white font-bold shadow-lg shadow-indigo-500/30">G</div>
            <h1 className="hidden md:block ml-3 text-lg font-bold tracking-tight text-gray-900 dark:text-white">GrowthCmd</h1>
          </div>

          <nav className="flex-1 space-y-2 p-3 md:p-4">
            <SidebarItem 
                icon={LayoutDashboard} 
                label="Command Center" 
                active={currentView === 'command'}
                onClick={() => setCurrentView('command')}
            />
            <SidebarItem 
                icon={BarChart3} 
                label="Deep Dive" 
                active={currentView === 'deep-dive'}
                onClick={() => setCurrentView('deep-dive')}
            />
            <SidebarItem 
                icon={User} 
                label="Audience" 
                active={currentView === 'audience'}
                onClick={() => setCurrentView('audience')}
            />
            <SidebarItem 
                icon={Settings} 
                label="Settings" 
                active={currentView === 'settings'}
                onClick={() => setCurrentView('settings')}
            />
          </nav>

          <div className="p-4 hidden md:flex flex-col gap-4">
             <button 
              onClick={toggleDarkMode}
              className="flex items-center justify-between w-full p-2.5 rounded-lg text-sm font-medium text-gray-500 dark:text-gray-400 hover:bg-gray-100 dark:hover:bg-slate-800 transition-colors"
             >
                <div className="flex items-center gap-3">
                  {isDarkMode ? <Moon size={16} /> : <Sun size={16} />}
                  <span>Theme</span>
                </div>
             </button>

            <div className="bg-gradient-to-br from-indigo-900 to-slate-900 p-4 rounded-xl border border-indigo-500/20 text-white relative overflow-hidden group">
              <div className="absolute inset-0 bg-indigo-500/10 group-hover:bg-indigo-500/20 transition-colors" />
              <h4 className="font-bold text-sm mb-1 relative z-10">Pro Access</h4>
              <p className="text-[10px] text-indigo-200 mb-3 relative z-10">Unlock competitor deep-dives.</p>
              <button className="w-full bg-indigo-500 hover:bg-indigo-400 text-white text-xs font-bold py-1.5 rounded shadow-lg shadow-indigo-500/20 relative z-10 transition-colors">
                Upgrade
              </button>
            </div>
          </div>
        </aside>

        {/* Main Content Area */}
        <main className="flex-1 flex flex-col h-full min-w-0 bg-[#f1f5f9] dark:bg-[#020617] p-4 gap-4 overflow-hidden relative">
            {currentView === 'command' && (
                <div className="h-full w-full animate-in fade-in zoom-in-95 duration-300">
                    <CommandCenterDashboard />
                </div>
            )}
            
            {currentView === 'deep-dive' && (
                <div className="h-full w-full animate-in fade-in zoom-in-95 duration-300">
                    <DeepDiveDashboard isDarkMode={isDarkMode} />
                </div>
            )}

            {(currentView === 'audience' || currentView === 'settings') && (
                <div className="h-full w-full flex items-center justify-center text-gray-400 dark:text-gray-600 animate-in fade-in">
                    <div className="text-center">
                        <User size={48} className="mx-auto mb-4 opacity-20" />
                        <h3 className="text-lg font-bold mb-1">Coming Soon</h3>
                        <p className="text-sm">This module is under development.</p>
                    </div>
                </div>
            )}
        </main>
      </div>
    </div>
  );
}

export default App;