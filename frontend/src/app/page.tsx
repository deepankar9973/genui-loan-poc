'use client';

import { useState } from 'react';
import Image from "next/image";
import { JsonRenderer } from '@/components/JsonRenderer';
import { ComponentConfig } from '@/types/ui';

export default function Home() {
  const [uiConfig, setUiConfig] = useState<ComponentConfig | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const generateUI = async () => {
    setLoading(true);
    setError(null);

    try {
      console.log('Fetching UI config...');
      const response = await fetch('http://localhost:8005/generate-ui', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          prompt: 'Create a loan selection screen with amount slider and EMI display',
        }),
      });

      if (!response.ok) {
        throw new Error('Failed to fetch UI configuration');
      }

      const data = await response.json();
      // Add detailed logging
      console.log('Received UI config:', JSON.stringify(data, null, 2));
      console.log('Component structure:', data?.props?.children?.map(child => child.name));
      
      setUiConfig(data as ComponentConfig);
    } catch (err) {
      console.error('Error:', err);
      setError('Failed to load the UI configuration');
    } finally {
      setLoading(false);
    }
  };

  // Add debug render log
  console.log('Current UI config:', uiConfig);

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <header className="border-b">
        <div className="container mx-auto py-4">
          <Image
            className="dark:invert"
            src="/next.svg"
            alt="Next.js logo"
            width={120}
            height={30}
            priority
          />
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto py-8">
        {/* Generate UI Button */}
        <div className="max-w-2xl mx-auto mb-8">
          <button
            onClick={generateUI}
            disabled={loading}
            className="w-full bg-blue-500 text-white py-2 px-4 rounded-md hover:bg-blue-600 disabled:bg-blue-300"
          >
            {loading ? 'Generating...' : 'Generate Loan UI'}
          </button>
        </div>

        {/* Error Display */}
        {error && (
          <div className="max-w-2xl mx-auto mb-6 bg-red-50 border border-red-200 text-red-600 p-4 rounded-lg">
            {error}
          </div>
        )}

        {/* Loading State */}
        {loading && (
          <div className="max-w-2xl mx-auto space-y-4 animate-pulse">
            <div className="h-8 bg-gray-200 rounded w-1/3"></div>
            <div className="h-32 bg-gray-200 rounded"></div>
            <div className="h-32 bg-gray-200 rounded"></div>
          </div>
        )}

        {/* Generated UI */}
        {!loading && uiConfig && (
          <div className="max-w-2xl mx-auto">
            <JsonRenderer config={uiConfig} />
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="border-t mt-auto">
        <div className="container mx-auto py-6">
          <div className="flex gap-6 items-center justify-center flex-wrap">
            <a
              href="https://nextjs.org/learn"
              target="_blank"
              rel="noopener noreferrer"
              className="flex items-center gap-2 text-sm text-muted-foreground hover:text-foreground transition-colors"
            >
              <Image
                src="/file.svg"
                alt="Learn icon"
                width={16}
                height={16}
                className="opacity-70"
              />
              Learn Next.js
            </a>
          </div>
        </div>
      </footer>
    </div>
  );
}