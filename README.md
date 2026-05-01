# Faith-Based WhatsApp Support Bot

A WhatsApp chatbot providing emotional support, Christian encouragement, and human escalation for those in crisis.

## Features

- **LLM-based Responses** - AI-powered compassionate responses
- **Suicide Risk Detection** - Identifies high-risk keywords and escalates appropriately
- **Human Handover** - Seamless escalation to human counselors
- **Multi-language Support** - English, Nigerian Pidgin, and Yoruba
- **Christian Guardrails** - Responses aligned with Christian values
- **Safety First** - Never provides medical/psychiatric advice

## Project Structure

```
faith-support-bot/
├── app/
│   ├── main.py              # Flask application entry point
│   ├── routes.py            # WhatsApp webhook routes
│   ├── services/
│   │   ├── llm_service.py   # LLM interaction & response generation
│   │   ├── safety.py        # Risk detection & content filtering
│   │   ├── handover.py      # Human escalation & alert system
│   │   └── language.py      # Language detection & translation
│   ├── prompts/
│   │   └── system_prompt.txt # LLM system prompt
│   └── utils/
│       └── helpers.py       # Utility functions
├── requirements.txt
├── .env                     # Environment variables
└── README.md
```

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repo-url>
   cd faith-support-bot
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   - Copy `.env.example` to `.env`
   - Fill in your credentials:
     - Email for alerts (Gmail recommended)
     - Admin email for notifications
     - Twilio credentials for WhatsApp integration

## Running the Application

```bash
python app/main.py
```

The server will start on `http://localhost:5000`

## Twilio WhatsApp Setup

1. Create a Twilio account: https://www.twilio.com
2. Set up WhatsApp Sandbox
3. Configure webhook URL:
   ```
   https://your-codespace-url/webhook
   ```
4. Update `.env` with Twilio credentials

## Environment Variables

Create a `.env` file based on `.env.example`:

```env
EMAIL=your_email@gmail.com
EMAIL_PASS=your_app_password
ADMIN_EMAIL=admin_email@gmail.com
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token
TWILIO_PHONE_NUMBER=your_twilio_number
```

**Note:** For Gmail, use an [App Password](https://support.google.com/accounts/answer/185833), not your regular password.

## How It Works

1. **User sends message** via WhatsApp
2. **Language Detection** - Determines if message is English, Pidgin, or Yoruba
3. **Human Handover Check** - If user requests human help, escalates immediately
4. **Risk Assessment** - Detects high-risk keywords (suicide, self-harm, etc.)
5. **Response Generation** - Uses LLM with Christian guardrails to generate response
6. **Translation** - Translates response to user's language
7. **Delivery** - Sends response back via WhatsApp

## Safety Features

### High-Risk Detection
Automatically detects and handles:
- Suicide ideation
- Self-harm expressions
- Severe distress

### Handover Triggers
Escalates to human when user requests:
- To talk to a real person
- Pastoral counseling
- Professional help

### Response Safeguards
- No medical/psychiatric diagnoses
- Encourages professional help when needed
- Always respectful and non-judgmental
- Christian tone without being preachy

## Next Steps for Production

1. **Better LLM Model** - Replace GPT-2 with:
   - Facebook's DialoGPT
   - OpenAI's GPT-3.5/GPT-4 (via API)
   - Hugging Face's conversational models

2. **Conversation Memory** - Add user session tracking:
   - Store recent conversation history
   - Personalize responses based on context
   - Better continuity

3. **Human Dashboard** - Build admin interface:
   - View escalated cases
   - Chat with users directly
   - Analytics and reporting

4. **Language Improvements** - Professional translations:
   - Replace placeholder Yoruba/Pidgin
   - Add more local languages
   - Cultural sensitivity review

5. **Database Integration** - Add persistence:
   - User conversation history
   - Risk assessment logs
   - Analytics

## API Response Format

Return WhatsApp formatted responses:

```python
{
    "Body": "Your response text here"
}
```

## Troubleshooting

**ImportError for transformers**
```bash
pip install --upgrade transformers torch
```

**Twilio webhook not receiving messages**
- Verify webhook URL in Twilio console
- Check ngrok/Codespaces tunnel is active
- Review Twilio logs

**Language detection not working**
```bash
pip install langdetect --upgrade
```

## Support & Contribution

This is a sensitive intervention tool. Please:
- Test thoroughly before deployment
- Review responses for cultural appropriateness
- Get feedback from real users in your community
- Have real counselors review the system

## License

MIT License - See LICENSE file for details

## Disclaimer

**This bot is NOT a substitute for professional mental health care.** Always encourage users to seek professional help for serious mental health concerns. For immediate crisis support, refer users to:

- **National Suicide Prevention Lifeline (US):** 988
- **Crisis Text Line:** Text HOME to 741741
- **International Association for Suicide Prevention:** https://www.iasp.info/resources/Crisis_Centres/

---

**Remember:** The goal is to provide compassionate support and bridge to human help, not to replace professional care.
