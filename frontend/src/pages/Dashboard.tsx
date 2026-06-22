import React, { useEffect, useState } from 'react';
import { Navbar } from '../components/Navbar';
import { AlertTriangle, Upload } from 'lucide-react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { useStore } from '../store/useStore';
import { fetchAnalytics, fetchViolations } from '../services/api';
import { useWebSocket } from '../hooks/useWebSocket';

export const Dashboard = () => {
  const { totalVehicles, parkingOccupancy, avgRiskScore, currentTab, setAnalytics } = useStore();
  const fileInputRef = React.useRef<HTMLInputElement>(null);
  const [uploading, setUploading] = React.useState(false);
  const [violations, setViolations] = useState<any[]>([]);

  const loadData = async () => {
    try {
      const analyticsData = await fetchAnalytics();
      setAnalytics({
        totalVehicles: analyticsData.total_vehicles,
        parkingOccupancy: analyticsData.parking_occupancy,
        avgRiskScore: analyticsData.avg_risk_score,
      });
    } catch (e) {
      console.error("Failed to load analytics", e);
    }

    try {
      const violationsData = await fetchViolations();
      setViolations(violationsData);
    } catch (e) {
      console.error("Failed to load violations", e);
    }
  };

  useEffect(() => {
    loadData();
  }, []);

  // Poll for updates every 5 seconds to ensure live telemetry is updated
  useEffect(() => {
    const interval = setInterval(loadData, 5000);
    return () => clearInterval(interval);
  }, []);

  useWebSocket("ws://localhost:8001/api/ws", (msg) => {
    console.log("WebSocket event:", msg);
    loadData();
  });

  const handleUploadClick = () => {
    fileInputRef.current?.click();
  };

  const handleFileChange = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file) return;

    setUploading(true);
    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch("http://localhost:8001/api/upload", {
        method: "POST",
        body: formData,
      });
      const data = await response.json();
      alert(`Upload successful! Job ID: ${data.job_id} is processing.`);
      loadData();
    } catch (error) {
      console.error("Upload failed", error);
      alert("Upload failed. Please check backend connection.");
    } finally {
      setUploading(false);
    }
  };
  
  const data = [
    { time: '08:00', vehicles: 400 },
    { time: '09:00', vehicles: 600 },
    { time: '10:00', vehicles: 550 },
    { time: '11:00', vehicles: 700 },
  ];

  const renderContent = () => {
    switch (currentTab) {
      case 'parking':
        return (
          <div>
            <header className="mb-8">
              <h2 className="text-3xl font-semibold">Parking Intelligence</h2>
              <p className="text-gray-400 mt-1">Real-time occupancy metrics for PKLot restricted zones.</p>
            </header>
            
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
              <div className="bg-gray-800 p-6 rounded-lg border border-gray-700 shadow-lg">
                <h3 className="text-gray-400 text-sm font-medium">Total Slots</h3>
                <p className="text-3xl font-bold mt-2">20</p>
              </div>
              <div className="bg-gray-800 p-6 rounded-lg border border-gray-700 shadow-lg">
                <h3 className="text-gray-400 text-sm font-medium">Occupied Slots</h3>
                <p className="text-3xl font-bold mt-2 text-blue-400">
                  {(20 * parkingOccupancy).toFixed(0)}
                </p>
              </div>
              <div className="bg-gray-800 p-6 rounded-lg border border-gray-700 shadow-lg">
                <h3 className="text-gray-400 text-sm font-medium">Vacant Slots</h3>
                <p className="text-3xl font-bold mt-2 text-green-400">
                  {(20 * (1 - parkingOccupancy)).toFixed(0)}
                </p>
              </div>
              <div className="bg-gray-800 p-6 rounded-lg border border-gray-700 shadow-lg">
                <h3 className="text-gray-400 text-sm font-medium">Occupancy Rate</h3>
                <p className="text-3xl font-bold mt-2 text-yellow-400">
                  {(parkingOccupancy * 100).toFixed(0)}%
                </p>
              </div>
            </div>

            <div className="bg-gray-800 p-6 rounded-lg border border-gray-700 shadow-lg">
              <h3 className="text-lg font-medium mb-4">Lot Space Spatial Map</h3>
              <div className="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-5 gap-4">
                {Array.from({ length: 20 }).map((_, idx) => {
                  const isOccupied = idx < Math.round(20 * parkingOccupancy);
                  return (
                    <div
                      key={idx}
                      className={`h-24 rounded border flex flex-col justify-between p-3 transition-all ${
                        isOccupied
                          ? 'bg-blue-600/10 border-blue-500/50 text-blue-400 shadow-[0_0_15px_rgba(59,130,246,0.1)]'
                          : 'bg-green-600/10 border-green-500/50 text-green-400 shadow-[0_0_15px_rgba(34,197,94,0.1)]'
                      }`}
                    >
                      <span className="text-xs font-semibold text-gray-400">Space #{100 + idx}</span>
                      <span className="text-sm font-bold self-end">
                        {isOccupied ? 'Occupied' : 'Vacant'}
                      </span>
                    </div>
                  );
                })}
              </div>
            </div>
          </div>
        );

      case 'violations':
        return (
          <div>
            <header className="mb-8">
              <h2 className="text-3xl font-semibold">Security & Violations Log</h2>
              <p className="text-gray-400 mt-1">Real-time list of detected traffic and parking offenses.</p>
            </header>

            <div className="bg-gray-800 rounded-lg border border-gray-700 shadow-lg overflow-hidden">
              <div className="overflow-x-auto">
                <table className="w-full text-left border-collapse">
                  <thead>
                    <tr className="bg-gray-700/50 text-gray-400 text-sm font-medium border-b border-gray-700">
                      <th className="p-4">Event Type</th>
                      <th className="p-4">Vehicle ID</th>
                      <th className="p-4">Timestamp</th>
                      <th className="p-4">Confidence</th>
                      <th className="p-4">Explanation</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-gray-700 text-sm">
                    {violations.length === 0 ? (
                      <tr>
                        <td colSpan={5} className="p-8 text-center text-gray-400">
                          No violations recorded. Upload a video to start analysis.
                        </td>
                      </tr>
                    ) : (
                      violations.map((v) => (
                        <tr key={v.id} className="hover:bg-gray-700/30 transition-colors">
                          <td className="p-4 font-semibold text-red-400 flex items-center">
                            <AlertTriangle size={16} className="mr-2 text-red-500" />
                            {v.event_type}
                          </td>
                          <td className="p-4 text-gray-300 font-mono">{v.vehicle_id}</td>
                          <td className="p-4 text-gray-400">
                            {new Date(v.timestamp).toLocaleTimeString()}
                          </td>
                          <td className="p-4">
                            <span className="px-2 py-1 rounded text-xs font-bold bg-red-500/10 text-red-400">
                              {(v.confidence * 100).toFixed(0)}%
                            </span>
                          </td>
                          <td className="p-4 text-gray-400">{v.explanation}</td>
                        </tr>
                      ))
                    )}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        );

      case 'command-center':
      default:
        return (
          <>
            <header className="flex justify-between items-center mb-8">
              <h2 className="text-3xl font-semibold">City Analytics Dashboard</h2>
              <input 
                type="file" 
                accept="video/*" 
                ref={fileInputRef} 
                onChange={handleFileChange} 
                className="hidden" 
              />
              <button 
                onClick={handleUploadClick}
                disabled={uploading}
                className="bg-blue-600 hover:bg-blue-700 disabled:bg-blue-800 px-4 py-2 rounded flex items-center shadow-lg shadow-blue-500/20 transition-all">
                <Upload className="mr-2 h-4 w-4" /> {uploading ? "Uploading..." : "Upload Video"}
              </button>
            </header>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
              <div className="bg-gray-800 p-6 rounded-lg border border-gray-700 shadow-lg relative overflow-hidden group">
                <div className="absolute inset-0 bg-gradient-to-r from-blue-600/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
                <h3 className="text-gray-400 text-sm font-medium">Total Vehicles</h3>
                <p className="text-3xl font-bold mt-2">{totalVehicles}</p>
              </div>
              <div className="bg-gray-800 p-6 rounded-lg border border-gray-700 shadow-lg relative overflow-hidden group">
                <div className="absolute inset-0 bg-gradient-to-r from-green-600/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
                <h3 className="text-gray-400 text-sm font-medium">Parking Occupancy</h3>
                <p className="text-3xl font-bold mt-2">{(parkingOccupancy * 100).toFixed(0)}%</p>
              </div>
              <div className="bg-gray-800 p-6 rounded-lg border border-gray-700 shadow-lg relative overflow-hidden group">
                <div className="absolute inset-0 bg-gradient-to-r from-yellow-600/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
                <h3 className="text-gray-400 text-sm font-medium">Avg Risk Score</h3>
                <p className="text-3xl font-bold mt-2 text-yellow-400">{avgRiskScore}</p>
              </div>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <div className="bg-gray-800 p-6 rounded-lg border border-gray-700 shadow-lg h-96 flex flex-col">
                <h3 className="text-lg font-medium mb-4">Traffic Density Trends</h3>
                <div className="flex-1 w-full min-h-0">
                  <ResponsiveContainer width="100%" height="100%">
                    <AreaChart data={data} margin={{ top: 10, right: 10, left: -10, bottom: 0 }}>
                      <defs>
                        <linearGradient id="colorVehicles" x1="0" y1="0" x2="0" y2="1">
                          <stop offset="5%" stopColor="#3B82F6" stopOpacity={0.8}/>
                          <stop offset="95%" stopColor="#3B82F6" stopOpacity={0}/>
                        </linearGradient>
                      </defs>
                      <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                      <XAxis dataKey="time" stroke="#9CA3AF" />
                      <YAxis stroke="#9CA3AF" />
                      <Tooltip contentStyle={{ backgroundColor: '#1F2937', border: '1px solid #374151', borderRadius: '0.5rem' }} />
                      <Area type="monotone" dataKey="vehicles" stroke="#3B82F6" fillOpacity={1} fill="url(#colorVehicles)" />
                    </AreaChart>
                  </ResponsiveContainer>
                </div>
              </div>
              
              <div className="bg-gray-800 p-6 rounded-lg border border-gray-700 shadow-lg h-96 overflow-auto">
                <h3 className="text-lg font-medium mb-4">Recent Violations</h3>
                <div className="space-y-4">
                  {violations.length === 0 ? (
                    <p className="text-gray-400 text-sm text-center py-8">No violations detected</p>
                  ) : (
                    violations.slice(0, 5).map((v) => (
                      <div key={v.id} className="flex items-center justify-between p-4 bg-gray-700/50 hover:bg-gray-700 rounded transition-colors border border-gray-600/50">
                        <div className="flex items-center">
                          <div className="h-10 w-10 rounded-full bg-red-500/20 flex items-center justify-center text-red-500 shadow-[0_0_15px_rgba(239,68,68,0.3)]">
                            <AlertTriangle size={20} />
                          </div>
                          <div className="ml-4">
                            <p className="font-medium text-gray-100">{v.event_type}</p>
                            <p className="text-sm text-gray-400">Vehicle ID: {v.vehicle_id} • {v.explanation}</p>
                          </div>
                        </div>
                        <span className="text-red-400 font-bold bg-red-500/10 px-2 py-1 rounded">
                          {(v.confidence * 100).toFixed(0)}%
                        </span>
                      </div>
                    ))
                  )}
                </div>
              </div>
            </div>
          </>
        );
    }
  };

  return (
    <div className="min-h-screen bg-gray-900 text-white font-sans flex flex-col">
      <Navbar />

      <div className="flex-1 overflow-auto p-8">
        {renderContent()}
      </div>
    </div>
  );
};
