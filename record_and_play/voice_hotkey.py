import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pickle
import librosa
import numpy as np
import sounddevice as sd
import soundfile as sf
import keyboard
from core.router import route_task 
from utils.audio_features import extract_features

MODEL_PATH = "models/intent_model.pkl"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("❌ Model not found. Run train_voice_model.py first.")

with open(MODEL_PATH, "rb") as f:
    clf = pickle.load(f)

def record_and_predict(filename="temp_input.wav", duration=3, fs=16000):
    print("🎤 Recording started... Speak your command!")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype="float32")
    sd.wait()
    sf.write(filename, recording, fs)

    # Extract features & predict
    feature = extract_features(filename).reshape(1, -1)

    probs = clf.predict_proba(feature)[0]
    pred_idx = np.argmax(probs)
    confidence = probs[pred_idx]
    print(confidence)
    if confidence < 0.1:
        print("❌ Not confident, please repeat")
    else:
        pred = clf.classes_[pred_idx]
        print(f"🤖 Predicted Command: {pred}")
        route_task(pred)

def main():
    print("⚡ Voice Assistant Hotkey Mode Activated")
    print("Press CTRL + ALT + V to give a command. Press ESC to quit.")
    while True:
        if keyboard.is_pressed("ctrl+alt+v"):
            record_and_predict()                        

        if keyboard.is_pressed("esc"):
            print("👋 Exiting...")
            break

if __name__ == "__main__":
    main()