import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import os
import playsound
import tempfile

def realtime_translator():
    # Initialize recognizer and translator
    recognizer = sr.Recognizer()
    translator = Translator()

    # Use the default microphone as the audio source
    with sr.Microphone() as source:
        print("\n--- Sinhala to Tamil Real-time Converter ---")
        print("Adjusting for ambient noise... Please wait.")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Ready! Start speaking in Sinhala...\n")

        while True:
            try:
                # Listen for speech
                print("Listening...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
                
                print("Processing...")
                
                # Transcribe Sinhala speech to text using Google Web Speech API
                # language code for Sinhala is 'si-LK'
                sinhala_text = recognizer.recognize_google(audio, language="si-LK")
                print(f"You (Sinhala): {sinhala_text}")

                # Translate Sinhala text to Tamil text
                # src='si' (Sinhala), dest='ta' (Tamil)
                translation = translator.translate(sinhala_text, src='si', dest='ta')
                tamil_text = translation.text
                print(f"Translated (Tamil): {tamil_text}")

                # Convert Tamil text to speech
                # lang='ta' (Tamil)
                tts = gTTS(text=tamil_text, lang='ta', slow=False)
                
                # Save to a temporary file and play it
                with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_audio:
                    temp_filename = temp_audio.name
                    
                tts.save(temp_filename)
                
                print("Speaking Tamil...")
                playsound.playsound(temp_filename)
                
                # Clean up the temporary file
                os.remove(temp_filename)

            except sr.WaitTimeoutError:
                pass # Just loop back and listen again
            except sr.UnknownValueError:
                print("[Did not catch that. Please speak again.]")
            except sr.RequestError as e:
                print(f"[Could not request results from Google Speech Recognition service; {e}]")
            except Exception as e:
                print(f"[An error occurred: {e}]")

if __name__ == "__main__":
    try:
        realtime_translator()
    except KeyboardInterrupt:
        print("\nExiting...")
