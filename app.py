# # ---- Python 3.13 audioop compatibility fix ----
# # ---- Python 3.13 audioop compatibility fix ----
# import sys, types
# if "pyaudioop" not in sys.modules:
#     fake = types.ModuleType("pyaudioop")

#     # Dummy return helpers
#     def _fakebytes(*args, **kwargs):
#         return b""

#     def _fakeratecv(fragment, width, nchannels, inrate, outrate, state, weightA=1, weightB=0):
#         return (b"", None)

#     # Add all functions pydub/ffmpeg might call
#     for name in [
#         "add", "adpcm2lin", "alaw2lin", "bias", "lin2adpcm", "lin2alaw",
#         "lin2ulaw", "ulaw2lin", "mul", "avg", "max", "tomono"
#     ]:
#         setattr(fake, name, _fakebytes)

#     setattr(fake, "ratecv", _fakeratecv)

#     sys.modules["pyaudioop"] = fake
# # ------------------------------------------------

# # ------------------------------------------------

# import os
# import tempfile
# from datetime import datetime
# import requests
# import streamlit as st
# import whisper
# from pydub import AudioSegment

# # -------------------- Streamlit UI --------------------
# st.set_page_config(page_title="Meeting Summarizer (Gemini Free)", layout="centered")
# st.title("🎙️ Meeting Summarizer (Gemini Free API)")
# st.caption("Upload audio → Whisper transcribes → Gemini summarizes (MakerSuite free key)")

# with st.sidebar:
#     st.header("Settings")
#     gemini_key = st.text_input("Gemini API Key (from makersuite.google.com/app/apikey)", type="password")
#     if gemini_key:
#         os.environ["GEMINI_API_KEY"] = gemini_key
#     whisper_model_name = st.selectbox("Whisper model", ["tiny", "base", "small"], index=1)
#     gemini_model_name = st.selectbox("Gemini model (MakerSuite REST)", ["gemini-1.5-flash", "gemini-1.5-pro"], index=0)
#     st.info("Tip: upload clear audio with at least 2 seconds of speech.")

# uploaded_file = st.file_uploader("Upload meeting audio", type=["mp3", "wav", "m4a", "ogg", "flac"])

# # ---------------- Helper functions ----------------
# def convert_audio_to_wav(in_bytes: bytes, out_path: str) -> None:
#     """Convert uploaded audio to normalized 16kHz mono WAV."""
#     try:
#         tmp = tempfile.NamedTemporaryFile(delete=False)
#         tmp.write(in_bytes)
#         tmp.flush()
#         audio = AudioSegment.from_file(tmp.name)
#         print(f"DEBUG: loaded audio duration = {len(audio)} ms, channels = {audio.channels}, rate = {audio.frame_rate}")

#         if len(audio) < 1000:
#             raise ValueError("Audio too short or silent. Please upload ≥ 2 seconds.")

#         # normalize and convert to Whisper-friendly format
#         audio = audio.set_channels(1).set_frame_rate(16000).apply_gain(-3.0)
#         audio.export(out_path, format="wav")

#     except Exception as e:
#         raise RuntimeError(f"Audio conversion failed: {e}")

# @st.cache_resource
# def load_whisper_model(name: str):
#     return whisper.load_model(name)

# def transcribe_with_whisper(model, audio_path: str) -> str:
#     """Transcribe with Whisper (force English for reliability)."""
#     print(f"DEBUG: Transcribing file: {audio_path}")
#     result = model.transcribe(audio_path, language="en", fp16=False)
#     print(f"DEBUG: Transcription result keys: {result.keys()}")
#     return result.get("text", "").strip()

# def summarize_with_gemini_makersuite(transcript: str, model_name: str) -> str:
#     """Call free MakerSuite Gemini REST API to summarize transcript."""
#     api_key = os.getenv("GEMINI_API_KEY")
#     if not api_key:
#         raise RuntimeError("Gemini API key not set. Paste it in sidebar.")
#     url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
#     headers = {"Content-Type": "application/json"}

#     prompt = f"""
# You are an assistant that reads a meeting transcript and produces:
# 1) A concise 5-line summary.
# 2) A bulleted list of key decisions.
# 3) A bulleted list of action items with owners and deadlines.

# Return sections clearly labeled:
# Summary
# Key Decisions
# Action Items

# Transcript:
# {transcript}
# """
#     data = {"contents": [{"parts": [{"text": prompt}]}]}
#     resp = requests.post(url, headers=headers, json=data, timeout=120)

#     if resp.status_code != 200:
#         raise RuntimeError(f"Gemini API error {resp.status_code}: {resp.text}")
#     j = resp.json()
#     try:
#         return j["candidates"][0]["content"]["parts"][0]["text"].strip()
#     except Exception:
#         raise RuntimeError(f"Unexpected Gemini response format: {j}")

# # ---------------- Main flow ----------------
# if uploaded_file is not None:
#     with st.spinner("Processing audio ..."):
#         raw = uploaded_file.read()
#         ts = datetime.now().strftime("%Y%m%d%H%M%S")
#         tmp_wav = f"input_{ts}.wav"
#         convert_audio_to_wav(raw, tmp_wav)

#         if os.path.getsize(tmp_wav) == 0:
#             st.error("Converted audio is empty (0 bytes). Try another file.")
#             st.stop()

#     st.info("Loading Whisper model ... (first time can take a minute)")
#     model = load_whisper_model(whisper_model_name)

#     with st.spinner("Transcribing with Whisper ..."):
#         transcript = transcribe_with_whisper(model, tmp_wav)

#     if not transcript:
#         st.error("❌ Whisper produced empty text — ensure the file has clear English speech.")
#         st.stop()

#     st.subheader("🗒️ Transcript")
#     st.text_area("Transcribed Text", transcript, height=260)

#     if not gemini_key:
#         st.warning("Enter your MakerSuite Gemini API key in the sidebar to generate a summary.")
#         st.stop()

#     with st.spinner("Generating summary with Gemini (free) ..."):
#         summary = summarize_with_gemini_makersuite(transcript, gemini_model_name)

#     st.subheader("📄 Summary & Action Items")
#     st.write(summary)

#     st.download_button("⬇️ Download Transcript", transcript, file_name=f"transcript_{ts}.txt")
#     st.download_button("⬇️ Download Summary", summary, file_name=f"summary_{ts}.txt")



# ---- Python 3.13 audioop compatibility fix ----
import sys
import types

# --- Faking pyaudioop module ---
if "pyaudioop" not in sys.modules:
    fake = types.ModuleType("pyaudioop")
    def _fakefunc(*args, **kwargs): return None
    for name in ["add", "adpcm2lin", "alaw2lin", "bias", "lin2adpcm",
                 "lin2alaw", "lin2ulaw", "ulaw2lin", "mul", "avg", "max"]:
        setattr(fake, name, _fakefunc)
    sys.modules["pyaudioop"] = fake
# ------------------------------------------------

import os
import streamlit as st
import whisper
from pydub import AudioSegment
import tempfile
from datetime import datetime
import requests
import json

# ---------------- Streamlit UI -----------------
st.set_page_config(page_title="Meeting Summarizer (Gemini Free)", layout="centered")
st.title("🎙️ Meeting Summarizer")
st.markdown("Upload a meeting audio file and get a concise summary, key decisions, and action items using **Google Gemini (MakerSuite Free API)**.")

with st.sidebar:
    st.header("Settings")
    st.info("You need FFmpeg installed for this app to work. See instructions online for your OS.")
    gemini_key = st.text_input("Enter your Gemini API Key", type="password")
    model_choice = st.selectbox("Whisper model", ["tiny", "base", "small"])
    if gemini_key:
        os.environ["GEMINI_API_KEY"] = gemini_key

uploaded_file = st.file_uploader("Upload meeting audio", type=["mp3", "wav", "m4a", "ogg"])

# -------------- Helper functions -----------------
# **FIXED**: Correct file handling and cleanup
def convert_audio_to_wav(in_bytes, out_path):
    """Converts in-memory audio file to a WAV file on disk."""
    temp_in_path = None
    try:
        # Create a temporary file to write the uploaded bytes
        with tempfile.NamedTemporaryFile(delete=False, suffix=".tmp") as temp_in:
            temp_in.write(in_bytes)
            temp_in_path = temp_in.name

        # pydub reads the temp file and exports it as WAV
        audio = AudioSegment.from_file(temp_in_path)
        audio.export(out_path, format="wav")
    finally:
        # Clean up the initial temporary file
        if temp_in_path and os.path.exists(temp_in_path):
            os.remove(temp_in_path)


@st.cache_resource
def load_whisper_model(name):
    return whisper.load_model(name)

def transcribe_with_whisper(model, audio_path):
    result = model.transcribe(audio_path)
    return result["text"]

def summarize_with_gemini(transcript):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        st.error("Gemini API key not set. Please add it in the sidebar.")
        st.stop()


    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash-latest:generateContent?key={api_key}"
    headers = {"Content-Type": "application/json"}

    prompt = f"""
You are an expert assistant that analyzes meeting transcripts. Your task is to provide:
1.  A concise, 5-line summary of the meeting's purpose and key discussion points.
2.  A bulleted list of all key decisions that were finalized.
3.  A bulleted list of action items, including who is responsible and any mentioned deadlines.

Format the output clearly with these exact headings:
### Summary
### Key Decisions
### Action Items

Transcript:
---
{transcript}
---
"""

    data = {"contents": [{"parts": [{"text": prompt}]}]}

    try:
        response = requests.post(url, headers=headers, json=data, timeout=120)
        response.raise_for_status() # Raises an exception for bad status codes (4xx or 5xx)
        result = response.json()
        return result["candidates"][0]["content"]["parts"][0]["text"]
    except requests.exceptions.RequestException as e:
        st.error(f"API request failed: {e}")
    except (KeyError, IndexError) as e:
        st.error(f"Failed to parse Gemini API response: {response.text}")
    st.stop()

# ------------------- Main logic -------------------
if uploaded_file is not None:
    if not gemini_key:
        st.warning("Please enter your Gemini API Key in the sidebar to proceed.")
        st.stop()

    tmp_wav_path = f"temp_{datetime.now().strftime('%Y%m%d%H%M%S')}.wav"

    try:
        with st.spinner("1/3 - Converting audio to a compatible format..."):
            audio_bytes = uploaded_file.read()
            convert_audio_to_wav(audio_bytes, tmp_wav_path)

        st.info("2/3 - Loading Whisper model (this may take a minute on first run)...")
        model = load_whisper_model(model_choice)

        with st.spinner(f"3/3 - Transcribing meeting with '{model_choice}' model... This can take a while."):
            transcript = transcribe_with_whisper(model, tmp_wav_path)

        if transcript:
            st.subheader("🗒️ Transcript")
            with st.expander("Click to view the full transcript"):
                st.write(transcript)

            st.subheader("✨ Summary (from Gemini)")
            with st.spinner("Generating summary with Gemini..."):
                summary = summarize_with_gemini(transcript)
                st.markdown(summary)
        else:
            st.error("Transcription failed. The audio might be silent or in an unsupported format.")

    except Exception as e:
        st.error(f"An error occurred: {e}")
        st.error("Please ensure FFmpeg is installed on your system. It is required for audio conversion.")
    finally:
        # **IMPROVEMENT**: Clean up the WAV file
        if os.path.exists(tmp_wav_path):
            os.remove(tmp_wav_path)
