'use client';

import { useState } from 'react';

interface HealthLog {
  id: string;
  type: 'symptom' | 'measurement' | 'doctor_visit' | 'meal' | 'exercise';
  date: Date;
  details: any;
}

export default function AdvancedHealthForms() {
  const [activeForm, setActiveForm] = useState<'symptom' | 'measurement' | 'doctor' | 'meal' | 'exercise'>('measurement');
  const [logs, setLogs] = useState<HealthLog[]>([]);

  // Symptom Form
  const [symptomForm, setSymptomForm] = useState({
    name: '',
    severity: '3',
    duration: '',
    location: '',
    description: '',
  });

  // Measurement Form
  const [measurementForm, setMeasurementForm] = useState({
    type: 'blood_pressure',
    systolic: '',
    diastolic: '',
    value: '',
    unit: 'mmol/L',
    time: '',
  });

  // Doctor Visit Form
  const [doctorForm, setDoctorForm] = useState({
    doctorName: '',
    clinic: '',
    reason: '',
    diagnosis: '',
    prescriptions: '',
    nextVisit: '',
  });

  // Meal Form
  const [mealForm, setMealForm] = useState({
    mealType: 'breakfast',
    foods: '',
    calories: '',
    notes: '',
  });

  // Exercise Form
  const [exerciseForm, setExerciseForm] = useState({
    type: 'walking',
    duration: '',
    intensity: 'moderate',
    calories: '',
    notes: '',
  });

  const handleAddSymptom = (e: React.FormEvent) => {
    e.preventDefault();
    if (!symptomForm.name.trim()) return;

    const newLog: HealthLog = {
      id: Date.now().toString(),
      type: 'symptom',
      date: new Date(),
      details: symptomForm,
    };
    setLogs([newLog, ...logs]);
    setSymptomForm({ name: '', severity: '3', duration: '', location: '', description: '' });
  };

  const handleAddMeasurement = (e: React.FormEvent) => {
    e.preventDefault();
    const value = measurementForm.type === 'blood_pressure' ? `${measurementForm.systolic}/${measurementForm.diastolic}` : measurementForm.value;
    if (!value.trim()) return;

    const newLog: HealthLog = {
      id: Date.now().toString(),
      type: 'measurement',
      date: new Date(),
      details: { ...measurementForm, value },
    };
    setLogs([newLog, ...logs]);
    setMeasurementForm({
      type: 'blood_pressure',
      systolic: '',
      diastolic: '',
      value: '',
      unit: 'mmol/L',
      time: '',
    });
  };

  const handleAddDoctorVisit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!doctorForm.doctorName.trim()) return;

    const newLog: HealthLog = {
      id: Date.now().toString(),
      type: 'doctor_visit',
      date: new Date(),
      details: doctorForm,
    };
    setLogs([newLog, ...logs]);
    setDoctorForm({
      doctorName: '',
      clinic: '',
      reason: '',
      diagnosis: '',
      prescriptions: '',
      nextVisit: '',
    });
  };

  const handleAddMeal = (e: React.FormEvent) => {
    e.preventDefault();
    if (!mealForm.foods.trim()) return;

    const newLog: HealthLog = {
      id: Date.now().toString(),
      type: 'meal',
      date: new Date(),
      details: mealForm,
    };
    setLogs([newLog, ...logs]);
    setMealForm({ mealType: 'breakfast', foods: '', calories: '', notes: '' });
  };

  const handleAddExercise = (e: React.FormEvent) => {
    e.preventDefault();
    if (!exerciseForm.duration) return;

    const newLog: HealthLog = {
      id: Date.now().toString(),
      type: 'exercise',
      date: new Date(),
      details: exerciseForm,
    };
    setLogs([newLog, ...logs]);
    setExerciseForm({
      type: 'walking',
      duration: '',
      intensity: 'moderate',
      calories: '',
      notes: '',
    });
  };

  return (
    <div className="space-y-6">
      {/* Form Tabs */}
      <div className="flex gap-2 flex-wrap">
        {[
          { id: 'measurement', label: 'Measurements' },
          { id: 'symptom', label: 'Symptoms' },
          { id: 'doctor', label: 'Doctor Visit' },
          { id: 'meal', label: 'Nutrition' },
          { id: 'exercise', label: 'Exercise' },
        ].map((tab) => (
          <button
            key={tab.id}
            onClick={() => setActiveForm(tab.id as any)}
            className={`px-4 py-2 rounded-lg font-semibold transition ${
              activeForm === tab.id
                ? 'bg-emerald-600 text-white'
                : 'bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 border-2 border-gray-300 dark:border-gray-600'
            }`}
          >
            {tab.label}
          </button>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Forms Section */}
        <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-2xl p-6">
          {/* Measurement Form */}
          {activeForm === 'measurement' && (
            <form onSubmit={handleAddMeasurement} className="space-y-4">
              <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">Log Measurement</h2>
              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Type</label>
                <select
                  value={measurementForm.type}
                  onChange={(e) => setMeasurementForm({ ...measurementForm, type: e.target.value })}
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                >
                  <option value="blood_pressure">Blood Pressure</option>
                  <option value="blood_sugar">Blood Sugar</option>
                  <option value="weight">Weight</option>
                  <option value="heart_rate">Heart Rate</option>
                  <option value="oxygen">Oxygen Saturation</option>
                </select>
              </div>

              {measurementForm.type === 'blood_pressure' ? (
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Systolic</label>
                    <input
                      type="number"
                      value={measurementForm.systolic}
                      onChange={(e) => setMeasurementForm({ ...measurementForm, systolic: e.target.value })}
                      placeholder="120"
                      className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Diastolic</label>
                    <input
                      type="number"
                      value={measurementForm.diastolic}
                      onChange={(e) => setMeasurementForm({ ...measurementForm, diastolic: e.target.value })}
                      placeholder="80"
                      className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                    />
                  </div>
                </div>
              ) : (
                <div>
                  <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Value</label>
                  <div className="flex gap-2">
                    <input
                      type="number"
                      step="0.1"
                      value={measurementForm.value}
                      onChange={(e) => setMeasurementForm({ ...measurementForm, value: e.target.value })}
                      placeholder="Enter value"
                      className="flex-1 px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                    />
                    <select
                      value={measurementForm.unit}
                      onChange={(e) => setMeasurementForm({ ...measurementForm, unit: e.target.value })}
                      className="px-3 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg dark:bg-gray-700 dark:text-white"
                    >
                      <option>mmol/L</option>
                      <option>mg/dL</option>
                      <option>kg</option>
                      <option>bpm</option>
                      <option>%</option>
                    </select>
                  </div>
                </div>
              )}

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Time</label>
                <input
                  type="time"
                  value={measurementForm.time}
                  onChange={(e) => setMeasurementForm({ ...measurementForm, time: e.target.value })}
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                />
              </div>

              <button
                type="submit"
                className="w-full bg-emerald-600 hover:bg-emerald-700 text-white py-3 rounded-lg font-semibold transition"
              >
                Log Measurement
              </button>
            </form>
          )}

          {/* Symptom Form */}
          {activeForm === 'symptom' && (
            <form onSubmit={handleAddSymptom} className="space-y-4">
              <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">Log Symptom</h2>
              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Symptom Name</label>
                <input
                  type="text"
                  value={symptomForm.name}
                  onChange={(e) => setSymptomForm({ ...symptomForm, name: e.target.value })}
                  placeholder="e.g., Headache, Nausea"
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Severity (1-10)</label>
                <input
                  type="range"
                  min="1"
                  max="10"
                  value={symptomForm.severity}
                  onChange={(e) => setSymptomForm({ ...symptomForm, severity: e.target.value })}
                  className="w-full"
                />
                <p className="text-sm text-gray-600 dark:text-gray-400 mt-1">Current: {symptomForm.severity}/10</p>
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Duration</label>
                <input
                  type="text"
                  value={symptomForm.duration}
                  onChange={(e) => setSymptomForm({ ...symptomForm, duration: e.target.value })}
                  placeholder="e.g., 2 hours, 1 day"
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Location</label>
                <input
                  type="text"
                  value={symptomForm.location}
                  onChange={(e) => setSymptomForm({ ...symptomForm, location: e.target.value })}
                  placeholder="e.g., Head, Chest"
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Description</label>
                <textarea
                  value={symptomForm.description}
                  onChange={(e) => setSymptomForm({ ...symptomForm, description: e.target.value })}
                  placeholder="Describe your symptom in detail..."
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white h-20 resize-none"
                />
              </div>

              <button
                type="submit"
                className="w-full bg-emerald-600 hover:bg-emerald-700 text-white py-3 rounded-lg font-semibold transition"
              >
                Log Symptom
              </button>
            </form>
          )}

          {/* Doctor Visit Form */}
          {activeForm === 'doctor' && (
            <form onSubmit={handleAddDoctorVisit} className="space-y-4">
              <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">Log Doctor Visit</h2>
              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Doctor Name</label>
                <input
                  type="text"
                  value={doctorForm.doctorName}
                  onChange={(e) => setDoctorForm({ ...doctorForm, doctorName: e.target.value })}
                  placeholder="Dr. Name"
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Clinic/Hospital</label>
                <input
                  type="text"
                  value={doctorForm.clinic}
                  onChange={(e) => setDoctorForm({ ...doctorForm, clinic: e.target.value })}
                  placeholder="Clinic name"
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Reason for Visit</label>
                <input
                  type="text"
                  value={doctorForm.reason}
                  onChange={(e) => setDoctorForm({ ...doctorForm, reason: e.target.value })}
                  placeholder="Reason"
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Diagnosis</label>
                <textarea
                  value={doctorForm.diagnosis}
                  onChange={(e) => setDoctorForm({ ...doctorForm, diagnosis: e.target.value })}
                  placeholder="Doctor's diagnosis"
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white h-16 resize-none"
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Prescriptions</label>
                <textarea
                  value={doctorForm.prescriptions}
                  onChange={(e) => setDoctorForm({ ...doctorForm, prescriptions: e.target.value })}
                  placeholder="Medications prescribed"
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white h-16 resize-none"
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Next Visit Date</label>
                <input
                  type="date"
                  value={doctorForm.nextVisit}
                  onChange={(e) => setDoctorForm({ ...doctorForm, nextVisit: e.target.value })}
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                />
              </div>

              <button
                type="submit"
                className="w-full bg-emerald-600 hover:bg-emerald-700 text-white py-3 rounded-lg font-semibold transition"
              >
                Log Visit
              </button>
            </form>
          )}

          {/* Meal Form */}
          {activeForm === 'meal' && (
            <form onSubmit={handleAddMeal} className="space-y-4">
              <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">Log Meal</h2>
              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Meal Type</label>
                <select
                  value={mealForm.mealType}
                  onChange={(e) => setMealForm({ ...mealForm, mealType: e.target.value })}
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                >
                  <option value="breakfast">Breakfast</option>
                  <option value="lunch">Lunch</option>
                  <option value="dinner">Dinner</option>
                  <option value="snack">Snack</option>
                </select>
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Foods/Ingredients</label>
                <textarea
                  value={mealForm.foods}
                  onChange={(e) => setMealForm({ ...mealForm, foods: e.target.value })}
                  placeholder="List the foods you ate..."
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white h-20 resize-none"
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Calories (optional)</label>
                <input
                  type="number"
                  value={mealForm.calories}
                  onChange={(e) => setMealForm({ ...mealForm, calories: e.target.value })}
                  placeholder="Estimated calories"
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Notes</label>
                <textarea
                  value={mealForm.notes}
                  onChange={(e) => setMealForm({ ...mealForm, notes: e.target.value })}
                  placeholder="Any notes about how you felt..."
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white h-16 resize-none"
                />
              </div>

              <button
                type="submit"
                className="w-full bg-emerald-600 hover:bg-emerald-700 text-white py-3 rounded-lg font-semibold transition"
              >
                Log Meal
              </button>
            </form>
          )}

          {/* Exercise Form */}
          {activeForm === 'exercise' && (
            <form onSubmit={handleAddExercise} className="space-y-4">
              <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">Log Exercise</h2>
              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Exercise Type</label>
                <select
                  value={exerciseForm.type}
                  onChange={(e) => setExerciseForm({ ...exerciseForm, type: e.target.value })}
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                >
                  <option value="walking">Walking</option>
                  <option value="running">Running</option>
                  <option value="cycling">Cycling</option>
                  <option value="swimming">Swimming</option>
                  <option value="yoga">Yoga</option>
                  <option value="gym">Gym</option>
                  <option value="other">Other</option>
                </select>
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Duration (minutes)</label>
                <input
                  type="number"
                  value={exerciseForm.duration}
                  onChange={(e) => setExerciseForm({ ...exerciseForm, duration: e.target.value })}
                  placeholder="Duration in minutes"
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Intensity</label>
                <select
                  value={exerciseForm.intensity}
                  onChange={(e) => setExerciseForm({ ...exerciseForm, intensity: e.target.value })}
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                >
                  <option value="light">Light</option>
                  <option value="moderate">Moderate</option>
                  <option value="high">High</option>
                </select>
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Calories Burned (optional)</label>
                <input
                  type="number"
                  value={exerciseForm.calories}
                  onChange={(e) => setExerciseForm({ ...exerciseForm, calories: e.target.value })}
                  placeholder="Estimated calories"
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">Notes</label>
                <textarea
                  value={exerciseForm.notes}
                  onChange={(e) => setExerciseForm({ ...exerciseForm, notes: e.target.value })}
                  placeholder="How did you feel during exercise?"
                  className="w-full px-4 py-2 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white h-16 resize-none"
                />
              </div>

              <button
                type="submit"
                className="w-full bg-emerald-600 hover:bg-emerald-700 text-white py-3 rounded-lg font-semibold transition"
              >
                Log Exercise
              </button>
            </form>
          )}
        </div>

        {/* Logs Display */}
        <div className="lg:col-span-2 bg-white dark:bg-gray-800 rounded-2xl shadow-2xl p-6">
          <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">Recent Logs</h2>
          <div className="space-y-3 max-h-96 overflow-y-auto">
            {logs.length === 0 ? (
              <p className="text-gray-500 dark:text-gray-400 text-center py-8">No logs yet. Start tracking your health!</p>
            ) : (
              logs.map((log) => (
                <div key={log.id} className="p-4 bg-gradient-to-r from-emerald-50 to-blue-50 dark:from-gray-700 dark:to-gray-800 rounded-lg border-l-4 border-emerald-500">
                  <div className="flex items-start justify-between">
                    <div className="flex-1">
                      <h3 className="font-bold text-gray-900 dark:text-white capitalize">{log.type.replace('_', ' ')}</h3>
                      {log.type === 'measurement' && (
                        <>
                          <p className="text-sm text-gray-700 dark:text-gray-300 mt-1">
                            <span className="font-semibold">{log.details.type}</span>: {log.details.value} {log.details.unit}
                          </p>
                          {log.details.time && <p className="text-xs text-gray-600 dark:text-gray-400">Time: {log.details.time}</p>}
                        </>
                      )}
                      {log.type === 'symptom' && (
                        <>
                          <p className="text-sm text-gray-700 dark:text-gray-300 mt-1">
                            <span className="font-semibold">{log.details.name}</span> - Severity: {log.details.severity}/10
                          </p>
                          <p className="text-xs text-gray-600 dark:text-gray-400">Duration: {log.details.duration}</p>
                        </>
                      )}
                      {log.type === 'doctor_visit' && (
                        <>
                          <p className="text-sm text-gray-700 dark:text-gray-300 mt-1">
                            Dr. {log.details.doctorName} - {log.details.clinic}
                          </p>
                          <p className="text-xs text-gray-600 dark:text-gray-400">Reason: {log.details.reason}</p>
                        </>
                      )}
                      {log.type === 'meal' && (
                        <>
                          <p className="text-sm text-gray-700 dark:text-gray-300 mt-1 capitalize">
                            {log.details.mealType}: {log.details.foods}
                          </p>
                          {log.details.calories && <p className="text-xs text-gray-600 dark:text-gray-400">{log.details.calories} cal</p>}
                        </>
                      )}
                      {log.type === 'exercise' && (
                        <>
                          <p className="text-sm text-gray-700 dark:text-gray-300 mt-1 capitalize">
                            {log.details.type} - {log.details.duration} min ({log.details.intensity})
                          </p>
                          {log.details.calories && <p className="text-xs text-gray-600 dark:text-gray-400">{log.details.calories} cal burned</p>}
                        </>
                      )}
                      <p className="text-xs text-gray-500 dark:text-gray-500 mt-2">{log.date.toLocaleString()}</p>
                    </div>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
