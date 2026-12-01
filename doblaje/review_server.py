"""Pantalla de revisión humana (solo en esta computadora: 127.0.0.1).
Cada frase muestra: audio original del tramo, inglés transcrito, traducción cruda, propuesta, y el texto final editable.
Reglas:
- Aprobar es por frase y queda en la bitácora (quién, cuándo, qué cambió).
- Si se edita una frase ya aprobada, la aprobación se pierde y hay que volver a aprobar.
- El inglés transcrito también se puede corregir (errores del reconocimiento de voz) y queda registrado.
Uso: python -m doblaje.review_server proyectos/excel-xlookup fuente/voice_en.wav [revisor]"""
from __future__ import annotations

import json
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UI = Path(__file__).resolve().parent / "review_ui"
PORT = 4360
MAX_BODY = 20_000
_lock = threading.Lock()


def now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%S")


def apply_change(review: dict, i: int, change: dict, reviewer: str) -> dict:
    """Aplica un cambio a un ítem. Lógica pura (probada en tests/test_review.py)."""
    it = next((x for x in review["items"] if x["i"] == i), None)
    if it is None:
        raise KeyError(i)
    entry = {"at": now(), "by": reviewer}
    if "es" in change:
        new = str(change["es"]).strip()
        if not new:
            raise ValueError("el texto final no puede quedar vacío")
        if new != it["es"]:
            entry["es"] = {"from": it["es"], "to": new}
            it["es"] = new
            if it.get("approved"):
                it["approved"] = False
                entry["approval_reset"] = True
    if "en" in change and it["kind"] == "segment":
        new = str(change["en"]).strip()
        if new and new != it["en"]:
            entry["en"] = {"from": it["en"], "to": new}
            it.setdefault("en_asr", it["en"])
            it["en"] = new
    if "comment" in change:
        c = str(change["comment"]).strip()[:500]
        if c != it.get("comment", ""):
            entry["comment"] = c
            it["comment"] = c
    if "approved" in change:
        val = bool(change["approved"])
        if val != it.get("approved"):
            entry["approved"] = val
            it["approved"] = val
    if len(entry) > 2:
        it.setdefault("log", []).append(entry)
    return it


def summary(review: dict) -> dict:
    items = review["items"]
    return {"total": len(items), "approved": sum(1 for x in items if x.get("approved")),
            "edited": sum(1 for x in items if x["es"] != x["proposed"]),
            "en_fixed": sum(1 for x in items if "en_asr" in x)}


def make_handler(proj: Path, audio: Path, reviewer: str):
    path = proj / "review.json"
    types = {".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8"}

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, code: int, body: bytes, ctype: str):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", "default-src 'self'; media-src 'self'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(body)

        def _json(self, code: int, obj):
            self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

        def do_GET(self):
            p = self.path.split("?")[0]
            if p == "/api/review":
                with _lock:
                    r = json.loads(path.read_text(encoding="utf-8"))
                return self._json(200, {"review": r, "summary": summary(r), "reviewer": reviewer})
            if p == "/audio.wav":
                return self._send(200, audio.read_bytes(), "audio/wav")
            name = "index.html" if p == "/" else p.lstrip("/")
            f = (UI / name).resolve()
            if f.parent != UI.resolve() or not f.is_file():
                return self._send(404, b"no", "text/plain")
            return self._send(200, f.read_bytes(), types.get(f.suffix, "application/octet-stream"))

        def do_POST(self):
            n = int(self.headers.get("Content-Length") or 0)
            body = self.rfile.read(min(n, MAX_BODY + 1))
            if self.headers.get("X-Revision") != "1" or n > MAX_BODY:
                return self._json(403, {"error": "petición no permitida"})
            if not self.path.startswith("/api/item/"):
                return self._json(404, {"error": "ruta"})
            try:
                i = int(self.path.rsplit("/", 1)[1])
                change = json.loads(body)
                with _lock:
                    r = json.loads(path.read_text(encoding="utf-8"))
                    it = apply_change(r, i, change, reviewer)
                    path.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
                return self._json(200, {"item": it, "summary": summary(r)})
            except (KeyError, ValueError) as e:
                return self._json(400, {"error": str(e)})

    return H


def main(proj: Path, audio: Path, reviewer: str):
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), make_handler(proj, audio, reviewer))
    print(f"Revisión en http://127.0.0.1:{PORT}  (revisor: {reviewer}; Ctrl+C para cerrar)")
    srv.serve_forever()


if __name__ == "__main__":
    main(ROOT / sys.argv[1], ROOT / sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "Jeremy")
