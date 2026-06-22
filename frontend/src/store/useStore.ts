import { create } from 'zustand';

interface State {
  totalVehicles: number;
  parkingOccupancy: number;
  avgRiskScore: number;
  currentTab: string;
  setAnalytics: (data: { totalVehicles: number; parkingOccupancy: number; avgRiskScore: number }) => void;
  setCurrentTab: (tab: string) => void;
}

export const useStore = create<State>((set) => ({
  totalVehicles: 1245,
  parkingOccupancy: 0.84,
  avgRiskScore: 0.32,
  currentTab: 'command-center',
  setAnalytics: (data) => set(() => ({
    totalVehicles: data.totalVehicles,
    parkingOccupancy: data.parkingOccupancy,
    avgRiskScore: data.avgRiskScore,
  })),
  setCurrentTab: (tab) => set(() => ({
    currentTab: tab,
  })),
}));
