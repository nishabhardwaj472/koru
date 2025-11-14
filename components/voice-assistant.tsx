'use client';

import { useState, useRef, useEffect } from 'react';

interface Message {
  id: string;
  type: 'user' | 'assistant';
  text: string;
  timestamp: Date;
}

export default function VoiceAssistant() {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: '0',
      type: 'assistant',
      text: "Namaste! I'm Kuro, your health friend. How are you feeling today?",
      timestamp: new Date(),
    },
  ]);
  const [isListening, setIsListening] = useState(false);
  const [isSpeaking, setIsSpeaking] = useState(false);
  const [userInput, setUserInput] = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const recognitionRef = useRef<SpeechRecognition | null>(null);

  // Initialize Speech Recognition
  useEffect(() => {
    const SpeechRecognition = window.SpeechRecognition || (window as any).webkitSpeechRecognition;
    if (SpeechRecognition) {
      recognitionRef.current = new SpeechRecognition();
      recognitionRef.current.continuous = false;
      recognitionRef.current.interimResults = true;
      recognitionRef.current.lang = 'hi-IN'; // Hindi for Hinglish support

      recognitionRef.current.onstart = () => {
        setIsListening(true);
      };

      recognitionRef.current.onresult = (event) => {
        let interimTranscript = '';
        for (let i = event.resultIndex; i < event.results.length; i++) {
          const transcript = event.results[i][0].transcript;
          if (event.results[i].isFinal) {
            setUserInput(transcript);
            handleSendMessage(transcript);
          } else {
            interimTranscript += transcript;
          }
        }
      };

      recognitionRef.current.onend = () => {
        setIsListening(false);
      };
    }
  }, []);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async (text?: string) => {
    const messageText = text || userInput;
    if (!messageText.trim()) return;

    // Add user message
    const userMessage: Message = {
      id: Date.now().toString(),
      type: 'user',
      text: messageText,
      timestamp: new Date(),
    };
    setMessages((prev) => [...prev, userMessage]);
    setUserInput('');

    // Simulate Kuro's response (replace with actual API call)
    setTimeout(() => {
      const responses: { [key: string]: string } = {
        default:
          "I've noted that. Remember to take your medications on time and drink plenty of water. It's best to discuss this with your doctor.",
        medicine: "I'll help you track your medications. When did you take your last dose?",
        blood: "Blood pressure tracking is important. What's your reading?",
        sugar: "Let me note your blood sugar level. What's the reading?",
        pain: "I'm sorry you're experiencing pain. Please consult your doctor about this.",
      };

      let response = responses.default;
      const lowerText = messageText.toLowerCase();
      if (lowerText.includes('medicin') || lowerText.includes('tablet')) response = responses.medicine;
      else if (lowerText.includes('blood')) response = responses.blood;
      else if (lowerText.includes('sugar')) response = responses.sugar;
      else if (lowerText.includes('pain') || lowerText.includes('dard')) response = responses.pain;

      const assistantMessage: Message = {
        id: (Date.now() + 1).toString(),
        type: 'assistant',
        text: response,
        timestamp: new Date(),
      };
      setMessages((prev) => [...prev, assistantMessage]);
      speakResponse(response);
    }, 500);
  };

  const speakResponse = (text: string) => {
    if ('speechSynthesis' in window) {
      const utterance = new SpeechSynthesisUtterance(text);
      utterance.lang = 'en-US';
      utterance.rate = 0.9;
      utterance.onstart = () => setIsSpeaking(true);
      utterance.onend = () => setIsSpeaking(false);
      window.speechSynthesis.speak(utterance);
    }
  };

  const toggleListening = () => {
    if (recognitionRef.current) {
      if (isListening) {
        recognitionRef.current.stop();
        setIsListening(false);
      } else {
        recognitionRef.current.start();
      }
    }
  };

  return (
    <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-2xl overflow-hidden flex flex-col h-[600px]">
      {/* Chat Messages */}
      <div className="flex-1 overflow-y-auto p-6 space-y-4 bg-gradient-to-b from-emerald-50 to-white dark:from-gray-800 dark:to-gray-900">
        {messages.map((msg) => (
          <div key={msg.id} className={`flex ${msg.type === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div
              className={`max-w-xs px-4 py-3 rounded-lg ${
                msg.type === 'user'
                  ? 'bg-emerald-600 text-white rounded-br-none'
                  : 'bg-blue-100 dark:bg-blue-900 text-gray-900 dark:text-white rounded-bl-none'
              }`}
            >
              <p className="text-sm md:text-base">{msg.text}</p>
              <span className="text-xs opacity-70 block mt-1">
                {msg.timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
              </span>
            </div>
          </div>
        ))}
        <div ref={messagesEndRef} />
      </div>

      {/* Input Area */}
      <div className="border-t-2 border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 p-4 space-y-3">
        {/* Voice Status */}
        {(isListening || isSpeaking) && (
          <div className="text-center text-sm font-semibold">
            {isListening && <span className="text-emerald-600 dark:text-emerald-400 animate-pulse">🎤 Listening...</span>}
            {isSpeaking && <span className="text-blue-600 dark:text-blue-400 animate-pulse">🔊 Speaking...</span>}
          </div>
        )}

        {/* Text Input */}
        <div className="flex gap-2">
          <input
            type="text"
            value={userInput}
            onChange={(e) => setUserInput(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
            placeholder="Type or use voice..."
            className="flex-1 px-4 py-3 border-2 border-gray-300 dark:border-gray-600 rounded-lg focus:outline-none focus:border-emerald-500 dark:bg-gray-700 dark:text-white"
          />
          <button
            onClick={() => handleSendMessage()}
            className="bg-emerald-600 hover:bg-emerald-700 text-white px-6 py-3 rounded-lg font-semibold transition"
          >
            Send
          </button>
        </div>

        {/* Voice Control Buttons */}
        <div className="flex gap-3">
          <button
            onClick={toggleListening}
            className={`flex-1 py-3 rounded-lg font-semibold flex items-center justify-center gap-2 transition-all ${
              isListening
                ? 'bg-red-500 hover:bg-red-600 text-white'
                : 'bg-emerald-100 dark:bg-emerald-900 text-emerald-700 dark:text-emerald-300 hover:bg-emerald-200 dark:hover:bg-emerald-800'
            }`}
          >
            {isListening ? '⏹️' : '🎤'}
            {isListening ? 'Stop Listening' : 'Start Listening'}
          </button>
          <button
            onClick={() => window.speechSynthesis.cancel()}
            className="flex-1 py-3 bg-blue-100 dark:bg-blue-900 text-blue-700 dark:text-blue-300 rounded-lg font-semibold hover:bg-blue-200 dark:hover:bg-blue-800 transition flex items-center justify-center gap-2"
          >
            🔇
            Stop Audio
          </button>
        </div>

        {/* Disclaimer */}
        <p className="text-xs text-gray-500 dark:text-gray-400 text-center">
          Kuro is not a doctor. Always consult your healthcare provider.
        </p>
      </div>
    </div>
  );
}
