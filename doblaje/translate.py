"""Traducción EN→ES con glosario por cliente y presupuesto de duración por segmento.
Usa Claude (Claude Code sin interfaz con la suscripción del desarrollador; en producción, la API).
Produce dos versiones para comparar honestamente:
- "cruda": traducción directa, sin glosario ni límites (lo que haría un auto-doblaje).
- "propuesta": con glosario, tono y límite de caracteres por segmento. Esta pasa a REVISIÓN HUMANA."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path

import yaml

CLAUDE = shutil.which("claude.cmd") or shutil.which("claude")
CHARS_PER_SECOND = 15.0  # ritmo medido de la voz española a velocidad normal (ver verificacion)


def budget(seg: dict, next_start: float | None) -> int:
    slot = (next_start - seg["start"] - 0.1) if next_start else (seg["end"] - seg["start"] + 0.6)
    return max(20, int(slot * CHARS_PER_SECOND))


def ask_claude(prompt: str, cwd: Path) -> str:
    cwd.mkdir(parents=True, exist_ok=True)
    out = subprocess.run([CLAUDE, "-p", "--output-format", "json", "--tools", "", "--strict-mcp-config", "--effort", "low"],
                         input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=str(cwd), timeout=600)
    if out.returncode != 0:
        raise RuntimeError((out.stderr or out.stdout)[:400])
    return json.loads(out.stdout)["result"]


def parse_json_array(text: str) -> list:
    m = re.search(r"\[.*\]", text, re.S)
    if not m:
        raise ValueError("la respuesta no trae un arreglo JSON")
    return json.loads(m.group(0))


def raw_translation(segs: list[dict], cwd: Path) -> list[str]:
    items = [{"i": s["i"], "en": s["text"]} for s in segs]
    prompt = ("Translate each item to Spanish. Reply with only a JSON array of {\"i\": number, \"es\": string}.\n\n" + json.dumps(items, ensure_ascii=False))
    res = {r["i"]: r["es"] for r in parse_json_array(ask_claude(prompt, cwd))}
    return [res[s["i"]] for s in segs]


def proposed_translation(segs: list[dict], glossary: dict, cwd: Path) -> list[str]:
    items = []
    for k, s in enumerate(segs):
        nxt = segs[k + 1]["start"] if k + 1 < len(segs) else None
        items.append({"i": s["i"], "en": s["text"], "max_chars": budget(s, nxt)})
    prompt = ("You are a professional EN→ES dubbing translator. Translate each line for a Spanish voice-over that must fit the same time slot.\n"
              f"Variant: {glossary.get('variant', 'Latin American neutral Spanish')}. Tone: {glossary.get('tone', 'friendly, tú')}.\n"
              "Rules: respect max_chars strictly (shorten naturally, never drop meaning); apply the glossary exactly; "
              "write numbers and symbols the way a narrator would say them; keep brand names.\n"
              "GLOSSARY (source → target; 'keep' means do not translate):\n" + yaml.safe_dump(glossary.get("terms", {}), allow_unicode=True) +
              "\nReply with only a JSON array of {\"i\": number, \"es\": string}.\n\n" + json.dumps(items, ensure_ascii=False))
    res = {r["i"]: r["es"] for r in parse_json_array(ask_claude(prompt, cwd))}
    return [res[s["i"]] for s in segs]


def load_glossary(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}
