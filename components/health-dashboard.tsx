'use client';

import { useState } from 'react';

interface HealthEntry {
  id: string;
  type: 'medication' | 'blood_pressure' | 'blood_sugar' | 'symptom';
  value: string;
  timestamp: Date;
  notes?: string;
}

export default function HealthDashboard() {
  const [entries, setEntries] = useState<HealthEntry[]>([
    {
      id: '1',
      type: 'medication',
      value: 'Aspirin 100mg',
      timestamp: new Date(Date.now() - 2 * 60 * 60 * 1000),
      notes: 'Morning dose',
    },
    {
      id: '2',
      type: 'blood_pressure',
      value: '120/80 mmHg',
      timestamp: new Date(Date.now() - 4 * 60 * 60 * 1000),
    },
  ]);

  const [formData, setFormData] = useState({
    type: 'medication' as const,
    value: '',
    notes: '',
  });

  const handleAddEntry = (e: React.FormEvent) => {
    e.preventDefault();
    if (!formData.value.trim()) return;

    const newEntry: HealthEntry = {
      id: Date.now().toString(),
      type: formData.type,
      value: formData.value,
      timestamp: new Date(),
      notes: formData.notes,
    };

    setEntries([newEntry, ...entries]);
    setFormData({ type: 'medication', value: '', notes: '' });
  };

  const getIcon = (type: string) => {
    switch (type) {
      case 'medication':
        return '💊';
      case 'blood_pressure':
        return '❤️';
      case 'blood_sugar':
        return '🩸';
      case 'symptom':
        return '⚠️';
      default:
        return '📋';
    }
  };

  return (
    <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
      {/* Form */}
      <div className="lg:col-span-1 bg-white dark:bg-gray-800 rounded-2xl shadow-2xl p-6">
        <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">Log Health Data</h2>
        <form onSubmit={handleAddEntry} className="space-y-4">
          <div>
            <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Type</label>
            <select
              value={formData.type}
              onChange={(e) => setFormData({ ...formData, type: e.target.value as any })}
              className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
            >
              <option value="medication">Medication</option>
              <option value="blood_pressure">Blood Pressure</option>
              <option value="blood_sugar">Blood Sugar</option>
              <option value="symptom">Symptom</option>
            </select>
          </div>

          <div>
            <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Value</label>
            <input
              type="text"
              value={formData.value}
              onChange={(e) => setFormData({ ...formData, value: e.target.value })}
              placeholder="e.g., 120/80, 5.2 mmol/L"
              className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
            />
          </div>

          <div>
            <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Notes</label>
            <textarea
              value={formData.notes}
              onChange={(e) => setFormData({ ...formData, notes: e.target.value })}
              placeholder="Optional notes..."
              className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white h-20 resize-none"
            />
          </div>

          <button
            type="submit"
            className="w-full bg-emerald-600 hover:bg-emerald-700 text-white py-3 rounded-lg font-semibold transition"
          >
            Log Entry
          </button>
        </form>
      </div>

      {/* Health History */}
      <div className="lg:col-span-2 bg-white dark:bg-gray-800 rounded-2xl shadow-2xl p-6">
        <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">Health History</h2>
        <div className="space-y-3 max-h-96 overflow-y-auto">
          {entries.length === 0 ? (
            <p className="text-gray-500 dark:text-gray-400 text-center py-8">No entries yet. Start logging your health data!</p>
          ) : (
            entries.map((entry) => (
              <div
                key={entry.id}
                className="flex items-start gap-4 p-4 bg-gradient-to-r from-emerald-50 to-blue-50 dark:from-gray-700 dark:to-gray-800 rounded-lg border-l-4 border-emerald-500"
              >
                <div className="text-2xl">{getIcon(entry.type)}</div>
                <div className="flex-1">
                  <h3 className="font-semibold text-gray-900 dark:text-white capitalize">
                    {entry.type.replace('_', ' ')}
                  </h3>
                  <p className="text-lg font-bold text-gray-700 dark:text-gray-200">{entry.value}</p>
                  {entry.notes && <p className="text-sm text-gray-600 dark:text-gray-400">{entry.notes}</p>}
                  <p className="text-xs text-gray-500 dark:text-gray-500 mt-1">
                    {entry.timestamp.toLocaleString()}
                  </p>
                </div>
              </div>
            ))
          )}
        </div>
      </div>
    </div>
  );
}
