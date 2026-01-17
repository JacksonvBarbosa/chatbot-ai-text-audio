"""
Whisper ASR Module (Production Ready)
====================================

Módulo responsável pela transcrição de áudio utilizando Faster-Whisper.

Motivação:
- Mais estável que openai/whisper em Windows
- Compatível com Python 3.11+
- Performance superior
- Uso profissional e em produção

Repositório oficial:
https://github.com/SYSTRAN/faster-whisper
"""

from pathlib import Path
from typing import Union

from faster_whisper import WhisperModel


def transcribe_audio(
    audio_path: Union[str, Path],
    model_size: str = "small",
    language: str = "pt",
    device: str = "cpu",
) -> str:
    """
    Transcreve um arquivo de áudio utilizando Faster-Whisper.

    Parameters
    ----------
    audio_path : str | Path
        Caminho do arquivo de áudio.
    model_size : str
        Modelo Whisper (tiny, base, small, medium, large).
    language : str
        Idioma do áudio (ISO 639-1).
    device : str
        Dispositivo de execução ("cpu" ou "cuda").

    Returns
    -------
    str
        Texto transcrito.

    Raises
    ------
    FileNotFoundError
        Se o arquivo de áudio não existir.
    RuntimeError
        Se nenhuma fala for detectada.
    """

    audio_path = Path(audio_path)

    if not audio_path.exists():
        raise FileNotFoundError(f"Arquivo de áudio não encontrado: {audio_path}")

    print("🧠 Carregando modelo Faster-Whisper...")
    model = WhisperModel(model_size, device=device)

    print("📝 Transcrevendo áudio...")
    segments, info = model.transcribe(
        str(audio_path),
        language=language,
        vad_filter=True,  # ESSENCIAL em produção
    )

    transcription = ""

    for segment in segments:
        transcription += segment.text

    transcription = transcription.strip()

    if not transcription:
        raise RuntimeError(
            "Nenhuma fala detectada no áudio. "
            "Verifique volume, microfone ou idioma."
        )

    return transcription
