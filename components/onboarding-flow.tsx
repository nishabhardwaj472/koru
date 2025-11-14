New authentication and onboarding component
'use client';

import { useState } from 'react';

export default function OnboardingFlow() {
  const [stage, setStage] = useState<'login' | 'profile' | 'allergies' | 'consent'>('login');
  const [phone, setPhone] = useState('');
  const [otp, setOtp] = useState('');
  const [showOtpInput, setShowOtpInput] = useState(false);
  const [profile, setProfile] = useState({ name: '', dob: '', gender: '' });
  const [allergies, setAllergies] = useState<string[]>([]);
  const [conditions, setConditions] = useState<string[]>([]);

  const handleSendOtp = () => {
    if (phone.length === 10) {
      setShowOtpInput(true);
    }
  };

  const handleVerifyOtp = () => {
    if (otp === '123456') {
      setStage('profile');
    }
  };

  if (stage === 'login') {
    return (
      <div className="max-w-md mx-auto p-8 bg-white dark:bg-slate-950 rounded-2xl shadow-lg">
        <h2 className="text-2xl font-bold text-primary mb-6 text-center">Welcome to Kuro</h2>
        <div className="space-y-4">
          <input
            type="tel"
            placeholder="Enter your 10-digit phone number"
            maxLength={10}
            value={phone}
            onChange={(e) => setPhone(e.target.value)}
            className="w-full px-4 py-3 border-2 border-primary/20 rounded-lg focus:border-primary focus:outline-none text-lg"
          />
          {!showOtpInput ? (
            <button
              onClick={handleSendOtp}
              className="w-full bg-primary text-white py-3 rounded-lg font-semibold hover:opacity-90 transition-opacity"
            >
              Send OTP
            </button>
          ) : (
            <div className="space-y-2">
              <input
                type="text"
                placeholder="Enter OTP (try: 123456)"
                maxLength={6}
                value={otp}
                onChange={(e) => setOtp(e.target.value)}
                className="w-full px-4 py-3 border-2 border-primary/20 rounded-lg focus:border-primary focus:outline-none"
              />
              <button
                onClick={handleVerifyOtp}
                className="w-full bg-primary text-white py-3 rounded-lg font-semibold hover:opacity-90 transition-opacity"
              >
                Verify OTP
              </button>
            </div>
          )}
        </div>
      </div>
    );
  }

  if (stage === 'profile') {
    return (
      <div className="max-w-md mx-auto p-8 bg-white dark:bg-slate-950 rounded-2xl shadow-lg">
        <h2 className="text-2xl font-bold text-primary mb-6">Your Profile</h2>
        <div className="space-y-4">
          <input
            type="text"
            placeholder="Full Name"
            value={profile.name}
            onChange={(e) => setProfile({ ...profile, name: e.target.value })}
            className="w-full px-4 py-3 border-2 border-primary/20 rounded-lg focus:border-primary focus:outline-none"
          />
          <input
            type="date"
            value={profile.dob}
            onChange={(e) => setProfile({ ...profile, dob: e.target.value })}
            className="w-full px-4 py-3 border-2 border-primary/20 rounded-lg focus:border-primary focus:outline-none"
          />
          <select
            value={profile.gender}
            onChange={(e) => setProfile({ ...profile, gender: e.target.value })}
            className="w-full px-4 py-3 border-2 border-primary/20 rounded-lg focus:border-primary focus:outline-none"
          >
            <option value="">Select Gender</option>
            <option value="male">Male</option>
            <option value="female">Female</option>
            <option value="other">Other</option>
          </select>
          <button
            onClick={() => setStage('allergies')}
            className="w-full bg-primary text-white py-3 rounded-lg font-semibold hover:opacity-90 transition-opacity"
          >
            Continue
          </button>
        </div>
      </div>
    );
  }

  if (stage === 'allergies') {
    const commonAllergies = ['Ibuprofen', 'Penicillin', 'Aspirin', 'Sulfa', 'Shellfish'];
    const commonConditions = ['Hypertension', 'Diabetes', 'Asthma', 'Arthritis', 'Thyroid'];

    return (
      <div className="max-w-md mx-auto p-8 bg-white dark:bg-slate-950 rounded-2xl shadow-lg space-y-6">
        <div>
          <h3 className="text-lg font-bold text-primary mb-3">Your Allergies</h3>
          <div className="space-y-2">
            {commonAllergies.map((allergy) => (
              <label key={allergy} className="flex items-center gap-3 cursor-pointer">
                <input
                  type="checkbox"
                  checked={allergies.includes(allergy)}
                  onChange={(e) =>
                    setAllergies(
                      e.target.checked
                        ? [...allergies, allergy]
                        : allergies.filter((a) => a !== allergy)
                    )
                  }
                  className="w-5 h-5 accent-primary"
                />
                <span>{allergy}</span>
              </label>
            ))}
          </div>
        </div>

        <div>
          <h3 className="text-lg font-bold text-primary mb-3">Your Conditions</h3>
          <div className="space-y-2">
            {commonConditions.map((condition) => (
              <label key={condition} className="flex items-center gap-3 cursor-pointer">
                <input
                  type="checkbox"
                  checked={conditions.includes(condition)}
                  onChange={(e) =>
                    setConditions(
                      e.target.checked
                        ? [...conditions, condition]
                        : conditions.filter((c) => c !== condition)
                    )
                  }
                  className="w-5 h-5 accent-primary"
                />
                <span>{condition}</span>
              </label>
            ))}
          </div>
        </div>

        <button
          onClick={() => setStage('consent')}
          className="w-full bg-primary text-white py-3 rounded-lg font-semibold hover:opacity-90 transition-opacity"
        >
          Continue
        </button>
      </div>
    );
  }

  return (
    <div className="max-w-md mx-auto p-8 bg-white dark:bg-slate-950 rounded-2xl shadow-lg">
      <h2 className="text-2xl font-bold text-primary mb-6">Permissions & Consent</h2>
      <div className="space-y-4">
        <label className="flex items-start gap-3 cursor-pointer">
          <input type="checkbox" defaultChecked className="w-5 h-5 accent-primary mt-1" />
          <span className="text-sm">I consent to use microphone for voice commands</span>
        </label>
        <label className="flex items-start gap-3 cursor-pointer">
          <input type="checkbox" defaultChecked className="w-5 h-5 accent-primary mt-1" />
          <span className="text-sm">I consent to receive medication reminders</span>
        </label>
        <label className="flex items-start gap-3 cursor-pointer">
          <input type="checkbox" defaultChecked className="w-5 h-5 accent-primary mt-1" />
          <span className="text-sm">I understand Kuro is not a doctor and cannot provide medical advice</span>
        </label>
        <button
          onClick={() => window.location.reload()}
          className="w-full bg-primary text-white py-3 rounded-lg font-semibold hover:opacity-90 transition-opacity"
        >
          Complete Setup
        </button>
      </div>
    </div>
  );
}
