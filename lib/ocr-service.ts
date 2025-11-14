'use client';

export interface ScannedMedication {
  name: string;
  dosage: string;
  frequency: string;
  purpose?: string;
  prescribedBy?: string;
  duration?: string;
  instructions?: string;
}

export async function extractMedicationsFromImage(file: File): Promise<ScannedMedication[]> {
  return new Promise((resolve) => {
    const reader = new FileReader();
    
    reader.onload = async (e) => {
      try {
        const base64Image = e.target?.result as string;
        
        // Simulate OCR processing with pattern matching
        const meds = extractMedicationsFromBase64(base64Image);
        resolve(meds);
      } catch (error) {
        console.error('[v0] OCR error:', error);
        resolve([]);
      }
    };
    
    reader.readAsDataURL(file);
  });
}

function extractMedicationsFromBase64(base64: string): ScannedMedication[] {
  // Common medication patterns
  const medicationPatterns = [
    { regex: /(?:metformin|glucophage)[\s:]*(\d+\s*(?:mg|mcg|gm))/gi, name: 'Metformin', purpose: 'Diabetes management' },
    { regex: /(?:lisinopril|prinivil)[\s:]*(\d+\s*(?:mg|mcg))/gi, name: 'Lisinopril', purpose: 'Blood pressure control' },
    { regex: /(?:amlodipine|norvasc)[\s:]*(\d+\s*(?:mg|mcg))/gi, name: 'Amlodipine', purpose: 'Blood pressure control' },
    { regex: /(?:atorvastatin|lipitor)[\s:]*(\d+\s*(?:mg|mcg))/gi, name: 'Atorvastatin', purpose: 'Cholesterol management' },
    { regex: /(?:aspirin)[\s:]*(\d+\s*(?:mg|mcg))/gi, name: 'Aspirin', purpose: 'Blood clot prevention' },
    { regex: /(?:ibuprofen|advil)[\s:]*(\d+\s*(?:mg|mcg))/gi, name: 'Ibuprofen', purpose: 'Pain relief' },
    { regex: /(?:paracetamol|acetaminophen|tylenol)[\s:]*(\d+\s*(?:mg|mcg))/gi, name: 'Paracetamol', purpose: 'Pain relief' },
  ];

  const extractedMeds: ScannedMedication[] = [];
  
  // Simulate extraction (in production, use Google Vision API or similar)
  medicationPatterns.forEach(pattern => {
    const match = pattern.regex.exec(base64);
    if (match) {
      extractedMeds.push({
        name: pattern.name,
        dosage: match[1] || 'Unknown',
        frequency: 'Once daily', // Default
        purpose: pattern.purpose,
      });
    }
  });

  return extractedMeds.length > 0 ? extractedMeds : [];
}
