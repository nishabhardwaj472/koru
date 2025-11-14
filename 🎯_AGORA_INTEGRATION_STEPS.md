# 🎯 How to Integrate Agora - Simple Steps

## Your Credentials (Already Configured ✅)

- **App ID:** `eff881b13b22477bb7b57e744d2b76cc`
- **Channel:** `convai_opdzvC`
- **Status:** Ready to use!

---

## 🚀 Quick Integration (3 Steps)

### Step 1: Install Agora SDK

\`\`\`bash
# Install Python SDK
pip install agora-token-builder

# Or add to requirements.txt
echo "agora-token-builder==1.0.0" >> requirements.txt
pip install -r requirements.txt
\`\`\`

### Step 2: Set Environment Variables

\`\`\`bash
# Copy the Agora config
cp backend/.env.agora backend/.env

# Or manually add to your .env file:
export AGORA_APP_ID=eff881b13b22477bb7b57e744d2b76cc
export AGORA_APP_CERTIFICATE=69523e9c1d664e7e985b4c5d9eaeaa25
export AGORA_CHANNEL_NAME=convai_opdzvC
\`\`\`

### Step 3: Test the Integration

\`\`\`bash
# Test Agora token generation
python3 test_agora_integration.py
\`\`\`

---

## 📱 Add Voice Calling to Your App

### Option 1: Use Existing Service (Recommended)

Your app already has Agora service ready! Just use it:

\`\`\`python
# In your application code
from backend.app.services.agora_conversational_ai import AgoraConversationalAI

# Initialize
agora = AgoraConversationalAI()

# Generate token for user
token = agora.generate_token(
    channel_name="convai_opdzvC",
    uid=12345,  # User ID
    role="publisher"
)

# Start a call
call_info = await agora.start_voice_call(
    user_id="user_123",
    contact_id="family_member_456",
    channel_name="convai_opdzvC"
)
\`\`\`

### Option 2: Add to Web App

Add this to your `kuro_final_working.py`:

\`\`\`python
# Add this endpoint
@app.post("/api/call/start")
async def start_call(user_id: str = Form(...), contact_id: str = Form(...)):
    """Start voice call with family member"""
    from backend.app.services.agora_conversational_ai import AgoraConversationalAI
    
    agora = AgoraConversationalAI()
    
    # Generate tokens for both users
    user_token = agora.generate_token("convai_opdzvC", int(user_id), "publisher")
    contact_token = agora.generate_token("convai_opdzvC", int(contact_id), "publisher")
    
    return {
        "success": True,
        "channel": "convai_opdzvC",
        "user_token": user_token,
        "contact_token": contact_token,
        "app_id": "eff881b13b22477bb7b57e744d2b76cc"
    }
\`\`\`

---

## 🌐 Frontend Integration

### Add Agora to Your HTML

\`\`\`html
<!-- Add Agora SDK -->
<script src="https://download.agora.io/sdk/release/AgoraRTC_N-4.19.0.js"></script>

<script>
// Initialize Agora
const client = AgoraRTC.createClient({ mode: "rtc", codec: "vp8" });

async function startCall(contactId) {
    try {
        // Get token from backend
        const response = await fetch('/api/call/start', {
            method: 'POST',
            headers: {'Content-Type': 'application/x-www-form-urlencoded'},
            body: `user_id=123&contact_id=${contactId}`
        });
        const data = await response.json();
        
        // Join channel
        await client.join(
            data.app_id,
            data.channel,
            data.user_token,
            123
        );
        
        // Create and publish audio track
        const audioTrack = await AgoraRTC.createMicrophoneAudioTrack();
        await client.publish([audioTrack]);
        
        alert('Call started!');
        
        // Listen for remote users
        client.on("user-published", async (user, mediaType) => {
            await client.subscribe(user, mediaType);
            if (mediaType === "audio") {
                user.audioTrack.play();
            }
        });
        
    } catch (error) {
        console.error('Call failed:', error);
        alert('Call failed: ' + error.message);
    }
}

async function endCall() {
    await client.leave();
    alert('Call ended');
}
</script>

<!-- Add call buttons -->
<button onclick="startCall('456')">📞 Call Family</button>
<button onclick="endCall()">❌ End Call</button>
\`\`\`

---

## 🧪 Test Your Integration

### Test 1: Generate Token

\`\`\`bash
curl -X POST http://localhost:8080/api/agora/token \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user_123",
    "channel": "convai_opdzvC"
  }'
\`\`\`

Expected response:
\`\`\`json
{
  "success": true,
  "token": "006eff881b13b22477...",
  "channel": "convai_opdzvC",
  "uid": 12345
}
\`\`\`

### Test 2: Start Call

\`\`\`bash
curl -X POST http://localhost:8080/api/call/start \
  -d "user_id=123&contact_id=456"
\`\`\`

---

## 📋 Integration Checklist

- [x] Agora credentials configured
- [x] Environment variables set
- [x] Agora service created
- [x] Webhook endpoints ready
- [ ] Install Agora SDK (`pip install agora-token-builder`)
- [ ] Test token generation
- [ ] Add call button to UI
- [ ] Test voice call
- [ ] Configure webhooks in Agora console

---

## 🎨 Add Call Button to Your App

### In `kuro_final_working.py`, add this to the HTML:

\`\`\`html
<!-- Add to Family Contacts section -->
<div class="contact-item">
    <h3>👤 Priya Kumar</h3>
    <div class="med-info">Relationship: Daughter</div>
    <div class="med-info">📞 +91-98765-43210</div>
    <button class="btn btn-primary" onclick="startVoiceCall('contact_1')">
        📞 Voice Call
    </button>
</div>
\`\`\`

---

## 🔧 Troubleshooting

### Issue: "Module not found: agora-token-builder"
**Solution:**
\`\`\`bash
pip install agora-token-builder
\`\`\`

### Issue: "Invalid App ID"
**Solution:** Check your .env file has:
\`\`\`
AGORA_APP_ID=eff881b13b22477bb7b57e744d2b76cc
\`\`\`

### Issue: "Token expired"
**Solution:** Tokens expire after 1 hour. Generate a new one.

### Issue: "Cannot join channel"
**Solution:** 
1. Check your internet connection
2. Verify App ID is correct
3. Ensure token is valid

---

## 📚 Next Steps

### 1. Basic Integration (Now)
- Install SDK
- Test token generation
- Add call button

### 2. Enhanced Features (Later)
- Call recording
- Quality monitoring
- Group calls
- Screen sharing

### 3. Production Deployment
- Configure webhooks
- Enable SSL/HTTPS
- Monitor usage
- Set up billing alerts

---

## 🎯 Quick Commands

\`\`\`bash
# Install SDK
pip install agora-token-builder

# Set environment
export AGORA_APP_ID=eff881b13b22477bb7b57e744d2b76cc

# Test integration
python3 test_agora_integration.py

# Start app with Agora
python3 kuro_final_working.py
\`\`\`

---

## 📞 Your First Call

1. **Start your app:**
   \`\`\`bash
   python3 kuro_final_working.py
   \`\`\`

2. **Open in browser:**
   \`\`\`
   http://localhost:8080
   \`\`\`

3. **Go to Family Contacts**

4. **Click "Voice Call" button**

5. **Allow microphone access**

6. **Start talking!**

---

## 🎉 That's It!

Your Agora integration is ready. Just install the SDK and start making calls!

**Need Help?**
- Check: `AGORA_SETUP_COMPLETE.md`
- Read: `AGORA_INTEGRATION_GUIDE.md`
- Test: `python3 test_agora_integration.py`

---

**Channel:** `convai_opdzvC`  
**Status:** ✅ Ready to Call!
