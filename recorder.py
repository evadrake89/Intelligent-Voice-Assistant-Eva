import sounddevice as sd
import scipy.io.wavfile as wav
import numpy as np

def record_audio(filename="./stt/temp.wav", fs=16000):
    print("Recording... Press Ctrl+C to stop.")
    recording = []

    def callback(indata, frames, time, status):
        recording.append(indata.copy())

    try:
        with sd.InputStream(samplerate=fs, channels=1, callback=callback):
            while True:
                pass
    except KeyboardInterrupt:
        audio = np.concatenate(recording, axis=0)
        wav.write(filename, fs, audio)
        print("Recording saved.")

if __name__ == "__main__":
    record_audio()
