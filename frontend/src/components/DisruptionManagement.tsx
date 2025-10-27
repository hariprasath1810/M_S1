"use client";

import React from 'react';

interface DisruptionManagementProps {
  data: {
    disruption: string;
    location: string;
    mitigation: string;
  };
}

const DisruptionManagement: React.FC<DisruptionManagementProps> = ({ data }) => {
  return (
    <div className="bg-gray-800 text-white p-4 rounded-lg">
      <h2 className="text-xl font-bold mb-4">Disruption Management</h2>
      <p><strong>Disruption:</strong> {data.disruption}</p>
      <p><strong>Location:</strong> {data.location}</p>
      <p><strong>Mitigation:</strong> {data.mitigation}</p>
    </div>
  );
};

export default DisruptionManagement;
