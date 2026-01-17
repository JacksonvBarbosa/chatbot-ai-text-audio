"""
Text-to-Speech Module (Streamlit and terminal friendly)
=======================================================

- Gera arquivo de áudio a partir de texto
- Retorna caminho do arquivo ou pode tocar no terminal
- Compatível Windows/Linux/macOS
- Recomendado para Streamlit Cloud
"""

from pathlib import Path
from typing import Optional
from gtts import gTTS

AUDIO_DIR = Path("response_audio")
AUDIO_DIR.mkdir(exist_ok=True)

def speak(text: str, filename: Optional[str] = None) -> Path:
    """
    Converte texto em áudio usando Google TTS e retorna caminho do arquivo WAV/MP3.

    Parameters
    ----------
    text : str
        Texto que será convertido em fala
    filename : str, opcional
        Nome do arquivo (default: response.mp3)

    Returns
    -------
    Path
        Caminho do arquivo de áudio gerado
    """
    if not text.strip():
        raise ValueError("Texto vazio não pode ser convertido em áudio.")

    filename = filename or "response.mp3"
    audio_path = AUDIO_DIR / filename

    tts = gTTS(text=text, lang="pt", slow=False)
    tts.save(str(audio_path))

    return audio_path
