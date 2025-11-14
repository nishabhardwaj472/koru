'use client';

import { useState, useEffect } from 'react';

interface Medication {
  id: string;
  name: string;
  dosage: string;
  times: string[]; // HH:MM format
  notes?: string;
  lastTaken?: Date;
  isActive: boolean;
  frequency: 'daily' | 'weekly' | 'as-needed';
  daysOfWeek?: number[];
  startDate: Date;
  endDate?: Date;
  refillDate?: Date;
  prescribedBy?: string;
  reason?: string;
  sideEffects?: string;
}

export default function MedicationReminders() {
  const [medications, setMedications] = useState<Medication[]>([
    {
      id: '1',
      name: 'Aspirin',
      dosage: '100mg',
      times: ['08:00', '20:00'],
      frequency: 'daily',
      lastTaken: new Date(Date.now() - 2 * 60 * 60 * 1000),
      isActive: true,
      startDate: new Date('2023-06-15'),
      prescribedBy: 'Dr. Sharma',
      reason: 'Blood clot prevention',
    },
    {
      id: '2',
      name: 'Blood Pressure Medicine',
      dosage: '5mg',
      times: ['09:00'],
      frequency: 'daily',
      lastTaken: new Date(Date.now() - 24 * 60 * 60 * 1000),
      isActive: true,
      startDate: new Date('2023-06-01'),
      prescribedBy: 'Dr. Sharma',
      reason: 'Hypertension control',
    },
  ]);

  const [formData, setFormData] = useState({
    name: '',
    dosage: '',
    time: '08:00',
    notes: '',
    frequency: 'daily' as const,
    prescribedBy: '',
    reason: '',
  });

  const [nextReminder, setNextReminder] = useState<Medication | null>(null);
  const [notificationPermission, setNotificationPermission] = useState<NotificationPermission>('default');
  const [upcomingReminders, setUpcomingReminders] = useState<Medication[]>([]);

  // Request notification permission on mount
  useEffect(() => {
    if ('Notification' in window) {
      setNotificationPermission(Notification.permission);
      if (Notification.permission === 'default') {
        Notification.requestPermission().then((permission) => {
          setNotificationPermission(permission);
        });
      }
    }
  }, []);

  // Check for next reminder every minute
  useEffect(() => {
    const checkReminders = () => {
      const now = new Date();
      const currentTime = now.getHours().toString().padStart(2, '0') + ':' + now.getMinutes().toString().padStart(2, '0');
      const dayOfWeek = now.getDay();

      const upcomingMeds = medications.filter((med) => {
        if (!med.isActive) return false;
        if (med.frequency === 'daily') return med.times.includes(currentTime);
        if (med.frequency === 'weekly' && med.daysOfWeek) {
          return med.daysOfWeek.includes(dayOfWeek) && med.times.includes(currentTime);
        }
        return false;
      });

      if (upcomingMeds.length > 0) {
        upcomingMeds.forEach((med) => {
          sendNotification(med);
        });
      }

      // Find upcoming reminders for the next 24 hours
      const upcoming: Medication[] = [];
      medications.forEach((med) => {
        if (!med.isActive) return;
        
        med.times.forEach((time) => {
          const [hours, mins] = time.split(':').map(Number);
          const medTime = new Date();
          medTime.setHours(hours, mins, 0);

          if (medTime < now) {
            medTime.setDate(medTime.getDate() + 1);
          }

          const timeDiff = (medTime.getTime() - now.getTime()) / (1000 * 60);
          if (timeDiff < 24 * 60 && timeDiff > 0) {
            upcoming.push(med);
          }
        });
      });

      setUpcomingReminders(upcoming.sort((a, b) => {
        const aTime = a.times[0];
        const bTime = b.times[0];
        return aTime.localeCompare(bTime);
      }));

      // Find next single reminder
      let next: Medication | null = null;
      let minTimeDiff = 24 * 60;

      medications.forEach((med) => {
        if (!med.isActive) return;

        med.times.forEach((time) => {
          const [hours, mins] = time.split(':').map(Number);
          const medTime = new Date();
          medTime.setHours(hours, mins, 0);

          if (medTime < now) {
            medTime.setDate(medTime.getDate() + 1);
          }

          const timeDiff = (medTime.getTime() - now.getTime()) / (1000 * 60);
          if (timeDiff < minTimeDiff) {
            minTimeDiff = timeDiff;
            next = med;
          }
        });
      });

      setNextReminder(next);
    };

    checkReminders();
    const interval = setInterval(checkReminders, 60000); // Check every minute
    return () => clearInterval(interval);
  }, [medications]);

  const sendNotification = (medication: Medication) => {
    if (notificationPermission === 'granted' && 'Notification' in window) {
      new Notification(`Time for your medicine: ${medication.name}`, {
        body: `Take ${medication.dosage}. ${medication.notes || ''}`,
        icon: '/icon.svg',
        tag: medication.id,
        requireInteraction: true,
      });

      // Also use speech synthesis for audio reminder
      if ('speechSynthesis' in window) {
        const utterance = new SpeechSynthesisUtterance(
          `It's time to take your ${medication.name}. Dosage: ${medication.dosage}. Please take it with water.`
        );
        utterance.lang = 'en-IN';
        utterance.pitch = 1.2;
        utterance.rate = 0.8;
        window.speechSynthesis.speak(utterance);
      }
    }
  };

  const handleAddMedication = (e: React.FormEvent) => {
    e.preventDefault();
    if (!formData.name.trim() || !formData.dosage.trim()) return;

    const newMed: Medication = {
      id: Date.now().toString(),
      name: formData.name,
      dosage: formData.dosage,
      times: [formData.time],
      notes: formData.notes,
      frequency: formData.frequency,
      isActive: true,
      startDate: new Date(),
      prescribedBy: formData.prescribedBy,
      reason: formData.reason,
    };

    setMedications([...medications, newMed]);
    setFormData({ name: '', dosage: '', time: '08:00', notes: '', frequency: 'daily', prescribedBy: '', reason: '' });
  };

  const toggleMedication = (id: string) => {
    setMedications(medications.map((med) => (med.id === id ? { ...med, isActive: !med.isActive } : med)));
  };

  const markAsTaken = (id: string) => {
    setMedications(
      medications.map((med) => (med.id === id ? { ...med, lastTaken: new Date() } : med))
    );
  };

  const deleteMedication = (id: string) => {
    setMedications(medications.filter((med) => med.id !== id));
  };

  const getTimeUntilNext = (med: Medication | null) => {
    if (!med) return 'No reminders scheduled';

    const now = new Date();
    let nextTime = new Date();
    const [hours, mins] = med.times[0].split(':').map(Number);
    nextTime.setHours(hours, mins, 0);

    if (nextTime < now) {
      nextTime.setDate(nextTime.getDate() + 1);
    }

    const diff = nextTime.getTime() - now.getTime();
    const hours_until = Math.floor(diff / (1000 * 60 * 60));
    const mins_until = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));

    return `${hours_until}h ${mins_until}m away`;
  };

  return (
    <div className="space-y-6">
      {/* Next Reminder Alert */}
      {nextReminder && (
        <div className="bg-gradient-to-r from-emerald-50 to-blue-50 dark:from-emerald-900 dark:to-blue-900 border-2 border-emerald-300 dark:border-emerald-700 rounded-2xl p-6">
          <div className="flex items-start gap-4">
            <span className="text-3xl">🔔</span>
            <div className="flex-1">
              <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-1">Next Reminder</h3>
              <p className="text-lg text-gray-700 dark:text-gray-300">
                <span className="font-semibold">{nextReminder.name}</span> - {nextReminder.dosage}
              </p>
              <p className="text-sm text-gray-600 dark:text-gray-400 mt-2">🕐 {getTimeUntilNext(nextReminder)}</p>
              {nextReminder.reason && (
                <p className="text-sm text-emerald-600 dark:text-emerald-400 mt-1">For: {nextReminder.reason}</p>
              )}
            </div>
          </div>
        </div>
      )}

      {/* Upcoming Reminders */}
      {upcomingReminders.length > 0 && (
        <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-2xl p-6">
          <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-4">Today's Schedule</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {upcomingReminders.slice(0, 6).map((med, idx) => (
              <div key={idx} className="p-4 bg-gradient-to-br from-blue-50 to-emerald-50 dark:from-gray-700 dark:to-gray-800 rounded-lg border-l-4 border-blue-500">
                <p className="font-bold text-gray-900 dark:text-white">{med.name}</p>
                <p className="text-sm text-gray-700 dark:text-gray-300 mt-1">{med.dosage}</p>
                <p className="text-xs text-blue-600 dark:text-blue-400 mt-1">Time: {med.times[0]}</p>
                {med.reason && <p className="text-xs text-gray-600 dark:text-gray-400 mt-1">{med.reason}</p>}
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Add Medication Form */}
        <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-2xl p-6">
          <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">Add Medication</h2>
          <form onSubmit={handleAddMedication} className="space-y-4">
            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                Medicine Name
              </label>
              <input
                type="text"
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                placeholder="e.g., Aspirin"
                className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
              />
            </div>

            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Dosage</label>
              <input
                type="text"
                value={formData.dosage}
                onChange={(e) => setFormData({ ...formData, dosage: e.target.value })}
                placeholder="e.g., 100mg"
                className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
              />
            </div>

            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Time</label>
              <input
                type="time"
                value={formData.time}
                onChange={(e) => setFormData({ ...formData, time: e.target.value })}
                className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
              />
            </div>

            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Frequency</label>
              <select
                value={formData.frequency}
                onChange={(e) => setFormData({ ...formData, frequency: e.target.value as any })}
                className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
              >
                <option value="daily">Daily</option>
                <option value="weekly">Weekly</option>
                <option value="as-needed">As Needed</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Prescribed By</label>
              <input
                type="text"
                value={formData.prescribedBy}
                onChange={(e) => setFormData({ ...formData, prescribedBy: e.target.value })}
                placeholder="Doctor's name"
                className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
              />
            </div>

            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Reason/Purpose</label>
              <input
                type="text"
                value={formData.reason}
                onChange={(e) => setFormData({ ...formData, reason: e.target.value })}
                placeholder="e.g., Blood pressure control"
                className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
              />
            </div>

            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Notes</label>
              <textarea
                value={formData.notes}
                onChange={(e) => setFormData({ ...formData, notes: e.target.value })}
                placeholder="e.g., Take with food"
                className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white h-16 resize-none"
              />
            </div>

            <button
              type="submit"
              className="w-full bg-emerald-600 hover:bg-emerald-700 text-white py-3 rounded-lg font-semibold transition"
            >
              Add Medication
            </button>
          </form>

          {notificationPermission === 'denied' && (
            <div className="mt-4 p-3 bg-red-100 dark:bg-red-900 text-red-700 dark:text-red-300 rounded-lg text-sm">
              Notifications are disabled. Enable them in your browser settings.
            </div>
          )}
        </div>

        {/* Medications List */}
        <div className="lg:col-span-2 bg-white dark:bg-gray-800 rounded-2xl shadow-2xl p-6">
          <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">Your Medications</h2>
          <div className="space-y-3 max-h-96 overflow-y-auto">
            {medications.length === 0 ? (
              <p className="text-gray-500 dark:text-gray-400 text-center py-8">No medications added yet.</p>
            ) : (
              medications.map((med) => {
                const isTakenToday =
                  med.lastTaken && new Date(med.lastTaken).toDateString() === new Date().toDateString();
                return (
                  <div
                    key={med.id}
                    className={`p-4 rounded-lg border-2 transition ${
                      med.isActive
                        ? 'bg-gradient-to-r from-emerald-50 to-blue-50 dark:from-gray-700 dark:to-gray-800 border-emerald-300 dark:border-emerald-700'
                        : 'bg-gray-100 dark:bg-gray-700 border-gray-300 dark:border-gray-600 opacity-60'
                    }`}
                  >
                    <div className="flex items-start justify-between">
                      <div className="flex-1">
                        <div className="flex items-center gap-2 mb-1">
                          <h3 className="font-bold text-lg text-gray-900 dark:text-white">{med.name}</h3>
                          {isTakenToday && <span className="text-xl">✅</span>}
                        </div>
                        <p className="text-gray-700 dark:text-gray-300 font-semibold">{med.dosage}</p>
                        <div className="flex items-center gap-2 text-sm text-gray-600 dark:text-gray-400 mt-2">
                          🕐 {med.times.join(', ')} ({med.frequency})
                        </div>
                        {med.reason && (
                          <p className="text-sm text-blue-600 dark:text-blue-400 mt-1">For: {med.reason}</p>
                        )}
                        {med.prescribedBy && (
                          <p className="text-xs text-gray-600 dark:text-gray-400 mt-1">Dr. {med.prescribedBy}</p>
                        )}
                        {med.notes && <p className="text-sm text-gray-600 dark:text-gray-400 mt-1">{med.notes}</p>}
                        {med.lastTaken && (
                          <p className="text-xs text-emerald-600 dark:text-emerald-400 mt-2">
                            Last taken: {new Date(med.lastTaken).toLocaleTimeString()}
                          </p>
                        )}
                      </div>
                      <div className="flex flex-col gap-2">
                        <button
                          onClick={() => markAsTaken(med.id)}
                          className="px-3 py-2 bg-emerald-600 hover:bg-emerald-700 text-white text-sm font-semibold rounded-lg transition"
                        >
                          Mark Taken
                        </button>
                        <button
                          onClick={() => toggleMedication(med.id)}
                          className={`px-3 py-2 text-sm font-semibold rounded-lg transition ${
                            med.isActive
                              ? 'bg-blue-600 hover:bg-blue-700 text-white'
                              : 'bg-gray-400 hover:bg-gray-500 text-white'
                          }`}
                        >
                          {med.isActive ? 'Disable' : 'Enable'}
                        </button>
                        <button
                          onClick={() => deleteMedication(med.id)}
                          className="px-3 py-2 bg-red-600 hover:bg-red-700 text-white text-sm font-semibold rounded-lg transition"
                        >
                          Delete
                        </button>
                      </div>
                    </div>
                  </div>
                );
              })
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
