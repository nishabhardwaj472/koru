New app settings component
'use client';

import { useState } from 'react';

export default function Settings() {
  const [language, setLanguage] = useState('hinglish');
  const [fontSize, setFontSize] = useState('normal');
  const [notifications, setNotifications] = useState(true);
  const [darkMode, setDarkMode] = useState(false);

  return (
    <div className="bg-white dark:bg-slate-950 rounded-2xl p-6 border-2 border-primary/20 space-y-6">
      <h3 className="text-xl font-bold text-primary">Settings</h3>

      <div>
        <label className="block text-sm font-semibold text-foreground mb-2">Language</label>
        <select
          value={language}
          onChange={(e) => setLanguage(e.target.value)}
          className="w-full px-4 py-2 border-2 border-primary/20 rounded-lg focus:border-primary focus:outline-none"
        >
          <option value="english">English</option>
          <option value="hindi">Hindi</option>
          <option value="hinglish">Hinglish (Mix)</option>
        </select>
      </div>

      <div>
        <label className="block text-sm font-semibold text-foreground mb-2">Font Size</label>
        <div className="flex gap-2">
          {['small', 'normal', 'large', 'xlarge'].map((size) => (
            <button
              key={size}
              onClick={() => setFontSize(size)}
              className={`flex-1 py-2 rounded-lg font-semibold transition-all ${
                fontSize === size
                  ? 'bg-primary text-white'
                  : 'bg-primary/10 text-foreground hover:bg-primary/20'
              }`}
            >
              {size.charAt(0).toUpperCase() + size.slice(1)}
            </button>
          ))}
        </div>
      </div>

      <label className="flex items-center gap-3 cursor-pointer">
        <input
          type="checkbox"
          checked={notifications}
          onChange={(e) => setNotifications(e.target.checked)}
          className="w-6 h-6 accent-primary"
        />
        <span className="font-semibold text-foreground">Enable Notifications</span>
      </label>

      <label className="flex items-center gap-3 cursor-pointer">
        <input
          type="checkbox"
          checked={darkMode}
          onChange={(e) => setDarkMode(e.target.checked)}
          className="w-6 h-6 accent-primary"
        />
        <span className="font-semibold text-foreground">Dark Mode</span>
      </label>

      <button className="w-full bg-destructive text-white py-3 rounded-lg font-semibold hover:opacity-90 transition-opacity">
        Logout
      </button>
    </div>
  );
}
