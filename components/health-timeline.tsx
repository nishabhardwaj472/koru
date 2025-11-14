New health event timeline visualization
'use client';

export default function HealthTimeline() {
  const events = [
    { date: '2025-11-14', type: 'measurement', title: 'Blood Pressure Check', value: '140/90 mmHg', icon: '📊' },
    { date: '2025-11-13', type: 'symptom', title: 'Mild Headache', duration: '2 hours', severity: 'Low', icon: '🤕' },
    { date: '2025-11-12', type: 'doctor_visit', title: 'Check-up with Dr. Sharma', diagnosis: 'Hypertension controlled', icon: '👨‍⚕️' },
    { date: '2025-11-10', type: 'measurement', title: 'Blood Sugar', value: '120 mg/dL', icon: '🩸' },
    { date: '2025-11-08', type: 'symptom', title: 'Fatigue', duration: '1 day', severity: 'Medium', icon: '😴' },
  ];

  return (
    <div className="bg-white dark:bg-slate-950 rounded-2xl p-6 border-2 border-primary/20">
      <h3 className="text-xl font-bold text-primary mb-6">Your Health Timeline</h3>
      
      <div className="space-y-6">
        {events.map((event, i) => (
          <div key={i} className="flex gap-4">
            <div className="flex flex-col items-center">
              <div className="text-3xl">{event.icon}</div>
              {i < events.length - 1 && <div className="w-1 h-16 bg-primary/20 mt-2"></div>}
            </div>
            <div className="flex-1">
              <div className="flex justify-between items-start">
                <div>
                  <h4 className="font-semibold text-foreground">{event.title}</h4>
                  <p className="text-sm text-muted-foreground">{event.date}</p>
                </div>
                <span className="bg-primary/10 text-primary px-3 py-1 rounded-full text-xs font-medium capitalize">
                  {event.type.replace('_', ' ')}
                </span>
              </div>
              <p className="text-sm text-muted-foreground mt-2">
                {(event as any).value || (event as any).diagnosis || `${(event as any).duration}, ${(event as any).severity}`}
              </p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
