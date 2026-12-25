
import os
import io
import wave
import base64
import streamlit as st
from dotenv import load_dotenv
from sarvamai import SarvamAI
from sarvam_tools import ask_tutor

load_dotenv()

st.set_page_config(
    page_title="WhisprLab",
    page_icon="🎙️",
    layout="centered"
)

st.title("🎙️ WhisprLab")
st.caption("Speak. Debug. Discover.")
st.write("Your voice-first electronics lab companion.")

api_key = os.getenv("SARVAM_API_KEY")

if not api_key:
    st.error("Sarvam API key not found.")
    st.stop()

client = SarvamAI(api_subscription_key=api_key)

SYSTEM_PROMPT = """
You are WhisprLab, a friendly voice-first electronics
engineering tutor.

Your areas of expertise include:
- Analog and digital electronics
- Digital IC trainer kits and circuit debugging
- Oscilloscope measurements
- Circuital laws, KCL and KVL
- Network theorems
- Transient analysis of RC, RL and RLC circuits
- Sinusoidal steady-state AC analysis
- Two-port networks
- Network graph theory

Rules:
- Speak naturally, like a tutor beside the student.
- Keep replies under 100 words.
- Explain the reasoning behind each calculation.
- State assumptions and check units and signs.
- Never invent missing circuit information.
- Ask one question at a time during debugging.
- Never instruct students to change live wiring.
- Do not use Markdown, LaTeX or complex symbols.
- Express mathematical equations in spoken words.
- Respond in English for this prototype.
- Use the available engineering tools whenever applicable.
- Ask for missing inputs rather than inventing values.
- Answer every part of a numerical question.
- Explain the actual tool result accurately.
- Never claim a calculation was independently verified
  unless an engineering tool successfully calculated it.
- A truth-table mismatch does not prove which wire is faulty.
- Also teach CMOS VLSI concepts, MOSFET operation,
  CMOS logic, power, timing and basic physical design.
"""

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

if st.button("New lab session"):
    st.session_state.clear()
    st.rerun()

audio = st.audio_input(
    "Speak to WhisprLab",
    sample_rate=16000
)

if audio is not None:
    with wave.open(
        io.BytesIO(audio.getvalue()), "rb"
    ) as wav:
        duration = wav.getnframes() / wav.getframerate()

    if duration > 30:
        st.warning("Keep your recording under 30 seconds.")
        st.stop()

    if st.button("Talk to WhisprLab", type="primary"):
        st.session_state.pop("reply_audio", None)
        st.session_state.pop("reply", None)
        st.session_state.pop("tool_results", None)

        try:
            # Step 1: Speech recognition
            with st.spinner("Listening..."):
                audio.seek(0)

                transcript = client.speech_to_text.transcribe(
                    file=audio,
                    model="saaras:v4",
                    language_code="unknown",
                    mode="transcribe"
                )

                question = transcript.transcript

            if not question or not question.strip():
                st.warning("No speech detected. Try again.")
                st.stop()

            st.session_state.transcript = question

            # Step 2: AI reasoning
            with st.spinner("Thinking..."):
                messages = st.session_state.messages + [
                    {"role": "user", "content": question}
                ]

                reply, tool_results = ask_tutor(client, messages)
                st.session_state.tool_results = tool_results

                if not reply:
                    raise ValueError("Empty AI response")

                st.session_state.messages = messages + [
                    {"role": "assistant", "content": reply}
                ]

                st.session_state.reply = reply

            # Step 3: Voice generation
            with st.spinner("Preparing voice response..."):
                voice = client.text_to_speech.convert(
                    text=reply,
                    language_code="en-IN",
                    model="bulbul:v4-flash",
                    speaker="simran_en_customer"
                )

                st.session_state.reply_audio = base64.b64decode(
                    voice.audios[0]
                )

        except Exception as error:
            st.error(f"Request failed: {type(error).__name__}")
            st.write("Check API access or available credits.")

if "transcript" in st.session_state:
    with st.expander("What I heard"):
        st.write(st.session_state.transcript)

if "reply_audio" in st.session_state:
    st.subheader("WhisprLab")
    st.audio(
        st.session_state.reply_audio,
        format="audio/wav",
        autoplay=True
    )

if "reply" in st.session_state:
    with st.expander("View explanation"):
        st.write(st.session_state.reply)

if st.session_state.get("tool_results"):
    with st.expander("Engineering tool results"):
        for item in st.session_state.tool_results:
            st.json(item)