# AGENTS.md · PP05 Doblaje EN→ES con revisión humana

## Comandos (siempre con `.venv/Scripts/python.exe`)
| Qué | Comando |
|---|---|
| Video fuente propio | `python fuente/make_source.py` (voz Windows "David", música FFmpeg, imágenes Pillow) |
| 1. Transcribir y traducir | `python scripts/prepare.py proyectos/excel-xlookup fuente/voice_en.wav` → `review.json` |
| 2. Revisión humana | `python -m doblaje.review_server proyectos/excel-xlookup fuente/voice_en.wav Jeremy` → http://127.0.0.1:4360 |
| 3. Voz, mezcla y medición | `python scripts/finish.py proyectos/excel-xlookup` (se niega si falta una aprobación) |
| Página del caso | `python scripts/build_site.py` → `site/` |
| Pruebas | `python -m pytest -q tests` |
| Desplegar | `git push` a `main` (Vercel `pp05-doblaje-en-es`, Root Directory `site`) |

Puertos: 4360–4369. Modelos en `modelos/` (no van a git): Whisper "small" y Piper `es_MX-ald-medium`.

## Reglas
- **Nada se sintetiza sin el 100 % aprobado** (`render.require_all_approved`). No agregar atajos ni "aprobar todo".
- La versión "cruda" existe solo para la comparación del caso; va a `salida_cruda/` y nunca a `salida/`.
- Editar una frase aprobada anula su aprobación. Toda acción queda en `log` con revisor y hora.
- Traducción con Claude Code (`claude -p`) de la suscripción del desarrollador solo para pruebas propias; con clientes, la API oficial.
- Nunca doblar contenido sin derechos ni clonar una voz sin consentimiento escrito (`docs/PLANTILLA-CONSENTIMIENTO-VOZ.md`). Solo EN→ES.
- La pantalla de revisión escucha solo en 127.0.0.1 y exige la cabecera `X-Revision: 1` en cada cambio.
- Cifras del README solo desde `verificacion/resultados.json`.
