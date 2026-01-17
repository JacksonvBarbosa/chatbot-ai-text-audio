import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[3]
SRC_DIR = ROOT_DIR / "src"

if str(SRC_DIR) not in sys.path:
    sys.path.append(str(SRC_DIR))


# Libs
import streamlit as st
from pathlib import Path
import numpy as np
from scipy.io.wavfile import write
import sounddevice as sd
import pyttsx3

# Modulos
from chatbot_ai_text_audio.audio.recorder import record_audio, record_audio_manual_streamlit
from chatbot_ai_text_audio.speech.whisper_asr import transcribe_audio
from chatbot_ai_text_audio.llm.openai_client import generate_response
from chatbot_ai_text_audio.audio.tts import speak  # seu tts.py com gtts

st.set_page_config(page_title="🎤 Chatbot por Voz", layout="centered")
st.title("🎙️ Chatbot por Voz com IA")
st.markdown("""
Bem-vindo ao seu **assistente de voz com IA**!  
Escolha o modo de gravação, fale com o chatbot e ouça a resposta.
""")

# --- Configuração de áudio ---
AUDIO_DIR = Path("record_audio")
AUDIO_DIR.mkdir(exist_ok=True)
AUDIO_PATH = AUDIO_DIR / "request_audio.wav"
RESPONSE_AUDIO = AUDIO_DIR / "response_audio.mp3"

# --- Sessão ---
if "manual_recording" not in st.session_state:
    st.session_state.manual_recording = False
    st.session_state.stream = None
    st.session_state.buffer = None
if "resposta" not in st.session_state:
    st.session_state.resposta = ""
if "tts_ready" not in st.session_state:
    st.session_state.tts_ready = False

# --- Gravação ---
mode = st.radio("Escolha o modo de gravação:", ["⏱️ Por tempo", "⏯️ Manual (Start / Stop)"])

if mode == "⏱️ Por tempo":
    duration = st.slider("Tempo de gravação (segundos)", 3, 20, 5)
    if st.button("🎤 Gravar"):
        record_audio(duration=duration)
        st.success("✅ Áudio gravado com sucesso!")
        st.audio(str(AUDIO_PATH), format="audio/wav")

elif mode == "⏯️ Manual (Start / Stop)":
    st.info("Clique em iniciar e depois em parar para gravar manualmente.")
    if st.button("▶️ Iniciar gravação") and not st.session_state.manual_recording:
        st.session_state.stream, st.session_state.buffer, AUDIO_PATH = record_audio_manual_streamlit()
        st.session_state.manual_recording = True
        st.success("🎤 Gravação iniciada! Fale agora...")

    if st.session_state.manual_recording:
        if st.button("⏹️ Parar gravação"):
            st.session_state.stream.stop()
            st.session_state.stream.close()
            audio_data = np.concatenate(st.session_state.buffer, axis=0)
            write(AUDIO_PATH, 44100, audio_data)
            st.session_state.manual_recording = False
            st.success(f"✅ Áudio manual salvo em: {AUDIO_PATH}")
            st.audio(str(AUDIO_PATH), format="audio/wav")

# --- Processar áudio e gerar resposta ---
if st.button("🧠 Processar áudio"):
    if not AUDIO_PATH.exists():
        st.error("❌ Nenhum áudio encontrado. Grave antes de processar!")
    else:
        with st.spinner("🔊 Transcrevendo áudio..."):
            try:
                texto = transcribe_audio(AUDIO_PATH)
            except Exception as e:
                st.error(f"Erro na transcrição: {e}")
                texto = ""
        if texto:
            st.subheader("🗣️ Você disse:")
            st.write(texto)

            with st.spinner("🤖 Gerando resposta da IA..."):
                try:
                    resposta = generate_response(texto)
                    st.session_state.resposta = resposta  # guarda na sessão
                    st.session_state.tts_ready = False  # indica que TTS ainda não foi gerado
                except Exception as e:
                    st.error(f"Erro ao gerar resposta: {e}")
                    st.session_state.resposta = ""

# --- Mostra resposta e botão TTS ---
if st.session_state.resposta:
    st.subheader("💬 Resposta da IA:")
    st.write(st.session_state.resposta)

    if st.button("🔊 Ouvir resposta"):
        # Gera áudio apenas se ainda não estiver pronto
        if not st.session_state.tts_ready:
            try:
                response_audio_path = speak(st.session_state.resposta, filename="response.mp3")
                st.session_state.response_audio_path = response_audio_path
                st.session_state.tts_ready = True
            except Exception as e:
                st.error(f"❌ Erro ao gerar áudio da resposta: {e}")

        # Toca o áudio gerado, garantindo que existe
        if "response_audio_path" in st.session_state and st.session_state.response_audio_path.exists():
            st.audio(str(st.session_state.response_audio_path), format="audio/mp3")
        else:
            st.error("❌ Erro: não foi possível gerar o áudio da resposta.")

