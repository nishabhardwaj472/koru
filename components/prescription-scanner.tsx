'use client';

import { useState } from 'react';
import { extractMedicationsFromImage, ScannedMedication } from '@/lib/ocr-service';

interface ExtendedScannedMed extends ScannedMedication {
  id: string;
  status: 'detected' | 'validated' | 'conflict' | 'new';
  existingDosage?: string;
  validated: boolean;
}

export default function PrescriptionScanner() {
  const [scannedMeds, setScannedMeds] = useState<ExtendedScannedMed[]>([]);
  const [isProcessing, setIsProcessing] = useState(false);
  const [doctorInfo, setDoctorInfo] = useState({ name: '', date: '', clinic: '' });
  const [uploadedFile, setUploadedFile] = useState<File | null>(null);
  const [validationResults, setValidationResults] = useState<any>(null);

  const handleFileUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      setUploadedFile(file);
      setIsProcessing(true);

      try {
        // Extract medications using OCR
        const extractedMeds = await extractMedicationsFromImage(file);

        // Map and validate against existing medications
        const mappedMeds: ExtendedScannedMed[] = extractedMeds.map((med, idx) => {
          const existing = scannedMeds.find(
            (m) => m.name.toLowerCase() === med.name.toLowerCase()
          );

          let status: 'detected' | 'validated' | 'conflict' | 'new' = 'detected';
          let validated = false;

          if (existing) {
            // Check if dosage matches
            if (existing.dosage === med.dosage) {
              status = 'validated';
              validated = true;
            } else {
              status = 'conflict'; // Dosage mismatch - needs doctor confirmation
            }
          } else {
            status = 'new'; // New medication detected
          }

          return {
            ...med,
            id: `scanned-${idx}`,
            status,
            existingDosage: existing?.dosage,
            validated,
          };
        });

        setScannedMeds(mappedMeds);

        // Create validation report
        const conflicts = mappedMeds.filter((m) => m.status === 'conflict');
        const newMeds = mappedMeds.filter((m) => m.status === 'new');
        
        setValidationResults({
          total: mappedMeds.length,
          conflicts: conflicts.length,
          new: newMeds.length,
          validated: mappedMeds.filter((m) => m.status === 'validated').length,
        });

        setIsProcessing(false);
      } catch (error) {
        console.error('[v0] Error processing prescription:', error);
        setIsProcessing(false);
      }
    }
  };

  const handleMedicationConfirm = (medId: string, confirmed: boolean) => {
    setScannedMeds(
      scannedMeds.map((med) =>
        med.id === medId ? { ...med, validated: confirmed } : med
      )
    );
  };

  return (
    <div className="space-y-6">
      {/* File Upload Section */}
      <div className="bg-white dark:bg-slate-800 rounded-2xl p-8 border-2 border-purple-200 dark:border-purple-800">
        <h3 className="text-2xl font-bold text-purple-600 dark:text-purple-400 mb-4">
          📸 Scan Doctor's Prescription
        </h3>

        <div className="border-3 border-dashed border-purple-300 dark:border-purple-700 rounded-xl p-8 text-center mb-6 hover:border-purple-500 transition-colors cursor-pointer bg-purple-50 dark:bg-slate-700">
          <input
            type="file"
            accept="image/*"
            onChange={handleFileUpload}
            className="hidden"
            id="prescription-upload"
          />
          <label htmlFor="prescription-upload" className="cursor-pointer block">
            <div className="text-5xl mb-3">📄</div>
            <p className="font-semibold text-gray-800 dark:text-white text-lg">
              Click to upload prescription image
            </p>
            <p className="text-sm text-gray-600 dark:text-gray-400 mt-2">
              or drag and drop (JPG, PNG, PDF)
            </p>
          </label>
        </div>

        {uploadedFile && (
          <div className="bg-purple-50 dark:bg-slate-700 rounded-xl p-4 space-y-3 mb-6">
            <p className="font-semibold text-gray-700 dark:text-gray-300">Doctor's Information (Optional)</p>
            <input
              type="text"
              placeholder="Doctor's name"
              value={doctorInfo.name}
              onChange={(e) => setDoctorInfo({ ...doctorInfo, name: e.target.value })}
              className="w-full px-3 py-2 border border-purple-300 dark:border-purple-600 rounded-lg focus:outline-none focus:border-purple-500 dark:bg-slate-600 dark:text-white"
            />
            <input
              type="date"
              value={doctorInfo.date}
              onChange={(e) => setDoctorInfo({ ...doctorInfo, date: e.target.value })}
              className="w-full px-3 py-2 border border-purple-300 dark:border-purple-600 rounded-lg focus:outline-none focus:border-purple-500 dark:bg-slate-600 dark:text-white"
            />
            <input
              type="text"
              placeholder="Clinic name"
              value={doctorInfo.clinic}
              onChange={(e) => setDoctorInfo({ ...doctorInfo, clinic: e.target.value })}
              className="w-full px-3 py-2 border border-purple-300 dark:border-purple-600 rounded-lg focus:outline-none focus:border-purple-500 dark:bg-slate-600 dark:text-white"
            />
          </div>
        )}

        {isProcessing && (
          <div className="text-center py-6 bg-purple-50 dark:bg-slate-700 rounded-lg">
            <div className="inline-block animate-spin text-3xl mb-2">⏳</div>
            <p className="text-purple-600 dark:text-purple-400 font-semibold">
              Analyzing prescription...
            </p>
            <p className="text-sm text-gray-600 dark:text-gray-400 mt-1">
              Extracting medications and validating dosages
            </p>
          </div>
        )}

        {validationResults && !isProcessing && (
          <div className="bg-blue-50 dark:bg-slate-700 rounded-lg p-4 mb-6 border-l-4 border-blue-500">
            <p className="font-semibold text-blue-900 dark:text-blue-300 mb-2">
              Prescription Analysis Complete
            </p>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-2 text-sm">
              <div>
                <span className="text-2xl">📊 {validationResults.total}</span>
                <p className="text-xs text-gray-600 dark:text-gray-400">Total Meds</p>
              </div>
              <div>
                <span className="text-2xl">✅ {validationResults.validated}</span>
                <p className="text-xs text-gray-600 dark:text-gray-400">Matching</p>
              </div>
              <div>
                <span className="text-2xl">⚠️ {validationResults.conflicts}</span>
                <p className="text-xs text-gray-600 dark:text-gray-400">Dosage Issues</p>
              </div>
              <div>
                <span className="text-2xl">🆕 {validationResults.new}</span>
                <p className="text-xs text-gray-600 dark:text-gray-400">New Meds</p>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Detected Medications Review */}
      {scannedMeds.length > 0 && !isProcessing && (
        <div className="bg-white dark:bg-slate-800 rounded-2xl p-8 border-2 border-purple-200 dark:border-purple-800">
          <h3 className="text-2xl font-bold text-purple-600 dark:text-purple-400 mb-6">
            Review Detected Medications
          </h3>

          <div className="space-y-4">
            {scannedMeds.map((med) => (
              <div
                key={med.id}
                className={`p-4 rounded-xl border-2 transition ${
                  med.status === 'conflict'
                    ? 'border-orange-400 bg-orange-50 dark:bg-orange-900/20'
                    : med.status === 'new'
                    ? 'border-green-400 bg-green-50 dark:bg-green-900/20'
                    : med.status === 'validated'
                    ? 'border-blue-400 bg-blue-50 dark:bg-blue-900/20'
                    : 'border-purple-300 bg-purple-50 dark:bg-purple-900/20'
                }`}
              >
                <div className="flex items-start justify-between gap-4">
                  <div className="flex-1">
                    <div className="flex items-center gap-2 mb-2 flex-wrap">
                      <h4 className="font-bold text-lg text-gray-900 dark:text-white">
                        {med.name}
                      </h4>
                      <span className="text-sm px-2 py-1 rounded font-semibold text-white bg-purple-600">
                        {med.dosage}
                      </span>
                      {med.status === 'conflict' && (
                        <span className="text-xs px-2 py-1 rounded bg-orange-600 text-white font-semibold">
                          ⚠️ DOSAGE MISMATCH
                        </span>
                      )}
                      {med.status === 'validated' && (
                        <span className="text-xs px-2 py-1 rounded bg-green-600 text-white font-semibold">
                          ✅ VERIFIED
                        </span>
                      )}
                      {med.status === 'new' && (
                        <span className="text-xs px-2 py-1 rounded bg-blue-600 text-white font-semibold">
                          🆕 NEW
                        </span>
                      )}
                    </div>

                    <p className="text-sm text-gray-700 dark:text-gray-300 mb-1">
                      📅 Frequency: {med.frequency}
                    </p>

                    {med.purpose && (
                      <p className="text-sm text-gray-600 dark:text-gray-400 mb-1">
                        💊 Purpose: {med.purpose}
                      </p>
                    )}

                    {med.instructions && (
                      <p className="text-sm text-gray-600 dark:text-gray-400 mb-1">
                        📝 Instructions: {med.instructions}
                      </p>
                    )}

                    {med.status === 'conflict' && med.existingDosage && (
                      <div className="mt-2 p-2 bg-orange-100 dark:bg-orange-900/40 rounded border border-orange-300 dark:border-orange-700">
                        <p className="text-sm font-semibold text-orange-900 dark:text-orange-300">
                          Your current dosage: {med.existingDosage}
                        </p>
                        <p className="text-xs text-orange-800 dark:text-orange-400 mt-1">
                          Doctor prescribed: {med.dosage}. Please consult your doctor to confirm the change.
                        </p>
                      </div>
                    )}
                  </div>

                  <div className="flex gap-2 flex-col">
                    <button
                      onClick={() => handleMedicationConfirm(med.id, true)}
                      className={`px-4 py-2 rounded-lg font-semibold transition text-sm whitespace-nowrap ${
                        med.validated
                          ? 'bg-green-600 text-white'
                          : 'bg-gray-300 dark:bg-gray-600 text-gray-700 dark:text-gray-300 hover:bg-green-600 hover:text-white'
                      }`}
                    >
                      ✓ Confirm
                    </button>
                    <button
                      onClick={() => handleMedicationConfirm(med.id, false)}
                      className={`px-4 py-2 rounded-lg font-semibold transition text-sm whitespace-nowrap ${
                        !med.validated
                          ? 'bg-red-600 text-white'
                          : 'bg-gray-300 dark:bg-gray-600 text-gray-700 dark:text-gray-300 hover:bg-red-600 hover:text-white'
                      }`}
                    >
                      ✕ Skip
                    </button>
                  </div>
                </div>
              </div>
            ))}
          </div>

          <button
            onClick={() => alert('Medications added to your list!')}
            className="w-full mt-6 bg-gradient-to-r from-purple-600 to-purple-700 hover:from-purple-700 hover:to-purple-800 text-white py-3 rounded-lg font-bold text-lg transition"
          >
            ✅ Add Confirmed Medications to My List
          </button>
        </div>
      )}
    </div>
  );
}
