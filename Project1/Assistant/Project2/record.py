import sounddevice as sd
from scipy.io.wavfile import write
import whisper

def record(duration=5, filename="voice.wav", fs=16000):
    print("🎙 Speak now...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    write(filename, fs, audio)
    print(f"✔ Recorded: {filename}")
    return filename

def transcribe(file):
    model = whisper.load_model("small")
    result = model.transcribe(file)
    print("\n📝 Text:", result["text"])
    return result["text"]

if __name__ == "__main__":
    audio_file = record(duration=6)
    transcribe(audio_file)



