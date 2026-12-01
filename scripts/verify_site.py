"""Verificación de la página del caso (site/ servido en 127.0.0.1:4361):
axe-core (WCAG 2.2 AA + buenas prácticas) en ES y EN, claro y oscuro; videos con subtítulos; capturas.
Salida: verificacion/sitio.json y docs/capturas/*.png"""
import functools
import json
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
PORT = 4361
TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main():
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Q, directory=str(SITE)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    out = {"axe": {}, "videos": {}}
    axe = Axe()
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in ("/", "/en/"):
                pg.goto(f"http://127.0.0.1:{PORT}{path}")
                pg.wait_for_load_state("networkidle")
                res = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}})
                v = res.response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
                if scheme == "light":
                    out["videos"][path] = pg.eval_on_selector_all("video", "vs => vs.map(v => ({tracks: v.querySelectorAll('track').length, poster: !!v.poster, src: v.querySelector('source').src.split('/').pop()}))")
            name = "oscuro" if scheme == "dark" else "claro"
            pg.goto(f"http://127.0.0.1:{PORT}/")
            pg.screenshot(path=str(shots / f"pagina-{name}.png"), full_page=(scheme == "light"))
            ctx.close()
        m = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        pg = m.new_page()
        pg.goto(f"http://127.0.0.1:{PORT}/")
        out["movil_sin_scroll_horizontal"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.screenshot(path=str(shots / "pagina-movil.png"))
        b.close()
    srv.shutdown()
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
