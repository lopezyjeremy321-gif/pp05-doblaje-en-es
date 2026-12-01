# Decisiones · PP05

1. **Video fuente propio, no de terceros.** Un tutorial de Excel de 61 s hecho aquí (voz sintética de Windows, música generada, imágenes dibujadas). Así no hay dudas de derechos y tenemos voz y fondo por separado. Con videos de clientes con el audio mezclado hará falta separar voz y fondo (Demucs); está en PENDIENTES.
2. **Whisper "small" local con vocabulario del glosario.** Corre en CPU sin costo. En la primera pasada oyó "SLOOKUP" en vez de XLOOKUP (`verificacion/review-sin-vocabulario.json`). Darle el glosario mejoró la traducción propuesta (BUSCARX), pero el texto en inglés siguió diciendo SLOOKUP. Por eso la pantalla de revisión deja corregir también el inglés: el error del reconocimiento se arregla a la vista de una persona y no se esconde.
3. **Dos traducciones a la vista.** "Cruda" (lo que haría un auto-doblaje: sin glosario ni límite) y "propuesta" (glosario, tono, máximo de caracteres por frase). El revisor ve ambas y decide.
4. **Presupuesto de 15 caracteres por segundo** para que la frase quepa en su hueco; si aun así no cabe, se acelera hasta 1,15× (más rápido suena apurado) y se marca.
5. **Piper es_MX-ald-medium**: voz masculina abierta, gratuita y local, como el narrador original (hombre). No es clonación: no imita a nadie.
6. **Volumen en dos pasadas** (medir y luego normalizar en lineal) para caer en -14 LUFS sin bombeo.
7. **Sincronía medida por energía en la pista de voz aislada.** Whisper sobre el español daba 190 ms de mediana porque sus marcas por palabra tienen un margen propio; el inicio real de la voz se mide mejor por energía (prueba técnica: máximo 50 ms). Whisper queda como comprobación independiente y su texto reconocido se guarda.
8. **Revisión local (127.0.0.1)** con servidor de la biblioteca estándar: los textos de clientes no salen de la computadora durante la revisión.
9. **La aprobación es solo de Jeremy.** Ni Claude ni Muse aprueban frases.
