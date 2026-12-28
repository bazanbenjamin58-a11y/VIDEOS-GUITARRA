# Serie "Curiosidades de guitarra": videos animados verticales

Shorts 9:16 (1080x1920) de 20-25 s, en español rioplatense, para Instagram, Facebook y TikTok. El usuario los pide
muchas veces desde el celular: **entregá el video terminado** (MP4 + .txt) sin pasos intermedios, con
respuestas cortas. Consultá solo si falta un dato que solo él tiene.

## Cómo se hace un video

0. **Antes de elegir un tema, leé `TEMAS_HECHOS.md`** y descartá todo tema o persona que ya esté, también de la serie
   vieja (pedido del usuario 2026-12-23). Al terminar, sumá el tema a esa lista.
1. Instalá dependencias si faltan: `pip install -r requisitos.txt`.
2. Copiá un video parecido como base (por ejemplo `proyectos/48/video.py` o `proyectos/13/video.py`) a
   `proyectos/NN/video.py` y cambiá `CFG` (num, nombre, texto) y `SPEC`.
3. Prueba rápida: `SOLO="0.5,3,6,9,12,15,18,21" herramientas/render.sh NN`, luego
   `python3 herramientas/hoja.py NN hojaNN.jpg`, y mirá la hoja. Revisá que nada se pise ni se corte.
4. Video final: `herramientas/render.sh NN`. Sale en `listos/NN nombre.mp4`.
5. Control: `python3 skill/videos-animados/motores/revisar.py "listos/NN nombre.mp4" revNN.jpg`. No tiene que
   dar alertas de imagen quieta, negros ni silencios.
6. Escribí `listos/NN nombre.txt` con el mismo formato que los otros: TÍTULO, 2 alternativas,
   DESCRIPCIÓN, hashtags y la línea de crédito de música.
7. Commit y push (MP4, txt, proyecto y `trabajo/estilos_2d/gemini_*.pcm`, que es la caché de voz). Mandale
   al usuario el MP4 y el txt por el chat.

## Formato (aprobado por el usuario, desde el #48 y en todos los huecos)

Está en `proyectos/formato36.py`, y `F.modulo(SPEC, TT, ...)` arma todo:
- Pregunta gancho grande en pantalla desde el cuadro 0 (`gancho`, que se va en `gancho_hasta`).
- Golpe de "¡ERROR!" (`error`): sello rojo, flash, sacudida y golpe de sonido. El guion dice "¡Error!".
- Tarjetas blancas con íconos o dibujos propios. La cámara da un golpe de zoom en cada tarjeta.
- Cierre "Mandáselo a ese amigo que…" (`cta_card`).
- Loop: el último segundo vuelve el primer fondo, la pose y la pregunta, para que empalme al repetirse.
- Barra fija arriba: "CURIOSIDADES DE GUITARRA #NN".
- Guion: 55-70 palabras. Si la voz pasa de `max_voz`, el motor la acelera; acortá el texto antes que
  dejarlo a más de +12 %.

## Variantes de estética y música (desde el #50)
- `SPEC["musica"]`: "pop" (la de siempre, por defecto), "rock", "blues" o "lofi" (en `comun.MUSICA`).
- `SPEC["tema"]`: colores de barra (`barra`, `num`, `num_txt`), `gancho_borde`, tarjeta (`card`, `borde`,
  `tinta`, `acento`) y `estilo`: "blanca", "neon", "cuaderno" o "pizarra".
- `SPEC["sello"] = (texto, color)` cambia el "¡ERROR!" (p. ej. "¡VERDAD!"); `sello_sfx` su sonido; `error=None`
  lo saca.
- `SPEC["acabado"] = True` (desde el #53, aprobado por el usuario): volumen en personaje y tarjetas, fondo
  apenas desenfocado, viñeta y grano fino (los subtítulos y la barra quedan sin grano).
- Exportación en alta calidad para que el acabado sobreviva a la compresión de Instagram: H.264 CRF 17,
  preset fast, hasta 16 Mbps, audio AAC estéreo 44,1 kHz (en `palitos.py`; se cambia con `X264` y `CRF`).
- `proyectos/rapido.py` (desde el 2026-12-24): arma cada cuadro con OpenCV (`pip install opencv-python-headless`). Mismo aspecto, y el video
  sale en menos de 2 minutos en vez de 10. Sin OpenCV, o con `LENTO=1`, usa el camino viejo.
- Secciones: #50 "Mito o verdad" (rock, neón), #51 "Historia en 20 segundos" (blues, cuaderno), #52 "Top 3"
  (lo-fi, pizarrón).

## Fórmula nueva (desde el #54, por métricas de Instagram del 2026-12-18)
Los reels nuevos no pasaban el lote de prueba de Instagram (≈1.100-1.400 vistas): skip en 3 s subió de ~31 % a ~38 %
y la visualización media bajó de ~14 s a ~11 s. Desde el #54:
- Guion de 38-48 palabras (15-17 s de voz): `max_voz=17.0`, `max_dur=19.0`.
- Gancho afirmativo con algo en juego (plata, un famoso con giro, la vida del principiante). Nada de "¿X? Error".
- `heroe(draw, b)`: tarjeta grande visible desde el cuadro 0, abajo de la pregunta y al lado del personaje.
- Cierre con `pregunta_card(a, l1, l2)` ("COMENTÁ" + pregunta) en vez de "Mandáselo a ese amigo".
- Caption: título + dato + una pregunta para comentar.
- Cola: intercalar nuevos con los viejos pendientes; nunca publicar en tanda el mismo día.
- Ritmo de voz: `gemini_voz.py` descarta tomas fuera de 0,22-0,50 s por palabra (los modelos 3.8 a veces leen el doble
  de lento) y reintenta; el 3.1 va primero. `render.sh` muestra solo las últimas 3 líneas del log.
- Voz enérgica (desde el #58, pedido del usuario): `CFG(estilo_voz="energica", rate="+0%")`. `gemini_voz.py` le
  antepone a Gemini una indicación de estilo (narrador entusiasta, ritmo rápido, énfasis). Guion que le hable
  directo al que mira ("¿Sabías que…?", "¡…!") y cierre con pregunta.

## Videos de práctica y fondos variados (desde el #110, pedido del usuario 2026-12-22: "que no sea tan repetitivo")
- `proyectos/practica.py`: `spec(...)` arma el SPEC, y `diagrama` / `mastil` dibujan acordes y mástil. Base: `proyectos/110/video.py`.
- `SPEC["vivo"]` mueve el fondo despacio; `transicion`: "barrido", "circulo", "persiana" o "fundido"; `ambiente`:
  "luces", "notas" u "hojas"; `lado="der"` pone al personaje a la derecha (espejado).
- Fondos 58-71 dibujados: terraza, fogón, playa, lago, estudio, synthwave, pared de amplis, dentro de la guitarra,
  diapasón, plaza, explosión, pampa, calle de colores, aula. En cada tanda, que cada video abra con un fondo distinto,
  alternar lado y transición, y sumar escenas nuevas. Fondos 72-77 (2026-12-23): chimenea, salón de baile, lago con muelle, fábrica,
  ciudad africana al amanecer, cochera.
- `practica.spec` sirve también para historias (#144-#150). Las palabras clave buscan por comienzo: para "iglesia" cuando
  antes dice "iglesias", usar `('iglesia', 0, 'exact')`.

## "Tocalo en guitarra": canciones cristianas en el mástil (desde el #122, aprobado por el usuario 2026-12-22)
- Mástil en primer plano, sin personaje ni voz: la nota se ilumina cuando suena, tablatura o rasgueo abajo. Se intercalan con
  los videos de siempre. **Lo que le gusta al usuario: adoración actual, baladas en español y rock/pop cristiano** (himnos viejos,
  solo los muy conocidos; 124-127 quedaron guardados sin armar ni publicar). **Siempre canciones cristianas evangélicas**, famosas y viejitas, de todo estilo (rock, pop, baladas, góspel).
- **Tiene que sonar la melodía principal o el riff, para que se reconozca la canción** (pedido del usuario, 2026-12-22), sola o con
  acordes de fondo. No hacer más videos de solo acordes: 128-136 quedaron en la cola como `guardado_acordes` y no se publican.
- Motor: `proyectos/mastil_video.py` (imagen) y `proyectos/banda.py` (sonido). Cada video es un `CANCION` corto; copiá el 122
  (melodía) o el 128 (acordes). Video final: `python3 proyectos/NN/video.py` (1,5 min). Prueba: `SOLO="1,5,9" python3 proyectos/NN/video.py hoja.jpg`.
- Antes, si falta: `apt-get install -y fluidsynth musescore-general-soundfont` (sonidos grabados, licencia MIT).
- Guitarras: `proyectos/cuerdas.py` toca con grabaciones reales (Karoryfer, CC0; varias tomas y fuerzas por nota) que baja solo a
  `~/.cache/guitarras`. En estilo rock el acompañamiento todavía tapa parte de la melodía: revisarlo antes de usarlo.
- El usuario pidió que no suene robótico: fuerza y tiempo variables, vibrato, rasgueo cuerda por cuerda, tempo que afloja al final.
- Derechos: melodía completa solo de himnos en dominio público (autor muerto hace más de 70 años). De las canciones actuales,
  solo la progresión de acordes (verificada en dos fuentes), sin melodía, letra ni grabación.
- Variar `cuerpo` (color de la guitarra), `luces` y `estilo` en cada uno.
- **Formato pausado (2026-12-22):** al usuario tampoco le gustó la versión de acordes con voz (#130, "no me gusta para nada") y no quiere
  agregar la canción él en Instagram ("tiene que ser autónomo"). No hacer más. En la cola quedan solo 122 y 123.
- Lo cristiano actual (Hillsong, Way Maker, Barak, Miel San Marcos) entra como historia o dato contado por el personaje (#149, #150).

## Reglas
- Personaje: "vos", basado en el usuario (pelo corto oscuro, remera negra con cuello blanco y rayas,
  pantalón beige, Strato crema). Está en `proyectos/personajes.py`. No usar otro.
- Voz: **Charon** (masculina) por Gemini TTS. Los #31, #33 y #35 quedan con Kore: no rehacerlos.
- Datos verificables, sin cifras inventadas. No nombrar plataformas de venta como inseguras.
- Fondos: `fondos/fondo_NN_*.jpg` (vista general en `fondos/_hoja_de_fondos.jpg`). **No usar el 25 ni
  el 35**, que tienen personas dibujadas. Algunos útiles: 07-09 salas de ensayo, 10-12 y 44-46 talleres,
  14-16 y 29 livings y cuartos, 17-19 y 38-40 casas de música, 24 cuarto con lucecitas, 26-27 teatros,
  31-33 escenarios, 20 cuarto de noche, 21-22 cuartos vacíos.
- Música y efectos: los genera el motor (sin licencias de terceros).
- Fondos nuevos sin pagar plataformas (pedido del usuario 2026-12-18: combinar las dos cosas, "sobre todo creemos"):
  `python3 herramientas/fondos_nuevos.py [NN ...]` los genera en `fondos/`. Dibujados de cero: 51 Belén de noche,
  52 templo con candelabro, 53 desierto al atardecer, 54 calle navideña nevada. Variantes: 55 living navideño (del 14),
  56 casa de música de noche (del 17), 57 teatro dorado (del 26). Para sumar una escena, agregá una función al
  diccionario `FONDOS`. Priorizá escenas dibujadas nuevas para que la serie cambie de aspecto.
- Permisos: `.claude/settings.json` deja usar Higgsfield y Windsor sin pedir permiso (pedido del usuario 2026-12-18).
  Subir videos y publicar lo de la cola no necesita consulta. Gastar créditos o tocar anuncios y presupuestos, sí.

## Voz (Gemini TTS)
- La clave está guardada como secreto de red del entorno (header `x-goog-api-key`). No la pidas ni la
  escribas.
- El plan gratis da 10 pedidos por día por modelo (se renueva a las 05:00 de Argentina). `herramientas/gemini_voz.py` pasa solo a otro
  de los cuatro modelos (3.1-flash-tts-preview, 3.8-flash-tts, 2.5-flash-preview-tts, 3.8-flash-lite-tts) cuando uno da 429. La voz Charon es la misma.
- `herramientas/voz_lote.py 214 215 … 221` pide **ocho guiones en un solo pedido** y los separa solo (320 voces por día con el plan gratis). Necesita faster-whisper:
  `WHISPER_DIR=<modelos> <venv>/bin/python herramientas/voz_lote.py NN NN…`. Sale con 3 si no queda cupo y con 9 si alguno no se pudo separar. El audio entero
  queda en `trabajo/lotes/`: se vuelve a separar sin gastar cupo con `voz_lote.py trabajo/lotes/lote_A_B.pcm A B`. Si 3.1-flash rechaza un grupo ("SAFETY"), sigue solo con otro modelo.
- `herramientas/tanda/cola_voz.sh` pide todas las voces que faltan en grupos de ocho hasta que se acaba el cupo; `mide_voz.py` da duración y tono de cada una.
- El modelo *lite* lee en voz alta la indicación de estilo en inglés: `recorta_voz.py` la recorta si están `RECORTA_PY` y `WHISPER_DIR`.
- La voz se guarda en `trabajo/estilos_2d/gemini_*.pcm`. Si el texto no cambia, no se pide de nuevo.

## Fondos 3D de alta calidad (desde el #151, pedido del usuario 2026-12-23: "que se noten de muy buena calidad")
- Aprobados por el usuario ("perfecto y bello"). **Son los únicos que se usan desde el #166**, y cada tanda suma escenas nuevas.
- `herramientas/fondos3d.py` los modela y renderiza con Blender (gratis, luz y materiales reales). El encabezado del archivo dice cómo
  instalar `bpy` y cómo probar en chico. Final 1080x1920: de 2 a 12 minutos cada uno, de a uno por vez (usa todos los núcleos).
- Hechos (78 a 164): la lista está en `ESCENAS`, al final del archivo. Interiores, calles, ciudades, naturaleza, historia, espacio y fiestas.
- Para una escena nueva: función con piezas ya hechas (`guitarra`, `violin`, `ampli`, `bandoneon`, `acordeon`, `saxo`, `metronomo`, `silla`,
  `lampara`, `bombitas`, `fuego`, `piso_tablas`, `ladrillos`, `terreno`...), `camara()` al final y una línea en `ESCENAS`
  (`herramientas/tanda/mete.py` la agrega o la reemplaza sin romper el archivo). `une(...)` junta piezas en una malla y `copia(...)` la repite sin gastar memoria.
- **La cámara se mueve de verdad:** cada escena tiene su mapa de distancia en `fondos/prof/prof_NN.png` (lo hace `herramientas/tanda/prof.sh`). `rapido.Capas` separa el fondo en
  capas y las corre distinto (empuje de entrada `EMPUJE = 0.4`). `PLANO=1` lo apaga. Una escena sin mapa se ve plana: hacelo siempre.
- Las partículas dependen de la escena (nieve, hojas, luciérnagas, chispas, papelitos): tabla en `proyectos/comun.py`.
- Composición: `camara(-5.6, 1.45, 1.8, 71)`; a la profundidad y se ve hasta |x| = (y+5.6)*0.4. Abajo al centro queda libre para el personaje;
  guitarras a los costados (escala 1.42, y -1.75, x ±1.2). Luz de frente con `brillo=False` y madera oscura ("a0602a") para que no se queme.

## Hacer una tanda grande (desde el #166)
- `herramientas/tanda/` tiene los programas y los guiones de origen. Se copian a una carpeta de trabajo (`SC`). `cab.py` define `v(...)`: un video por llamada
  (guion, gancho de 3 renglones, fondos, poses, tarjetas y el dibujo). `arma.sh` escribe los `proyectos/NN/` y los textos.
- Orden: `valida.py` (palabras clave, orden de tarjetas, momentos `tt`) → `dib.py` (dibujos sin voz, `T=1.0,3.6` elige los segundos) → `cola_voz.sh` → `tj.sh nombre NN NN…` (hoja con 5
  cuadros de cada video, ya con voz y fondos) → `suma.py NN…` los aprueba → `render3.py` (el archivo `paralelo` dice cuántos a la vez: 4 en una máquina de 4 núcleos, unos 60-70 por hora; usa `fin2.sh`: renderiza, revisa y nivela a −15 LUFS) → `vis.sh` (hoja de lo terminado) →
  subir (`media_upload` de a 15-20 archivos por pedido) → `acomoda.py NN…` (nuevos al final, bíblicos separados) o `cola.py NN:posición` o `cambia.py NN` (cambia el link de uno que ya está en la cola) → `commitea.sh`.
- **El dibujo sigue a la voz.** Si cambia de estado (antes/después, paso 1-2-3, dos personajes), no lo dejes girar por reloj: `P.fase(t, TT, ("b", "c"))`, `P.paso(t, TT, "x")` o
  `P.tramo(...)` de `practica.py`, con los momentos en `tt={"x": "palabra o frase"}` al final de `v(...)`. Sin voz van rotando, para la vista previa.
- `CAPAS=<carpeta>` guarda las capas de cada fondo ya separadas (6,5 GB) y acelera mucho. Con Blender a la vez: `echo 0 > /proc/sys/kernel/sched_autogroup_enabled`, para que `nice` valga entre procesos.
- `busca.py "palabra|otra"` busca un tema en todos los guiones: correlo con cada tema y mirá lo que encuentra ANTES de escribir. `caps.py` arma los textos, `ver.py NN` muestra el guion, `ata.py` lo edita.
- Personas: `P.figura(...)` (brazos y codos en grados; devuelve las dos manos para apoyar el objeto ahí) y `P.lira(...)`. `P.suave` devuelve una curva cerrada. En `P.notas`, la altura menor va de 124 para abajo, si no tapan el título.
- `VIDEOS_ANIMADOS=<carpeta>` cambia dónde salen los videos (los de una tanda van fuera del repositorio). Un video tarda unos 3-5 minutos con el compositor `rapido.py`
  (se usa solo si el SPEC tiene `acabado=True` y `vivo=True`; `LENTO=1` usa el viejo).
- Guion de 38 a 53 palabras. Gancho: hasta 16 letras por renglón. La primera tarjeta arranca en la palabra `hasta` o después, y el sello (`err`) antes.
- Las palabras clave buscan por texto sin acentos y la primera aparición; `('palabra', n)` toma la número n y también sirven frases.
- Dibujos: colores sólidos con `P.lerp3` (nada transparente), `P.tit(..., m=)` limita el tamaño del título, todo entre x 26-454 e y 80-365. En `rojo` y `turquesa` hay
  un margen en x=30: títulos con m 37-40. Ayudas en `practica.py`: `nota`, `onda`, `corazon`, `pua`, `rayos`, `carita`, `monigote`, `teclado`, `libro`, `cartel`, `zapatilla`, `suave`...
- Paletas: azul, verde, naranja, pizarra, cian, violeta, oro, lima, rojo, turquesa, lacre. Música: folk, pop, rock, blues, lofi, vals, milonga, reggae, epica, bossa.
- Los MP4 desde el 186 no se guardan en GitHub (el repositorio ya pesa 4,6 GB): quedan en Higgsfield, con su link en `cola_publicacion.json`.
- No repetir temas ni personas: mirar siempre `TEMAS_HECHOS.md` (pedido del usuario 2026-12-23).

## Publicación (Instagram, página de Facebook y TikTok, automática 6 veces por día)
- `python3 herramientas/publica.py` muestra qué toca (vista previa); `... sale` arranca la pasada con los parámetros listos y anota "enviando"; `... marca instagram 117 facebook 117 tiktok 117` anota lo confirmado.
  Los dos últimos hacen commit y push solos.
- `python3 herramientas/tiktok_audio.py` compara el audio de lo publicado en TikTok con el nuestro (pedido del usuario: una vez salió con un sonido ajeno pegado) y muestra las vistas de los últimos.
- Topes por día (medidos el 2026-12-26, ver `ESTRATEGIA.md`): Facebook 6 reels y TikTok 3, este solo con la lista `TIKTOK` de `publica.py` (lo que ya funcionó en Instagram).
- `python3 herramientas/semana.py` arma las tablas de la revisión semanal con lo que devolvió Windsor en la sesión.
- El orden de la cola se cambia en `herramientas/tanda/orden.py` (vista previa sin argumentos, `aplicar` para guardar).
- **Carruseles e historias**: `herramientas/carruseles/`. `personaje_png.py CARPETA` saca al personaje con fondo transparente (`PERSONAJES=CARPETA` para lo demás). Cada ficha es un archivo de `fichas/`
  (día, texto, primer comentario y láminas con `alt`), con las piezas de `piezas.js`: `acorde`, `rasgueo`, `tab`, `junto`, `lab`, `pasos`, `tip`, `sello`. `node hace.js SALIDA id` la dibuja (1440x1800) y avisa si algo
  se sale; `revisa.py` arma la hoja para mirarla. `historias.js SALIDA` hace los "Acorde del día". Se suben a Higgsfield y `arma_json.js` escribe `carruseles.json` e `historias.json` sin perder lo publicado.

## Numeración
- Manejo del perfil y criterios de publicación: ver `ESTRATEGIA.md`.
- Ya publicados en Drive ("Vídeos listos"): 6-11, 14, 15, 22, 24, 26-30, 36-47 y 101-103.
- Hechos con este motor: 1-5, 12, 13, 16-21, 23, 25, 31-35 y 48 (en `listos/`).
- **Producción frenada por el usuario el 2026-12-24** («ya no hagas mas videos son suficientes por el momento»): no hacer videos, voces ni escenas nuevas hasta que lo pida. La cola se sigue publicando sola.
- Para retomar: `herramientas/tanda/por_renderizar.txt` (166 con voz y tarjetas aprobadas, falta el video; 95 esperan una escena 3D: 132, 134, 135, 137-147 y 158, en el orden de `cola3d.txt`);
  sin voz: 329, 330, 365, 416, 449, 450, 495, 496 y 514-717 (el 666 no existe). El 718-721 son borradores con detalles del dibujo por corregir (719: brazo fuera del cuadro; 720: guitarra encima del título;
  721: texto del rollo encimado y 66 palabras). El próximo número libre es el **#722**. `python3 herramientas/tanda/listos.py` muestra el estado (usa la carpeta de trabajo `SC`).
- Antes de grabar la voz: confirmar en la web el #708 (Queen y Peter Gabriel con la LM-1), el #712 (apretar las cuerdas sube la nota) y el #715 (18 millones); corregir en el #696 la nota sobre el mástil y la bandera griega.
  Los viejos de la cola (#50-#149) se rehicieron con fondos 3D: vale el link de la cola, no el MP4 de `listos/`. Temas: solo música, guitarras e historias bíblicas de música (pedido del usuario 2026-12-22). Desde el #90, mitad de cada tanda con gancho "tu guitarra… + giro" y caption estilo soniko (gancho, dato, pregunta 👇, "Seguí @mundoguitarrab…", 5 hashtags); la cola publica 6 por día.

## Skill para compartir
- `compartir/videos-dibujados-3d.zip` (2026-12-28): la skill con el estilo de la serie, sin guitarras ni datos de la cuenta, preparada para una empresa de cobranzas. Si el usuario la vuelve a pedir, mandarle ese zip.

## Créditos
El motor es la skill gratuita "Videos animados" (`skill/videos-animados`, ver su LEEME). Su licencia
permite modificarla para uso propio y no permite revenderla. `herramientas/gemini_voz.py` reemplaza su
voz edge-tts (que no conecta desde la nube) por Gemini.
