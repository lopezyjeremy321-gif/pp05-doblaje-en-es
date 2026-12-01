"""Contraste WCAG de los pares de colores de la página (claro y oscuro)."""


def lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PAIRS = {  # (texto, fondo, mínimo)
    "claro texto": ("#16140f", "#f8f5ee", 4.5), "claro apagado": ("#4b4538", "#fffdf8", 4.5),
    "claro enlace": ("#1d5c57", "#f8f5ee", 4.5), "claro acento": ("#b3401a", "#fffdf8", 4.5),
    "claro malo": ("#7a2a10", "#fbe3d8", 4.5), "claro bueno": ("#1e6232", "#dcf0e1", 4.5),
    "héroe texto": ("#f8f5ee", "#16140f", 4.5), "héroe apagado": ("#d6cfbf", "#16140f", 4.5),
    "botón héroe": ("#16140f", "#f29a73", 4.5),
    "oscuro texto": ("#f3efe5", "#13110d", 4.5), "oscuro apagado": ("#cbc3b1", "#1d1a14", 4.5),
    "oscuro enlace": ("#a9ddd6", "#13110d", 4.5), "oscuro malo": ("#ffb59a", "#3a1a10", 4.5),
    "oscuro bueno": ("#9be0ad", "#142a1a", 4.5), "oscuro héroe": ("#f8f5ee", "#0b0a07", 4.5),
}


def test_contraste():
    bad = {k: round(ratio(a, b), 2) for k, (a, b, m) in PAIRS.items() if ratio(a, b) < m}
    assert not bad, bad
