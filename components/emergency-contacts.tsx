'use client';

import { useState } from 'react';

interface EmergencyContact {
  id: string;
  name: string;
  relationship: string;
  phone: string;
  email: string;
  notifyFor: 'all' | 'missed' | 'emergency';
  isActive: boolean;
  addedDate: Date;
}

export default function EmergencyContacts() {
  const [contacts, setContacts] = useState<EmergencyContact[]>([
    {
      id: '1',
      name: 'Priya Sharma',
      relationship: 'Daughter',
      phone: '9876543210',
      email: 'priya@email.com',
      notifyFor: 'all',
      isActive: true,
      addedDate: new Date('2024-01-15'),
    },
    {
      id: '2',
      name: 'Rajesh Sharma',
      relationship: 'Son',
      phone: '9876543211',
      email: 'rajesh@email.com',
      notifyFor: 'missed',
      isActive: true,
      addedDate: new Date('2024-01-20'),
    },
  ]);

  const [showForm, setShowForm] = useState(false);
  const [newContact, setNewContact] = useState({
    name: '',
    relationship: '',
    phone: '',
    email: '',
    notifyFor: 'missed' as const,
  });

  const addContact = () => {
    if (newContact.name && newContact.phone) {
      setContacts([
        ...contacts,
        {
          ...newContact,
          id: Date.now().toString(),
          isActive: true,
          addedDate: new Date(),
        },
      ]);
      setNewContact({ name: '', relationship: '', phone: '', email: '', notifyFor: 'missed' });
      setShowForm(false);
    }
  };

  const toggleContact = (id: string) => {
    setContacts(
      contacts.map((c) => (c.id === id ? { ...c, isActive: !c.isActive } : c))
    );
  };

  const updateNotificationPreference = (id: string, notifyFor: 'all' | 'missed' | 'emergency') => {
    setContacts(
      contacts.map((c) => (c.id === id ? { ...c, notifyFor } : c))
    );
  };

  const deleteContact = (id: string) => {
    setContacts(contacts.filter((c) => c.id !== id));
  };

  return (
    <div className="bg-white dark:bg-slate-800 rounded-2xl p-8 border-2 border-purple-200 dark:border-purple-800">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-purple-600 dark:text-purple-400 mb-2">
          🔔 Emergency & Notification Contacts
        </h2>
        <p className="text-gray-600 dark:text-gray-400 text-sm">
          These contacts will receive notifications about your medications and health reminders
        </p>
      </div>

      {/* Add Contact Button */}
      <button
        onClick={() => setShowForm(!showForm)}
        className="mb-6 bg-gradient-to-r from-purple-600 to-purple-700 hover:from-purple-700 hover:to-purple-800 text-white px-6 py-3 rounded-lg font-semibold transition flex items-center gap-2"
      >
        + Add Emergency Contact
      </button>

      {/* Add Contact Form */}
      {showForm && (
        <div className="bg-purple-50 dark:bg-slate-700 p-6 rounded-xl mb-6 border-2 border-purple-200 dark:border-purple-800">
          <h3 className="font-bold text-gray-900 dark:text-white mb-4">New Emergency Contact</h3>

          <div className="space-y-4">
            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                Full Name
              </label>
              <input
                type="text"
                placeholder="Enter name"
                value={newContact.name}
                onChange={(e) => setNewContact({ ...newContact, name: e.target.value })}
                className="w-full px-4 py-2 border-2 border-purple-300 dark:border-purple-600 rounded-lg focus:outline-none focus:border-purple-500 dark:bg-slate-600 dark:text-white"
              />
            </div>

            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                Relationship
              </label>
              <select
                value={newContact.relationship}
                onChange={(e) => setNewContact({ ...newContact, relationship: e.target.value })}
                className="w-full px-4 py-2 border-2 border-purple-300 dark:border-purple-600 rounded-lg focus:outline-none focus:border-purple-500 dark:bg-slate-600 dark:text-white"
              >
                <option value="">Select relationship</option>
                <option value="Son">Son</option>
                <option value="Daughter">Daughter</option>
                <option value="Spouse">Spouse</option>
                <option value="Sibling">Sibling</option>
                <option value="Parent">Parent</option>
                <option value="Guardian">Guardian</option>
                <option value="Friend">Friend</option>
                <option value="Caregiver">Caregiver</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                Phone Number
              </label>
              <input
                type="tel"
                placeholder="+91 98765 43210"
                value={newContact.phone}
                onChange={(e) => setNewContact({ ...newContact, phone: e.target.value })}
                className="w-full px-4 py-2 border-2 border-purple-300 dark:border-purple-600 rounded-lg focus:outline-none focus:border-purple-500 dark:bg-slate-600 dark:text-white"
              />
            </div>

            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                Email Address
              </label>
              <input
                type="email"
                placeholder="email@example.com"
                value={newContact.email}
                onChange={(e) => setNewContact({ ...newContact, email: e.target.value })}
                className="w-full px-4 py-2 border-2 border-purple-300 dark:border-purple-600 rounded-lg focus:outline-none focus:border-purple-500 dark:bg-slate-600 dark:text-white"
              />
            </div>

            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                Notify For
              </label>
              <select
                value={newContact.notifyFor}
                onChange={(e) => setNewContact({ ...newContact, notifyFor: e.target.value as any })}
                className="w-full px-4 py-2 border-2 border-purple-300 dark:border-purple-600 rounded-lg focus:outline-none focus:border-purple-500 dark:bg-slate-600 dark:text-white"
              >
                <option value="all">All medication reminders</option>
                <option value="missed">Missed doses only</option>
                <option value="emergency">Emergency alerts only</option>
              </select>
            </div>

            <div className="flex gap-3">
              <button
                onClick={addContact}
                className="flex-1 bg-green-600 hover:bg-green-700 text-white py-2 rounded-lg font-semibold transition"
              >
                Save Contact
              </button>
              <button
                onClick={() => setShowForm(false)}
                className="flex-1 bg-gray-400 hover:bg-gray-500 text-white py-2 rounded-lg font-semibold transition"
              >
                Cancel
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Contacts List */}
      <div className="space-y-4">
        {contacts.length === 0 ? (
          <div className="text-center py-8 bg-purple-50 dark:bg-slate-700 rounded-lg">
            <p className="text-gray-600 dark:text-gray-400">No emergency contacts added yet.</p>
            <p className="text-sm text-gray-500 dark:text-gray-500 mt-1">
              Add family members or caregivers to receive health notifications.
            </p>
          </div>
        ) : (
          contacts.map((contact) => (
            <div
              key={contact.id}
              className={`p-4 rounded-xl border-2 transition ${
                contact.isActive
                  ? 'border-purple-300 bg-purple-50 dark:bg-slate-700 dark:border-purple-700'
                  : 'border-gray-300 bg-gray-100 dark:bg-slate-700 dark:border-gray-600 opacity-60'
              }`}
            >
              <div className="flex items-start justify-between gap-4">
                <div className="flex-1">
                  <div className="flex items-center gap-2 mb-2">
                    <h3 className="font-bold text-lg text-gray-900 dark:text-white">
                      {contact.name}
                    </h3>
                    <span className="text-xs px-2 py-1 rounded bg-purple-600 text-white font-semibold">
                      {contact.relationship}
                    </span>
                    {contact.isActive ? (
                      <span className="text-xs px-2 py-1 rounded bg-green-600 text-white font-semibold">
                        Active
                      </span>
                    ) : (
                      <span className="text-xs px-2 py-1 rounded bg-gray-600 text-white font-semibold">
                        Inactive
                      </span>
                    )}
                  </div>

                  <p className="text-sm text-gray-700 dark:text-gray-300 mb-1">
                    📞 {contact.phone}
                  </p>
                  {contact.email && (
                    <p className="text-sm text-gray-700 dark:text-gray-300 mb-2">
                      📧 {contact.email}
                    </p>
                  )}

                  <div className="mt-3 pt-3 border-t border-purple-300 dark:border-purple-700">
                    <p className="text-xs font-semibold text-gray-600 dark:text-gray-400 mb-2">
                      Notification Preference:
                    </p>
                    <div className="flex gap-2 flex-wrap">
                      {['all', 'missed', 'emergency'].map((pref) => (
                        <button
                          key={pref}
                          onClick={() => updateNotificationPreference(contact.id, pref as any)}
                          className={`text-xs px-3 py-1 rounded font-semibold transition ${
                            contact.notifyFor === pref
                              ? 'bg-purple-600 text-white'
                              : 'bg-gray-300 dark:bg-gray-600 text-gray-700 dark:text-gray-300 hover:bg-purple-500 hover:text-white'
                          }`}
                        >
                          {pref === 'all' && '📢 All Reminders'}
                          {pref === 'missed' && '⚠️ Missed Doses'}
                          {pref === 'emergency' && '🚨 Emergency Only'}
                        </button>
                      ))}
                    </div>
                  </div>
                </div>

                <div className="flex flex-col gap-2">
                  <button
                    onClick={() => toggleContact(contact.id)}
                    className={`px-3 py-2 rounded-lg font-semibold transition text-sm ${
                      contact.isActive
                        ? 'bg-blue-600 hover:bg-blue-700 text-white'
                        : 'bg-gray-400 hover:bg-gray-500 text-white'
                    }`}
                  >
                    {contact.isActive ? 'Disable' : 'Enable'}
                  </button>
                  <button
                    onClick={() => deleteContact(contact.id)}
                    className="px-3 py-2 bg-red-600 hover:bg-red-700 text-white rounded-lg font-semibold transition text-sm"
                  >
                    Delete
                  </button>
                </div>
              </div>
            </div>
          ))
        )}
      </div>

      {/* Notification System Info */}
      <div className="mt-6 p-4 bg-blue-50 dark:bg-blue-900/20 rounded-lg border-l-4 border-blue-500">
        <p className="font-semibold text-blue-900 dark:text-blue-300 mb-2">
          💌 How notifications work:
        </p>
        <ul className="text-sm text-blue-800 dark:text-blue-400 space-y-1">
          <li>✓ Contacts receive SMS/email based on their notification preference</li>
          <li>✓ Missed doses trigger immediate alerts to active contacts</li>
          <li>✓ Emergency alerts sent for critical medication issues</li>
          <li>✓ Daily summaries can be sent to all contacts</li>
        </ul>
      </div>
    </div>
  );
}
