"use client";

import React from 'react';

interface AIAnalysisPanelProps {
  data: {
    trends: string;
    anomalies: string;
    predictions: string;
  };
}

const AIAnalysisPanel: React.FC<AIAnalysisPanelProps> = ({ data }) => {
  return (
    <div className="bg-gray-800 text-white p-4 rounded-lg">
      <h2 className="text-xl font-bold mb-4">AI Analysis Panel</h2>
      <p><strong>Trends:</strong> {data.trends}</p>
      <p><strong>Anomalies:</strong> {data.anomalies}</p>
      <p><strong>Predictions:</strong> {data.predictions}</p>
    </div>
  );
};

export default AIAnalysisPanel;
