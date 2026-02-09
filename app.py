import streamlit as st
import librosa
import pandas as pd
import plotly.express as px
from emotion_model import predict_emotion

st.set_page_config(page_title="Voice Emotion Analyzer", layout="wide")

st.title("🎙️ Voice Emotion & Sentiment Analyzer")
st.write("⬇️ Please upload an audio file (.wav recommended)")

audio_file = st.file_uploader("Upload Audio File", type=["wav", "mp3"])

if audio_file is None:
    st.info("Waiting for audio upload...")
else:
    audio, sr = librosa.load(audio_file, sr=None)

    segment_duration = 2
    emotions = []
    timestamps = []

    for i in range(0, len(audio), segment_duration * sr):
        segment = audio[i:i + segment_duration * sr]
        if len(segment) < segment_duration * sr:
            continue

        emotion = predict_emotion(segment, sr)
        emotions.append(emotion)
        timestamps.append(i / sr)

    df = pd.DataFrame({
        "Time (seconds)": timestamps,
        "Emotion": emotions
    })

    st.subheader("📊 Emotion Timeline")
    fig = px.scatter(df, x="Time (seconds)", y="Emotion", color="Emotion")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("🧠 Emotion Distribution")
    pie = px.pie(df, names="Emotion")
    st.plotly_chart(pie, use_container_width=True)

    st.subheader("⏱️ Emotion Log")
    st.dataframe(df)