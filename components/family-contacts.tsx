New family contacts management
'use client';

import { useState } from 'react';

export default function FamilyContacts() {
  const [contacts, setContacts] = useState([
    { id: 1, name: 'Priya Sharma', relationship: 'Daughter', phone: '9876543210', email: 'priya@email.com' },
    { id: 2, name: 'Rajesh Sharma', relationship: 'Son', phone: '9876543211', email: 'rajesh@email.com' },
  ]);
  const [showForm, setShowForm] = useState(false);
  const [newContact, setNewContact] = useState({ name: '', relationship: '', phone: '', email: '' });

  const addContact = () => {
    if (newContact.name && newContact.phone) {
      setContacts([...contacts, { ...newContact, id: Date.now() }]);
      setNewContact({ name: '', relationship: '', phone: '', email: '' });
      setShowForm(false);
    }
  };

  return (
    <div className="bg-white dark:bg-slate-950 rounded-2xl p-6 border-2 border-primary/20">
      <div className="flex justify-between items-center mb-6">
        <h3 className="text-xl font-bold text-primary">Emergency Contacts</h3>
        <button
          onClick={() => setShowForm(!showForm)}
          className="bg-primary text-white px-4 py-2 rounded-lg font-semibold hover:opacity-90 transition-opacity"
        >
          + Add Contact
        </button>
      </div>

      {showForm && (
        <div className="bg-primary/5 p-4 rounded-lg mb-4 border border-primary/20">
          <input
            type="text"
            placeholder="Name"
            value={newContact.name}
            onChange={(e) => setNewContact({ ...newContact, name: e.target.value })}
            className="w-full px-3 py-2 mb-2 border border-primary/20 rounded-lg focus:border-primary focus:outline-none"
          />
          <input
            type="text"
            placeholder="Relationship"
            value={newContact.relationship}
            onChange={(e) => setNewContact({ ...newContact, relationship: e.target.value })}
            className="w-full px-3 py-2 mb-2 border border-primary/20 rounded-lg focus:border-primary focus:outline-none"
          />
          <input
            type="tel"
            placeholder="Phone"
            value={newContact.phone}
            onChange={(e) => setNewContact({ ...newContact, phone: e.target.value })}
            className="w-full px-3 py-2 mb-2 border border-primary/20 rounded-lg focus:border-primary focus:outline-none"
          />
          <input
            type="email"
            placeholder="Email"
            value={newContact.email}
            onChange={(e) => setNewContact({ ...newContact, email: e.target.value })}
            className="w-full px-3 py-2 mb-3 border border-primary/20 rounded-lg focus:border-primary focus:outline-none"
          />
          <button
            onClick={addContact}
            className="w-full bg-primary text-white py-2 rounded-lg font-semibold hover:opacity-90 transition-opacity"
          >
            Save Contact
          </button>
        </div>
      )}

      <div className="space-y-3">
        {contacts.map((contact) => (
          <div key={contact.id} className="bg-primary/5 p-4 rounded-lg border border-primary/20">
            <div className="flex justify-between items-start">
              <div>
                <h4 className="font-semibold text-foreground">{contact.name}</h4>
                <p className="text-sm text-muted-foreground">{contact.relationship}</p>
              </div>
              <button
                onClick={() => setContacts(contacts.filter((c) => c.id !== contact.id))}
                className="text-destructive hover:opacity-70 transition-opacity"
              >
                ✕
              </button>
            </div>
            <p className="text-sm text-muted-foreground mt-2">📞 {contact.phone}</p>
            {contact.email && <p className="text-sm text-muted-foreground">📧 {contact.email}</p>}
          </div>
        ))}
      </div>
    </div>
  );
}
