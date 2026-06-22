import React from 'react';
import { Activity, AlertTriangle, Car, TrendingUp } from 'lucide-react';
import { useStore } from '../store/useStore';

export const Navbar = () => {
  const { currentTab, setCurrentTab } = useStore();

  return (
    <nav className="bg-gray-800/85 backdrop-blur-md border-b border-gray-700 px-8 py-4 flex items-center justify-between sticky top-0 z-50">
      <div className="flex items-center space-x-8">
        <h1 className="text-2xl font-bold text-blue-400 flex items-center mr-4">
          <Activity className="mr-2 h-6 w-6" /> UrbanFlow
        </h1>
        <div className="flex space-x-2">
          <button
            onClick={() => setCurrentTab('command-center')}
            className={`flex items-center px-4 py-2 rounded transition-all text-sm font-medium ${
              currentTab === 'command-center'
                ? 'text-white bg-gray-700 shadow-md shadow-gray-950/20'
                : 'text-gray-400 hover:text-white hover:bg-gray-700/50'
            }`}
          >
            <TrendingUp className="mr-2 h-4 w-4" /> Command Center
          </button>
          <button
            onClick={() => setCurrentTab('parking')}
            className={`flex items-center px-4 py-2 rounded transition-all text-sm font-medium ${
              currentTab === 'parking'
                ? 'text-white bg-gray-700 shadow-md shadow-gray-950/20'
                : 'text-gray-400 hover:text-white hover:bg-gray-700/50'
            }`}
          >
            <Car className="mr-2 h-4 w-4" /> Parking Intel
          </button>
          <button
            onClick={() => setCurrentTab('violations')}
            className={`flex items-center px-4 py-2 rounded transition-all text-sm font-medium ${
              currentTab === 'violations'
                ? 'text-white bg-gray-700 shadow-md shadow-gray-950/20'
                : 'text-gray-400 hover:text-white hover:bg-gray-700/50'
            }`}
          >
            <AlertTriangle className="mr-2 h-4 w-4" /> Violations
          </button>
        </div>
      </div>
      <div className="flex items-center text-xs text-gray-500 font-mono">
        SYSTEM STATUS: ONLINE
      </div>
    </nav>
  );
};
