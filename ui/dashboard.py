import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
import time

from core.router import route_task
from utils.audio_features import extract_features
import sounddevice as sd
import soundfile as sf
import pickle
import numpy as np
from models.train_voice_model import train_model_function

# Paths

MODEL_PATH = "models/intent_model.pkl"
HISTORY_PATH = "data/command_history.csv"
TEMP_FILE = "temp_input.wav"
NEW_COMMAND_FILE = "temp_new_command.wav"

# Load Model

if not os.path.exists(MODEL_PATH):
    st.error("Model not found! Run train_model.py first.")
    st.stop()


with open(MODEL_PATH, "rb") as f:
    clf = pickle.load(f)

# Command History
# Ensure file exists and has headers
if not os.path.exists(HISTORY_PATH) or os.path.getsize(HISTORY_PATH) == 0:
    pd.DataFrame(columns=["timestamp", "command"]).to_csv(HISTORY_PATH, index=False)

# Now safely read
history_df = pd.read_csv(HISTORY_PATH)

history_df["timestamp"] = pd.to_datetime(history_df["timestamp"], errors="coerce")
history_df = history_df.dropna(subset=["timestamp"])

# UI

CONF_THRESHOLD = 0.35  # Minimum probability to execute

st.title("🎙️ Local System Assistant Dashboard")
st.write("Press the button to record a voice command (3-4 seconds).")



if st.button("🎤 Record Command"):
    st.info("Recording... Speak now!")

    duration = 3
    fs = 16000
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype="float32")
    sd.wait()

    sf.write(TEMP_FILE, recording, fs)

    features = extract_features(TEMP_FILE).reshape(1, -1)
    probs = clf.predict_proba(features)[0]
    pred_idx = np.argmax(probs)
    confidence = probs[pred_idx]
    pred_label = clf.classes_[pred_idx]

    if confidence >= CONF_THRESHOLD:
        st.success(f"✅ Predicted Command: {pred_label} (Confidence: {confidence:.2f})")
        # Execute
        route_task(pred_label)
    else:
        st.warning(f"⚠️ Low confidence ({confidence:.2f}). Command not executed.")


    # Log History

    new_entry = pd.DataFrame([[pd.Timestamp.now(), pred_label]], columns=["timestamp", "command"])
    history_df = pd.concat([history_df, new_entry], ignore_index=True)
    history_df.to_csv(HISTORY_PATH, index=False)

    
# ---------------- Display History ----------------
st.subheader("📜 Command History")
st.dataframe(history_df.sort_values(by="timestamp", ascending=False))

st.subheader("🛠️ Manual Retrain / Add New Command")
st.write("Record a command and assign its correct label.")

if st.button("🎤 Record New Command for Dataset"):
    st.info("Recording... Speak now!")
    duration = 3
    fs = 16000
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype="float32")
    sd.wait()
    sf.write(NEW_COMMAND_FILE, recording, fs)
    st.success("Recording saved temporarily!")

labels = [d for d in os.listdir("voice_dataset") if os.path.isdir(os.path.join("voice_dataset", d))]
selected_label = st.selectbox("Select the correct command label: ", labels)


if st.button("💾 Add to Dataset & Retrain"):
    if not os.path.exists(NEW_COMMAND_FILE):
        st.error("No recording found. Please record first.")
    else:
        label_dir = os.path.join("voice_dataset", selected_label)
        os.makedirs(label_dir, exist_ok=True)
        new_filename = os.path.join(label_dir, f"{int(time.time())}.wav")
        os.rename(NEW_COMMAND_FILE, new_filename)
        st.success(f"Saved to dataset: {new_filename}")

from models import train_voice_model  # Ensure train_model.py has this function


st.info("Retraining model...")
train_model_function()
st.success("✅ Model retrained successfully!")

