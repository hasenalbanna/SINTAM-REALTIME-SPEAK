from audio.capture import record_audio
from audio.preprocess import preprocess_pipeline
from ai.stt import transcribe_audio
from ai.llm import generate_response
from ai.tts import synthesize_speech
from database import save_message

def run_voice_assistant_cycle(duration=5):
    """
    Run a single cycle of the voice assistant:
    Capture -> Preprocess -> STT -> LLM -> TTS
    """
    print("--- Starting Voice Assistant Cycle ---")
    
    # 1. Capture Audio
    audio_data, sr = record_audio(duration=duration)
    
    # 2. Preprocess
    clean_audio = preprocess_pipeline(audio_data, sr=sr)
    
    # 3. Speech-to-Text
    print("Transcribing...")
    user_text = transcribe_audio(clean_audio, sr=sr)
    print(f"User Said: {user_text}")
    
    if not user_text.strip():
        print("No speech detected.")
        return
        
    save_message("user", user_text)
    
    # 4. LLM Intent & Generation
    print("Generating response...")
    assistant_response = generate_response(user_text)
    print(f"Assistant: {assistant_response}")
    save_message("assistant", assistant_response)
    
    # 5. Text-to-Speech
    tts_audio = synthesize_speech(assistant_response)
    
    print("--- Cycle Complete ---")
    return {
        "user_text": user_text,
        "assistant_response": assistant_response
    }

if __name__ == "__main__":
    run_voice_assistant_cycle()
