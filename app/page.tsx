'use client';

import { useState } from 'react';
import AdvancedVoiceAssistant from '@/components/advanced-voice-assistant';
import SonikaHealthDashboard from '@/components/sonika-health-dashboard';
import MedicationReminders from '@/components/medication-reminders';
import AdvancedHealthForms from '@/components/advanced-health-forms';
import PrescriptionScanner from '@/components/prescription-scanner';
import EmergencyContacts from '@/components/emergency-contacts';

export default function Home() {
  const [activeTab, setActiveTab] = useState<'home' | 'voice' | 'health' | 'reminders' | 'forms' | 'prescription' | 'contacts'>('home');

  return (
    <main className="min-h-screen bg-gradient-to-br from-white via-purple-50 to-white dark:from-slate-950 dark:via-slate-900 dark:to-purple-950">
      <div className="max-w-7xl mx-auto p-4 md:p-6">
        {/* Header */}
        <div className="text-center mb-8 pb-6 border-b-2 border-purple-200 dark:border-purple-800">
          <h1 className="text-5xl md:text-6xl font-bold bg-gradient-to-r from-purple-500 to-purple-600 bg-clip-text text-transparent mb-2">Kuro</h1>
          <p className="text-lg text-gray-600 dark:text-gray-400">Your Friendly Health Assistant</p>
        </div>

        {/* Navigation */}
        <div className="grid grid-cols-3 md:grid-cols-7 gap-2 mb-8 overflow-x-auto">
          {[
            { id: 'home', label: 'Home', emoji: '🏠' },
            { id: 'voice', label: 'Voice', emoji: '🎤' },
            { id: 'health', label: 'Health', emoji: '📊' },
            { id: 'reminders', label: 'Meds', emoji: '💊' },
            { id: 'forms', label: 'Log', emoji: '📝' },
            { id: 'prescription', label: 'Scan', emoji: '📸' },
            { id: 'contacts', label: 'Contacts', emoji: '👥' },
          ].map((tab) => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id as any)}
              className={`py-2 px-2 rounded-lg font-semibold text-xs transition-all flex flex-col items-center gap-1 whitespace-nowrap ${
                activeTab === tab.id
                  ? 'bg-gradient-to-r from-purple-500 to-purple-600 text-white shadow-lg'
                  : 'bg-white dark:bg-slate-800 text-gray-700 dark:text-gray-300 border-2 border-purple-200 dark:border-purple-800 hover:border-purple-400 dark:hover:border-purple-600'
              }`}
            >
              <span className="text-xl">{tab.emoji}</span>
              <span className="text-xs">{tab.label}</span>
            </button>
          ))}
        </div>

        {/* Content */}
        <div className="space-y-6">
          {activeTab === 'home' && (
            <div className="space-y-6">
              <div className="bg-gradient-to-r from-purple-500 to-purple-600 text-white rounded-2xl p-8 shadow-lg">
                <h2 className="text-3xl font-bold mb-2">Good Morning, Sonika! 🌅</h2>
                <p className="text-lg opacity-90">You're doing great with your health routine.</p>
              </div>
              <div className="grid md:grid-cols-3 gap-4">
                <div className="bg-white dark:bg-slate-800 rounded-2xl p-6 border-2 border-purple-200 dark:border-purple-800 shadow-sm hover:shadow-md transition">
                  <p className="text-gray-500 dark:text-gray-400 text-sm mb-2">Next Dose</p>
                  <p className="text-2xl font-bold text-purple-600 dark:text-purple-400">Metformin 500mg</p>
                  <p className="text-sm text-gray-600 dark:text-gray-400 mt-2">📍 In 3 hours</p>
                </div>
                <div className="bg-white dark:bg-slate-800 rounded-2xl p-6 border-2 border-purple-200 dark:border-purple-800 shadow-sm hover:shadow-md transition">
                  <p className="text-gray-500 dark:text-gray-400 text-sm mb-2">Today's Progress</p>
                  <p className="text-2xl font-bold text-purple-600 dark:text-purple-400">8/8 Doses</p>
                  <p className="text-sm text-purple-600 dark:text-purple-400 font-medium mt-2">✨ Perfect Day!</p>
                </div>
                <div className="bg-white dark:bg-slate-800 rounded-2xl p-6 border-2 border-purple-200 dark:border-purple-800 shadow-sm hover:shadow-md transition">
                  <p className="text-gray-500 dark:text-gray-400 text-sm mb-2">This Week</p>
                  <p className="text-2xl font-bold text-purple-600 dark:text-purple-400">94%</p>
                  <p className="text-sm text-gray-600 dark:text-gray-400 mt-2">Adherence Rate</p>
                </div>
              </div>
            </div>
          )}
          {activeTab === 'voice' && <AdvancedVoiceAssistant />}
          {activeTab === 'health' && <SonikaHealthDashboard />}
          {activeTab === 'reminders' && <MedicationReminders />}
          {activeTab === 'forms' && <AdvancedHealthForms />}
          {activeTab === 'prescription' && <PrescriptionScanner />}
          {activeTab === 'contacts' && <EmergencyContacts />}
        </div>
      </div>
    </main>
  );
}
