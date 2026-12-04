"""Genera site/ (página del caso ES y EN) a partir de los archivos reales: review.json, resultados.json y las salidas.
Uso: python scripts/build_site.py"""
import html
import json
import shutil
from pathlib import Path

import yaml

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

ROOT = Path(__file__).resolve().parent.parent
PROJ = ROOT / "proyectos" / "excel-xlookup"
SITE = ROOT / "site"
URL = "https://pp05-doblaje-en-es.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/pp05-doblaje-en-es"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape


def issues(it: dict, gl: dict) -> list[str]:
    """Problemas de la traducción cruda, detectados con reglas (no a ojo)."""
    out = []
    terms = gl.get("terms") or {}
    for src, dst in terms.items():
        if dst == "keep" and src in it["en"] and src not in it["raw"]:
            out.append("brand")
        elif dst != "keep" and dst.isupper() and dst in it["es"] and dst not in it["raw"]:
            out.append("function")
    if "#N/D" in it["es"] and "#N/D" not in it["raw"]:
        out.append("error")
    if len(it["raw"]) > it["max_chars"]:
        out.append("length")
    return sorted(set(out))


LABEL = {
    "es": {"brand": "tradujo el nombre del canal", "function": "nombre de función que no existe en Excel en español",
           "error": "nombre de error que no existe en Excel en español", "length": "no cabe en el tiempo"},
    "en": {"brand": "translated the channel name", "function": "function name that doesn't exist in Spanish Excel",
           "error": "error name that doesn't exist in Spanish Excel", "length": "too long for the time slot"},
}

T = {
    "es": {
        "lang": "es", "other": "/en/", "other_label": "English", "title": "Doblaje inglés a español para cursos y YouTube | Jeiperd",
        "desc": "Doblaje de inglés a español para cursos: borrador con IA, cada frase revisada por un nativo, pista para YouTube y subtítulos. Pide una muestra de 60 s.",
        "skip": "Saltar al contenido", "tag": "PP05 · Doblaje EN-ES",
        "h1": "Doblaje de inglés a español para cursos y YouTube, revisado por un nativo",
        "hero": "Para creadores y academias en inglés que quieren audiencia hispana. La IA hace el primer borrador; un hispanohablante nativo revisa cada frase antes de grabar. Entrego la pista de audio lista para la función multilenguaje de YouTube, los subtítulos y el título y la descripción en español.",
        "cta": "Pide una muestra de 60 segundos",
        "cmp_h": "Escucha la diferencia", "cmp_p": "El mismo tutorial de 61 segundos en tres versiones. El video y el canal son una demo hecha aquí, con voz sintética, para no usar contenido ajeno.",
        "orig": ("Original en inglés", "Narrador sintético de Windows. Canal ficticio “Spreadsheet Shortcuts”."),
        "raw": ("IA sin revisar", "Traducción automática directa, como un auto-doblaje. Sin glosario ni límite de tiempo."),
        "final": ("Revisado y aprobado", "Glosario del cliente, ajuste al tiempo y 15 de 15 piezas aprobadas por Jeremy."),
        "err_h": "Lo que la revisión corrigió", "err_p": "Detectado con reglas sobre los textos reales, no a ojo.",
        "th": ["#", "Inglés", "IA sin revisar", "Problema", "Versión final"],
        "qa_h": "Medido, no estimado", "qa_p": "Cifras de verificacion/resultados.json, generadas por scripts/finish.py.",
        "qa_th": ["Medición", "Resultado", "Meta"],
        "how_h": "Cómo trabajo",
        "steps": ["Me envías el video y firmamos el consentimiento de derechos y de voz.",
                  "Armamos tu glosario: nombre del canal, productos, funciones y tono.",
                  "La IA transcribe y propone la traducción ajustada al tiempo de cada frase.",
                  "Reviso y apruebo cada frase. Sin el 100 % aprobado, el sistema no graba.",
                  "Recibes la pista para YouTube, subtítulos SRT/VTT y título, descripción y miniatura en español."],
        "note": "Solo de inglés a español. Nunca clono una voz sin permiso escrito del dueño, y nunca doblo contenido sin derechos.",
        "price_h": "Precio", "price": "Desde US$5 por minuto de video, o paquetes mensuales desde US$300. La muestra de 60 segundos es gratis.",
        "docs": "Plantillas: <a href=\"{r}/blob/main/docs/PLANTILLA-CONSENTIMIENTO-VOZ.md\">consentimiento de voz y derechos</a> · <a href=\"{r}/blob/main/docs/PLANTILLA-GLOSARIO.yaml\">glosario por cliente</a> · <a href=\"{r}\">código en GitHub</a>",
        "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)",
        "limits_h": "Lo que todavía no está perfecto",
        "limits": ["“#N/D” es difícil para la voz sintética: probé 14 formas de decirlo y solo “numeral, letra ene, barra, letra de” se entiende, a costa de acelerar esa frase 1,10×. En una entrega real lo grabaría con otra voz.",
                   "El texto dibujado en el video sigue en inglés; se puede rehacer como extra.",
                   "Al reconocer el audio en inglés, el sistema oyó “SLOOKUP” en vez de XLOOKUP. La traducción propuesta salió bien gracias al glosario; la transcripción en inglés se corrigió después a mano (el original queda en el registro)."],
    },
    "en": {
        "lang": "en", "other": "/", "other_label": "Español", "title": "English to Spanish dubbing for course creators | Jeiperd",
        "desc": "English to Spanish dubbing for course creators: AI draft, every line reviewed by a native speaker, YouTube audio track and subtitles. Ask for a sample.",
        "skip": "Skip to content", "tag": "PP05 · EN-ES dubbing",
        "h1": "English to Spanish dubbing for courses and YouTube, reviewed by a native speaker",
        "hero": "For English-speaking creators and course makers who want a Hispanic audience. AI writes the first draft; a native Spanish speaker reviews every line before anything is recorded. You get an audio track ready for YouTube multi-language audio, subtitles, and a Spanish title and description.",
        "cta": "Ask for a free 60-second sample",
        "cmp_h": "Hear the difference", "cmp_p": "The same 61-second tutorial in three versions. The video and channel are a demo made here with a synthetic voice, so no one else's content is used.",
        "orig": ("English original", "Windows synthetic narrator. Fictional channel “Spreadsheet Shortcuts”."),
        "raw": ("Unreviewed AI", "Straight machine translation, like auto-dubbing. No glossary, no timing limit."),
        "final": ("Reviewed and approved", "Client glossary, fitted to timing, 15 of 15 pieces approved by Jeremy."),
        "err_h": "What the review fixed", "err_p": "Found with rules over the real texts, not by eye.",
        "th": ["#", "English", "Unreviewed AI", "Problem", "Final version"],
        "qa_h": "Measured, not estimated", "qa_p": "Figures from verificacion/resultados.json, produced by scripts/finish.py.",
        "qa_th": ["Measurement", "Result", "Target"],
        "how_h": "How I work",
        "steps": ["You send the video and we sign the rights and voice consent.",
                  "We build your glossary: channel name, products, functions and tone.",
                  "AI transcribes and drafts a translation fitted to each line's timing.",
                  "I review and approve every line. Without 100% approval the system won't record.",
                  "You get the YouTube track, SRT/VTT subtitles and a Spanish title, description and thumbnail text."],
        "note": "English to Spanish only. I never clone a voice without the owner's written permission, and never dub content without rights.",
        "price_h": "Price", "price": "From US$5 per video minute, or monthly packages from US$300. The 60-second sample is free.",
        "docs": "Templates: <a href=\"{r}/blob/main/docs/PLANTILLA-CONSENTIMIENTO-VOZ.md\">voice and rights consent</a> · <a href=\"{r}/blob/main/docs/PLANTILLA-GLOSARIO.yaml\">client glossary</a> · <a href=\"{r}\">code on GitHub</a>",
        "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)",
        "limits_h": "What isn't perfect yet",
        "limits": ["“#N/D” is hard for the synthetic voice: I tried 14 ways of saying it and only “numeral, letra ene, barra, letra de” is understood, at the cost of speeding that line up 1.10×. In real delivery I'd re-voice it.",
                   "Text drawn in the video stays in English; it can be redone as an extra.",
                   "When recognizing the English audio, the system heard “SLOOKUP” instead of XLOOKUP. The proposed translation came out right thanks to the glossary; the English transcript was corrected by hand afterwards (the original stays in the log)."],
    },
}

WAVE = ('<svg class="wave" viewBox="0 0 600 40" preserveAspectRatio="none" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" '
        'd="M0 20 Q15 4 30 20 T60 20 T90 20 Q100 2 110 20 T130 20 Q140 34 150 20 T180 20 Q190 6 200 20 T240 20 Q250 38 260 20 T300 20 Q310 0 320 20 '
        'T360 20 Q370 30 380 20 T420 20 Q430 8 440 20 T480 20 Q490 36 500 20 T540 20 Q550 10 560 20 T600 20"/></svg>')


def qa_rows(m: dict, lang: str) -> list[tuple[str, str, str]]:
    es = lang == "es"
    d = m["desfase_ms"]
    return [
        ("Volumen integrado de la pista" if es else "Integrated loudness of the track", f'{m["lufs_integrado"]} LUFS', "-14 ±1"),
        ("Desfase subtítulo ↔ voz (12 frases)" if es else "Subtitle ↔ voice offset (12 lines)", f'mediana {d["mediana"]} ms · máx. {d["maximo"]} ms' if es else f'median {d["mediana"]} ms · max {d["maximo"]} ms', "≤ 150 ms"),
        ("Piezas aprobadas por una persona antes de grabar" if es else "Pieces approved by a person before recording", f'{m["revision"]["items"]} / {m["revision"]["items"]}', "100 %"),
        ("Frases aceleradas para caber · revisada" if es else "Lines sped up to fit · reviewed", f'{m["encaje"]["aceleradas"]} de 12 · {len(m["encaje"]["no_caben"])} no caben' if es else f'{m["encaje"]["aceleradas"]} of 12 · {len(m["encaje"]["no_caben"])} overflow', "≤ 1,15×"),
        ("Frases aceleradas para caber · IA sin revisar" if es else "Lines sped up to fit · unreviewed AI", f'{m["comparacion_cruda"]["aceleradas"]} de 12 · {len(m["comparacion_cruda"]["no_caben"])} no caben' if es else f'{m["comparacion_cruda"]["aceleradas"]} of 12 · {len(m["comparacion_cruda"]["no_caben"])} overflow', "—"),
    ]


def page(lang: str, review: dict, m: dict, gl: dict) -> str:
    t = T[lang]
    segs = [x for x in review["items"] if x["kind"] == "segment"]
    rows = []
    for it in segs:
        iss = issues(it, gl)
        if not iss:
            continue
        rows.append(f'<tr><td class="num">{it["i"] + 1}</td><td lang="en">{E(it["en"])}</td><td class="bad" lang="es">{E(it["raw"])}</td>'
                    f'<td>{E("; ".join(LABEL[lang][k] for k in iss))}</td><td class="good" lang="es">{E(it["es"])}</td></tr>')
    qa = "".join(f"<tr><th scope=\"row\">{E(a)}</th><td class=\"num\">{E(b)}</td><td class=\"num\">{E(c)}</td></tr>" for a, b, c in qa_rows(m, lang))
    pre = "../" if lang == "en" else ""
    takes = [("orig", "media/original-en.mp4", "media/original-en.vtt", "en"), ("raw", "media/ia-sin-revisar-es.mp4", "media/ia-sin-revisar-es.vtt", "es"),
             ("final", "media/revisado-es.mp4", "media/revisado-es.vtt", "es")]
    tk = ""
    for key, src, vtt, vl in takes:
        h, p = t[key]
        track = f'<track kind="captions" srclang="{vl}" label="{"English" if vl == "en" else "Español"}" src="/{vtt}" default>'
        tk += (f'<article class="take {key}"><video controls preload="none" playsinline width="1280" height="720" poster="/{src[:-4]}.jpg" aria-label="{E(h)}" lang="{vl}">'
               f'<source src="/{src}" type="video/mp4">{track}</video><div class="meta"><h3>{E(h)}</h3><p>{E(p)}</p></div></article>')
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "serviceType": "Video localization EN→ES",
          "areaServed": ["US", "Latin America"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL},
          "offers": {"@type": "Offer", "priceCurrency": "USD", "price": "5", "unitText": "per video minute"}}
    url = URL + ("/en/" if lang == "en" else "/")
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t['title'])}</title>
<meta name="description" content="{E(t['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="es" href="{URL}/"><link rel="alternate" hreflang="en" href="{URL}/en/"><link rel="alternate" hreflang="x-default" href="{URL}/">
<meta property="og:title" content="{E(t['title'])}"><meta property="og:description" content="{E(t['desc'])}"><meta property="og:url" content="{url}"><meta property="og:type" content="website">
<meta name="theme-color" content="#16140f">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/bricolage-grotesque-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{E(t['skip'])}</a>
<header class="hallmark">
  <div class="bar"><span class="tag">{E(t['tag'])}</span><a href="{t['other']}" hreflang="{'en' if lang == 'es' else 'es'}" lang="{'en' if lang == 'es' else 'es'}">{t['other_label']}</a></div>
  <div class="hero">
    {WAVE}
    <h1>{t['h1']}</h1>
    <p>{E(t['hero'])}</p>
    <a class="cta" href="mailto:{MAIL}?subject=Muestra%2060%20s">{E(t['cta'])}</a>
  </div>
</header>
<main id="main">
<section><div class="wrap"><h2>{E(t['cmp_h'])}</h2><p class="lead">{E(t['cmp_p'])}</p><div class="trio">{tk}</div></div></section>
<section><div class="wrap"><h2>{E(t['err_h'])}</h2><p class="lead">{E(t['err_p'])}</p>
<div class="scroll" tabindex="0" role="region" aria-label="{E(t['err_h'])}"><table><thead><tr>{''.join(f'<th scope="col">{E(h)}</th>' for h in t['th'])}</tr></thead><tbody>{''.join(rows)}</tbody></table></div></div></section>
<section><div class="wrap"><h2>{E(t['qa_h'])}</h2><p class="lead">{E(t['qa_p'])}</p>
<div class="scroll" tabindex="0" role="region" aria-label="{E(t['qa_h'])}"><table><thead><tr>{''.join(f'<th scope="col">{E(h)}</th>' for h in t['qa_th'])}</tr></thead><tbody>{qa}</tbody></table></div>
<h3>{E(t['limits_h'])}</h3><ul>{''.join(f'<li>{E(x)}</li>' for x in t['limits'])}</ul></div></section>
<section><div class="wrap"><h2>{E(t['how_h'])}</h2><ol class="steps">{''.join(f'<li>{E(s)}</li>' for s in t['steps'])}</ol>
<p class="note">{E(t['note'])}</p>
<h3>{E(t['price_h'])}</h3><p>{E(t['price'])}</p>
<p><a class="link-sec" href="{CAL}">{'Agenda 15 minutos' if lang == 'es' else 'Book 15 minutes'}</a></p>
<p>{t['docs'].format(r=REPO)}</p></div></section>
</main>
<footer><div class="wrap">{E(t['foot'])} · <a href="mailto:{MAIL}">{MAIL}</a></div></footer>
</body>
</html>
"""


def main():
    review = json.loads((PROJ / "review.json").read_text(encoding="utf-8"))
    m = json.loads((ROOT / "verificacion" / "resultados.json").read_text(encoding="utf-8"))
    gl = yaml.safe_load((PROJ / "glosario.yaml").read_text(encoding="utf-8"))
    keep = SITE / ".vercel"
    saved = None
    if keep.exists():
        saved = ROOT / ".vercel-site-bak"
        shutil.rmtree(saved, ignore_errors=True)
        shutil.copytree(keep, saved)
    shutil.rmtree(SITE, ignore_errors=True)
    (SITE / "en").mkdir(parents=True)
    (SITE / "media").mkdir()
    if saved:
        shutil.copytree(saved, keep)
        shutil.rmtree(saved)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    shutil.copy(ROOT / "web" / "site.css", SITE / "site.css")
    shutil.copy(ROOT / "fuente" / "video_en.mp4", SITE / "media" / "original-en.mp4")
    from doblaje.render import ts  # subtítulos en inglés del original, desde el guion real
    guion = json.loads((ROOT / "fuente" / "guion.json").read_text(encoding="utf-8"))["segments"]
    cues = "".join(f'{ts(g["start"], ".")} --> {ts(g["end"], ".")}\n{g["text"]}\n\n' for g in guion)
    (SITE / "media" / "original-en.vtt").write_text("WEBVTT\n\n" + cues, encoding="utf-8")
    for src, name in ((PROJ / "salida_cruda", "ia-sin-revisar-es"), (PROJ / "salida", "revisado-es")):
        shutil.copy(src / "video_es.mp4", SITE / "media" / f"{name}.mp4")
        shutil.copy(src / "subtitulos_es.vtt", SITE / "media" / f"{name}.vtt")
    import subprocess
    for v in (SITE / "media").glob("*.mp4"):  # portada: cuadro del segundo 16 (fórmula en pantalla)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "16", "-i", str(v), "-frames:v", "1", "-vf", "scale=640:-2", "-q:v", "4", str(v.with_suffix(".jpg"))], check=True)
    (SITE / "index.html").write_text(page("es", review, m, gl), encoding="utf-8")
    (SITE / "en" / "index.html").write_text(page("en", review, m, gl), encoding="utf-8")
    (SITE / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#16140f"/>'
                                      '<circle cx="16" cy="16" r="6" fill="#f29a73"/></svg>', encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      f"<url><loc>{URL}/</loc></url><url><loc>{URL}/en/</loc></url></urlset>\n", encoding="utf-8")
    (SITE / "llms.txt").write_text(f"# PP05 · Doblaje EN→ES revisado por un nativo\n\n> {T['en']['desc']}\n\n- [Español]({URL}/)\n- [English]({URL}/en/)\n- [Código]({REPO})\n"
                                   f"\nContacto: {MAIL}. Solo inglés a español. Demo con canal ficticio.\n", encoding="utf-8")
    shutil.copy(ROOT / "vercel.json", SITE / "vercel.json")
    print("site/ listo")


if __name__ == "__main__":
    main()
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
