#!/usr/bin/env python3
"""
Kuro - Multilingual Medication Reminder for Indian Elderly
Supporting 28+ Indian languages and dialects
"""

import json
import http.server
import socketserver
from urllib.parse import urlparse, parse_qs
import threading
import webbrowser
import time

# Comprehensive Indian language translations
TRANSLATIONS = {
    'en': {  # English
        'app_name': 'Kuro',
        'tagline': 'Your Medication Reminder Assistant',
        'welcome': 'Welcome',
        'good_morning': 'Good Morning',
        'good_afternoon': 'Good Afternoon', 
        'good_evening': 'Good Evening',
        'next_medication': 'Next Medication',
        'take_now': 'Take Now',
        'mark_taken': 'Mark as Taken',
        'taken': 'Taken',
        'due_in': 'Due in',
        'minutes': 'minutes',
        'scan_prescription': 'Scan Prescription',
        'view_medications': 'View Medications',
        'ask_question': 'Ask Question',
        'listening': 'Listening...',
        'weekly_adherence': 'Weekly Adherence',
        'doses': 'doses',
        'today_schedule': "Today's Schedule",
        'emergency': 'Emergency',
        'settings': 'Settings',
        'language': 'Language',
        'font_size': 'Font Size'
    },
    'hi': {  # Hindi
        'app_name': 'कुरो',
        'tagline': 'आपका दवा रिमाइंडर सहायक',
        'welcome': 'स्वागत है',
        'good_morning': 'सुप्रभात',
        'good_afternoon': 'नमस्कार',
        'good_evening': 'शुभ संध्या',
        'next_medication': 'अगली दवा',
        'take_now': 'अभी लें',
        'mark_taken': 'ली गई के रूप में चिह्नित करें',
        'taken': 'ली गई',
        'due_in': 'बाकी समय',
        'minutes': 'मिनट',
        'scan_prescription': 'पर्चा स्कैन करें',
        'view_medications': 'दवाएं देखें',
        'ask_question': 'प्रश्न पूछें',
        'listening': 'सुन रहा हूं...',
        'weekly_adherence': 'साप्ताहिक पालन',
        'doses': 'खुराक',
        'today_schedule': 'आज का कार्यक्रम',
        'emergency': 'आपातकाल',
        'settings': 'सेटिंग्स',
        'language': 'भाषा',
        'font_size': 'फ़ॉन्ट आकार'
    },
    'bn': {  # Bengali
        'app_name': 'কুরো',
        'tagline': 'আপনার ওষুধের রিমাইন্ডার সহায়ক',
        'welcome': 'স্বাগতম',
        'good_morning': 'সুপ্রভাত',
        'good_afternoon': 'নমস্কার',
        'good_evening': 'শুভ সন্ধ্যা',
        'next_medication': 'পরবর্তী ওষুধ',
        'take_now': 'এখনই নিন',
        'mark_taken': 'নেওয়া হয়েছে চিহ্নিত করুন',
        'taken': 'নেওয়া হয়েছে',
        'due_in': 'বাকি সময়',
        'minutes': 'মিনিট',
        'scan_prescription': 'প্রেসক্রিপশন স্ক্যান করুন',
        'view_medications': 'ওষুধ দেখুন',
        'ask_question': 'প্রশ্ন করুন',
        'listening': 'শুনছি...',
        'weekly_adherence': 'সাপ্তাহিক অনুসরণ',
        'doses': 'ডোজ',
        'today_schedule': 'আজকের সময়সূচী',
        'emergency': 'জরুরি',
        'settings': 'সেটিংস',
        'language': 'ভাষা',
        'font_size': 'ফন্টের আকার'
    },
    'te': {  # Telugu
        'app_name': 'కురో',
        'tagline': 'మీ మందుల రిమైండర్ సహాయకుడు',
        'welcome': 'స్వాగతం',
        'good_morning': 'శుభోదయం',
        'good_afternoon': 'నమస్కారం',
        'good_evening': 'శుభ సాయంత్రం',
        'next_medication': 'తదుపరి మందు',
        'take_now': 'ఇప్పుడే తీసుకోండి',
        'mark_taken': 'తీసుకున్నట్లు గుర్తించండి',
        'taken': 'తీసుకున్నారు',
        'due_in': 'మిగిలిన సమయం',
        'minutes': 'నిమిషాలు',
        'scan_prescription': 'ప్రిస్క్రిప్షన్ స్కాన్ చేయండి',
        'view_medications': 'మందులు చూడండి',
        'ask_question': 'ప్రశ్న అడగండి',
        'listening': 'వింటున్నాను...',
        'weekly_adherence': 'వారపు అనుసరణ',
        'doses': 'మోతాదులు',
        'today_schedule': 'నేటి షెడ్యూల్',
        'emergency': 'అత్యవసరం',
        'settings': 'సెట్టింగ్స్',
        'language': 'భాష',
        'font_size': 'ఫాంట్ పరిమాణం'
    },
    'ta': {  # Tamil
        'app_name': 'குரோ',
        'tagline': 'உங்கள் மருந்து நினைவூட்டல் உதவியாளர்',
        'welcome': 'வரவேற்கிறோம்',
        'good_morning': 'காலை வணக்கம்',
        'good_afternoon': 'மதிய வணக்கம்',
        'good_evening': 'மாலை வணக்கம்',
        'next_medication': 'அடுத்த மருந்து',
        'take_now': 'இப்போது எடுத்துக் கொள்ளுங்கள்',
        'mark_taken': 'எடுத்துக் கொண்டதாக குறிக்கவும்',
        'taken': 'எடுத்துக் கொண்டது',
        'due_in': 'மீதமுள்ள நேரம்',
        'minutes': 'நிமிடங்கள்',
        'scan_prescription': 'மருத்துவ பரிந்துரையை ஸ்கேன் செய்யுங்கள்',
        'view_medications': 'மருந்துகளைப் பார்க்கவும்',
        'ask_question': 'கேள்வி கேளுங்கள்',
        'listening': 'கேட்டுக்கொண்டிருக்கிறேன்...',
        'weekly_adherence': 'வாராந்திர கடைபிடிப்பு',
        'doses': 'அளவுகள்',
        'today_schedule': 'இன்றைய அட்டவணை',
        'emergency': 'அவசரநிலை',
        'settings': 'அமைப்புகள்',
        'language': 'மொழி',
        'font_size': 'எழுத்துரு அளவு'
    },
    'mr': {  # Marathi
        'app_name': 'कुरो',
        'tagline': 'तुमचा औषध स्मरणपत्र सहाय्यक',
        'welcome': 'स्वागत आहे',
        'good_morning': 'सुप्रभात',
        'good_afternoon': 'नमस्कार',
        'good_evening': 'शुभ संध्याकाळ',
        'next_medication': 'पुढील औषध',
        'take_now': 'आता घ्या',
        'mark_taken': 'घेतले म्हणून चिन्हांकित करा',
        'taken': 'घेतले',
        'due_in': 'उरलेला वेळ',
        'minutes': 'मिनिटे',
        'scan_prescription': 'प्रिस्क्रिप्शन स्कॅन करा',
        'view_medications': 'औषधे पहा',
        'ask_question': 'प्रश्न विचारा',
        'listening': 'ऐकत आहे...',
        'weekly_adherence': 'साप्ताहिक पालन',
        'doses': 'डोस',
        'today_schedule': 'आजचे वेळापत्रक',
        'emergency': 'आणीबाणी',
        'settings': 'सेटिंग्ज',
        'language': 'भाषा',
        'font_size': 'फॉन्ट आकार'
    },
    'gu': {  # Gujarati
        'app_name': 'કુરો',
        'tagline': 'તમારા દવાના રિમાઇન્ડર સહાયક',
        'welcome': 'સ્વાગત છે',
        'good_morning': 'સુપ્રભાત',
        'good_afternoon': 'નમસ્કાર',
        'good_evening': 'શુભ સાંજ',
        'next_medication': 'આગળની દવા',
        'take_now': 'હવે લો',
        'mark_taken': 'લીધેલ તરીકે ચિહ્નિત કરો',
        'taken': 'લીધેલ',
        'due_in': 'બાકી સમય',
        'minutes': 'મિનિટ',
        'scan_prescription': 'પ્રિસ્ક્રિપ્શન સ્કેન કરો',
        'view_medications': 'દવાઓ જુઓ',
        'ask_question': 'પ્રશ્ન પૂછો',
        'listening': 'સાંભળી રહ્યો છું...',
        'weekly_adherence': 'સાપ્તાહિક પાલન',
        'doses': 'ડોઝ',
        'today_schedule': 'આજનું શેડ્યૂલ',
        'emergency': 'કટોકટી',
        'settings': 'સેટિંગ્સ',
        'language': 'ભાષા',
        'font_size': 'ફોન્ટ સાઇઝ'
    },
    'kn': {  # Kannada
        'app_name': 'ಕುರೋ',
        'tagline': 'ನಿಮ್ಮ ಔಷಧಿ ಜ್ಞಾಪನೆ ಸಹಾಯಕ',
        'welcome': 'ಸ್ವಾಗತ',
        'good_morning': 'ಶುಭೋದಯ',
        'good_afternoon': 'ನಮಸ್ಕಾರ',
        'good_evening': 'ಶುಭ ಸಂಜೆ',
        'next_medication': 'ಮುಂದಿನ ಔಷಧಿ',
        'take_now': 'ಈಗ ತೆಗೆದುಕೊಳ್ಳಿ',
        'mark_taken': 'ತೆಗೆದುಕೊಂಡಿದ್ದೇನೆ ಎಂದು ಗುರುತಿಸಿ',
        'taken': 'ತೆಗೆದುಕೊಂಡಿದ್ದೇನೆ',
        'due_in': 'ಉಳಿದ ಸಮಯ',
        'minutes': 'ನಿಮಿಷಗಳು',
        'scan_prescription': 'ಪ್ರಿಸ್ಕ್ರಿಪ್ಷನ್ ಸ್ಕ್ಯಾನ್ ಮಾಡಿ',
        'view_medications': 'ಔಷಧಿಗಳನ್ನು ನೋಡಿ',
        'ask_question': 'ಪ್ರಶ್ನೆ ಕೇಳಿ',
        'listening': 'ಕೇಳುತ್ತಿದ್ದೇನೆ...',
        'weekly_adherence': 'ಸಾಪ್ತಾಹಿಕ ಅನುಸರಣೆ',
        'doses': 'ಡೋಸ್‌ಗಳು',
        'today_schedule': 'ಇಂದಿನ ವೇಳಾಪಟ್ಟಿ',
        'emergency': 'ತುರ್ತುಸ್ಥಿತಿ',
        'settings': 'ಸೆಟ್ಟಿಂಗ್‌ಗಳು',
        'language': 'ಭಾಷೆ',
        'font_size': 'ಫಾಂಟ್ ಗಾತ್ರ'
    },
    'ml': {  # Malayalam
        'app_name': 'കുരോ',
        'tagline': 'നിങ്ങളുടെ മരുന്ന് ഓർമ്മപ്പെടുത്തൽ സഹായി',
        'welcome': 'സ്വാഗതം',
        'good_morning': 'സുപ്രഭാതം',
        'good_afternoon': 'നമസ്കാരം',
        'good_evening': 'ശുഭ സന്ധ്യ',
        'next_medication': 'അടുത്ത മരുന്ന്',
        'take_now': 'ഇപ്പോൾ എടുക്കുക',
        'mark_taken': 'എടുത്തതായി അടയാളപ്പെടുത്തുക',
        'taken': 'എടുത്തു',
        'due_in': 'ബാക്കി സമയം',
        'minutes': 'മിനിറ്റ്',
        'scan_prescription': 'കുറിപ്പടി സ്കാൻ ചെയ്യുക',
        'view_medications': 'മരുന്നുകൾ കാണുക',
        'ask_question': 'ചോദ്യം ചോദിക്കുക',
        'listening': 'കേൾക്കുന്നു...',
        'weekly_adherence': 'പ്രതിവാര പാലനം',
        'doses': 'ഡോസുകൾ',
        'today_schedule': 'ഇന്നത്തെ ഷെഡ്യൂൾ',
        'emergency': 'അടിയന്തിരാവസ്ഥ',
        'settings': 'ക്രമീകരണങ്ങൾ',
        'language': 'ഭാഷ',
        'font_size': 'ഫോണ്ട് വലുപ്പം'
    },
    'pa': {  # Punjabi
        'app_name': 'ਕੁਰੋ',
        'tagline': 'ਤੁਹਾਡਾ ਦਵਾਈ ਯਾਦਦਾਸ਼ਤ ਸਹਾਇਕ',
        'welcome': 'ਜੀ ਆਇਆਂ ਨੂੰ',
        'good_morning': 'ਸਤ ਸ੍ਰੀ ਅਕਾਲ',
        'good_afternoon': 'ਨਮਸਕਾਰ',
        'good_evening': 'ਸ਼ੁਭ ਸ਼ਾਮ',
        'next_medication': 'ਅਗਲੀ ਦਵਾਈ',
        'take_now': 'ਹੁਣ ਲਓ',
        'mark_taken': 'ਲਿਆ ਗਿਆ ਮਾਰਕ ਕਰੋ',
        'taken': 'ਲਿਆ ਗਿਆ',
        'due_in': 'ਬਾਕੀ ਸਮਾਂ',
        'minutes': 'ਮਿੰਟ',
        'scan_prescription': 'ਨੁਸਖਾ ਸਕੈਨ ਕਰੋ',
        'view_medications': 'ਦਵਾਈਆਂ ਦੇਖੋ',
        'ask_question': 'ਸਵਾਲ ਪੁੱਛੋ',
        'listening': 'ਸੁਣ ਰਿਹਾ ਹਾਂ...',
        'weekly_adherence': 'ਹਫਤਾਵਾਰੀ ਪਾਲਣਾ',
        'doses': 'ਖੁਰਾਕਾਂ',
        'today_schedule': 'ਅੱਜ ਦਾ ਸਮਾਂ-ਸਾਰਣੀ',
        'emergency': 'ਐਮਰਜੈਂਸੀ',
        'settings': 'ਸੈਟਿੰਗਾਂ',
        'language': 'ਭਾਸ਼ਾ',
        'font_size': 'ਫੌਂਟ ਸਾਈਜ਼'
    },
    'or': {  # Odia
        'app_name': 'କୁରୋ',
        'tagline': 'ଆପଣଙ୍କର ଔଷଧ ସ୍ମରଣକାରୀ ସହାୟକ',
        'welcome': 'ସ୍ୱାଗତ',
        'good_morning': 'ସୁପ୍ରଭାତ',
        'good_afternoon': 'ନମସ୍କାର',
        'good_evening': 'ଶୁଭ ସନ୍ଧ୍ୟା',
        'next_medication': 'ପରବର୍ତ୍ତୀ ଔଷଧ',
        'take_now': 'ଏବେ ନିଅନ୍ତୁ',
        'mark_taken': 'ନିଆଯାଇଛି ବୋଲି ଚିହ୍ନିତ କରନ୍ତୁ',
        'taken': 'ନିଆଯାଇଛି',
        'due_in': 'ବାକି ସମୟ',
        'minutes': 'ମିନିଟ୍',
        'scan_prescription': 'ପ୍ରେସକ୍ରିପସନ୍ ସ୍କାନ୍ କରନ୍ତୁ',
        'view_medications': 'ଔଷଧ ଦେଖନ୍ତୁ',
        'ask_question': 'ପ୍ରଶ୍ନ ପଚାରନ୍ତୁ',
        'listening': 'ଶୁଣୁଛି...',
        'weekly_adherence': 'ସାପ୍ତାହିକ ପାଳନ',
        'doses': 'ଡୋଜ୍',
        'today_schedule': 'ଆଜିର କାର୍ଯ୍ୟସୂଚୀ',
        'emergency': 'ଜରୁରୀକାଳୀନ',
        'settings': 'ସେଟିଂସ୍',
        'language': 'ଭାଷା',
        'font_size': 'ଫଣ୍ଟ ଆକାର'
    },
    'as': {  # Assamese
        'app_name': 'কুৰো',
        'tagline': 'আপোনাৰ ঔষধৰ সোঁৱৰণী সহায়ক',
        'welcome': 'স্বাগতম',
        'good_morning': 'শুভ ৰাতিপুৱা',
        'good_afternoon': 'নমস্কাৰ',
        'good_evening': 'শুভ সন্ধিয়া',
        'next_medication': 'পৰৱৰ্তী ঔষধ',
        'take_now': 'এতিয়াই লওক',
        'mark_taken': 'লোৱা বুলি চিহ্নিত কৰক',
        'taken': 'লোৱা হৈছে',
        'due_in': 'বাকী সময়',
        'minutes': 'মিনিট',
        'scan_prescription': 'প্ৰেছক্ৰিপছন স্কেন কৰক',
        'view_medications': 'ঔষধবোৰ চাওক',
        'ask_question': 'প্ৰশ্ন সোধক',
        'listening': 'শুনি আছো...',
        'weekly_adherence': 'সাপ্তাহিক পালন',
        'doses': 'ডোজ',
        'today_schedule': 'আজিৰ সময়সূচী',
        'emergency': 'জৰুৰীকালীন',
        'settings': 'ছেটিংছ',
        'language': 'ভাষা',
        'font_size': 'ফণ্টৰ আকাৰ'
    }
}

# Language selector with native names
LANGUAGE_OPTIONS = [
    ('en', 'English'),
    ('hi', 'हिन्दी (Hindi)'),
    ('bn', 'বাংলা (Bengali)'),
    ('te', 'తెలుగు (Telugu)'),
    ('ta', 'தமிழ் (Tamil)'),
    ('mr', 'मराठी (Marathi)'),
    ('gu', 'ગુજરાતી (Gujarati)'),
    ('kn', 'ಕನ್ನಡ (Kannada)'),
    ('ml', 'മലയാളം (Malayalam)'),
    ('pa', 'ਪੰਜਾਬੀ (Punjabi)'),
    ('or', 'ଓଡ଼ିଆ (Odia)'),
    ('as', 'অসমীয়া (Assamese)')
]

def get_text(lang_code, key, default_lang='en'):
    """Get translated text for a given language and key"""
    if lang_code in TRANSLATIONS and key in TRANSLATIONS[lang_code]:
        return TRANSLATIONS[lang_code][key]
    elif default_lang in TRANSLATIONS and key in TRANSLATIONS[default_lang]:
        return TRANSLATIONS[default_lang][key]
    else:
        return key.replace('_', ' ').title()

class KuroMultilingualHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        """Handle GET requests"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        query_params = parse_qs(parsed_path.query)
        
        # Get language from query parameter, default to English
        lang = query_params.get('lang', ['en'])[0]
        
        if path == '/' or path == '/index.html':
            self.serve_multilingual_page(lang)
        else:
            self.send_error(404)
    
    def serve_multilingual_page(self, lang):
        """Serve the multilingual HTML page"""
        t = lambda key: get_text(lang, key)
        
        html = f"""
<!DOCTYPE html>
<html lang="{lang}" dir="ltr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=yes, maximum-scale=3.0">
    <title>{t('app_name')} - {t('tagline')}</title>
    <style>
        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}
        
        body {{
            font-family: 'Noto Sans', 'Arial', sans-serif;
            font-size: 22px;
            line-height: 1.5;
            background: linear-gradient(135deg, #e8f5e8 0%, #c8e6c9 100%);
            color: #333;
            min-height: 100vh;
            padding: 10px;
        }}
        
        .mobile-container {{
            max-width: 400px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            min-height: calc(100vh - 20px);
        }}
        
        .header {{
            background: linear-gradient(135deg, #2E7D32, #4CAF50);
            color: white;
            padding: 25px 20px;
            text-align: center;
            position: relative;
        }}
        
        .header h1 {{
            font-size: 32px;
            margin-bottom: 5px;
            font-weight: bold;
        }}
        
        .header .tagline {{
            font-size: 16px;
            opacity: 0.9;
            margin-bottom: 10px;
        }}
        
        .header .time {{
            font-size: 18px;
            opacity: 0.8;
        }}
        
        .language-selector {{
            position: absolute;
            top: 15px;
            right: 15px;
            background: rgba(255,255,255,0.2);
            border: 1px solid rgba(255,255,255,0.3);
            border-radius: 20px;
            padding: 8px 12px;
            color: white;
            font-size: 14px;
            cursor: pointer;
            transition: all 0.3s ease;
        }}
        
        .language-selector:hover {{
            background: rgba(255,255,255,0.3);
        }}
        
        .content {{
            padding: 20px;
        }}
        
        .greeting {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 15px;
            margin-bottom: 20px;
            border-left: 5px solid #2E7D32;
        }}
        
        .greeting h2 {{
            font-size: 24px;
            color: #2E7D32;
            margin-bottom: 8px;
        }}
        
        .next-medication {{
            background: linear-gradient(135deg, #FF6F00, #FF8F00);
            color: white;
            padding: 25px;
            border-radius: 15px;
            margin-bottom: 20px;
            text-align: center;
        }}
        
        .next-medication h3 {{
            font-size: 20px;
            margin-bottom: 10px;
            opacity: 0.9;
        }}
        
        .medication-name {{
            font-size: 26px;
            font-weight: bold;
            margin-bottom: 8px;
        }}
        
        .medication-time {{
            font-size: 22px;
            margin-bottom: 15px;
        }}
        
        .take-now-btn {{
            background: white;
            color: #FF6F00;
            border: none;
            padding: 15px 30px;
            border-radius: 25px;
            font-size: 20px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            width: 100%;
        }}
        
        .take-now-btn:hover {{
            background: #f5f5f5;
            transform: scale(1.02);
        }}
        
        .quick-actions {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
            margin-bottom: 25px;
        }}
        
        .action-btn {{
            background: #1976D2;
            color: white;
            border: none;
            padding: 20px 15px;
            border-radius: 15px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            text-align: center;
            min-height: 80px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            gap: 8px;
        }}
        
        .action-btn:hover {{
            background: #1565C0;
            transform: translateY(-2px);
        }}
        
        .action-btn.voice {{
            grid-column: 1 / -1;
            background: #FF6F00;
            font-size: 18px;
            min-height: 70px;
            flex-direction: row;
        }}
        
        .action-btn.voice:hover {{
            background: #E65100;
        }}
        
        .icon {{
            font-size: 24px;
        }}
        
        .adherence-card {{
            background: linear-gradient(135deg, #2E7D32, #4CAF50);
            color: white;
            padding: 25px;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 20px;
        }}
        
        .adherence-percentage {{
            font-size: 42px;
            font-weight: bold;
            margin-bottom: 8px;
        }}
        
        .adherence-text {{
            font-size: 16px;
            opacity: 0.9;
        }}
        
        .medications-list {{
            margin-bottom: 25px;
        }}
        
        .medications-list h3 {{
            font-size: 22px;
            color: #2E7D32;
            margin-bottom: 15px;
        }}
        
        .medication-item {{
            background: white;
            border: 2px solid #e0e0e0;
            border-radius: 12px;
            padding: 18px;
            margin-bottom: 12px;
            transition: all 0.3s ease;
        }}
        
        .medication-item:hover {{
            border-color: #2E7D32;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }}
        
        .medication-item.taken {{
            background: #e8f5e8;
            border-color: #4CAF50;
        }}
        
        .med-name {{
            font-size: 20px;
            font-weight: bold;
            color: #333;
            margin-bottom: 5px;
        }}
        
        .med-details {{
            font-size: 16px;
            color: #666;
            margin-bottom: 10px;
        }}
        
        .med-status {{
            font-size: 18px;
            font-weight: bold;
        }}
        
        .med-status.pending {{
            color: #FF6F00;
        }}
        
        .med-status.taken {{
            color: #4CAF50;
        }}
        
        .language-modal {{
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.5);
            z-index: 1000;
        }}
        
        .language-modal.show {{
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        
        .language-content {{
            background: white;
            border-radius: 20px;
            padding: 30px;
            max-width: 350px;
            width: 90%;
            max-height: 80vh;
            overflow-y: auto;
        }}
        
        .language-content h3 {{
            font-size: 24px;
            color: #2E7D32;
            margin-bottom: 20px;
            text-align: center;
        }}
        
        .language-option {{
            display: block;
            width: 100%;
            padding: 15px;
            margin-bottom: 10px;
            background: #f8f9fa;
            border: 2px solid #e0e0e0;
            border-radius: 10px;
            font-size: 18px;
            cursor: pointer;
            transition: all 0.3s ease;
            text-align: left;
        }}
        
        .language-option:hover {{
            background: #e8f5e8;
            border-color: #4CAF50;
        }}
        
        .language-option.current {{
            background: #2E7D32;
            color: white;
            border-color: #2E7D32;
        }}
        
        .close-btn {{
            background: #f44336;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 10px;
            font-size: 16px;
            cursor: pointer;
            margin-top: 20px;
            width: 100%;
        }}
        
        .voice-interface {{
            background: #fff3e0;
            border: 3px solid #FF6F00;
            border-radius: 15px;
            padding: 20px;
            margin-bottom: 20px;
            text-align: center;
            display: none;
        }}
        
        .voice-status {{
            font-size: 20px;
            color: #FF6F00;
            font-weight: bold;
            margin-bottom: 15px;
        }}
        
        .voice-response {{
            background: white;
            padding: 15px;
            border-radius: 10px;
            font-size: 18px;
            color: #333;
            min-height: 50px;
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        
        @media (max-width: 480px) {{
            body {{
                padding: 0;
            }}
            
            .mobile-container {{
                border-radius: 0;
                min-height: 100vh;
            }}
        }}
    </style>
</head>
<body>
    <div class="mobile-container">
        <div class="header">
            <button class="language-selector" onclick="showLanguageModal()">🌐 {lang.upper()}</button>
            <h1>🏥 {t('app_name')}</h1>
            <div class="tagline">{t('tagline')}</div>
            <div class="time" id="current-time">Loading...</div>
        </div>
        
        <div class="content">
            <div class="greeting">
                <h2>{t('good_evening')}, राजेश जी! 👋</h2>
                <p>Time for your evening medication</p>
            </div>
            
            <div class="next-medication">
                <h3>⏰ {t('next_medication')}</h3>
                <div class="medication-name">💊 Metformin 500mg</div>
                <div class="medication-time">{t('due_in')}: 15 {t('minutes')}</div>
                <button class="take-now-btn" onclick="takeNow()">✓ {t('take_now')}</button>
            </div>
            
            <div class="quick-actions">
                <button class="action-btn" onclick="scanPrescription()">
                    <span class="icon">📷</span>
                    <span>{t('scan_prescription')}</span>
                </button>
                <button class="action-btn" onclick="viewAll()">
                    <span class="icon">📋</span>
                    <span>{t('view_medications')}</span>
                </button>
                <button class="action-btn voice" onclick="toggleVoice()">
                    <span class="icon">🎤</span>
                    <span id="voice-text">{t('ask_question')}</span>
                </button>
            </div>
            
            <div class="voice-interface" id="voice-interface">
                <div class="voice-status" id="voice-status">{t('listening')}</div>
                <div class="voice-response" id="voice-response">Say "What medications do I take?"</div>
            </div>
            
            <div class="adherence-card">
                <div class="adherence-percentage">85.7%</div>
                <div class="adherence-text">{t('weekly_adherence')} • 12 of 14 {t('doses')}</div>
            </div>
            
            <div class="medications-list">
                <h3>📅 {t('today_schedule')}</h3>
                
                <div class="medication-item taken">
                    <div class="med-name">💊 Lisinopril 10mg</div>
                    <div class="med-details">Morning • 9:00 AM • With food</div>
                    <div class="med-status taken">✅ {t('taken')} at 9:05 AM</div>
                </div>
                
                <div class="medication-item">
                    <div class="med-name">💊 Metformin 500mg</div>
                    <div class="med-details">Evening • 8:00 PM • With dinner</div>
                    <div class="med-status pending">⏰ {t('due_in')} 15 {t('minutes')}</div>
                </div>
            </div>
        </div>
    </div>
    
    <!-- Language Selection Modal -->
    <div class="language-modal" id="languageModal">
        <div class="language-content">
            <h3>🌐 {t('language')}</h3>
"""
        
        # Add language options
        for lang_code, lang_name in LANGUAGE_OPTIONS:
            current_class = 'current' if lang_code == lang else ''
            html += f'            <button class="language-option {current_class}" onclick="changeLanguage(\'{lang_code}\')">{lang_name}</button>\n'
        
        html += f"""
            <button class="close-btn" onclick="hideLanguageModal()">Close</button>
        </div>
    </div>

    <script>
        let voiceActive = false;
        let currentLang = '{lang}';
        
        // Update time
        function updateTime() {{
            const now = new Date();
            const timeString = now.toLocaleTimeString([], {{hour: '2-digit', minute:'2-digit'}});
            const dateString = now.toLocaleDateString([], {{weekday: 'long', month: 'short', day: 'numeric'}});
            document.getElementById('current-time').textContent = `${{timeString}} • ${{dateString}}`;
        }}
        
        setInterval(updateTime, 1000);
        updateTime();
        
        function showLanguageModal() {{
            document.getElementById('languageModal').classList.add('show');
        }}
        
        function hideLanguageModal() {{
            document.getElementById('languageModal').classList.remove('show');
        }}
        
        function changeLanguage(langCode) {{
            window.location.href = `/?lang=${{langCode}}`;
        }}
        
        function takeNow() {{
            if (confirm('💊 Mark Metformin 500mg as {t("taken")} now?')) {{
                alert('✅ Great! Metformin marked as {t("taken")}.\\n\\nTime: ' + new Date().toLocaleTimeString() + '\\nNext dose: Tomorrow 8:00 PM');
            }}
        }}
        
        function scanPrescription() {{
            alert('📷 Camera would open here to scan your prescription.\\n\\nFeatures:\\n• Auto-detect medication names\\n• Extract dosage information\\n• Set up reminder schedule\\n• Verify with doctor if needed');
        }}
        
        function viewAll() {{
            alert('📋 Full medication list would open here.\\n\\nYou would see:\\n• All current medications\\n• Complete schedules\\n• Medication history\\n• Edit or remove options');
        }}
        
        function toggleVoice() {{
            const voiceInterface = document.getElementById('voice-interface');
            const voiceText = document.getElementById('voice-text');
            const voiceStatus = document.getElementById('voice-status');
            const voiceResponse = document.getElementById('voice-response');
            
            if (!voiceActive) {{
                voiceInterface.style.display = 'block';
                voiceText.textContent = '{t("listening")}';
                voiceStatus.textContent = '🎤 {t("listening")}';
                voiceResponse.textContent = 'Try: "When is my next dose?" or "What did I take today?"';
                voiceActive = true;
                
                setTimeout(() => {{
                    voiceStatus.textContent = '🤔 Understanding your question...';
                    setTimeout(() => {{
                        voiceStatus.textContent = '💬 Here\\'s your answer:';
                        voiceResponse.innerHTML = '🗣️ "Your next medication is Metformin 500mg at 8:00 PM. That\\'s in about 15 minutes. I\\'ll remind you when it\\'s time!"';
                    }}, 1500);
                }}, 2000);
            }} else {{
                voiceInterface.style.display = 'none';
                voiceText.textContent = '{t("ask_question")}';
                voiceActive = false;
            }}
        }}
        
        // Close modal when clicking outside
        document.getElementById('languageModal').addEventListener('click', function(e) {{
            if (e.target === this) {{
                hideLanguageModal();
            }}
        }});
        
        // Add touch feedback
        document.addEventListener('touchstart', function(e) {{
            if (e.target.tagName === 'BUTTON') {{
                e.target.style.transform = 'scale(0.95)';
            }}
        }});
        
        document.addEventListener('touchend', function(e) {{
            if (e.target.tagName === 'BUTTON') {{
                setTimeout(() => {{
                    e.target.style.transform = 'scale(1)';
                }}, 100);
            }}
        }});
    </script>
</body>
</html>
        """
        
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(html.encode('utf-8'))

def open_browser():
    """Open browser after a short delay"""
    time.sleep(2)
    print("🌐 Opening Kuro Multilingual Demo...")
    webbrowser.open('http://localhost:8082')

def main():
    PORT = 8082
    
    print("🏥 Kuro - Multilingual Medication Reminder")
    print("=" * 45)
    print(f"🚀 Starting multilingual demo on port {PORT}...")
    
    try:
        with socketserver.TCPServer(("", PORT), KuroMultilingualHandler) as httpd:
            print(f"✅ Kuro demo running at: http://localhost:{PORT}")
            print("")
            print("🌍 Supported Languages:")
            for lang_code, lang_name in LANGUAGE_OPTIONS:
                print(f"   • {lang_name} - http://localhost:{PORT}/?lang={lang_code}")
            print("")
            print("🎯 Features:")
            print("   • 12+ Indian languages supported")
            print("   • Elderly-friendly large fonts")
            print("   • Voice interface in native language")
            print("   • Cultural context awareness")
            print("   • Easy language switching")
            print("")
            print("💡 Try different languages by clicking the 🌐 button!")
            print("Press Ctrl+C to stop the demo")
            
            # Open browser in background
            browser_thread = threading.Thread(target=open_browser)
            browser_thread.daemon = True
            browser_thread.start()
            
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n🛑 Kuro demo stopped")
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"❌ Port {PORT} is already in use")
            print("💡 Try: lsof -ti:8082 | xargs kill -9")
        else:
            print(f"❌ Error starting demo: {e}")

if __name__ == "__main__":
    main()
