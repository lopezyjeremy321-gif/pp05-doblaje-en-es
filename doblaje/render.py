"""Voz, mezcla y exportación. NADA se sintetiza si no está aprobado el 100 % de los segmentos y del paquete.
- Voz: Piper (es_MX-ald-medium, voz masculina como el original).
- Encaje: si la frase dura más que su hueco, se acelera hasta 1,15×; si aún no cabe, se marca.
- Mezcla: voz nueva + fondo original, normalización a -14 LUFS (YouTube).
- Salidas: pista de audio aparte (multilenguaje de YouTube), video doblado, subtítulos SRT/VTT."""
from __future__ import annotations

import json
import subprocess
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOICE = ROOT / "modelos" / "piper" / "es_MX-ald-medium.onnx"
MAX_TEMPO = 1.15
TARGET_LUFS = -14.0


class NotApproved(RuntimeError):
    pass


def require_all_approved(review: dict):
    pending = [it["i"] for it in review["items"] if not it.get("approved")]
    if pending:
        raise NotApproved(f"faltan {len(pending)} aprobaciones humanas: {pending}")


def spoken(text: str, pronounce: dict) -> str:
    """Texto que recibe la voz: aplica la tabla de pronunciación del glosario (siglas, marcas, nombres de funciones)."""
    import re
    for src in sorted(pronounce, key=len, reverse=True):
        text = re.sub(r"(?<![\w#])" + re.escape(src) + r"(?!\w)", pronounce[src], text)
    return text


def wav_seconds(path: Path) -> float:
    with wave.open(str(path)) as w:
        return w.getnframes() / w.getframerate()


def synth(text: str, out: Path):
    from piper import PiperVoice
    voice = PiperVoice.load(str(VOICE))
    with wave.open(str(out), "wb") as wf:
        voice.synthesize_wav(text, wf)


def fit(src: Path, dst: Path, slot: float) -> tuple[float, bool]:
    dur = wav_seconds(src)
    tempo = 1.0
    if dur > slot:
        tempo = min(MAX_TEMPO, dur / slot)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-af", f"atempo={tempo:.4f},aresample=48000", "-ac", "1", str(dst)], check=True)
    return tempo, wav_seconds(dst) <= slot + 0.05


def ts(t: float, sep: str) -> str:
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d}{sep}{int(round((s - int(s)) * 1000)):03d}"


def measure_lufs(path: Path) -> float:
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    vals = [float(l.split("I:")[1].split("LUFS")[0]) for l in err.splitlines() if "I:" in l and "LUFS" in l]
    return vals[-1]


def render(proj: Path, video_in: Path, bg: Path, duration: float, version: str = "revisada") -> dict:
    """version="revisada": la entrega; exige el 100 % aprobado. version="cruda": SOLO para la comparación del caso
    (traducción automática sin glosario ni revisión), va a otra carpeta y nunca reemplaza la entrega."""
    review = json.loads((proj / "review.json").read_text(encoding="utf-8"))
    if version == "revisada":
        require_all_approved(review)
        out, key = proj / "salida", "es"
    elif version == "cruda":
        out, key = proj / "salida_cruda", "raw"
    else:
        raise ValueError(version)
    gpath = proj / "glosario.yaml"
    pronounce = {}
    if gpath.exists():
        import yaml
        pronounce = (yaml.safe_load(gpath.read_text(encoding="utf-8")) or {}).get("pronounce") or {}
    tmp = out / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    segs = sorted((it for it in review["items"] if it["kind"] == "segment"), key=lambda x: x["start"])
    placed, cues, retimed, spill = [], [], 0, []
    for k, it in enumerate(segs):
        nxt = segs[k + 1]["start"] if k + 1 < len(segs) else duration
        slot = max(0.6, nxt - it["start"] - 0.08)
        raw = tmp / f"raw{it['i']}.wav"
        fitted = tmp / f"fit{it['i']}.wav"
        synth(spoken(it[key], pronounce), raw)
        tempo, ok = fit(raw, fitted, slot)
        retimed += tempo > 1.0
        if not ok:
            spill.append(it["i"])
        d = wav_seconds(fitted)
        placed.append((fitted, it["start"]))
        cues.append((it["start"], it["start"] + d, it[key]))
    # voz española en su lugar exacto
    inputs = sum([["-i", str(p)] for p, _ in placed], [])
    delays = "".join(f"[{n}:a]adelay={int(st * 1000)}|{int(st * 1000)}[d{n}];" for n, (_, st) in enumerate(placed))
    mixv = "".join(f"[d{n}]" for n in range(len(placed))) + f"amix=inputs={len(placed)}:normalize=0,apad=whole_dur={duration:.3f}[voz]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", delays + mixv, "-map", "[voz]", "-ac", "1", "-ar", "48000", str(tmp / "voz_es.wav")], check=True)
    # mezcla con fondo (fondo atenuado) y normalización en dos pasadas a -14 LUFS
    pre = tmp / "mezcla_pre.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp / "voz_es.wav"), "-i", str(bg), "-filter_complex",
                    "[0:a]aformat=channel_layouts=stereo,volume=1.0[v];[1:a]volume=0.55[b];[v][b]amix=inputs=2:duration=first:normalize=0[m]",
                    "-map", "[m]", "-ar", "48000", str(pre)], check=True)
    meas = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(pre), "-af", f"loudnorm=I={TARGET_LUFS}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                          capture_output=True, text=True).stderr
    j = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
    ln = (f"loudnorm=I={TARGET_LUFS}:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
          f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    track = out / "pista_es.m4a"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(pre), "-af", ln, "-ar", "48000", "-c:a", "aac", "-b:a", "160k", str(track)], check=True)
    srt = "".join(f"{n + 1}\n{ts(a, ',')} --> {ts(b, ',')}\n{t}\n\n" for n, (a, b, t) in enumerate(cues))
    (out / "subtitulos_es.srt").write_text(srt, encoding="utf-8")
    (out / "subtitulos_es.vtt").write_text("WEBVTT\n\n" + "".join(f"{ts(a, '.')} --> {ts(b, '.')}\n{t}\n\n" for a, b, t in cues), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video_in), "-i", str(track), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy",
                    "-metadata:s:a:0", "language=spa", str(out / "video_es.mp4")], check=True)
    pkg = {it["kind"]: it["es"] for it in review["items"] if it["kind"] != "segment"}
    if version == "revisada":
        (out / "paquete_es.json").write_text(json.dumps(pkg, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"lufs": round(measure_lufs(track), 2), "segments": len(segs), "retimed": retimed, "spill": spill, "cues": cues}
