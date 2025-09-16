'use client';

import { useState, useEffect } from 'react';
import Image from "next/image";
import { JsonRenderer } from '@/components/JsonRenderer';
import { ComponentConfig } from '@/types/ui';

interface User {
  id: string;
  name: string;
  tech_familiarity: string;
  income_category: string;
  preferred_view: string;
}

export default function Home() {
  const [uiConfig, setUiConfig] = useState<ComponentConfig | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [users, setUsers] = useState<User[]>([]);
  const [selectedUser, setSelectedUser] = useState<string>('');
  const [query, setQuery] = useState('');

  // Fetch users on component mount
  useEffect(() => {
    const fetchUsers = async () => {
      try {
        const response = await fetch('http://localhost:8006/users');
        const data = await response.json();
        setUsers(data);
      } catch (err) {
        console.error('Error fetching users:', err);
        setError('Failed to load users');
      }
    };
    fetchUsers();
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    try {
        console.log('Sending request:', {
            user_id: selectedUser,
            prompt: query
        });

        const response = await fetch('http://localhost:8006/generate-ui', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                user_id: selectedUser,
                prompt: query,
            }),
        });

        const data = await response.json();
        
        if (!response.ok) {
            console.error('Server error:', data);
            throw new Error(data.detail || 'Failed to fetch UI configuration');
        }

        console.log('Server response:', data);
        setUiConfig(data as ComponentConfig);
    } catch (err) {
        console.error('Detailed error:', err);
        setError(err instanceof Error ? err.message : 'An unknown error occurred');
    } finally {
        setLoading(false);
    }
};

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
        <div className="max-w-2xl mx-auto space-y-6">
          {/* User Selection */}
          <div className="p-4 bg-white rounded-lg shadow">
            <label className="block text-sm font-medium mb-2">Select User</label>
            <select
              value={selectedUser}
              onChange={(e) => setSelectedUser(e.target.value)}
              className="w-full p-2 border rounded-md mb-4"
            >
              <option value="">Select a user</option>
              {users.map(user => (
                <option key={user.id} value={user.id}>
                  {user.name} - Category {user.income_category}
                </option>
              ))}
            </select>

            {/* Selected User Info */}
            {selectedUser && users.find(u => u.id === selectedUser) && (
              <div className="mb-4 p-3 bg-gray-50 rounded-md">
                <h3 className="font-medium mb-2">User Profile</h3>
                <p>Tech Familiarity: {users.find(u => u.id === selectedUser)?.tech_familiarity}</p>
                <p>Preferred View: {users.find(u => u.id === selectedUser)?.preferred_view}</p>
              </div>
            )}

            {/* Query Input */}
            <form onSubmit={handleSubmit}>
              <div className="flex gap-2">
                <input
                  type="text"
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  placeholder="Ask about your spending... (e.g., 'Show my expenses for this month')"
                  className="flex-1 p-2 border rounded-md"
                />
                <button
                  type="submit"
                  disabled={!selectedUser || loading}
                  className="px-4 py-2 bg-blue-500 text-white rounded-md hover:bg-blue-600 disabled:bg-gray-300 disabled:cursor-not-allowed"
                >
                  {loading ? 'Loading...' : 'Ask'}
                </button>
              </div>
            </form>
          </div>

          {/* Error Display */}
          {error && (
            <div className="bg-red-50 border border-red-200 text-red-600 p-4 rounded-lg">
              {error}
            </div>
          )}

          {/* Loading State */}
          {loading && (
            <div className="space-y-4 animate-pulse">
              <div className="h-8 bg-gray-200 rounded w-1/3"></div>
              <div className="h-32 bg-gray-200 rounded"></div>
              <div className="h-32 bg-gray-200 rounded"></div>
            </div>
          )}

          {/* Generated UI */}
          {!loading && uiConfig && (
            <div className="bg-white rounded-lg shadow p-4">
              <JsonRenderer config={uiConfig} />
            </div>
          )}
        </div>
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