export const sonikaUserData = {
  id: "sonika-001",
  name: "Sonika Juyal",
  age: 40,
  height: 160, // cm
  weight: 65, // kg
  bloodType: "O+",
  allergies: ["Ibuprofen"],
  conditions: ["Hypertension"],
  doctorContact: "+91-98765-43210",
  emergencyContact: "+91-87654-32109",
};

export const sonikaHealthTimeline = [
  {
    date: new Date("2023-05-15"),
    event: "Diagnosed with Hepatitis A",
    type: "diagnosis",
    status: "recovered",
  },
  {
    date: new Date("2023-06-01"),
    event: "Started monitoring blood pressure",
    type: "treatment",
    status: "ongoing",
  },
  {
    date: new Date("2023-08-20"),
    event: "Hepatitis A recovery confirmed",
    type: "recovery",
    status: "completed",
  },
  {
    date: new Date("2024-01-10"),
    event: "Weight management started",
    type: "lifestyle",
    status: "ongoing",
  },
  {
    date: new Date("2024-06-15"),
    event: "Doctor follow-up - BP stable",
    type: "checkup",
    status: "completed",
  },
  {
    date: new Date("2024-11-01"),
    event: "Quarterly health assessment",
    type: "checkup",
    status: "completed",
  },
];

export const sonikaMedications = [
  {
    id: "med-1",
    name: "Amlodipine",
    dosage: "5mg",
    frequency: "Once daily",
    times: ["08:00"],
    purpose: "Blood pressure control",
    prescribedBy: "Dr. Sharma",
    startDate: new Date("2023-06-01"),
  },
  {
    id: "med-2",
    name: "Atorvastatin",
    dosage: "20mg",
    frequency: "Once daily",
    times: ["20:00"],
    purpose: "Cholesterol management",
    prescribedBy: "Dr. Sharma",
    startDate: new Date("2023-06-01"),
  },
  {
    id: "med-3",
    name: "Aspirin",
    dosage: "75mg",
    frequency: "Once daily",
    times: ["09:00"],
    purpose: "Blood clot prevention",
    prescribedBy: "Dr. Sharma",
    startDate: new Date("2023-06-15"),
  },
];

export const sonikaHealthReadings = [
  {
    date: new Date(Date.now() - 1 * 24 * 60 * 60 * 1000),
    bloodPressure: "128/82",
    bloodSugar: "5.1",
    weight: "64.8",
    notes: "Feeling good, regular exercise",
  },
  {
    date: new Date(Date.now() - 3 * 24 * 60 * 60 * 1000),
    bloodPressure: "125/80",
    bloodSugar: "4.9",
    weight: "65.1",
    notes: "Morning walk completed",
  },
  {
    date: new Date(Date.now() - 7 * 24 * 60 * 60 * 1000),
    bloodPressure: "130/85",
    bloodSugar: "5.2",
    weight: "65.3",
    notes: "Slightly stressed",
  },
];
