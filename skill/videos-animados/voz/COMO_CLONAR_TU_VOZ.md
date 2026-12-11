# Cómo usar TU propia voz (gratis, sin ElevenLabs)

No necesitas pagar ElevenLabs ni ningún servicio. Puedes clonar tu voz en tu propia computadora con **OmniVoice** (modelo `k2-fsa/OmniVoice`), gratis y sin internet después de la primera descarga.

> **Avisos importantes**
> 1. Clona **solo tu propia voz** o una voz cuyo dueño te haya dado permiso por escrito. Imitar a otra persona sin permiso puede ser ilegal.
> 2. Revisa la licencia del modelo en su página de Hugging Face (huggingface.co/k2-fsa/OmniVoice) antes de usarlo, sobre todo en videos monetizados. Lo usas bajo tu propia responsabilidad.
>
> Si prefieres no usarlo, la skill funciona igual con la voz gratuita (edge-tts) sin clonar nada.

## 1. Instalar (una sola vez)
Se recomienda Python 3.12 y una carpeta aparte para no mezclar programas. Pídeselo a Claude ("instálame OmniVoice para clonar mi voz") o hazlo tú:

**Mac (chip M1/M2/M3/M4):**
```
python3.12 -m venv ~/omnivoice
~/omnivoice/bin/pip install torch torchaudio
~/omnivoice/bin/pip install -r requisitos_voz.txt
```
**Windows (PowerShell):**
```
py -3.12 -m venv $HOME\omnivoice
$HOME\omnivoice\Scripts\pip install torch torchaudio      # con tarjeta NVIDIA: usa el comando de pytorch.org para CUDA
$HOME\omnivoice\Scripts\pip install -r requisitos_voz.txt
```
Luego avisa a los motores dónde quedó ese Python con la variable `OMNIVOICE_PYTHON`
(Mac: `~/omnivoice/bin/python`, Windows: `$HOME\omnivoice\Scripts\python.exe`). Claude lo hace por ti.

El programa elige solo dónde correr: en Mac usa `mps` (el chip de Apple); en Windows/Linux usa `cuda` si tienes tarjeta NVIDIA; si no, `cpu` (funciona, pero bastante más lento).
La primera vez descarga el modelo (varios GB); después ya no necesita internet.

## 2. Grabar tu muestra (5 a 10 segundos)
- Graba con el celular o la computadora, en un cuarto callado, sin música ni eco, hablando natural como en tus videos.
- Entre 5 y 10 segundos (más largo no mejora y puede empeorar).
- Guárdala como **`mi_voz.wav`** en tu carpeta de trabajo (`~/VideosAnimados/`, o sea `C:\Users\<tú>\VideosAnimados\` en Windows). Si la tienes en mp3/m4a, pídele a Claude que la convierta a wav.
- Escribe en **`mi_voz.txt`** (misma carpeta) **exactamente** lo que dices en la grabación, palabra por palabra.

## 3. Probar
Desde la carpeta `voz` de la skill, con el Python donde instalaste OmniVoice:
```
~/omnivoice/bin/python clonar_voz.py --texto "Hola, esta es mi voz clonada para mis videos." --salida prueba.wav
```
(Windows: `$HOME\omnivoice\Scripts\python.exe clonar_voz.py --texto "..." --salida prueba.wav`)
Escucha `prueba.wav`. Si te gusta, desde ahora los motores usan tu voz automáticamente (mientras existan `mi_voz.wav` y `mi_voz.txt`). Para volver a la voz gratuita del sistema en un video: `VOZ=sistema`.

## 4. Cómo funciona por dentro (para Claude)
`clonar_voz.py` llama a `model.generate(text, ref_audio, ref_text, speed)`; después Whisper escucha el resultado y lo compara con el guion. Si se parece menos de 0,8 (se comió o cambió palabras) lo repite, hasta 4 intentos, y se queda con el mejor. Los tiempos de Whisper se pegan a cada palabra del guion para los subtítulos karaoke y para sincronizar la animación (`.palabras.json`).

## 5. Ajustes útiles
- **Velocidad**: `--velocidad 1.0` normal; `1.05` un poco más ágil (bueno para Shorts); `0.95` más pausado. En el motor de producción va en `"voz_speed"` del `lineas.json`; en general con la variable `VOZ_VELOCIDAD`.
- **Tiempo**: en una Mac M1 tarda más o menos el doble de lo que dura el audio (20 s de voz ≈ 40 s). En `cpu` puede tardar mucho más.
- Si una frase sale rara, cámbiale un poco la puntuación o escribe los números en letras ("veinte" en vez de "20").

## 6. Prompt para pedírselo a Claude
> "Quiero usar mi propia voz en los videos. Ayúdame a instalar OmniVoice paso a paso en mi computadora, revisa que mi_voz.wav dure entre 5 y 10 segundos y que mi_voz.txt diga exactamente lo mismo, haz una prueba corta y dime si se escucha bien."
