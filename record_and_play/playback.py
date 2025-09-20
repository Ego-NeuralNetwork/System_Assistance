import sounddevice as sd
import soundfile as sf
import os

DATASET_PATH = "voice_dataset"

def play_sample(command, index):
    filename = os.path.join(DATASET_PATH, command, f"sample{index}.wav")
    if not os.path.exists(filename):
        print("❌ File not found:", filename)
        return
    data, fs = sf.read(filename, dtype="float32")
    print(f"▶️ Playing {filename} ...")
    sd.play(data, fs)
    sd.wait()

if __name__ == "__main__":
    # Example: play sample 1 of "open_chrome"
    play_sample("open_chrome", 7)
