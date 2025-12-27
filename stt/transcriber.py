from faster_whisper import WhisperModel

model = WhisperModel("base", compute_type="int8")

def transcribe(audio_path):
    segments, info = model.transcribe(audio_path)

    text = ""
    for seg in segments:
        text += seg.text + " "

    return text.strip()

if __name__ == "__main__":
    result = transcribe("./stt/temp.wav")
    print(result)
