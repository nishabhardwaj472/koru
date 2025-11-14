'use client';

import { useState, useRef, useEffect } from 'react';
import { generateKuroResponse } from '@/lib/conversational-ai';

interface Message {
  id: string;
  type: 'user' | 'assistant';
  text: string;
  timestamp: Date;
}

export default function AdvancedVoiceAssistant() {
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
  const [voiceMode, setVoiceMode] = useState<'text' | 'voice-to-voice'>('text');
  const [selectedVoice, setSelectedVoice] = useState('female-soothing');
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const recognitionRef = useRef<any>(null);

  // Initialize Speech Recognition
  useEffect(() => {
    const SpeechRecognition = window.SpeechRecognition || (window as any).webkitSpeechRecognition;
    if (SpeechRecognition) {
      recognitionRef.current = new SpeechRecognition();
      recognitionRef.current.continuous = false;
      recognitionRef.current.interimResults = true;
      recognitionRef.current.lang = 'hi-IN';

      recognitionRef.current.onstart = () => {
        setIsListening(true);
      };

      recognitionRef.current.onresult = (event: any) => {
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
  }, [voiceMode]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async (text?: string) => {
    const messageText = text || userInput;
    if (!messageText.trim()) return;

    const userMessage: Message = {
      id: Date.now().toString(),
      type: 'user',
      text: messageText,
      timestamp: new Date(),
    };
    setMessages((prev) => [...prev, userMessage]);
    setUserInput('');

    // Use conversational AI to generate response
    setTimeout(() => {
      const response = generateKuroResponse(messageText);
      const assistantMessage: Message = {
        id: (Date.now() + 1).toString(),
        type: 'assistant',
        text: response,
        timestamp: new Date(),
      };
      setMessages((prev) => [...prev, assistantMessage]);
      
      // Auto-speak in voice-to-voice mode
      if (voiceMode === 'voice-to-voice') {
        speakResponse(response);
      }
    }, 500);
  };

  const speakResponse = (text: string) => {
    if ('speechSynthesis' in window) {
      // Cancel any ongoing speech
      window.speechSynthesis.cancel();
      
      const utterance = new SpeechSynthesisUtterance(text);
      utterance.lang = 'en-IN';
      
      // Apply voice characteristics
      if (selectedVoice === 'female-soothing') {
        utterance.pitch = 1.2;
        utterance.rate = 0.8;
        utterance.volume = 0.9;
      } else if (selectedVoice === 'male-calm') {
        utterance.pitch = 0.8;
        utterance.rate = 0.85;
        utterance.volume = 0.9;
      } else if (selectedVoice === 'female-gentle') {
        utterance.pitch = 1.1;
        utterance.rate = 0.75;
        utterance.volume = 0.85;
      }
      
      utterance.onstart = () => setIsSpeaking(true);
      utterance.onend = () => {
        setIsSpeaking(false);
        // Auto-restart listening in voice-to-voice mode
        if (voiceMode === 'voice-to-voice' && recognitionRef.current) {
          setTimeout(() => {
            recognitionRef.current.start();
          }, 500);
        }
      };
      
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

  const startVoiceToVoiceMode = () => {
    setVoiceMode('voice-to-voice');
    if (recognitionRef.current) {
      recognitionRef.current.start();
    }
  };

  const exitVoiceToVoiceMode = () => {
    setVoiceMode('text');
    window.speechSynthesis.cancel();
    if (recognitionRef.current && isListening) {
      recognitionRef.current.stop();
    }
  };

  return (
    <div className="bg-white dark:bg-slate-900 rounded-2xl shadow-2xl overflow-hidden flex flex-col h-[600px]">
      {/* Chat Messages */}
      <div className="flex-1 overflow-y-auto p-6 space-y-4 bg-white dark:bg-slate-900">
        {messages.map((msg) => (
          <div key={msg.id} className={`flex ${msg.type === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div
              className={`max-w-xs px-4 py-3 rounded-lg ${
                msg.type === 'user'
                  ? 'bg-primary text-white rounded-br-none'
                  : 'bg-secondary/20 text-foreground rounded-bl-none'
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
      <div className="border-t-2 border-primary/20 bg-white dark:bg-slate-900 p-4 space-y-3">
        {/* Status Indicators */}
        <div className="flex items-center justify-between text-sm font-semibold">
          <div>
            {isListening && <span className="text-primary animate-pulse">Listening...</span>}
            {isSpeaking && <span className="text-accent animate-pulse">Speaking...</span>}
          </div>
          {voiceMode === 'voice-to-voice' && (
            <span className="px-2 py-1 bg-primary/10 text-primary rounded-full text-xs font-semibold">
              Voice Mode
            </span>
          )}
        </div>

        {/* Voice Selection */}
        {voiceMode === 'text' && (
          <div>
            <label className="text-xs font-semibold text-foreground mb-2 block">
              Assistant Voice
            </label>
            <select
              value={selectedVoice}
              onChange={(e) => setSelectedVoice(e.target.value)}
              className="w-full px-3 py-2 border-2 border-primary/20 rounded-lg focus:border-primary focus:outline-none bg-white dark:bg-slate-800 text-foreground text-sm"
            >
              <option value="female-soothing">Female - Soothing & Gentle</option>
              <option value="male-calm">Male - Calm & Reassuring</option>
              <option value="female-gentle">Female - Soft & Meditative</option>
            </select>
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
            className="flex-1 px-4 py-3 border-2 border-primary/20 rounded-lg focus:border-primary focus:outline-none bg-white dark:bg-slate-800 text-foreground"
          />
          <button
            onClick={() => handleSendMessage()}
            className="bg-primary hover:opacity-90 text-white px-6 py-3 rounded-lg font-semibold transition"
          >
            Send
          </button>
        </div>

        {/* Mode Control */}
        {voiceMode === 'text' ? (
          <div className="flex gap-3">
            <button
              onClick={toggleListening}
              className={`flex-1 py-3 rounded-lg font-semibold transition-all ${
                isListening
                  ? 'bg-destructive text-white hover:opacity-90'
                  : 'bg-primary/10 text-primary hover:bg-primary/20'
              }`}
            >
              {isListening ? 'Stop Listening' : 'Listen'}
            </button>
            <button
              onClick={startVoiceToVoiceMode}
              className="flex-1 py-3 bg-accent hover:opacity-90 text-white rounded-lg font-semibold transition"
            >
              Voice Mode
            </button>
            <button
              onClick={() => window.speechSynthesis.cancel()}
              className="flex-1 py-3 bg-primary/10 text-primary hover:bg-primary/20 rounded-lg font-semibold"
            >
              Stop Audio
            </button>
          </div>
        ) : (
          <button
            onClick={exitVoiceToVoiceMode}
            className="w-full py-3 bg-destructive hover:opacity-90 text-white rounded-lg font-semibold transition"
          >
            Exit Voice Mode
          </button>
        )}

        <p className="text-xs text-muted-foreground text-center">
          Kuro is not a doctor. Always consult your healthcare provider.
        </p>
      </div>
    </div>
  );
}
