"""
Chatbot CLI - Production Ready
==============================

Pipeline completo:
🎤 Grava áudio
📝 Transcreve com Whisper
🤖 Gera resposta com OpenAI
🖥️ Exibe no terminal
"""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[3]
SRC_DIR = ROOT_DIR / "src"

if str(SRC_DIR) not in sys.path:
    sys.path.append(str(SRC_DIR))

# Modulos
from pathlib import Path
from chatbot_ai_text_audio.audio.recorder import record_audio
from chatbot_ai_text_audio.speech.whisper_asr import transcribe_audio
from chatbot_ai_text_audio.llm.openai_client import generate_response


AUDIO_PATH = Path("record_audio") / "request_audio.wav"


def run_chatbot(record_seconds: int = 5) -> None:
    """
    Executa o pipeline completo do chatbot.
    """

    print("\n🎤 Iniciando gravação...")
    record_audio(record_seconds)

    print("\n📝 Transcrevendo áudio...")
    user_text = transcribe_audio(AUDIO_PATH)

    print("\n👤 VOCÊ DISSE:")
    print("-" * 40)
    print(user_text)
    print("-" * 40)

    print("\n🤖 Gerando resposta...")
    response = generate_response(user_text)

    print("\n🤖 CHATBOT RESPONDEU:")
    print("-" * 40)
    print(response)
    print("-" * 40)


def main() -> None:
    """
    Ponto de entrada da aplicação.
    """
    try:
        run_chatbot(record_seconds=5)
    except Exception as error:
        print(f"\n❌ Erro durante execução: {error}")


if __name__ == "__main__":
    main()
