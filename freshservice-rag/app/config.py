import os

TARGET_URL = "https://api.freshservice.com/#ticket_attributes"

OUTPUT_DIR = "output"
TEXT_FILE = f"{OUTPUT_DIR}/ticket_attributes_text.json"
FAISS_DIR = f"{OUTPUT_DIR}/faiss_index"

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
