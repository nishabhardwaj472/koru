export interface ConversationContext {
  userMessage: string;
  healthData?: any;
  medications?: any;
}

const kuroResponses: { [key: string]: string[] } = {
  greeting: [
    "Namaste! I'm Kuro, your friendly health companion. How are you feeling today?",
    "Hello! It's wonderful to see you. How can I help you with your health today?",
    "Hi there! I'm here to help you stay healthy. What would you like to discuss?",
  ],
  medication: [
    "I can help you with your medications. Would you like to know about your next dose or add a new medication?",
    "Your medications are important for your health. What would you like to know about them?",
    "Let me help you with your medication schedule. What do you need?",
  ],
  bloodPressure: [
    "Blood pressure monitoring is great for your heart health. What's your reading today?",
    "Keeping track of your blood pressure is important. Would you like to log a reading?",
    "Your blood pressure matters. Please share your latest reading with me.",
  ],
  bloodSugar: [
    "Monitoring your blood sugar is important. What's your reading?",
    "Let's track your blood sugar levels. What's the reading?",
    "Your blood sugar health is important. Please share your reading.",
  ],
  symptoms: [
    "I'm here to listen. Can you tell me more about what you're experiencing?",
    "Please describe your symptoms in detail so I can help better.",
    "Thank you for sharing. Tell me more about how you're feeling.",
  ],
  doctor: [
    "For any serious concerns, please consult your doctor. It's best to discuss this with your healthcare provider.",
    "These symptoms require professional medical attention. Please contact your doctor.",
    "I recommend seeing your doctor about this. Your health comes first!",
  ],
  encouragement: [
    "You're doing great! Keep up with your medications and health tracking.",
    "I'm proud of you for taking care of your health!",
    "You're doing wonderful! Remember, consistency is key to good health.",
  ],
};

export function generateKuroResponse(message: string): string {
  const lowerMessage = message.toLowerCase();
  
  if (lowerMessage.match(/(hi|hello|namaste|greet)/)) {
    return getRandomResponse(kuroResponses.greeting);
  }
  if (lowerMessage.match(/(medicin|tablet|dose|drug|aspirin|amlodipine|atorvastatin)/)) {
    return getRandomResponse(kuroResponses.medication);
  }
  if (lowerMessage.match(/(blood pressure|bp|hypertension)/)) {
    return getRandomResponse(kuroResponses.bloodPressure);
  }
  if (lowerMessage.match(/(blood sugar|glucose|sugar level|diabetes)/)) {
    return getRandomResponse(kuroResponses.bloodSugar);
  }
  if (lowerMessage.match(/(symptom|pain|ache|dizz|feel|hurt|ugh|dard|pida)/)) {
    return getRandomResponse(kuroResponses.symptoms);
  }
  if (lowerMessage.match(/(doctor|hospital|clinic|help|serious)/)) {
    return getRandomResponse(kuroResponses.doctor);
  }
  if (lowerMessage.match(/(thank|good|great|okay|alright|fine)/)) {
    return getRandomResponse(kuroResponses.encouragement);
  }
  
  return "I understand. Is there anything specific about your health I can help you with? Remember, I'm here to help with health tracking and medication reminders.";
}

function getRandomResponse(responses: string[]): string {
  return responses[Math.floor(Math.random() * responses.length)];
}
