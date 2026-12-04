---
title: "English to Spanish dubbing for course creators | Jeiperd"
description: "English to Spanish dubbing for course creators: AI draft, every line reviewed by a native speaker, YouTube audio track and subtitles. Ask for a sample."
url: "https://pp05-doblaje-en-es.vercel.app/en/"
lang: "en"
updated: "2026-12-04"
---

## Hear the difference

The same 61-second tutorial in three versions. The video and channel are a demo made here with a synthetic voice, so no one else's content is used.

### English original

Windows synthetic narrator. Fictional channel “Spreadsheet Shortcuts”.

### Unreviewed AI

Straight machine translation, like auto-dubbing. No glossary, no timing limit.

### Reviewed and approved

Client glossary, fitted to timing, 15 of 15 pieces approved by Jeremy.

## What the review fixed

Found with rules over the real texts, not by eye.

| # | English | Unreviewed AI | Problem | Final version |
| 1 | Hi, welcome back to Spreadsheet Shortcuts. | Hola, bienvenido de nuevo a Atajos de Hojas de Cálculo. | translated the channel name; too long for the time slot | Hola, bienvenido de nuevo a Spreadsheet Shortcuts. |
| 2 | Today we're replacing VLOOKUP with XLOOKUP in under a minute. | Hoy vamos a reemplazar BUSCARV por SLOOKUP en menos de un minuto. | function name that doesn't exist in Spanish Excel | Hoy cambiamos BUSCARV por BUSCARX en menos de un minuto. |
| 3 | Say you have a list of product codes in column A and prices in column C. | Supongamos que tienes una lista de códigos de producto en la columna A y los precios en la columna C. | too long for the time slot | Imagina una lista de códigos de producto en la columna A y precios en la C. |
| 4 | Click the cell where you want the price, type equals XLOOKUP, and open the parenthesis. | Haz clic en la celda donde quieres el precio, escribe igual SLOOKUP y abre el paréntesis. | function name that doesn't exist in Spanish Excel | Haz clic en la celda del precio, escribe igual BUSCARX y abre el paréntesis. |
| 10 | If the code doesn't exist, add a fourth argument like, quote, not found, quote, and you'll never see that ugly N-slash-A error again. | Si el código no existe, agrega un cuarto argumento como, comillas, no encontrado, comillas, y nunca más verás ese feo error N barra A. | error name that doesn't exist in Spanish Excel | Si el código no existe, agrega un cuarto argumento, como comillas, no encontrado, comillas, y nunca más verás ese feo error #N/D. |
| 11 | Pro tip, XLOOKUP works left to right and right to left, so your columns can be in any order. | Consejo profesional: SLOOKUP funciona de izquierda a derecha y de derecha a izquierda, así que tus columnas pueden estar en cualquier orden. | function name that doesn't exist in Spanish Excel; too long for the time slot | Consejo: BUSCARX busca en ambas direcciones, así que tus columnas pueden ir en cualquier orden. |
| 12 | If this saved you time, subscribe, and I'll see you in the next workbook. | Si esto te ahorró tiempo, suscríbete, y nos vemos en el próximo libro de trabajo. | too long for the time slot | Si te ahorré tiempo, suscríbete y nos vemos en el próximo libro. |

## Measured, not estimated

Figures from verificacion/resultados.json, produced by scripts/finish.py.

| Measurement | Result | Target |
| Integrated loudness of the track | -14.0 LUFS | -14 ±1 |
| Subtitle ↔ voice offset (12 lines) | median 15 ms · max 38 ms | ≤ 150 ms |
| Pieces approved by a person before recording | 15 / 15 | 100 % |
| Lines sped up to fit · reviewed | 2 of 12 · 0 overflow | ≤ 1,15× |
| Lines sped up to fit · unreviewed AI | 6 of 12 · 2 overflow | — |

### What isn't perfect yet

- “#N/D” is hard for the synthetic voice: I tried 14 ways of saying it and only “numeral, letra ene, barra, letra de” is understood, at the cost of speeding that line up 1.10×. In real delivery I'd re-voice it.
- Text drawn in the video stays in English; it can be redone as an extra.
- When recognizing the English audio, the system heard “SLOOKUP” instead of XLOOKUP. The proposed translation came out right thanks to the glossary; the English transcript was corrected by hand afterwards (the original stays in the log).

## How I work

- You send the video and we sign the rights and voice consent.
- We build your glossary: channel name, products, functions and tone.
- AI transcribes and drafts a translation fitted to each line's timing.
- I review and approve every line. Without 100% approval the system won't record.
- You get the YouTube track, SRT/VTT subtitles and a Spanish title, description and thumbnail text.

English to Spanish only. I never clone a voice without the owner's written permission, and never dub content without rights.

### Price

From US$5 per video minute, or monthly packages from US$300. The 60-second sample is free.

[Book 15 minutes](https://cal.com/viralclip-studio/15min)

Templates: [voice and rights consent](https://github.com/lopezyjeremy321-gif/pp05-doblaje-en-es/blob/main/docs/PLANTILLA-CONSENTIMIENTO-VOZ.md) · [client glossary](https://github.com/lopezyjeremy321-gif/pp05-doblaje-en-es/blob/main/docs/PLANTILLA-GLOSARIO.yaml) · [code on GitHub](https://github.com/lopezyjeremy321-gif/pp05-doblaje-en-es)

## Frequently asked questions

### How much does it cost to dub a YouTube video from English to Spanish with native review?

From US$5 per video minute, or monthly packages from US$300. The 60-second sample is free.

### What exactly do I get when you dub my English course into Spanish?

An audio track ready for YouTube multi-language audio, SRT/VTT subtitles, and a Spanish title, description and thumbnail text. Text drawn inside the video stays in English, though it can be redone as an extra.

### How is this different from unreviewed AI auto-dubbing?

A native Spanish speaker reviews every line, and without 100% approval the system won't record. In the demo, unreviewed AI translated the channel name, used Excel function names that don't exist in Spanish and left 2 of 12 lines too long for their slot; the reviewed version left 0.

### What do I need to send you to start dubbing my channel?

The video, a signed rights and voice consent, and the details for your glossary: channel name, products, functions and tone.

### Can you clone my voice or dub videos from other channels?

I never clone a voice without the owner's written permission, and never dub content without rights. That is why the first step is signing the rights and voice consent.

### Do you dub into languages other than Spanish?

No, English to Spanish only.

### Do I need a separate Spanish channel to dub my YouTube videos?

Not necessarily. The track I deliver is made for YouTube's multi-language audio feature, which adds Spanish as another language on the same video, if that feature is available on your channel.

### How loud is the dubbed track, and what does -14 LUFS mean?

The track is normalized to -14 LUFS integrated in two passes; in the demo it measured -14.0. LUFS measures perceived loudness, and -14 is a common target so the track sounds neither quieter nor louder than the original.

### Are the Spanish subtitles in sync with the dubbed voice?

Yes. In the demo, the offset between subtitle and voice across 12 lines had a median of 15 ms and a maximum of 38 ms, against a target of 150 ms or less.

### What is the client glossary, and what does it do in a dub?

It is the list of how each term goes: what stays untranslated, like the channel name, and what functions are called in Spanish. In the demo, the reviewed version said 5 of 5 glossary terms right and unreviewed AI 2 of 5.

### Why does AI mistranslate Excel function names when dubbing a tutorial?

It translates word by word and can invent names that don't exist, such as SLOOKUP. In Spanish Excel, XLOOKUP is BUSCARX and VLOOKUP is BUSCARV, and the glossary locks those names before review.

### What happens when a Spanish line is longer than the English original?

It is rewritten shorter to fit, aiming at about 15 characters per second, and the voice is only sped up to 1.15x. In the demo, the reviewed version sped up 2 of 12 lines and none ran over.

### Why isn't speeding up the voice enough when dubbing English into Spanish?

Spanish often needs more syllables to say the same thing, and heavy speed-up sounds rushed. So the proposed translation is already fitted to each line's timing and the reviewer shortens where needed.

### Is the dubbing voice synthetic or a clone of mine?

The demo used Piper es_MX-ald-medium, an open voice that imitates no one. The consent form lets you choose a stock synthetic voice or a clone of your own voice, the latter only with your written permission.

### What happens to my cloned voice if I withdraw permission later?

You can withdraw it in writing at any time; from that day no new audio is made and the voice model is deleted within 7 days. Cloning is only used for the listed videos and client.

### Can I get the dub in Castilian Spanish or with a female voice?

The glossary already records the variant and the speaker type, but the demo uses neutral Latin American Spanish with a Mexican voice. Offering Spain Spanish and a female voice to match the speaker is listed as pending.

### How does the line-by-line review of the dub work?

A screen shows, for each line, the original audio, editable English, the raw translation, the proposal, the final Spanish and a counter of characters that fit. Editing an approved line removes its approval.

### Do I get proof that a person reviewed every line of the dub?

Yes. You receive the approval log, showing who approved each piece and when.

### Who reviews the translation before the dub is recorded?

Jeremy, a native Spanish speaker. In the demo he approved all 15 pieces: the 12 lines, the title, the description and the thumbnail text.

### What if speech recognition mishears a word in the English audio?

It is corrected by hand. In the demo it heard SLOOKUP instead of XLOOKUP; the translation still came out right thanks to the glossary, and the transcript was fixed later with the original text kept in the log.

### Do I need to send voice and music as separate tracks for dubbing?

It helps a lot: the demo video already had voice and background apart. Automatic separation of voice and background for videos with mixed audio is still pending.

### Are the Spanish title and description reviewed as well?

Yes, they are separate pieces that also need approval. In the demo the description had one edit, from #N/A to #N/D, and was approved again before recording.

### Is the Excel tutorial in the demo from a real channel?

No. The tutorial and the Spreadsheet Shortcuts channel are fictional and were made here, with a synthetic voice, generated music and drawn images, to avoid using anyone else's content.

### Why does #N/D sound odd in the demo's synthetic voice?

It is hard for a synthetic voice to read: of 14 versions tried, only one spelled-out reading was understandable, and it forces that line to speed up 1.10x. In a real delivery I would record it with another voice.

### How do you stop the voice from mispronouncing a term like BUSCARX?

The glossary has a pronunciation table that changes only what the voice says, for example buscar equis, while the subtitles keep the approved written form.

### Does this dubbing work for technical courses and software tutorials?

Yes, that is the demo case: an Excel tutorial. The glossary is built for function names, menus, products and technical terms as they appear in the Spanish version of the software.

### Is dubbing my course into Spanish worth it if it already has subtitles?

Subtitles serve people who want to read; a Spanish audio track lets them follow the course just by listening. I don't promise subscribers, views or revenue, since that depends on your content and audience.

### Do you publish the dubbed track on my YouTube channel?

No. You decide whether and where to publish the track; I never post anything to your accounts.

### What happens to my videos and files after the dub is finished?

They are kept only while the work lasts and deleted 30 days after delivery, unless you ask otherwise.

### How much would it cost to dub a two-hour course from English to Spanish?

At from US$5 per minute, a 120-minute course starts at US$600. The final price, scope and timeline are set in a written proposal before work starts.

### Which AI tools does the dubbing pipeline use?

Whisper small, run locally, to transcribe the English; Claude to propose the translation with your glossary and tone; and Piper for the Spanish voice. No line is recorded without human approval.

### Is my video's audio uploaded to an AI service?

Transcription runs locally with Whisper. The English text is sent to Claude to propose the translation, and the Spanish voice is generated locally with Piper.

### What is the difference between the raw translation and the proposed one?

The raw one is a direct machine translation with no glossary or time limit, like auto-dubbing. The proposal uses your glossary, your tone and about 15 characters per second, and it is what a person reviews.

### Is the dubbing pipeline open source?

Yes, it is on GitHub under the MIT license, along with the consent and glossary templates.

### Can I choose whether the Spanish dub uses informal tú or formal usted?

Yes. Tone goes in your glossary, for example friendly with tú or formal with usted, and the proposed translation follows it before review.

### How was subtitle-to-voice sync measured in the demo?

The start of each line was detected from the audio energy, giving a 15 ms median. As an independent check it was also measured with Whisper: a 220 ms median, within Whisper's own margin of about 200 ms.

### What if I want to change a line that was already approved?

Editing it removes its approval, and the system won't record until it is approved again.

### Do I need a lawyer to sign the voice and rights consent?

The template is not legal advice; it is a good idea to have a lawyer in your jurisdiction review it before you use it.

### What if my course uses third-party music or images?

In the consent you state that you own the videos or have written permission to authorize translated versions, including music and images. Without those rights there is no dub.

### Can I cancel a monthly dubbing package?

Yes. Monthly plans cancel with 30 days' notice, and months already started are not refunded. If you cancel a job before work starts, you get back what you paid minus processor fees.

### How do I book a call, and what time zone do you work in?

Book 15 minutes from the page or write to jeremy@jeiperdservices.com. I work from the Dominican Republic, UTC-4.

### Who owns the dubbed track once it is delivered?

Once paid in full, the deliverables made for you are yours. My own tools and methods stay mine, and the open-source code keeps its license.

### Does this work for an online academy with many English courses?

Yes. The service is for English-language creators and academies that want a Hispanic audience, and monthly packages from US$300 cover volume.

### How can I tell if the reviewed translation sounds natural before hiring you?

The page lets you hear the same tutorial in three versions: the English original, unreviewed AI and the reviewed, approved version.

### What mistakes does AI auto-dubbing typically make in a tutorial?

In the demo: translating the channel name, inventing function names, getting an Excel error name wrong and leaving lines too long for their slot. All were caught with rules on the actual text, not by eye.

### Is the dubbed voice mixed with the video's original music?

Yes. The Spanish voice is mixed with the original background, you get the audio track separately as m4a, and the pipeline also renders the full dubbed video.

### How many pieces get reviewed in a short video?

In the 61-second demo there were 15: the 12 lines plus the title, the description and the thumbnail text.

### What automated tests does the dubbing pipeline have?

Fourteen tests covering the approval lock, the log, pronunciation, page contrast and the SRT and VTT files.

### How do I pay for the dubbing?

Prices are in US dollars, and online payments are processed by Creem as merchant of record. When a job asks for a deposit, the balance is due on delivery.

### Will the dub change the length or the edit of my video?

No. Each Spanish line is fitted to the slot it fills in the original, so the dubbed video keeps the same edit.
