---
title: "Doblaje inglés a español para cursos y YouTube | Jeiperd"
description: "Doblaje de inglés a español para cursos: borrador con IA, cada frase revisada por un nativo, pista para YouTube y subtítulos. Pide una muestra de 60 s."
url: "https://pp05-doblaje-en-es.vercel.app/"
lang: "es"
updated: "2026-12-04"
---

## Escucha la diferencia

El mismo tutorial de 61 segundos en tres versiones. El video y el canal son una demo hecha aquí, con voz sintética, para no usar contenido ajeno.

### Original en inglés

Narrador sintético de Windows. Canal ficticio “Spreadsheet Shortcuts”.

### IA sin revisar

Traducción automática directa, como un auto-doblaje. Sin glosario ni límite de tiempo.

### Revisado y aprobado

Glosario del cliente, ajuste al tiempo y 15 de 15 piezas aprobadas por Jeremy.

## Lo que la revisión corrigió

Detectado con reglas sobre los textos reales, no a ojo.

| # | Inglés | IA sin revisar | Problema | Versión final |
| 1 | Hi, welcome back to Spreadsheet Shortcuts. | Hola, bienvenido de nuevo a Atajos de Hojas de Cálculo. | tradujo el nombre del canal; no cabe en el tiempo | Hola, bienvenido de nuevo a Spreadsheet Shortcuts. |
| 2 | Today we're replacing VLOOKUP with XLOOKUP in under a minute. | Hoy vamos a reemplazar BUSCARV por SLOOKUP en menos de un minuto. | nombre de función que no existe en Excel en español | Hoy cambiamos BUSCARV por BUSCARX en menos de un minuto. |
| 3 | Say you have a list of product codes in column A and prices in column C. | Supongamos que tienes una lista de códigos de producto en la columna A y los precios en la columna C. | no cabe en el tiempo | Imagina una lista de códigos de producto en la columna A y precios en la C. |
| 4 | Click the cell where you want the price, type equals XLOOKUP, and open the parenthesis. | Haz clic en la celda donde quieres el precio, escribe igual SLOOKUP y abre el paréntesis. | nombre de función que no existe en Excel en español | Haz clic en la celda del precio, escribe igual BUSCARX y abre el paréntesis. |
| 10 | If the code doesn't exist, add a fourth argument like, quote, not found, quote, and you'll never see that ugly N-slash-A error again. | Si el código no existe, agrega un cuarto argumento como, comillas, no encontrado, comillas, y nunca más verás ese feo error N barra A. | nombre de error que no existe en Excel en español | Si el código no existe, agrega un cuarto argumento, como comillas, no encontrado, comillas, y nunca más verás ese feo error #N/D. |
| 11 | Pro tip, XLOOKUP works left to right and right to left, so your columns can be in any order. | Consejo profesional: SLOOKUP funciona de izquierda a derecha y de derecha a izquierda, así que tus columnas pueden estar en cualquier orden. | nombre de función que no existe en Excel en español; no cabe en el tiempo | Consejo: BUSCARX busca en ambas direcciones, así que tus columnas pueden ir en cualquier orden. |
| 12 | If this saved you time, subscribe, and I'll see you in the next workbook. | Si esto te ahorró tiempo, suscríbete, y nos vemos en el próximo libro de trabajo. | no cabe en el tiempo | Si te ahorré tiempo, suscríbete y nos vemos en el próximo libro. |

## Medido, no estimado

Cifras de verificacion/resultados.json, generadas por scripts/finish.py.

| Medición | Resultado | Meta |
| Volumen integrado de la pista | -14.0 LUFS | -14 ±1 |
| Desfase subtítulo ↔ voz (12 frases) | mediana 15 ms · máx. 38 ms | ≤ 150 ms |
| Piezas aprobadas por una persona antes de grabar | 15 / 15 | 100 % |
| Frases aceleradas para caber · revisada | 2 de 12 · 0 no caben | ≤ 1,15× |
| Frases aceleradas para caber · IA sin revisar | 6 de 12 · 2 no caben | — |

### Lo que todavía no está perfecto

- “#N/D” es difícil para la voz sintética: probé 14 formas de decirlo y solo “numeral, letra ene, barra, letra de” se entiende, a costa de acelerar esa frase 1,10×. En una entrega real lo grabaría con otra voz.
- El texto dibujado en el video sigue en inglés; se puede rehacer como extra.
- Al reconocer el audio en inglés, el sistema oyó “SLOOKUP” en vez de XLOOKUP. La traducción propuesta salió bien gracias al glosario; la transcripción en inglés se corrigió después a mano (el original queda en el registro).

## Cómo trabajo

- Me envías el video y firmamos el consentimiento de derechos y de voz.
- Armamos tu glosario: nombre del canal, productos, funciones y tono.
- La IA transcribe y propone la traducción ajustada al tiempo de cada frase.
- Reviso y apruebo cada frase. Sin el 100 % aprobado, el sistema no graba.
- Recibes la pista para YouTube, subtítulos SRT/VTT y título, descripción y miniatura en español.

Solo de inglés a español. Nunca clono una voz sin permiso escrito del dueño, y nunca doblo contenido sin derechos.

### Precio

Desde US$5 por minuto de video, o paquetes mensuales desde US$300. La muestra de 60 segundos es gratis.

[Agenda 15 minutos](https://cal.com/viralclip-studio/15min)

Plantillas: [consentimiento de voz y derechos](https://github.com/lopezyjeremy321-gif/pp05-doblaje-en-es/blob/main/docs/PLANTILLA-CONSENTIMIENTO-VOZ.md) · [glosario por cliente](https://github.com/lopezyjeremy321-gif/pp05-doblaje-en-es/blob/main/docs/PLANTILLA-GLOSARIO.yaml) · [código en GitHub](https://github.com/lopezyjeremy321-gif/pp05-doblaje-en-es)

## Preguntas frecuentes

### ¿Cuánto cuesta doblar un video de YouTube del inglés al español con revisión nativa?

Desde US$5 por minuto de video, o paquetes mensuales desde US$300. La muestra de 60 segundos es gratis.

### ¿Qué recibo exactamente cuando doblas mi curso en inglés al español?

La pista de audio lista para la función multilenguaje de YouTube, subtítulos SRT/VTT y título, descripción y miniatura en español. El texto dibujado dentro del video sigue en inglés, aunque se puede rehacer como extra.

### ¿En qué se diferencia de usar el doblaje automático con IA sin revisión?

Un hispanohablante nativo revisa cada frase y sin el 100 % aprobado el sistema no graba. En la demo, la IA sin revisar tradujo el nombre del canal, puso funciones de Excel que no existen en español y dejó 2 de 12 frases sin caber en el tiempo; la versión revisada, 0.

### ¿Qué necesito enviarte para empezar el doblaje de mi canal?

El video, el consentimiento de derechos y de voz firmado, y los datos para armar tu glosario: nombre del canal, productos, funciones y tono.

### ¿Puedes clonar mi voz o doblar videos de otros canales?

Nunca clono una voz sin permiso escrito del dueño y nunca doblo contenido sin derechos. Por eso el primer paso es firmar el consentimiento de derechos y de voz.

### ¿Haces doblaje a otros idiomas además del español?

No, solo de inglés a español.

### ¿Necesito abrir un canal aparte en español para doblar mis videos de YouTube?

No necesariamente. La pista que entrego está pensada para la función de audio multilenguaje de YouTube, que añade el español como otro idioma del mismo video, si tu canal tiene esa función disponible.

### ¿A qué volumen queda la pista doblada y qué significa -14 LUFS?

La pista se normaliza a -14 LUFS integrados en dos pasadas; en la demo midió -14,0. LUFS mide el volumen percibido, y -14 es un objetivo habitual para que la pista no suene ni más baja ni más alta que el original.

### ¿Los subtítulos en español quedan sincronizados con la voz doblada?

Sí. En la demo, el desfase entre subtítulo y voz en las 12 frases tuvo una mediana de 15 ms y un máximo de 38 ms, con una meta de 150 ms o menos.

### ¿Qué es el glosario del cliente y para qué sirve en un doblaje?

Es la lista de cómo va cada término: qué no se traduce, como el nombre del canal, y cómo se llaman las funciones en español. En la demo, la versión revisada dijo bien 5 de 5 términos del glosario y la IA sin revisar, 2 de 5.

### ¿Por qué la IA traduce mal los nombres de funciones de Excel al doblar un tutorial?

Porque traduce palabra por palabra y puede inventar nombres que no existen, como SLOOKUP. En Excel en español XLOOKUP es BUSCARX y VLOOKUP es BUSCARV, y el glosario fija esos nombres antes de la revisión.

### ¿Qué pasa si una frase en español es más larga que la original en inglés?

Se reescribe más corta para que quepa, con una meta de unos 15 caracteres por segundo, y la voz solo se acelera hasta 1,15×. En la demo, la versión revisada aceleró 2 de 12 frases y ninguna se pasó del tiempo.

### ¿Por qué al doblar del inglés al español no basta con acelerar la voz?

El español suele necesitar más sílabas para decir lo mismo, y acelerar mucho suena forzado. Por eso la traducción propuesta ya se ajusta al tiempo de cada frase y el revisor acorta donde hace falta.

### ¿Qué voz se usa en el doblaje: sintética o clonada?

En la demo se usó Piper es_MX-ald-medium, una voz abierta que no imita a nadie. El consentimiento te deja elegir entre voz sintética de catálogo o una clonada de tu voz, esta última solo con tu permiso escrito.

### ¿Qué pasa con mi voz clonada si después retiro el permiso?

Puedes retirarlo por escrito cuando quieras; desde ese día no se crean audios nuevos y el modelo de voz se borra en 7 días. La clonación solo se usa para los videos y el cliente indicados.

### ¿Puedo pedir el doblaje en español de España o con voz femenina?

El glosario ya recoge la variante y el tipo de hablante, pero la demo usa español latino neutro con una voz de México. Ofrecer español de España y voz femenina según el hablante figura como pendiente.

### ¿Cómo funciona la revisión del doblaje frase por frase?

Una pantalla muestra por frase el audio original, el inglés editable, la traducción cruda, la propuesta, el español final y un contador de caracteres que caben. Si se edita una frase ya aprobada, pierde su aprobación.

### ¿Recibo prueba de que una persona revisó cada frase del doblaje?

Sí. Recibes el registro de aprobaciones, con quién aprobó cada pieza y cuándo.

### ¿Quién revisa la traducción antes de grabar el doblaje?

Jeremy, hispanohablante nativo. En la demo aprobó las 15 piezas: las 12 frases, el título, la descripción y el texto de la miniatura.

### ¿Qué pasa si el reconocimiento de voz entiende mal una palabra en inglés?

Se corrige a mano. En la demo oyó SLOOKUP en vez de XLOOKUP; la traducción salió bien gracias al glosario, y la transcripción se corrigió después dejando el texto original en el registro.

### ¿Necesito enviar la voz y la música por separado para el doblaje?

Ayuda mucho: el video de la demo ya traía voz y fondo por separado. La separación automática de voz y fondo para videos con audio mezclado está pendiente.

### ¿El título y la descripción en español también pasan por revisión?

Sí, cuentan como piezas aparte que también se aprueban. En la demo la descripción tuvo una edición, de #N/A a #N/D, y se volvió a aprobar antes de grabar.

### ¿El tutorial de Excel de la demo es de un canal real?

No. El tutorial y el canal Spreadsheet Shortcuts son ficticios y se hicieron aquí, con voz sintética, música generada e imágenes dibujadas, para no usar contenido ajeno.

### ¿Por qué #N/D suena raro en la voz sintética de la demo?

Es difícil de leer para una voz sintética: de 14 formas probadas, solo numeral, letra ene, barra, letra de se entiende, y obliga a acelerar esa frase 1,10×. En una entrega real lo grabaría con otra voz.

### ¿Cómo se evita que la voz pronuncie mal un término como BUSCARX?

El glosario tiene una tabla de pronunciación que cambia solo lo que dice la voz, por ejemplo buscar equis; los subtítulos conservan la forma escrita aprobada.

### ¿Sirve este doblaje para cursos técnicos y tutoriales de software?

Sí, es el caso de la demo: un tutorial de Excel. El glosario está pensado justo para nombres de funciones, menús, productos y términos técnicos tal como aparecen en el programa en español.

### ¿Vale la pena doblar mi curso al español si ya tiene subtítulos?

Los subtítulos sirven a quien quiere leer; una pista en español permite seguir el curso solo escuchando. No prometo suscriptores, vistas ni ingresos: eso depende de tu contenido y tu audiencia.

### ¿Publicas tú la pista doblada en mi canal de YouTube?

No. Tú decides si publicas la pista y dónde; yo no publico nada en tus cuentas.

### ¿Qué pasa con mis videos y archivos cuando termina el doblaje?

Se guardan solo mientras dura el trabajo y se borran a los 30 días de la entrega, salvo que pidas otra cosa.

### ¿Cuánto costaría doblar un curso de dos horas del inglés al español?

A partir de US$5 por minuto, un curso de 120 minutos parte de US$600. El precio final, el alcance y el plazo se fijan en una propuesta escrita antes de empezar.

### ¿Qué herramientas de IA usa el sistema de doblaje?

Whisper small en local para transcribir el inglés, Claude para proponer la traducción con tu glosario y tu tono, y Piper para la voz en español. Ninguna frase se graba sin aprobación humana.

### ¿El audio de mi video se sube a algún servicio de IA?

La transcripción se hace en local con Whisper. El texto en inglés sí se envía a Claude para proponer la traducción, y la voz en español se genera en local con Piper.

### ¿Qué diferencia hay entre la traducción cruda y la propuesta?

La cruda es la traducción automática directa, sin glosario ni límite de tiempo, como un auto-doblaje. La propuesta usa tu glosario, tu tono y unos 15 caracteres por segundo, y es la que revisa una persona.

### ¿El código del sistema de doblaje es abierto?

Sí, está publicado en GitHub con licencia MIT, junto con las plantillas de consentimiento y de glosario.

### ¿Puedo elegir si el doblaje me trata de tú o de usted?

Sí. El tono va en tu glosario, por ejemplo cercano con tuteo o formal con usted, y la traducción propuesta lo sigue antes de la revisión.

### ¿Cómo se midió la sincronía entre subtítulos y voz en la demo?

Se midió el inicio de cada frase por la energía del audio, con una mediana de 15 ms. Como comprobación independiente se midió también con Whisper: mediana de 220 ms, dentro del margen propio de Whisper de unos 200 ms.

### ¿Qué pasa si quiero cambiar una frase que ya estaba aprobada?

Al editarla pierde su aprobación, y el sistema no graba hasta que se vuelva a aprobar.

### ¿Necesito un abogado para firmar el consentimiento de voz y derechos?

La plantilla no es asesoría legal; lo recomendable es que la revise un abogado de tu jurisdicción antes de usarla.

### ¿Qué pasa si mi curso usa música o imágenes de terceros?

En el consentimiento declaras que eres dueño de los videos o tienes permiso escrito para autorizar versiones traducidas, incluidas la música y las imágenes. Sin esos derechos no se dobla.

### ¿Puedo cancelar un paquete mensual de doblaje?

Sí, los planes mensuales se cancelan con 30 días de aviso y no se reembolsan los meses ya cursados. Si cancelas un trabajo antes de empezar, se devuelve lo pagado menos las comisiones del procesador.

### ¿Cómo agendo una llamada y en qué zona horaria trabajas?

Agenda 15 minutos desde la página o escribe a jeremy@jeiperdservices.com. Trabajo desde la República Dominicana, UTC-4.

### ¿De quién es la pista doblada una vez entregada?

Al pagar por completo, los entregables hechos para ti son tuyos. Las herramientas y métodos propios siguen siendo míos, y el código abierto mantiene su licencia.

### ¿Sirve para una academia online con muchos cursos en inglés?

Sí, el servicio es para creadores y academias en inglés que quieren audiencia hispana. Para volumen hay paquetes mensuales desde US$300.

### ¿Cómo sé si la traducción revisada suena natural antes de contratar?

En la página puedes escuchar el mismo tutorial en tres versiones: el original en inglés, la IA sin revisar y la versión revisada y aprobada.

### ¿Qué errores típicos comete un auto-doblaje con IA en un tutorial?

En la demo: traducir el nombre del canal, inventar nombres de funciones, decir mal el nombre de un error de Excel y dejar frases demasiado largas para su tiempo. Todos se detectaron con reglas sobre los textos, no a ojo.

### ¿La voz doblada se mezcla con la música original del video?

Sí. La voz en español se mezcla con el fondo original y recibes la pista de audio aparte en m4a; el sistema también genera el video doblado completo.

### ¿Cuántas piezas se revisan en un video corto?

En la demo de 61 segundos fueron 15: las 12 frases más el título, la descripción y el texto de la miniatura.

### ¿Qué pruebas automáticas tiene el sistema de doblaje?

Catorce pruebas que cubren el candado de aprobación, la bitácora, la pronunciación, el contraste de la página y los archivos SRT y VTT.

### ¿Cómo se paga el doblaje?

Los precios están en dólares estadounidenses y los pagos en línea los procesa Creem como comerciante registrado. Si un trabajo pide depósito, el resto se paga a la entrega.

### ¿El doblaje cambia la duración o el montaje de mi video?

No. Cada frase en español se ajusta al hueco que ocupa en el original, así que el video doblado sigue el mismo montaje.
