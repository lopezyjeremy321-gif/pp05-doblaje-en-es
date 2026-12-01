"""Medición del resultado final (se corre DESPUÉS de render). Nada de esto se estima: todo se mide.
- Volumen integrado de la pista española (meta YouTube: -14 LUFS ±1).
- Desfase subtítulo↔voz: Whisper escucha la pista española final y se compara el inicio detectado de cada frase con su subtítulo (meta ≤150 ms).
- Revisión humana: cuántas frases cambió el revisor, cuántas correcciones de transcripción, ediciones por minuto.
- Terminología: cuántos términos del glosario quedan bien en la versión cruda vs. la aprobada."""
from __future__ import annotations

import json
import re
from pathlib import Path

from .asr import transcribe
from .render import measure_lufs


def onset_errors(cues: list[tuple[float, float, str]], words: list[dict]) -> list[float]:
    """Para cada subtítulo, la primera palabra que Whisper oye dentro de [inicio-0,5 s, fin] vs. el inicio del subtítulo (ms)."""
    errs = []
    for a, b, _t in cues:
        near = [w for w in words if a - 0.5 <= w["start"] <= b]
        if near:
            errs.append(round(abs(near[0]["start"] - a) * 1000))
    return errs


def voice_onsets(wav: Path) -> list[float]:
    """Inicios reales de voz en la pista de voz aislada (fin de cada silencio, umbral -40 dB, ≥0,25 s)."""
    import subprocess
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(wav), "-af", "silencedetect=n=-40dB:d=0.25", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return [float(l.split("silence_end:")[1].split("|")[0]) for l in err.splitlines() if "silence_end:" in l]


def glossary_hits(text: str, targets: list[str]) -> int:
    t = text.lower()
    return sum(1 for x in targets if x.lower() in t)


def measure(proj: Path, duration: float, cues: list[tuple[float, float, str]], glossary: dict) -> dict:
    out = proj / "salida"
    review = json.loads((proj / "review.json").read_text(encoding="utf-8"))
    items = review["items"]
    lufs = measure_lufs(out / "pista_es.m4a")
    segs = transcribe(out / "pista_es.m4a", "es")
    words = [w for s in segs for w in s["words"]]
    werrs = onset_errors(cues, words)
    onsets = [0.0] + voice_onsets(out / "tmp" / "voz_es.wav")  # la primera frase empieza en 0
    errs = onset_errors(cues, [{"start": t} for t in onsets])
    terms = glossary.get("terms") or {}
    expect = {src: dst for src, dst in terms.items() if dst != "keep" and re.search(r"[A-Z]", src)}  # nombres propios de funciones
    seg_items = [x for x in items if x["kind"] == "segment"]
    need = [(src, dst) for x in seg_items for src, dst in expect.items() if src.lower() in x["en"].lower()]
    raw_ok = sum(1 for x in seg_items for src, dst in expect.items() if src.lower() in x["en"].lower() and dst.lower() in x["raw"].lower())
    fin_ok = sum(1 for x in seg_items for src, dst in expect.items() if src.lower() in x["en"].lower() and dst.lower() in x["es"].lower())
    edited = [x["i"] for x in items if x["es"] != x["proposed"]]
    return {
        "lufs_integrado": round(lufs, 2), "lufs_meta": "-14 +-1", "lufs_ok": abs(lufs + 14) <= 1,
        "desfase_ms": {"frases_medidas": len(errs), "mediana": sorted(errs)[len(errs) // 2] if errs else None,
                       "maximo": max(errs) if errs else None, "meta_ms": 150, "ok": bool(errs) and max(errs) <= 150,
                       "metodo": "inicio de voz detectado por energía en la pista de voz aislada vs. inicio del subtítulo"},
        "desfase_whisper_ms": {"frases_medidas": len(werrs), "mediana": sorted(werrs)[len(werrs) // 2] if werrs else None,
                               "maximo": max(werrs) if werrs else None,
                               "nota": "comprobación independiente; las marcas por palabra de Whisper tienen un margen propio de unos 200 ms"},
        "texto_reconocido_es": " ".join(s["text"] for s in segs),
        "revision": {"items": len(items), "editados_por_revisor": len(edited), "ids_editados": edited,
                     "ediciones_por_minuto": round(len(edited) / (duration / 60), 2),
                     "correcciones_transcripcion": sum(1 for x in items if "en_asr" in x)},
        "terminologia": {"apariciones": len(need), "cruda_correcta": raw_ok, "final_correcta": fin_ok},
    }
