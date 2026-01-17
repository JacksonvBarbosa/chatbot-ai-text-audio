"""
Audio Recorder Module
=====================

Módulo responsável pela gravação de áudio via microfone utilizando Python puro.

Características:
- Compatível com Windows, Linux e macOS
- Funciona em terminal, VS Code e Streamlit
- Mantém modo por tempo e modo manual Start/Stop
- Não depende de browser, notebooks ou JavaScript
- Pronto para produção

Dependências:
- sounddevice
- numpy
- scipy
"""

from pathlib import Path
from typing import Optional, Tuple
import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write

# Função de Gravação por tempo
def record_audio(
    duration: int = 5,
    sample_rate: int = 44100,
    channels: int = 1,
    output_dir: str | Path = "record_audio",
    filename: Optional[str] = None,
) -> Path:
    """
    Grava áudio do microfone por tempo definido (modo ⏱️) e salva em WAV.

    Parameters
    ----------
    duration : int
        Tempo de gravação em segundos.
    sample_rate : int
        Taxa de amostragem (Hz).
    channels : int
        Número de canais (1 = mono, 2 = estéreo).
    output_dir : str or Path
        Diretório onde o áudio será salvo.
    filename : str, optional
        Nome do arquivo WAV. Default: 'request_audio.wav'.

    Returns
    -------
    Path
        Caminho absoluto do arquivo WAV gerado.
    """

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    filename = filename or "request_audio.wav"
    audio_path = output_dir / filename

    print(f"🎤 Gravando áudio por {duration} segundos...")

    try:
        audio_data = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=channels,
            dtype=np.int16
        )
        sd.wait()
    except Exception as exc:
        raise RuntimeError("Erro ao acessar o microfone.") from exc

    write(audio_path, sample_rate, audio_data)
    print(f"✅ Áudio salvo em: {audio_path.resolve()}")
    return audio_path

# Função de gravação no terminal
def record_audio_manual(
    sample_rate: int = 44100,
    channels: int = 1,
    output_dir: str | Path = "record_audio",
    filename: Optional[str] = None,
) -> Tuple[np.ndarray, Path]:
    """
    Grava áudio até o usuário interromper (modo ⏯️ manual).
    Pode ser usado fora do Streamlit via terminal.

    Pressione Ctrl+C para parar a gravação.

    Returns
    -------
    Tuple[np.ndarray, Path]
        Array do áudio gravado e caminho do arquivo WAV.
    """

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    filename = filename or "request_audio.wav"
    audio_path = output_dir / filename

    print("🎤 Gravando manualmente. Pressione Ctrl+C para parar...")

    audio_buffer = []

    def callback(indata, frames, time, status):
        audio_buffer.append(indata.copy())

    try:
        with sd.InputStream(samplerate=sample_rate, channels=channels, dtype=np.int16, callback=callback):
            while True:
                sd.sleep(100)
    except KeyboardInterrupt:
        print("⏹️ Gravação manual parada.")

    # Concatena os blocos de áudio
    audio_data = np.concatenate(audio_buffer, axis=0)
    write(audio_path, sample_rate, audio_data)
    print(f"✅ Áudio salvo em: {audio_path.resolve()}")
    return audio_data, audio_path

# Função de Gravação no Streamlit
def record_audio_manual_streamlit(
    sample_rate: int = 44100,
    channels: int = 1,
    output_dir: str | Path = "record_audio",
    filename: Optional[str] = None,
) -> Tuple[sd.InputStream, list, Path]:
    """
    Grava áudio manual Start/Stop diretamente no Streamlit (modo ⏯️).

    Retorna stream, buffer e caminho do arquivo. 
    A finalização e salvamento deve ser feita no app.

    Returns
    -------
    Tuple[InputStream, list, Path]
        Stream de áudio, buffer e caminho do arquivo WAV.
    """

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    filename = filename or "request_audio.wav"
    audio_path = output_dir / filename

    audio_buffer = []

    def callback(indata, frames, time, status):
        audio_buffer.append(indata.copy())

    stream = sd.InputStream(samplerate=sample_rate, channels=channels, dtype=np.int16, callback=callback)
    stream.start()
    return stream, audio_buffer, audio_path
