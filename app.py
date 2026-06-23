import asyncio
import os
import tempfile
import threading
from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import playsound
import uvicorn
import requests
import json

app = FastAPI(title="Real-time Converter Dashboard")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Store active websockets
active_connections = []
COLAB_URL = None

async def broadcast_message(message: dict):
    for connection in active_connections:
        try:
            await connection.send_json(message)
        except Exception as e:
            print(f"Error sending to websocket: {e}")

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    global COLAB_URL
    await websocket.accept()
    active_connections.append(websocket)
    try:
        while True:
            # Keep connection alive and receive data
            data = await websocket.receive_text()
            try:
                msg = json.loads(data)
                if msg.get("type") == "colab_url":
                    COLAB_URL = msg.get("url")
                    print(f"Colab URL updated to: {COLAB_URL}")
            except:
                pass
    except Exception as e:
        print("WebSocket disconnected")
    finally:
        active_connections.remove(websocket)

def run_translation_loop():
    recognizer = sr.Recognizer()
    recognizer.pause_threshold = 0.6  # Reduced to speed up detection of sentence end
    recognizer.energy_threshold = 3000 # Increased to ignore background noise
    translator = Translator()
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    with sr.Microphone() as source:
        print("Adjusting for ambient noise...")
        # Send status update
        asyncio.run(broadcast_message({"type": "status", "text": "Calibrating microphone..."}))
        recognizer.adjust_for_ambient_noise(source, duration=1)
        
        while True:
            try:
                print("Listening...")
                asyncio.run(broadcast_message({"type": "status", "text": "Listening for Sinhala..."}))
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5) # Reduced phrase limit
                
                asyncio.run(broadcast_message({"type": "status", "text": "Processing..."}))
                
                global COLAB_URL
                if COLAB_URL:
                    print("Sending to Colab for processing...")
                    # Save audio to temp wav to send
                    wav_data = audio.get_wav_data()
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_wav:
                        temp_wav.write(wav_data)
                        temp_wav_path = temp_wav.name
                    
                    try:
                        with open(temp_wav_path, "rb") as f:
                            response = requests.post(f"{COLAB_URL}/process_audio", files={"file": f})
                            result = response.json()
                            sinhala_text = result.get("sinhala", "")
                            tamil_text = result.get("tamil", "")
                    finally:
                        os.remove(temp_wav_path)
                else:
                    sinhala_text = recognizer.recognize_google(audio, language="si-LK")
                    translation = translator.translate(sinhala_text, src='si', dest='ta')
                    tamil_text = translation.text
                
                print(f"Sinhala: {sinhala_text}")
                asyncio.run(broadcast_message({"type": "transcription", "language": "Sinhala", "text": sinhala_text}))

                print(f"Tamil: {tamil_text}")
                asyncio.run(broadcast_message({"type": "translation", "language": "Tamil", "text": tamil_text}))

                tts = gTTS(text=tamil_text, lang='ta', slow=False)
                
                with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_audio:
                    temp_filename = temp_audio.name
                    
                tts.save(temp_filename)
                
                asyncio.run(broadcast_message({"type": "status", "text": "Speaking Tamil..."}))
                
                # Play audio in a separate thread so it doesn't block the next sentence from being recorded
                def play_and_clean(file_path):
                    try:
                        playsound.playsound(file_path)
                    finally:
                        try:
                            os.remove(file_path)
                        except:
                            pass

                threading.Thread(target=play_and_clean, args=(temp_filename,)).start()

            except sr.WaitTimeoutError:
                pass
            except sr.UnknownValueError:
                asyncio.run(broadcast_message({"type": "error", "text": "Could not understand audio. Please repeat."}))
            except Exception as e:
                print(f"Error: {e}")

@app.on_event("startup")
def startup_event():
    # Start the translation loop in a separate thread so it doesn't block the API
    thread = threading.Thread(target=run_translation_loop, daemon=True)
    thread.start()

@app.get("/")
def get_home():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read(), status_code=200)

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
