# Videos Animados — skill gratuita para Claude

Con esta skill, Claude te hace **videos animados de verdad** (monitos de palitos, diagramas que se mueven, presentador de papel, 3D y mundo de cubos) con **voz, subtítulos tipo karaoke, música y efectos**. Todo se fabrica en tu propia computadora: sin pagar créditos por cada video y sin imágenes quietas.

- 21 estilos listos (15 en 2D y 6 en 3D), cada uno con una muestra de 10 segundos.
- Un motor de producción para videos de **unos 2 minutos** paso a paso.
- Shorts/Reels/TikTok en **vertical** o videos de YouTube en **horizontal**.
- Puedes pedir **un video** o **muchos en lote** a partir de una lista de temas.
- Voz gratuita incluida, o **tu propia voz** clonada gratis (sin ElevenLabs).
- Claude revisa el video antes de entregártelo (que nada se quede quieto, que la voz se oiga bien).

---

## Qué necesitas

| Cosa | Para qué | Dónde se consigue |
|---|---|---|
| Mac o Windows | — | — |
| **Claude Code** (recomendado) | Que Claude pueda ejecutar los programas en tu computadora | claude.com/claude-code |
| **Python 3.11 o más nuevo** | Los motores están hechos en Python | python.org (en Windows marca "Add Python to PATH") |
| Paquetes: numpy, Pillow, opencv-python, imageio-ffmpeg, edge-tts | Dibujo, video y voz | se instalan con un comando (abajo) |
| **Blender** (solo estilos 3D, 16–21) | Dibujar en 3D | blender.org (gratis) |
| Internet | La voz gratuita (edge-tts) se genera en línea | — |

No hace falta instalar ffmpeg aparte: viene dentro de `imageio-ffmpeg`.

---

## Instalación paso a paso

### Opción A — Claude Code (la mejor: aquí funciona todo)
1. Descarga el `.zip` y descomprímelo. Te queda una carpeta llamada **`videos-animados`**.
2. Cópiala en la carpeta de skills de Claude:
   - **Mac:** `~/.claude/skills/` (en Finder: Ir → Ir a la carpeta… → escribe `~/.claude/skills` ; si no existe, créala).
   - **Windows:** `%USERPROFILE%\.claude\skills\` (pégalo en la barra del Explorador; si no existe, créala).
   Debe quedar así: `.../.claude/skills/videos-animados/SKILL.md`
3. Abre Claude Code y escribe: **"Revisa que tenga todo instalado para la skill videos-animados e instala lo que falte."**
   (Claude instalará los paquetes con `pip install -r requisitos.txt`; te pedirá permiso.)
4. Pide tu primera muestra: **"Hazme la muestra del estilo 03."** El video aparece en la carpeta `VideosAnimados/listos/` dentro de tu carpeta personal.

### Opción B — Claude.ai (web o app de escritorio)
1. Necesitas tener activado **"Ejecución de código y creación de archivos"** (en inglés *Code execution and file creation* / *Create and edit files*) en **Configuración → Capacidades**.
2. Ve a **Personalizar → Skills** (*Customize → Skills*), pulsa **"+"**, luego **"+ Crear skill"** y **"Subir una skill"** (*Upload a skill*).
3. Sube el archivo `.zip` **tal cual** (sin cambiarle nada adentro) y activa la skill con su interruptor.

**Importante (sé honesto contigo mismo):** en Claude.ai la skill corre en una computadora en la nube con límites (tiempo, internet y programas que se pueden instalar dependen de tu plan y de la configuración). Los videos cortos 2D pueden funcionar; los 3D (necesitan Blender), los videos largos, el lote y tu voz clonada **no van a funcionar ahí**. Para eso usa Claude Code en tu computadora. Los menús pueden cambiar de nombre con el tiempo; si no los encuentras, busca "Skills" en el Centro de ayuda de Claude.

---

## Tu voz
- **Voz gratuita (por defecto):** edge-tts, voces en español de México, EE. UU., Colombia, España, etc. Necesita internet. Es un servicio de Microsoft que se usa de forma no oficial: revisa si sus condiciones te sirven para videos monetizados; tú decides.
- **Tu propia voz (gratis, sin ElevenLabs):** grabas 5–10 segundos (`mi_voz.wav`) y escribes lo que dijiste (`mi_voz.txt`). Guía completa en **`voz/COMO_CLONAR_TU_VOZ.md`**.
  - Clona **solo tu propia voz** o una con permiso por escrito de su dueño.
  - Revisa la licencia del modelo OmniVoice en su página de Hugging Face antes de usarlo; lo usas bajo tu propia responsabilidad.

---

## Los 21 estilos
| # | Estilo | Ideal para |
|---|---|---|
| 01 | Monito de palitos clásico | explicar algo simple, datos curiosos |
| 02 | Palito blanco y negro | temas serios, minimalista |
| 03 | Palito pop moderno | tutoriales y trucos caseros |
| 04 | Palito cavernas | historia antigua con humor |
| 05 | Palito acogedor | hogar, cocina, manualidades |
| 06 | Palito histórico | relatos del pasado |
| 07 | Palito ámbar noir | misterio y suspenso |
| 08 | Palito trazo mínimo | ideas rápidas |
| 09 | Palito a mano coloreado | tono tierno, infantil |
| 10 | Palito TV retro | nostalgia |
| 11 | Palito supervivencia | emergencias, reglas útiles |
| 12 | Palito presentador | tutoriales con narrador |
| 13 | Palito meme | humor viral |
| 14 | Diagrama vivo | procesos y números |
| 15 | Presentador de papel | tutoriales tipo recortes |
| 16 | Animado 3D | explicadores 3D tiernos |
| 17 | ¿Y si…? 3D | preguntas hipotéticas |
| 18 | Terror de bloques | suspenso con cubos |
| 19 | Avatar de bloques ¿Y si…? | hipotéticos con personaje de bloques |
| 20 | Mundo de cubos | noticias y "¿y si…?" en cubos |
| 21 | Ruta 3D | rutas, mapas, pasos en orden |

---

## Prompts para copiar y pegar
1. **Ver un estilo:** "Hazme la muestra de 10 segundos del estilo 13 (Palito meme) y enséñamela."
2. **Elegir estilo:** "Mi canal es de recetas fáciles para gente ocupada. ¿Qué 3 estilos de la skill videos-animados me recomiendas y por qué? Haz la muestra de cada uno."
3. **Un video corto:** "Haz un Short vertical de 45 segundos estilo Palito pop moderno sobre cómo quitar manchas de grasa de la ropa con jabón de trastes. Enséñame el guion antes de hacerlo."
4. **Un video de 2 minutos:** "Con el motor de producción Palito pop, haz un video de 2 minutos paso a paso de cómo hacer una huerta en macetas. Primero el guion con medidas reales."
5. **Muchos en lote:** "Quiero 10 Shorts de 40 segundos, estilo Diagrama vivo, sobre estos temas: [pega tu lista]. Escribe los 10 guiones, enséñamelos juntos y, cuando te diga que sí, hazlos uno por uno y avísame cuáles quedaron listos."
6. **Cambiar a horizontal:** "Haz este mismo video en horizontal 1920x1080 para YouTube, adaptando las escenas al formato ancho."
7. **Cambiar a vertical:** "Pásalo a vertical para Reels y TikTok, con los subtítulos dentro de la zona segura."
8. **Usar mi voz:** "Ya puse mi_voz.wav y mi_voz.txt en la carpeta VideosAnimados. Haz una prueba con mi voz y, si suena bien, úsala en el próximo video."
9. **Revisar el video:** "Revisa el video que acabas de hacer: que nada se quede quieto más de 2,5 segundos, que la voz se oiga por encima de la música y que no haya ruido de fondo. Corrige lo que encuentres."
10. **Miniatura:** "Hazme una miniatura 1280x720 para este video, con 4 palabras grandes y muy legibles."
11. **Título y descripción:** "Escríbeme título (y 2 alternativas), descripción y etiquetas para YouTube y Facebook, y guárdalos en un .txt junto al video."
12. **Mi propio personaje:** "Cambia los colores del monito y ponle un sombrero rojo para que sea el personaje de mi canal."

---

## Si algo falla
- **"python no se reconoce"** (Windows): reinstala Python marcando "Add Python to PATH", o usa `py` en vez de `python`.
- **La voz gratuita no responde:** revisa tu internet y actualiza con `pip install -U edge-tts`.
- **Las letras se ven distintas en Windows:** es normal; los estilos usan fuentes de Mac y en Windows se reemplazan por otras parecidas.
- **Los 3D tardan mucho:** es normal (Blender dibuja cada cuadro). Pide "usa samples 12" para que vaya más rápido.
- Pídele a Claude: "Revisa qué falló y arréglalo". Él puede leer los mensajes de error.

---

## Licencia (sugerida)
- **Tus videos son tuyos:** puedes usar libremente, también con fines comerciales y monetizados, los videos que generes con esta skill.
- Puedes modificar la skill para tu propio uso y compartirla **gratis** citando de dónde salió.
- **No está permitido revender la skill** (tal cual o con cambios mínimos) ni ponerla detrás de un pago.
- Se entrega "tal cual", sin garantías. Los programas de terceros que instales (Python, Blender, edge-tts, OmniVoice y sus modelos) tienen sus propias licencias y condiciones: revísalas tú.
