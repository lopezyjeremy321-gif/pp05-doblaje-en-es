"""Transcripción con faster-whisper (modelo "small", multilingüe) y marcas de tiempo por palabra."""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

MODELS = Path(__file__).resolve().parent.parent / "modelos"


@lru_cache(maxsize=2)
def model(size: str = "small"):
    from faster_whisper import WhisperModel
    return WhisperModel(size, device="cpu", compute_type="int8", download_root=str(MODELS))


def load_audio(path: Path):
    """Decodifica a 16 kHz mono float32 con FFmpeg (evita la incompatibilidad de PyAV con faster-whisper)."""
    import subprocess

    import numpy as np
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def transcribe(audio: Path, language: str, vocabulary: list[str] | None = None) -> list[dict]:
    """vocabulary: términos del glosario del cliente (nombres de funciones, marcas) para que el ASR no los confunda."""
    extra = {"hotwords": " ".join(vocabulary), "initial_prompt": ", ".join(vocabulary) + "."} if vocabulary else {}
    segs, _info = model().transcribe(load_audio(audio), language=language, word_timestamps=True, vad_filter=True, beam_size=5, **extra)
    out = []
    for s in segs:
        out.append({"start": round(s.start, 3), "end": round(s.end, 3), "text": s.text.strip(),
                    "words": [{"w": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)} for w in (s.words or [])]})
    return out


def merge_to_sentences(segs: list[dict]) -> list[dict]:
    """Une los trozos de Whisper en frases completas (cierra en . ? !) para traducir con sentido."""
    out, cur = [], None
    for s in segs:
        if cur is None:
            cur = {"start": s["start"], "end": s["end"], "text": s["text"], "words": list(s["words"])}
        else:
            cur["end"], cur["text"], cur["words"] = s["end"], cur["text"] + " " + s["text"], cur["words"] + s["words"]
        if cur["text"].rstrip().endswith((".", "?", "!")):
            out.append(cur)
            cur = None
    if cur:
        out.append(cur)
    for i, s in enumerate(out):
        s["i"] = i
    return out
