import sounddevice as sd
import numpy as np

def record_audio(duration=5, fs=16000):
    """
    Record audio from the microphone.
    """
    print("Recording...")
    # Record audio
    myrecording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='float32')
    sd.wait()  # Wait until recording is finished
    print("Recording complete.")
    
    # Flatten the array
    audio_data = myrecording.flatten()
    return audio_data, fs
