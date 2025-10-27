"use client";

import React from 'react';

interface CapacityPlanningProps {
  data: {
    current_capacity: number;
    simulated_capacity: number;
    recommendation: string;
  };
}

const CapacityPlanning: React.FC<CapacityPlanningProps> = ({ data }) => {
  return (
    <div className="bg-gray-800 text-white p-4 rounded-lg">
      <h2 className="text-xl font-bold mb-4">Capacity Planning</h2>
      <p><strong>Current Capacity:</strong> {data.current_capacity}</p>
      <p><strong>Simulated Capacity:</strong> {data.simulated_capacity}</p>
      <p><strong>Recommendation:</strong> {data.recommendation}</p>
    </div>
  );
};

export default CapacityPlanning;
