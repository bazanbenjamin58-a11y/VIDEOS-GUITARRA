---
name: videos-animados
description: Hace videos animados de verdad (monitos de palitos, diagramas, presentador de papel, 3D y mundo de cubos), con voz, subtítulos karaoke, música y efectos, todo en la computadora y sin pagar créditos. Úsala cuando la persona pida "haz un video de palitos", "un video estilo X", "un monito de palitos explicando…", Shorts, Reels o TikToks de 30 s a 2 min, videos largos para YouTube, en vertical u horizontal, con su propia voz, o hacer muchos videos en lote a partir de una lista de temas. También para elegir estilo, revisar un video terminado, hacer la miniatura o escribir título y descripción.
---

# Videos animados (21 estilos + motor de producción)

Animación real, cuadro por cuadro, hecha con Python en la computadora de la persona. Nada de imágenes quietas con zoom: en todo momento algo se mueve.
Habla siempre en español sencillo; la persona puede no saber nada de programación. Explica qué vas a hacer, hazlo tú, y enséñale el resultado.

## 0. Antes de empezar (una sola vez)
- Comprueba: `python --version` (3.11 o más nuevo; en Windows puede ser `py`) y
  `python -c "import numpy, PIL, cv2, imageio_ffmpeg, edge_tts"`. Si falta algo, instala con `pip install -r requisitos.txt` (está en esta carpeta). Pide permiso antes de instalar.
- Estilos 3D (16–21): necesitan Blender (gratis, blender.org). Si no está, ofrece un estilo 2D o explica cómo instalarlo.
- Carpeta de trabajo: `~/VideosAnimados` (o la que diga la variable `VIDEOS_ANIMADOS`). Ahí quedan `listos/` (videos terminados), `trabajo/` (temporales), `episodios/` (guiones del motor de producción) y, si la persona quiere, `mi_voz.wav` + `mi_voz.txt`. Nunca escribas dentro de la carpeta de la skill.
- Ajustes por variable de entorno (todo en `motores/ajustes.py`): `FORMATO=horizontal` (1920x1080; por defecto vertical 1080x1920), `VOZ=sistema|mia|auto`, `VIDEOS_ANIMADOS=<carpeta>`.

## 1. Catálogo de estilos
Para enseñar un estilo, haz su muestra de 10 s (sección 3) y muéstrasela antes de producir.

| # | Estilo | Motor | Sirve para |
|---|---|---|---|
| 01 | Monito de palitos clásico | 2D `estilos/e01.py` | explicar algo simple, datos curiosos |
| 02 | Palito blanco y negro | 2D e02 | temas serios, errores que cuestan caro |
| 03 | Palito pop moderno | 2D e03 (y motor de producción, sección 4) | tutoriales paso a paso, trucos caseros |
| 04 | Palito cavernas | 2D e04 | historia antigua con humor |
| 05 | Palito acogedor | 2D e05 | hogar, cocina, manualidades |
| 06 | Palito histórico | 2D e06 | relatos del pasado, "así lo hacían antes" |
| 07 | Palito ámbar noir | 2D e07 | misterio, historias de suspenso |
| 08 | Palito trazo mínimo | 2D e08 | ideas rápidas, minimalista |
| 09 | Palito a mano coloreado | 2D e09 | tono tierno, infantil, consejos |
| 10 | Palito TV retro | 2D e10 | nostalgia, "anuncio de antes" |
| 11 | Palito supervivencia | 2D e11 | preparación, reglas y emergencias |
| 12 | Palito presentador | 2D e12 | tutoriales con narrador y listas |
| 13 | Palito meme | 2D e13 | humor viral, "error clásico" |
| 14 | Diagrama vivo | 2D e14 | procesos, números, comparaciones |
| 15 | Presentador de papel | 2D e15 | tutoriales tipo recortes de papel |
| 16 | Animado 3D | 3D `escena_16.py` | explicadores 3D tiernos (corte de un lugar) |
| 17 | ¿Y si…? 3D | 3D escena_17 | preguntas hipotéticas |
| 18 | Terror de bloques | 3D escena_18 | suspenso con cubos |
| 19 | Avatar de bloques ¿Y si…? | 3D escena_19 | hipotéticos con personaje de bloques |
| 20 | Mundo de cubos | 3D escena_20 | mundo de cubos, noticias, "¿y si…?" |
| 21 | Ruta 3D | 3D escena_21 | rutas, recorridos, mapas, procesos en orden |

Si no saben cuál elegir: tutorial → 03 o 12; dato curioso → 01 o 14; historia → 06 o 07; humor → 13; 3D → 16 o 20.
Nunca copies personajes, nombres, logos ni marcas de juegos, series o empresas reales (en cubos: personaje propio, sin nombres de juegos en pantalla ni en títulos).

## 2. Cómo produces un video (siempre este orden)
1. **Guion**: pregunta tema, duración, formato (vertical/horizontal) y estilo si no lo dijeron. Escribe un guion hablado: gancho en la primera frase, datos reales y concretos, cierre con pregunta. Medida: ~150 palabras por minuto (30 s ≈ 75, 1 min ≈ 150, 2 min ≈ 300–330). Enséñalo y espera el "sí" antes de renderizar.
2. **Voz**: gratuita (edge-tts, voces `es-MX-JorgeNeural`, `es-MX-DaliaNeural`, `es-US-AlonsoNeural`, `es-CO-SalomeNeural`… necesita internet) o **su propia voz** clonada con OmniVoice si existe `mi_voz.wav` + `mi_voz.txt` (ver `voz/COMO_CLONAR_TU_VOZ.md`). Solo su voz o una con permiso escrito.
3. **Escenas**: cada escena se dibuja en función del tiempo y se engancha a palabras de la voz (cuando dice "agua", aparece el agua). Planea una escena nueva cada 3–8 s.
4. **Fotos de prueba** antes del render completo; míralas tú (lee las imágenes) y corrige.
5. **Render** del video completo.
6. **Revisión** (sección 6). Solo entonces dile que está listo.
7. **Texto para publicar**: guarda junto al mp4 un `.txt` con TÍTULO (y 2 alternativas), DESCRIPCIÓN y ETIQUETAS.

## 3. Estilos 2D (01–15): `motores/estilos_2d/`
- Muestra de 10 s: `python motores/estilos_2d/palitos.py 03` → `listos/03 Palito pop moderno.mp4`.
- Fotos de prueba sin video: `SOLO="1.5,4,8" python motores/estilos_2d/palitos.py <estilo o archivo>` (en Windows PowerShell: `$env:SOLO="1.5,4,8"`), quedan en `trabajo/estilos_2d/test_*.png`.
- **Video propio**: copia `motores/estilos_2d/estilos/eNN.py` a `~/VideosAnimados/proyectos/<nombre>/video.py`, cambia `CFG["texto"]`, `nombre`, y pon `max_voz` (segundos de voz que permites; si no, la voz se acelera para caber en 10 s) y `max_dur`. Reescribe `setup/frame/audio` para el nuevo guion: los tiempos salen de `ctx.wt("palabra")`, que falla si la palabra no está en el texto. Luego `python motores/estilos_2d/palitos.py ~/VideosAnimados/proyectos/<nombre>/video.py`.
- API del archivo de estilo: `CFG`, `setup(ctx)`, `frame(ctx, t) -> (lienzo 2x, cámara)`, `post(ctx, t, img)` opcional, `audio(ctx) -> (música, [(t, sonido, volumen)])`. Herramientas en `palitos.py`: `Pen`, `Figura` (monito con poses `GESTOS`, `walk`, boca según la voz `ctx.mouth(t)`), `pop/ramp/smooth`, `sfx(...)`, `pad/seq/drums` (música sintetizada), `Subs` (karaoke).

## 4. Motor de producción "Palito pop" (videos de ~2 min): `motores/palito_pop/`
Es el motor probado para videos de 1:45–2:10 por escenas (ejemplos completos en `ejemplos/ep01–ep04`).
1. Guion en `~/VideosAnimados/episodios/epNN_lineas.json`: `{"name": "...", "voz": "es-MX-JorgeNeural", "rate": "+8%", "voz_speed": 1.0, "lines": [{"text": "Frase con *palabra clave*.", "pausa": 0.3}, ...]}` (las `*palabras*` salen resaltadas en los subtítulos). Estructura: gancho, materiales, pasos numerados con medidas reales, error más común, repaso, pregunta final (≈310–340 palabras).
2. Episodio en `~/VideosAnimados/episodios/epNN.py` (copia la forma de `ejemplos/ep01.py`): `TITULO`, `PASOS`, `ESCENAS = [(linea_inicial, funcion, opciones)]`; cada escena `fn(S, t)` dibuja el cuadro completo; `S.w('palabra', n)` = momento en que se dice; `S.cam` cámara; `S.post` tarjetas; `fxr(t, 'pop')` sonidos. Personaje: `Monito()`.
3. `python motores/palito_pop/hacer.py NN voz` → `hacer.py NN seco` (valida palabras y lista escenas) → `hacer.py NN esc I 6` (6 fotos de la escena I; míralas) → `hacer.py NN render 3` (3 procesos en paralelo) → `listos/NN TITULO/NN TITULO.mp4`.
Prueba rápida del motor: `hacer.py 01 voz` y `hacer.py 01 render 3` hacen el ejemplo del lavamanos (unos minutos).

## 5. Estilos 3D (16–21): `motores/estilos_3d/`
- Muestra: `python motores/estilos_3d/hacer3d.py 16` (voz → Blender → subtítulos y música → `listos/`). Rápido para revisar: `--prueba` (3 fotos en `trabajo/estilos_3d/<nombre>/NN/stills/post_*.jpg`).
- Video propio: `guion.json` (`{"texto": "...", "voz": "es-MX-DaliaNeural", "rate": "+10%"}`) + copia adaptada de `escena_NN.py` (los momentos salen de las palabras del guion, `WT["palabra"]`): `python motores/estilos_3d/hacer3d.py 17 --nombre "Mi video" --guion guion.json --escena mi_escena.py`. Subtítulos/colores por estilo en `post.py` (`ESTILOS`).
- Renderizar en 3D tarda (de varios minutos a más de una hora para videos largos). Avisa antes; usa `--samples 12` para ir más rápido.

## 6. Reglas de calidad (obligatorias)
- **Movimiento constante**: nada quieto más de 2,5 s; cámara que respira, personajes que gesticulan, cosas que aparecen con rebote. Nada de diapositivas.
- **Voz por encima de todo**: voz a −18 dB RMS; música y efectos 18–20 dB por debajo; final ≈ −16 LUFS (los motores ya lo hacen, comprueba la línea `AUDIO` / `FINAL`).
- **Sin ruido de fondo**: no uses camas de lluvia, viento, agua, estática o "whoosh" largos; molestan y parecen error.
- **Subtítulos** grandes, legibles y dentro de la zona segura (lejos de los bordes de abajo y la derecha en vertical).
- **Revisar antes de publicar**: `python motores/revisar.py "<video.mp4>" "<carpeta_revision>"` → mira `informe.txt`, `hoja.jpg` y las `tira_*.jpg` (lee las imágenes). Corrige toda alerta (imagen quieta, negros, silencios, volumen) y vuelve a revisar. Nunca subas nada a redes por la persona sin su "sí" explícito.
- Una sola cosa pesada a la vez (un render o una voz clonada). En Mac usa `caffeinate -i` delante para que no se duerma.

## 7. Videos en lote
1. Pide la lista de temas (o propónla) y guárdala en `~/VideosAnimados/lote/temas.txt`, uno por línea; acuerda estilo, duración y formato para todos.
2. Escribe TODOS los guiones primero y enséñalos juntos para un solo "sí".
3. Produce uno tras otro (nunca en paralelo): voz → fotos de prueba → render → revisión → `.txt` de publicación. Anota el avance en `~/VideosAnimados/lote/avance.txt` (hecho / falló y por qué) para poder seguir si se corta.
4. Al final, entrega la lista de videos listos con su duración y cualquier cosa que haya que mirar.

## 8. Vertical u horizontal
- Vertical 1080x1920 (Shorts, Reels, TikTok) es el diseño original de los 21 estilos y del motor de producción.
- Horizontal 1920x1080 (YouTube largo): ejecuta con `FORMATO=horizontal` (PowerShell: `$env:FORMATO="horizontal"`). El motor ya saca 1920x1080, pero las escenas de muestra están compuestas para vertical: al hacer un video horizontal, adapta posiciones, tamaños y la línea del suelo al nuevo ancho (usa `W` y `H`, no números fijos) y revisa con fotos de prueba antes del render.

## 9. Miniatura, título y descripción
- Miniatura (solo para videos horizontales largos): saca un cuadro llamativo con fotos de prueba, agrégale con Pillow 3–5 palabras grandes con borde grueso y alto contraste, 1280x720, guárdala como `miniatura.jpg` junto al video. Enséñala.
- Título: corto (≤ 60 caracteres), con la promesa o la pregunta del video, sin clickbait falso. Descripción: 2–3 líneas de resumen + puntos clave + pregunta para comentarios + 3–5 hashtags. Guarda todo en el `.txt` junto al video.
