"""Paso 3 (solo con el 100 % aprobado): voz, mezcla, subtítulos y medición.
Uso: python scripts/finish.py proyectos/excel-xlookup"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from doblaje.metrics import measure  # noqa: E402
from doblaje.render import render  # noqa: E402
from doblaje.translate import load_glossary  # noqa: E402


def main(proj: Path):
    duration = json.loads((ROOT / "fuente" / "guion.json").read_text(encoding="utf-8"))["duration"]
    res = render(proj, ROOT / "fuente" / "video_en.mp4", ROOT / "fuente" / "bg.wav", duration)  # se detiene si falta una aprobación
    raw = render(proj, ROOT / "fuente" / "video_en.mp4", ROOT / "fuente" / "bg.wav", duration, version="cruda")  # solo para comparar
    m = measure(proj, duration, res["cues"], load_glossary(proj / "glosario.yaml"))
    m["comparacion_cruda"] = {"lufs": raw["lufs"], "aceleradas": raw["retimed"], "no_caben": raw["spill"]}
    m["encaje"] = {"frases": res["segments"], "aceleradas": res["retimed"], "no_caben": res["spill"]}
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(m, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(ROOT / sys.argv[1])
