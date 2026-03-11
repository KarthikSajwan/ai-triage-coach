import requests
from config import BASE_URL, HEADERS


def get_conversation(contact_id):
    url = f"{BASE_URL}/conversations/search"
    params = {
        "contactId": contact_id
    }
    response = requests.get(url, headers=HEADERS, params=params)
    return response.json()


def get_call_messages(conversation_id):
    url = f"{BASE_URL}/conversations/{conversation_id}/messages"
    params = {
        "type": "TYPE_CALL"
    }
    response = requests.get(url, headers=HEADERS, params=params)
    return response.json()

def get_call_recording(message_id, location_id):
    url = f"{BASE_URL}/conversations/messages/{message_id}/locations/{location_id}/recording"
    response = requests.get(url, headers=HEADERS)
    if response.status_code != 200:
        print("❌ Failed to fetch recording:", response.text)
        return None
    file_path = f"recordings/{message_id}.mp3"
    with open(file_path, "wb") as f:
        f.write(response.content)
    print(f"🎧 Recording saved to {file_path}")
    return file_path

def create_contact_note(contact_id: str, body: str):

    url = f"{BASE_URL}/contacts/{contact_id}/notes"

    payload = {
        "userId": "QLOTR0qfCRK9TMKR9jHs", 
        "body": body
    }

    response = requests.post(url, headers=HEADERS, json=payload)

    return response.json()