"use client";

import React from 'react';
import { USMap } from 'react-us-map';
import { scaleQuantile } from 'd3-scale';

interface WorkforceHeatmapProps {
  data: {
    state: string;
    workforce_count: number;
  }[];
}

const WorkforceHeatmap: React.FC<WorkforceHeatmapProps> = ({ data }) => {
  const states = data.map((d) => d.state);
  const counts = data.map((d) => d.workforce_count);
  const colorScale = scaleQuantile<string>()
    .domain(counts)
    .range(['#ffffcc', '#a1dab4', '#41b6c4', '#2c7fb8', '#253494']);

  const statesConfig = states.reduce((acc, state) => {
    const count = data.find((d) => d.state === state)?.workforce_count;
    acc[state] = {
      fill: count ? colorScale(count) : '#ccc',
    };
    return acc;
  }, {} as { [key: string]: { fill: string } });

  return (
    <div className="bg-gray-800 text-white p-4 rounded-lg">
      <h2 className="text-xl font-bold mb-4">Workforce Heatmap</h2>
      <USMap statesConfig={statesConfig} />
    </div>
  );
};

export default WorkforceHeatmap;
