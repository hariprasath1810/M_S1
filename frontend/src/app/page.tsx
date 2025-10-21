"use client";

import { useState, useEffect } from 'react';

export default function Home() {
  const [data, setData] = useState<any[]>([]);
  const [isStreaming, setIsStreaming] = useState(false);

  useEffect(() => {
    if (!isStreaming) return;

    const eventSource = new EventSource('http://localhost:8000/stream/give me a price recommendation for a SKU');

    eventSource.onmessage = (event) => {
      const newChunk = JSON.parse(event.data);
      setData((prevData) => [...prevData, newChunk]);
    };

    eventSource.onerror = (error) => {
      console.error('EventSource failed:', error);
      eventSource.close();
      setIsStreaming(false);
    };

    return () => {
      eventSource.close();
    };
  }, [isStreaming]);

  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24">
      <h1 className="text-4xl font-bold mb-8">Agentic Pricing Optimization System</h1>
      <button
        onClick={() => setIsStreaming((prev) => !prev)}
        className="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded mb-8"
      >
        {isStreaming ? 'Stop Streaming' : 'Start Streaming'}
      </button>
      <div className="w-full max-w-4xl h-96 bg-gray-800 text-white p-4 rounded-lg overflow-y-auto">
        <pre>{JSON.stringify(data, null, 2)}</pre>
      </div>
    </main>
  );
}
