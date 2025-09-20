import sounddevice as sd
import soundfile as sf
import librosa
import numpy as np
import pickle
import os

MODEL_PATH = "models/intent_model.pkl"

if not os.path.exists(MODEL_PATH):
    raise RuntimeError("❌ Model not found. Run train_voice_model.py first.")

with open(MODEL_PATH, "rb") as f:
    clf = pickle.load(f)

def extract_features(filepath):
    y, sr = librosa.load(filepath, sr=None)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    return np.mean(mfcc.T, axis=0)

def record_audio(filename="live_input.wav", duration=3, fs=16000):
    print("🎤 Recording... Speak now!")
    recording = sd.rec(int(duration*fs), samplerate=fs, channels=1, dtype="float32")
    sd.wait()
    sf.write(filename, recording, fs)
    print("✅ Recording saved:", filename)
    return filename

def predict_command(filepath):
    feature = extract_features(filepath).reshape(1, -1)
    pred = clf.predict(feature)[0]
    return pred

if __name__=="__main__":
    file_path = record_audio()
    command = predict_command(file_path)
    print("🤖 Predicted Command:", command)