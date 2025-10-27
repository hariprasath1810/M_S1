"use client";

import React from 'react';
import { Gantt } from '@svar-ui/react-gantt';

interface CapacityGanttChartProps {
  data: {
    id: string;
    name: string;
    start: string;
    end: string;
    progress: number;
  }[];
}

const CapacityGanttChart: React.FC<CapacityGanttChartProps> = ({ data }) => {
  const tasks = data.map((task) => ({
    id: task.id,
    text: task.name,
    start: new Date(task.start),
    end: new Date(task.end),
    progress: task.progress,
  }));

  return (
    <div className="bg-gray-800 text-white p-4 rounded-lg">
      <h2 className="text-xl font-bold mb-4">Capacity Gantt Chart</h2>
      <Gantt tasks={tasks} />
    </div>
  );
};

export default CapacityGanttChart;
