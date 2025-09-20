import librosa
import numpy as np

def extract_features(file_path, sr=16000, n_mfcc=13):
    """
    Extracts MFCC + Delta + Delta-Delta features from an audio file.

    Args:
        file_path (str): Path to audio file (.wav).
        sr (int): Target sampling rate.
        n_mfcc (int): Number of MFCC coefficients.

    Returns:
        np.ndarray: Feature vector (39 dimensions).
    """
    y, sr = librosa.load(file_path, sr=sr)

    # MFCCs
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=n_mfcc)

    # First derivative (Delta)
    delta = librosa.feature.delta(mfcc)

    # Second derivative (Delta-Delta)
    delta2 = librosa.feature.delta(mfcc, order=2)

    # Concatenate mean of each
    features = np.hstack([
        np.mean(mfcc.T, axis=0),
        np.mean(delta.T, axis=0),
        np.mean(delta2.T, axis=0)
    ])

    return features
