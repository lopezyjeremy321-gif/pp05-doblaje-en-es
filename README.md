# Doblaje EN→ES revisado por un nativo (PP05) · pista multilenguaje para YouTube

Pipeline para convertir videos en inglés en **versiones en español revisadas por una persona**. La IA transcribe y propone la traducción con el **glosario del cliente** y ajustada al tiempo de cada frase. Un hispanohablante revisa y **aprueba frase por frase**: sin el 100 % aprobado, el sistema no graba. Salen la **pista de audio a -14 LUFS** para la función multilenguaje de YouTube, **subtítulos SRT/VTT** y **título, descripción y texto de miniatura** en español.

Página del caso: https://pp05-doblaje-en-es.vercel.app/ · English: https://pp05-doblaje-en-es.vercel.app/en/

> **Es una demo.** El tutorial de Excel y el canal "Spreadsheet Shortcuts" son ficticios y se hicieron aquí (voz sintética de Windows, música generada, imágenes dibujadas) para no usar contenido ajeno. La voz en español es Piper `es_MX-ald-medium`, una voz abierta: no es clonación de nadie.

Persona de ejemplo: un creador de cursos de Excel en inglés con 200 mil suscriptores que quiere audiencia latina.

![Página del caso](docs/capturas/pagina-claro.png)

## Resultados medidos (`verificacion/resultados.json`)
| Medición | Resultado | Meta |
|---|---|---|
| Volumen integrado de la pista española | -14,0 LUFS | -14 ±1 |
| Desfase subtítulo ↔ voz (12 frases, inicio de voz por energía) | mediana 15 ms · máximo 38 ms | ≤ 150 ms |
| Desfase medido además con Whisper (comprobación independiente) | mediana 220 ms · máximo 520 ms | margen propio de Whisper ≈ 200 ms |
| Piezas aprobadas por Jeremy antes de grabar (12 frases + título, descripción, miniatura) | 15 / 15, con registro de quién y cuándo | 100 % |
| Frases que hubo que acelerar para caber: revisada vs. IA sin revisar | 2 de 12 (ninguna se pasa) vs. 6 de 12 (2 se pasan) | ≤ 1,15× |
| Errores de la IA sin revisar que corrigió la versión propuesta | 3 nombres de función que no existen en Excel en español ("SLOOKUP"), 1 nombre de error equivocado ("N barra A" en vez de #N/D), 1 nombre de canal traducido, 4 frases demasiado largas | — |
| Ediciones del revisor sobre la propuesta | 1: la descripción decía "#N/A" y pasó a "#N/D" (se volvió a aprobar) | — |
| Términos del glosario bien dichos (BUSCARX, BUSCARV, #N/D): revisada vs. IA sin revisar | 5 / 5 vs. 2 / 5 | 100 % |
| Accesibilidad de la página (axe, ES y EN, claro y oscuro) | 0 violaciones · videos con subtítulos | 0 |
| Lighthouse móvil en producción (ES y EN) | accesibilidad, buenas prácticas y SEO 100; rendimiento entre 67 y 98 según la carga de la máquina que mide (sin JavaScript en la página) | — |
| Pruebas | 14 (candado de aprobación, bitácora, pronunciación, contraste, SRT/VTT) | — |

### Lo que todavía no está perfecto (dicho tal cual)
- **Reconocimiento en inglés:** oyó "SLOOKUP" en vez de XLOOKUP aun con el glosario como vocabulario. La traducción propuesta salió bien (BUSCARX), y la transcripción en inglés se corrigió a mano el 2026-12-02; el texto original del reconocimiento queda en `en_asr` ([primera pasada sin vocabulario](verificacion/review-sin-vocabulario.json)).
- **Pronunciación:** Piper leía "BUSCARX" como "buscac". Se agregó una tabla `pronounce` en el glosario que cambia solo lo que dice la voz ("buscar equis"); los subtítulos conservan lo aprobado. Para "#N/D" probé 14 variantes con Whisper como oyente: solo "numeral, letra ene, barra, letra de" se entiende, y obliga a acelerar esa frase 1,10×.
- El texto dibujado en el video queda en inglés, y la separación de voz y fondo (Demucs) para videos con audio mezclado está pendiente: este video ya trae voz y fondo por separado.

## Cómo funciona
1. `scripts/prepare.py`: Whisper "small" local (con el glosario como vocabulario) → frases → traducción **cruda** y **propuesta** con Claude (glosario, tono, 15 caracteres por segundo) → `review.json`.
2. `python -m doblaje.review_server …`: pantalla de revisión en `127.0.0.1:4360`. Por frase muestra el audio original, el inglés editable, la traducción cruda, la propuesta, el español final y el contador de caracteres que caben. Editar una frase aprobada anula su aprobación.
3. `scripts/finish.py`: **se niega si falta una aprobación**. Voz Piper, encaje hasta 1,15×, mezcla con el fondo, normalización a -14 LUFS en dos pasadas, pista `m4a` aparte, video doblado, SRT/VTT y medición.
4. `scripts/build_site.py` y `scripts/verify_site.py`: página del caso y verificación.

```
.venv/Scripts/python.exe scripts/prepare.py proyectos/excel-xlookup fuente/voice_en.wav
.venv/Scripts/python.exe -m doblaje.review_server proyectos/excel-xlookup fuente/voice_en.wav Jeremy
.venv/Scripts/python.exe scripts/finish.py proyectos/excel-xlookup
.venv/Scripts/python.exe -m pytest -q tests
```

Plantillas: [consentimiento de voz y derechos (ES/EN)](docs/PLANTILLA-CONSENTIMIENTO-VOZ.md) · [glosario por cliente](docs/PLANTILLA-GLOSARIO.yaml)

Límites: solo inglés → español; nunca doblar contenido sin derechos; nunca clonar una voz sin consentimiento escrito.

Precio: desde US$5 por minuto, o paquetes mensuales desde US$300. Muestra de 60 s gratis.

Autor: Jeremy López · Jeiperd Solutions · English: [README.en.md](README.en.md) · Licencia MIT
