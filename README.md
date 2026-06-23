# 🎙️ SINTAM-REALTIME-SPEAK: AI Voice Translator

Welcome to **SINTAM-REALTIME-SPEAK** — a world-class, completely free, real-time Sinhala to Tamil voice translation application.

This project was built to solve a major problem: running heavy, highly accurate AI models (like Whisper and Large Language Models) without requiring an expensive high-end computer. We achieved this by splitting the architecture!

## 🌟 Features
*   **0-Latency Architecture:** Uses optimized voice activity detection and background threading for near-instant translation.
*   **Premium Web Dashboard:** A stunning, Cyberpunk-inspired "Glassmorphism" UI with real-time audio visualizers and smooth animations.
*   **Google Colab GPU Integration:** Offload the heavy AI math to a free Google GPU, ensuring your laptop never crashes.
*   **Live Broadcast Subtitles:** Transcriptions and translations fade onto the screen smoothly as you speak.

---

## 🚀 How to Run the Project (For Beginners)

If you have just downloaded this repository, follow these simple steps to get the translator running:

### Part 1: Start the Dashboard on your Laptop
1. Install Python 3 on your computer.
2. Open your terminal in this folder and install the lightweight requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the local server:
   ```bash
   python app.py
   ```
4. Open your web browser and go to `http://localhost:8000`. You will see the gorgeous Dashboard!

### Part 2: Connect the Heavy AI (Google Colab)
By default, the dashboard can use lightweight APIs. However, to unlock the true power of the project:
1. Create a free account on [ngrok.com](https://ngrok.com/) to get an Authtoken.
2. Upload the `Colab_Backend.ipynb` file from this repository to [Google Colab](https://colab.research.google.com/).
3. In Colab, go to **Runtime > Change runtime type** and select a **T4 GPU**.
4. Scroll down to the `ngrok.set_auth_token` line in the notebook and paste your secret ngrok Authtoken.
5. Click **Runtime > Run all**. 
6. Scroll to the bottom to find your public URL (e.g., `https://something.ngrok.app`).
7. Paste that URL into your Web Dashboard and click **Use Colab GPU**.

Start speaking Sinhala, and watch the magic happen!

---

## 🔒 Security & Privacy Note
There are **no sensitive details, API keys, or tokens** hardcoded in this repository. All placeholders like `PUT_YOUR_NGROK_AUTHTOKEN_HERE` are meant for you (the user) to fill in securely on your own machine. Please never commit your personal tokens to a public repository!
