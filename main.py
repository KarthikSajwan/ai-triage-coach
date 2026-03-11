from fastapi import FastAPI, Request

from services.ghl_service import get_conversation, get_call_messages, get_call_recording, create_contact_note
from services.transcription_service import transcribe_audio
from services.analysis_service import analyze_call
from services.coaching_service import generate_ai_coaching
from utils.note_formatter import format_note
from utils.logger import log_block

app = FastAPI()


@app.post("/ghl-webhook")
async def ghl_webhook(request: Request):

    payload = await request.json()

    contact_id = payload.get("contact_id")

    if not contact_id:
        return {"error": "No contact_id found"}

    # STEP 1 — Get conversation
    conversation = get_conversation(contact_id)

    print("\nConversation Data:")
    print(conversation)

    conversations = conversation.get("conversations", [])

    if not conversations:
        return {"error": "No conversations found"}

    # Extract conversation ID
    conversation_id = conversations[0]["id"]

    print("\n Conversation ID:", conversation_id)

    # STEP 2 — Get call messages
    messages = get_call_messages(conversation_id)

    print("\n Call Messages:")
    print(messages)
    messages_data = messages.get("messages", {}).get("messages", [])

    if not messages_data:
        return {"error": "No call messages found"}

    latest_call = messages_data[0]

    message_id = latest_call.get("id")
    location_id = latest_call.get("locationId")

    print("\n Message ID:", message_id)
    print("📍 Location ID:", location_id)

    recording = get_call_recording(message_id, location_id)
    print("\n Recording Response:")
    print(recording)
    transcript = transcribe_audio(recording)

    print("\n Transcript:")
    print(transcript)

    analysis = analyze_call(transcript)

    print("\n AI Analysis:")
    print(analysis)
    if analysis["triage_call"]:
        print(" TRIAGE CALL")
        deposit_model = analysis["deposit_check"]

        coaching = generate_ai_coaching(transcript, deposit_model)

        print("\nAI Coach Output:\n")
        print(coaching)
        note_body = format_note(coaching)

         # Send note to GHL
        note_response = create_contact_note(contact_id, note_body)

        print("\nNote Created:")
        print(note_response)
        # run deeper coaching agent later
    else:
        print(" Non triage call")

    return {"status": "done"}