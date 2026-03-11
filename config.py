import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://services.leadconnectorhq.com"
API_TOKEN = "pit-149e47f4-8deb-4255-83a8-61ff4cd45df3"

HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Version": "2021-07-28"
}