'use client';

import { useState } from 'react';
import { sonikaUserData, sonikaHealthTimeline, sonikaMedications, sonikaHealthReadings } from '@/lib/sonika-data';

interface HealthEntry {
  id: string;
  type: 'medication' | 'blood_pressure' | 'blood_sugar' | 'symptom' | 'doctor_visit';
  value: string;
  timestamp: Date;
  notes?: string;
}

export default function SonikaHealthDashboard() {
  const [entries, setEntries] = useState<HealthEntry[]>([
    {
      id: '1',
      type: 'medication',
      value: 'Amlodipine 5mg',
      timestamp: new Date(Date.now() - 1 * 60 * 60 * 1000),
      notes: 'Morning dose taken',
    },
    {
      id: '2',
      type: 'blood_pressure',
      value: '128/82 mmHg',
      timestamp: new Date(Date.now() - 2 * 60 * 60 * 1000),
      notes: 'After morning walk',
    },
    {
      id: '3',
      type: 'blood_sugar',
      value: '5.1 mmol/L',
      timestamp: new Date(Date.now() - 3 * 60 * 60 * 1000),
    },
  ]);

  const [formData, setFormData] = useState({
    type: 'blood_pressure' as const,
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
    setFormData({ type: 'blood_pressure', value: '', notes: '' });
  };

  const getIcon = (type: string) => {
    switch (type) {
      case 'medication':
        return 'Medication';
      case 'blood_pressure':
        return 'BP';
      case 'blood_sugar':
        return 'Sugar';
      case 'symptom':
        return 'Symptom';
      case 'doctor_visit':
        return 'Doctor';
      default:
        return 'Health';
    }
  };

  const bmi = (sonikaUserData.weight / ((sonikaUserData.height / 100) ** 2)).toFixed(1);

  return (
    <div className="space-y-6">
      {/* User Profile Card */}
      <div className="bg-gradient-to-r from-emerald-600 to-blue-600 rounded-2xl shadow-2xl p-6 text-white">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-3xl font-bold mb-2">{sonikaUserData.name}</h2>
            <div className="space-y-1 text-sm opacity-90">
              <p>Age: {sonikaUserData.age} | Height: {sonikaUserData.height}cm | Weight: {sonikaUserData.weight}kg</p>
              <p>BMI: {bmi} | Blood Type: {sonikaUserData.bloodType}</p>
              <p>Allergies: {sonikaUserData.allergies.join(', ')}</p>
              <p>Condition: {sonikaUserData.conditions.join(', ')}</p>
            </div>
          </div>
          <div className="text-right text-sm">
            <p className="font-semibold">Doctor: +91-98765-43210</p>
            <p className="font-semibold">Emergency: +91-87654-32109</p>
          </div>
        </div>
      </div>

      {/* Health Status Summary */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        {sonikaHealthReadings.slice(0, 1).map((reading, idx) => (
          <div key={idx} className="bg-white dark:bg-gray-800 rounded-xl shadow-lg p-4">
            <p className="text-xs font-semibold text-gray-600 dark:text-gray-400 mb-1">BP</p>
            <p className="text-2xl font-bold text-emerald-600">{reading.bloodPressure}</p>
            <p className="text-xs text-gray-500 mt-1">mmHg</p>
          </div>
        ))}
        {sonikaHealthReadings.slice(0, 1).map((reading, idx) => (
          <div key={idx} className="bg-white dark:bg-gray-800 rounded-xl shadow-lg p-4">
            <p className="text-xs font-semibold text-gray-600 dark:text-gray-400 mb-1">Blood Sugar</p>
            <p className="text-2xl font-bold text-blue-600">{reading.bloodSugar}</p>
            <p className="text-xs text-gray-500 mt-1">mmol/L</p>
          </div>
        ))}
        {sonikaHealthReadings.slice(0, 1).map((reading, idx) => (
          <div key={idx} className="bg-white dark:bg-gray-800 rounded-xl shadow-lg p-4">
            <p className="text-xs font-semibold text-gray-600 dark:text-gray-400 mb-1">Weight</p>
            <p className="text-2xl font-bold text-purple-600">{reading.weight}</p>
            <p className="text-xs text-gray-500 mt-1">kg</p>
          </div>
        ))}
        <div className="bg-white dark:bg-gray-800 rounded-xl shadow-lg p-4">
          <p className="text-xs font-semibold text-gray-600 dark:text-gray-400 mb-1">BMI</p>
          <p className="text-2xl font-bold text-orange-600">{bmi}</p>
          <p className="text-xs text-gray-500 mt-1">Normal</p>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Health Data Form */}
        <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-2xl p-6">
          <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">Log Health Data</h2>
          <form onSubmit={handleAddEntry} className="space-y-4">
            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Type</label>
              <select
                value={formData.type}
                onChange={(e) => setFormData({ ...formData, type: e.target.value as any })}
                className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
              >
                <option value="blood_pressure">Blood Pressure</option>
                <option value="blood_sugar">Blood Sugar</option>
                <option value="symptom">Symptom</option>
                <option value="doctor_visit">Doctor Visit</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Value</label>
              <input
                type="text"
                value={formData.value}
                onChange={(e) => setFormData({ ...formData, value: e.target.value })}
                placeholder={formData.type === 'blood_pressure' ? "e.g., 120/80" : formData.type === 'blood_sugar' ? "e.g., 5.2" : "Enter value"}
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

        {/* Health Timeline & History */}
        <div className="lg:col-span-2 bg-white dark:bg-gray-800 rounded-2xl shadow-2xl p-6">
          <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">Health Timeline</h2>
          <div className="space-y-3 max-h-96 overflow-y-auto">
            {sonikaHealthTimeline.map((event, idx) => (
              <div key={idx} className="flex gap-4 pb-4 border-b border-gray-200 dark:border-gray-700 last:border-b-0">
                <div className="min-w-fit pt-1">
                  <span className="inline-block w-3 h-3 bg-emerald-500 rounded-full"></span>
                </div>
                <div className="flex-1">
                  <p className="font-semibold text-gray-900 dark:text-white">{event.event}</p>
                  <p className="text-sm text-gray-600 dark:text-gray-400">{event.date.toLocaleDateString()}</p>
                  <p className="text-xs text-emerald-600 dark:text-emerald-400 mt-1 capitalize">
                    Status: {event.status.replace('_', ' ')}
                  </p>
                </div>
              </div>
            ))}
          </div>

          <div className="mt-6 border-t border-gray-200 dark:border-gray-700 pt-6">
            <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-4">Recent Entries</h3>
            <div className="space-y-2">
              {entries.slice(0, 3).map((entry) => (
                <div key={entry.id} className="p-3 bg-emerald-50 dark:bg-gray-700 rounded-lg">
                  <p className="font-semibold text-gray-900 dark:text-white">{getIcon(entry.type)}: {entry.value}</p>
                  <p className="text-xs text-gray-600 dark:text-gray-400">{entry.timestamp.toLocaleString()}</p>
                  {entry.notes && <p className="text-sm text-gray-700 dark:text-gray-300 mt-1">{entry.notes}</p>}
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>

      {/* Current Medications */}
      <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-2xl p-6">
        <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">Current Medications</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          {sonikaMedications.map((med) => (
            <div key={med.id} className="p-4 bg-gradient-to-br from-blue-50 to-emerald-50 dark:from-gray-700 dark:to-gray-800 rounded-lg border-l-4 border-blue-500">
              <p className="font-bold text-gray-900 dark:text-white text-lg">{med.name}</p>
              <p className="text-sm text-gray-700 dark:text-gray-300 mt-1">{med.dosage} - {med.frequency}</p>
              <p className="text-xs text-gray-600 dark:text-gray-400 mt-2">Time: {med.times.join(', ')}</p>
              <p className="text-xs text-blue-600 dark:text-blue-400 mt-1">For: {med.purpose}</p>
              <p className="text-xs text-gray-500 dark:text-gray-500 mt-2">Dr. {med.prescribedBy}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
