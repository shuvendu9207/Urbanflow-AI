import React from 'react';
import { Activity, AlertTriangle, Car, TrendingUp } from 'lucide-react';
import { useStore } from '../store/useStore';

export const Sidebar = () => {
  const { currentTab, setCurrentTab } = useStore();

  return (
    <div className="w-64 bg-gray-800 border-r border-gray-700 p-4">
      <h1 className="text-2xl font-bold text-blue-400 mb-8 flex items-center">
        <Activity className="mr-2" /> UrbanFlow
      </h1>
      <nav className="space-y-4">
        <button
          onClick={() => setCurrentTab('command-center')}
          className={`w-full flex items-center p-2 rounded text-left transition-colors ${
            currentTab === 'command-center' ? 'text-white bg-gray-700' : 'text-gray-300 hover:text-white hover:bg-gray-700/50'
          }`}
        >
          <TrendingUp className="mr-3 h-5 w-5" /> Command Center
        </button>
        <button
          onClick={() => setCurrentTab('parking')}
          className={`w-full flex items-center p-2 rounded text-left transition-colors ${
            currentTab === 'parking' ? 'text-white bg-gray-700' : 'text-gray-300 hover:text-white hover:bg-gray-700/50'
          }`}
        >
          <Car className="mr-3 h-5 w-5" /> Parking Intel
        </button>
        <button
          onClick={() => setCurrentTab('violations')}
          className={`w-full flex items-center p-2 rounded text-left transition-colors ${
            currentTab === 'violations' ? 'text-white bg-gray-700' : 'text-gray-300 hover:text-white hover:bg-gray-700/50'
          }`}
        >
          <AlertTriangle className="mr-3 h-5 w-5" /> Violations
        </button>
      </nav>
    </div>
  );
};
