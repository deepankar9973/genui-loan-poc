// frontend/src/components/ChatInterface.tsx
"use client";

import { useEffect, useState } from 'react';
import { JsonRenderer } from './JsonRenderer';

interface User {
  id: string;
  name: string;
  tech_familiarity: string;
  income_category: string;
  preferred_view: string;
}

export const ChatInterface = () => {
  const [selectedUser, setSelectedUser] = useState<string>('');
  const [query, setQuery] = useState('');
  const [uiConfig, setUiConfig] = useState(null);
  const [users, setUsers] = useState<User[]>([]);
  const [loading, setLoading] = useState(false);

  // Fetch users on component mount
  useEffect(() => {
    const fetchUsers = async () => {
      const response = await fetch('http://localhost:8005/users');
      const data = await response.json();
      setUsers(data);
    };
    fetchUsers();
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);

    try {
      const response = await fetch('http://localhost:8005/generate-ui', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          user_id: selectedUser,
          query: query
        }),
      });

      const data = await response.json();
      setUiConfig(data);
    } catch (error) {
      console.error('Error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto p-4">
      {/* User Selection */}
      <div className="mb-4">
        <select
          value={selectedUser}
          onChange={(e) => setSelectedUser(e.target.value)}
          className="w-full p-2 border rounded"
        >
          <option value="">Select a user</option>
          {users.map(user => (
            <option key={user.id} value={user.id}>
              {user.name} - Category {user.income_category}
            </option>
          ))}
        </select>
      </div>

      {/* Selected User Info */}
      {selectedUser && users.find(u => u.id === selectedUser) && (
        <div className="mb-4 p-2 bg-gray-100 rounded">
          <p>Tech Familiarity: {users.find(u => u.id === selectedUser)?.tech_familiarity}</p>
          <p>Preferred View: {users.find(u => u.id === selectedUser)?.preferred_view}</p>
        </div>
      )}

      {/* Chat Input */}
      <form onSubmit={handleSubmit} className="mb-4">
        <div className="flex gap-2">
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Ask about your spending..."
            className="flex-1 p-2 border rounded"
          />
          <button
            type="submit"
            disabled={!selectedUser || loading}
            className="px-4 py-2 bg-blue-500 text-white rounded disabled:bg-gray-300"
          >
            {loading ? 'Loading...' : 'Ask'}
          </button>
        </div>
      </form>

      {/* Dynamic UI Rendering */}
      {uiConfig && <JsonRenderer config={uiConfig} />}
    </div>
  );
};