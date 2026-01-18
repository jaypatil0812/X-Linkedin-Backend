import React, { useState } from 'react';
import {
  BarChart3,
  Settings,
  User,
  Moon,
  Sun,
  LayoutGrid
} from 'lucide-react';

import SimpleDashboard from './components/SimpleDashboard';
import DeepDiveDashboard from './components/DeepDiveDashboard';

type View = 'dashboard' | 'deepdive' | 'audience' | 'settings';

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
  const [currentView, setCurrentView] = useState<View>('dashboard');

  const toggleDarkMode = () => setIsDarkMode(!isDarkMode);

  return (
    <div className={`${isDarkMode ? 'dark' : ''} h-full`}>
      <div className="flex h-screen w-full bg-[#f8fafc] dark:bg-[#020617] text-gray-900 dark:text-gray-100 font-sans overflow-hidden transition-colors duration-300">

        {/* Sidebar - Fixed Width */}
        <aside className="w-16 md:w-60 bg-white dark:bg-[#0f172a] border-r border-gray-200 dark:border-slate-800 flex flex-col z-20 shadow-xl transition-all duration-300">
          <div className="h-16 flex items-center justify-center md:justify-start md:px-6 border-b border-gray-100 dark:border-slate-800">
            <div className="w-8 h-8 bg-black rounded-lg flex items-center justify-center text-white font-bold shadow-lg">H</div>
            <h1 className="hidden md:block ml-3 text-lg font-bold tracking-tight text-gray-900 dark:text-white">Helixar</h1>
          </div>

          <nav className="flex-1 space-y-2 p-3 md:p-4">
            <SidebarItem
              icon={LayoutGrid}
              label="Dashboard"
              active={currentView === 'dashboard'}
              onClick={() => setCurrentView('dashboard')}
            />
            <SidebarItem
              icon={BarChart3}
              label="Deep Dive"
              active={currentView === 'deepdive'}
              onClick={() => setCurrentView('deepdive')}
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
          </div>
        </aside>

        {/* Main Content Area */}
        <main className="flex-1 flex flex-col h-full min-w-0 bg-[#f1f5f9] dark:bg-[#020617] overflow-hidden relative">
          {currentView === 'dashboard' && (
            <div className="h-full w-full">
              <SimpleDashboard isDarkMode={isDarkMode} />
            </div>
          )}

          {currentView === 'deepdive' && (
            <div className="h-full w-full p-4">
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