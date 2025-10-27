"use client";

import { useState, useEffect } from 'react';
import AIAnalysisPanel from '../components/AIAnalysisPanel';
import WorkforceHeatmap from '../components/WorkforceHeatmap';
import DemandForecast from '../components/DemandForecast';
import CapacityGanttChart from '../components/CapacityGanttChart';
import DisruptionManagement from '../components/DisruptionManagement';
import CapacityPlanning from '../components/CapacityPlanning';

export default function Home() {
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    fetch('http://localhost:8000/data')
      .then((res) => res.json())
      .then((data) => {
        setData(data);
      });
  }, []);

  if (!data) {
    return <div>Loading...</div>;
  }

  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24 bg-gray-900 text-white">
      <h1 className="text-4xl font-bold mb-8">Agentic Pricing Optimization System</h1>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 w-full max-w-7xl">
        <div className="col-span-1">
          <AIAnalysisPanel data={data.ai_analysis} />
        </div>
        <div className="col-span-1">
          <WorkforceHeatmap data={data.workforce_heatmap} />
        </div>
        <div className="col-span-1">
          <DemandForecast data={data.demand_forecast} />
        </div>
        <div className="col-span-1">
          <CapacityGanttChart data={data.capacity_gantt} />
        </div>
        <div className="col-span-1">
          <DisruptionManagement data={data.disruption_management} />
        </div>
        <div className="col-span-1">
          <CapacityPlanning data={data.capacity_planning} />
        </div>
      </div>
    </main>
  );
}
