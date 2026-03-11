# Triage Coach

Triage Coach is an AI-powered assistant built with FastAPI, LangChain, and OpenAI. It acts as a webhook receiver for GoHighLevel (GHL), automatically processing calls, transcribing audio, analyzing call intent, and leaving AI coaching notes directly on GHL contacts.

## 🚀 Features

- **Webhook Integration**: Listens for webhooks from GoHighLevel (`POST /ghl-webhook`).
- **Call Data Extraction**: Automatically fetches conversation history, call messages, and call recordings via the GHL API.
- **Audio Transcription**: Downloads and transcribes the recorded audio.
- **Call Analysis & Triage**: Uses AI to determine if the call was a "Triage Call" and checks if a deposit was discussed.
- **AI Coaching Generation**: Uses LangChain/OpenAI to generate actionable coaching feedback based on the call transcript.
- **Automated GHL Notes**: Pushes the generated AI coaching feedback directly to the user's GoHighLevel contact as a note.

## 🛠️ Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.9+
- Pip (Python Package Installer)

## 📦 Setting Up the Project

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/triage-coach.git
   cd triage-coach
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - On **Windows**:
     ```bash
     venv\Scripts\activate
     ```
   - On **Mac/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure Environment Variables:**
   - Create a `.env` file in the root directory.
   - You will need an OpenAI API Key.
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```
   *(Note: Ensure your GoHighLevel API credentials are set correctly in `config.py` or `.env` depending on your setup).*

## 🚀 Running the Server Locally

To start the FastAPI server locally, run:

```bash
uvicorn main:app --reload
```

The server will start on `http://127.0.0.1:8000`.

### Testing locally with ngrok
Since GHL needs a public URL to send webhooks to, you can use [ngrok](https://ngrok.com/) to expose your local server:
```bash
ngrok http 8000
```
Then take the forwarding URL (e.g., `https://abcdef.ngrok-free.app`) and use it in your GHL workflow webhook action (e.g., `https://abcdef.ngrok-free.app/ghl-webhook`).


```
And remember to add your environment variables (like `OPENAI_API_KEY`) to the platform's exact environment variable settings!
