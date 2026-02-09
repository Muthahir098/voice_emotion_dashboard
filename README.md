# voice_emotion_dashboard
🎙️ Voice Emotion Detection & Sentiment Dashboard

This project is a voice-based emotion analysis application that processes audio input and visualizes emotion changes over time in an interactive dashboard.
The application segments speech into short time windows and identifies emotions at each interval, enabling precise tracking of emotional transitions (minute & second level).

🚀 Features

🔹Upload WAV/MP3 audio files.

🔹 Segment audio into fixed time intervals.

🔹 Detect emotion per segment.

🔹 Identify exact timestamp of emotion changes.

🔹 Interactive dashboard with:

🔹 📊 Emotion timeline.

🔹 🧠 Emotion distribution pie chart.

🔹 ⏱️ Timestamp-wise emotion log.


🛠️ Tech Stack

Python.

Streamlit – UI & dashboard.

Librosa – Audio processing.

NumPy & Pandas – Data handling.

Plotly – Interactive visualizations.

📁 Project Structure
VOICE_EMOTION_DASHBOARD
├── app.py
├── emotion_model.py
├── requirements.txt
├── venv/

▶️ How to Run Locally.
pip install -r requirements.txt
streamlit run app.py

Then open:
http://localhost:8501.


