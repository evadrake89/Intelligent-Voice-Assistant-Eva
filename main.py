from recorder import record_audio
from stt.transcriber import transcribe
from datetime import datetime
import json, os

LOG_DIR = "logs"

def save_entry(text):
    today = datetime.now().strftime("%Y-%m-%d")
    timestamp = datetime.now().strftime("%H:%M:%S")

    os.makedirs(LOG_DIR, exist_ok=True)
    log_path = f"{LOG_DIR}/{today}.json"

    if os.path.exists(log_path):
        with open(log_path, "r") as f:
            data = json.load(f)
    else:
        data = {"date": today, "entries": []}

    data["entries"].append({
        "timestamp": timestamp,
        "text": text
    })

    with open(log_path, "w") as f:
        json.dump(data, f, indent=2)

if __name__ == "__main__":
    record_audio()
    text = transcribe("./stt/temp.wav")
    save_entry(text)
    print("Saved:", text)
