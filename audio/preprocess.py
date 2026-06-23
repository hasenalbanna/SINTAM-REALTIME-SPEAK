import numpy as np
import librosa

def normalize_audio(audio_data):
    """
    Normalize audio array to be between -1 and 1.
    """
    max_val = np.max(np.abs(audio_data))
    if max_val > 0:
        return audio_data / max_val
    return audio_data

def remove_silence(audio_data, sr=16000, top_db=20):
    """
    Trim silence from the beginning and end of the audio using librosa.
    """
    trimmed_audio, _ = librosa.effects.trim(audio_data, top_db=top_db)
    return trimmed_audio

def preprocess_pipeline(audio_data, sr=16000):
    """
    Run full preprocessing pipeline.
    """
    # 1. Normalize
    normalized = normalize_audio(audio_data)
    # 2. Trim silence
    trimmed = remove_silence(normalized, sr=sr)
    
    # Note: Noise reduction using spectral gating can be complex to implement from scratch.
    # We will stick to basic normalization and silence trimming for the initial version.
    
    return trimmed
