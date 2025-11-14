New health reports generation
'use client';

import { useState } from 'react';

export default function HealthReports() {
  const [selectedReport, setSelectedReport] = useState<string | null>(null);

  const reports = [
    {
      id: 'diabetes_summary',
      title: '3-Month Diabetes Summary',
      icon: '🩸',
      metrics: [
        { label: 'Avg Blood Sugar', value: '130 mg/dL', status: 'Slightly High' },
        { label: 'Latest Reading', value: '125 mg/dL', status: 'Normal' },
        { label: 'Readings This Month', value: '22', status: 'Good' },
      ],
    },
    {
      id: 'bp_summary',
      title: 'Blood Pressure Trends',
      icon: '💓',
      metrics: [
        { label: 'Avg Systolic', value: '138 mmHg', status: 'Stage 1' },
        { label: 'Avg Diastolic', value: '88 mmHg', status: 'Elevated' },
        { label: 'Best Reading', value: '130/82 mmHg', status: 'Good' },
      ],
    },
    {
      id: 'medication_adherence',
      title: 'Medication Adherence Report',
      icon: '💊',
      metrics: [
        { label: 'Adherence Rate', value: '94%', status: 'Excellent' },
        { label: 'Doses Taken', value: '188/200', status: 'On Track' },
        { label: 'Streak', value: '15 days', status: 'Perfect' },
      ],
    },
  ];

  return (
    <div className="bg-white dark:bg-slate-950 rounded-2xl p-6 border-2 border-primary/20">
      <h3 className="text-xl font-bold text-primary mb-6">Health Reports</h3>
      
      <div className="grid gap-4">
        {reports.map((report) => (
          <div
            key={report.id}
            onClick={() => setSelectedReport(selectedReport === report.id ? null : report.id)}
            className="bg-primary/5 border border-primary/20 rounded-lg p-4 cursor-pointer hover:bg-primary/10 transition-colors"
          >
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-3">
                <span className="text-3xl">{report.icon}</span>
                <h4 className="font-semibold text-foreground">{report.title}</h4>
              </div>
              <span className="text-primary">{selectedReport === report.id ? '▼' : '▶'}</span>
            </div>

            {selectedReport === report.id && (
              <div className="mt-4 space-y-3 pt-4 border-t border-primary/20">
                {report.metrics.map((metric, i) => (
                  <div key={i} className="flex justify-between items-center">
                    <span className="text-muted-foreground">{metric.label}</span>
                    <div className="text-right">
                      <p className="font-semibold text-foreground">{metric.value}</p>
                      <p className="text-xs text-primary">{metric.status}</p>
                    </div>
                  </div>
                ))}
                <button className="w-full mt-4 bg-primary text-white py-2 rounded-lg font-semibold hover:opacity-90 transition-opacity">
                  Download as PDF
                </button>
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
