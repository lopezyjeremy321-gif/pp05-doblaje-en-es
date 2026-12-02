# English→Spanish dubbing reviewed by a native speaker (PP05) · YouTube multi-language track

A pipeline that turns English videos into **Spanish versions reviewed by a person**. AI transcribes and drafts a translation using the **client glossary**, fitted to each line's timing. A native Spanish speaker reviews and **approves line by line**: without 100% approval the system won't record. Output: an **audio track at -14 LUFS** for YouTube multi-language audio, **SRT/VTT subtitles**, and a Spanish **title, description and thumbnail text**.

Case page: https://pp05-doblaje-en-es.vercel.app/en/ · Español: https://pp05-doblaje-en-es.vercel.app/

> **This is a demo.** The Excel tutorial and the "Spreadsheet Shortcuts" channel are fictional and were made here (Windows synthetic voice, generated music, drawn images) so no one else's content is used. The Spanish voice is Piper `es_MX-ald-medium`, an open voice, not a clone of anyone.

Example persona: an English Excel course creator with 200k subscribers who wants a Latin American audience.

![Case page](docs/capturas/pagina-claro.png)

## Measured results (`verificacion/resultados.json`)
| Check | Result | Target |
|---|---|---|
| Integrated loudness of the Spanish track | -14.0 LUFS | -14 ±1 |
| Subtitle ↔ voice offset (12 lines, voice onset by energy) | median 15 ms · max 38 ms | ≤ 150 ms |
| Offset also measured with Whisper (independent check) | median 220 ms · max 520 ms | Whisper's own margin ≈ 200 ms |
| Pieces approved by Jeremy before recording (12 lines + title, description, thumbnail) | 15 / 15, logged with who and when | 100% |
| Lines sped up to fit: reviewed vs. unreviewed AI | 2 of 12 (none overflow) vs. 6 of 12 (2 overflow) | ≤ 1.15× |
| Unreviewed-AI errors fixed by the proposed version | 3 function names that don't exist in Spanish Excel ("SLOOKUP"), 1 wrong error name ("N barra A" instead of #N/D), 1 translated channel name, 4 lines too long | — |
| Reviewer edits on top of the proposal | 1: the description said "#N/A" and became "#N/D" (re-approved) | — |
| Glossary terms said right (BUSCARX, BUSCARV, #N/D): reviewed vs. unreviewed AI | 5 / 5 vs. 2 / 5 | 100% |
| Page accessibility (axe, ES and EN, light and dark) | 0 violations · captioned videos | 0 |
| Lighthouse mobile in production (ES and EN) | accessibility, best practices and SEO 100; performance 67–98 depending on load on the measuring machine (no JavaScript on the page) | — |
| Tests | 14 (approval lock, log, pronunciation, contrast, SRT/VTT) | — |

### Not perfect yet (stated plainly)
- **English recognition** heard "SLOOKUP" instead of XLOOKUP even with the glossary as vocabulary. The proposed translation came out right (BUSCARX), and the English transcript was corrected by hand on 2026-12-02; the original recognition text stays in `en_asr`.
- **Pronunciation:** Piper read "BUSCARX" as "buscac". A `pronounce` table in the glossary now changes only what the voice says ("buscar equis"); subtitles keep the approved text. For "#N/D" I tried 14 variants with Whisper as the listener: only "numeral, letra ene, barra, letra de" is understood, and it forces that line to speed up 1.10×.
- On-screen text stays in English, and voice/background separation (Demucs) for mixed-audio videos is pending; this video already has separate stems.

## How it works
1. `scripts/prepare.py`: local Whisper "small" (glossary as vocabulary) → sentences → **raw** and **proposed** translations with Claude (glossary, tone, 15 characters per second) → `review.json`.
2. `python -m doblaje.review_server …`: review screen at `127.0.0.1:4360`, with the original audio, editable English, raw translation, proposal, final Spanish and a fit counter per line. Editing an approved line revokes its approval.
3. `scripts/finish.py`: **refuses if any approval is missing**. Piper voice, fit up to 1.15×, mix with background, two-pass loudness normalization to -14 LUFS, separate `m4a` track, dubbed video, SRT/VTT and measurement.
4. `scripts/build_site.py` and `scripts/verify_site.py`: case page and checks.

Templates: [voice and rights consent (ES/EN)](docs/PLANTILLA-CONSENTIMIENTO-VOZ.md) · [client glossary](docs/PLANTILLA-GLOSARIO.yaml)

Limits: English → Spanish only; never dub content without rights; never clone a voice without written consent.

Price: from US$5 per minute, or monthly packages from US$300. Free 60-second sample.

Author: Jeremy López · Jeiperd Solutions · Español: [README.md](README.md) · MIT License
