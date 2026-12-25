
import os
import io
import wave
import streamlit as st
from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv()

st.set_page_config(
    page_title="WhisprLab",
    page_icon="🎙️"
)

st.title("🎙️ WhisprLab")
st.caption("Speak. Debug. Discover.")
st.write("Your voice-first electronics lab companion.")

api_key = os.getenv("SARVAM_API_KEY")

if not api_key:
    st.error("Sarvam API key not found.")
    st.stop()

client = SarvamAI(api_subscription_key=api_key)

audio = st.audio_input(
    "Speak to WhisprLab",
    sample_rate=16000
)

if audio is not None:
    with wave.open(io.BytesIO(audio.getvalue()), "rb") as wav:
        duration = wav.getnframes() / wav.getframerate()

    if duration > 30:
        st.warning("Please record a message under 30 seconds.")
        st.stop()

    if st.button("Process recording", type="primary"):
        with st.spinner("WhisprLab is listening..."):
            try:
                audio.seek(0)

                response = client.speech_to_text.transcribe(
                    file=audio,
                    model="saaras:v4",
                    language_code="unknown",
                    mode="transcribe"
                )

                st.session_state.transcript = response.transcript

            except Exception as error:
                st.error(f"Speech recognition failed: {type(error).__name__}")
                st.write("Check your API access and account credits.")

if "transcript" in st.session_state:
    st.subheader("What I heard")
    st.write(st.session_state.transcript)
