"""Paso 1: transcribir, traducir (cruda + propuesta con glosario) y crear review.json para la revisión humana.
Uso: python scripts/prepare.py proyectos/excel-xlookup fuente/voice_en.wav"""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from doblaje.asr import merge_to_sentences, transcribe  # noqa: E402
from doblaje.translate import ask_claude, budget, load_glossary, parse_json_array, proposed_translation, raw_translation  # noqa: E402


def main(proj: Path, audio: Path):
    glossary = load_glossary(proj / "glosario.yaml")
    vocab = [k for k in (glossary.get("terms") or {}) if any(c.isupper() for c in k)]
    t0 = time.time()
    segs = merge_to_sentences(transcribe(audio, "en", vocab))
    t_asr = time.time() - t0
    work = proj / "_claude"
    raw = raw_translation(segs, work)
    prop = proposed_translation(segs, glossary, work)
    full_en = " ".join(s["text"] for s in segs)
    pkg_prompt = ("For this English YouTube tutorial, write the Spanish (Latin American neutral) localized package. Use the glossary names for Excel functions "
                  "(XLOOKUP=BUSCARX, VLOOKUP=BUSCARV). Reply with only a JSON array of three objects {\"field\": \"title\"|\"description\"|\"thumbnail\", \"es\": string}: "
                  "a title under 70 characters, a 2-sentence description, and thumbnail text under 4 words.\n\nTranscript: " + full_en)
    pkg = parse_json_array(ask_claude(pkg_prompt, work))
    items = []
    for k, (s, r, p) in enumerate(zip(segs, raw, prop)):
        nxt = segs[k + 1]["start"] if k + 1 < len(segs) else None
        items.append({"i": s["i"], "kind": "segment", "start": s["start"], "end": s["end"], "en": s["text"], "max_chars": budget(s, nxt),
                      "raw": r, "proposed": p, "es": p, "approved": False, "comment": "", "log": []})
    for k, x in enumerate(pkg):
        items.append({"i": 100 + k, "kind": x["field"], "en": "", "raw": "", "proposed": x["es"], "es": x["es"], "approved": False, "comment": "", "log": []})
    review = {"project": proj.name, "audio": str(audio.relative_to(ROOT)).replace("\\", "/"), "created": time.strftime("%Y-%m-%dT%H:%M:%S"), "asr_seconds": round(t_asr, 1),
              "asr_segments": segs, "items": items}
    (proj / "review.json").write_text(json.dumps(review, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ok: {len(segs)} frases, ASR {t_asr:.1f} s; review.json listo para revisión humana")
    for it in items:
        print(f"[{it['i']}] {it['en'][:60]}\n   cruda:     {it['raw']}\n   propuesta: {it['proposed']}")


if __name__ == "__main__":
    main(ROOT / sys.argv[1], ROOT / sys.argv[2])
