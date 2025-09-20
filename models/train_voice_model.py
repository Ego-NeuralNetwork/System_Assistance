import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
from utils.audio_features import extract_features

DATASET_PATH = "voice_dataset"
MODEL_PATH = "models/intent_model.pkl"

def load_dataset():
    X, y = [], []
    for label in os.listdir(DATASET_PATH):
        folder = os.path.join(DATASET_PATH, label)
        if not os.path.exists(folder):
            continue

        for file in os.listdir(folder):
            if file.endswith(".wav"):                     
                filepath = os.path.join(folder, file)       
                try:
                    feature = extract_features(filepath)
                    X.append(feature)
                    y.append(label)
                except Exception as e:
                    print(f"❌ Error processing {filepath}: {e}")
    return np.array(X), np.array(y)


def train_model_function():
    print("📂 Loading dataset...")
    X, y = load_dataset()

    if len(X) == 0:
        print("❌ Dataset is empty! Add recordings first.")
        return

    print("🔀 Splitting train/test...")
    from sklearn.model_selection import train_test_split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    print("🤖 Training classifier...")
    from sklearn.ensemble import RandomForestClassifier
    clf = RandomForestClassifier(n_estimators=200, random_state=42)
    clf.fit(X_train, y_train)

    print("✅ Evaluating...")
    from sklearn.metrics import classification_report, accuracy_score
    y_pred = clf.predict(X_test)
    print(classification_report(y_test, y_pred))
    print("🎯 Accuracy:", accuracy_score(y_test, y_pred))

    os.makedirs("models", exist_ok=True)
    with open(MODEL_PATH, "wb") as file:
        pickle.dump(clf, file)
    
    print(f"💾 Model saved to {MODEL_PATH}")


if __name__ == "__main__":
    train_model_function()

