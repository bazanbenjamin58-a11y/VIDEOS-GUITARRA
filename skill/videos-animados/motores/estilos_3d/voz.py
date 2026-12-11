# Voz edge-tts con tiempos por palabra (para karaoke) -> WORK/NN/voz.wav + palabras.json
# Uso: python voz.py WORK_DIR NN      (normalmente lo llama hacer3d.py)
# El guion sale de WORK_DIR/NN/guion.json si existe ({"texto": ..., "voz": ..., "rate": ...});
# si no, del guion de muestra en guiones.py. Usa tu voz clonada si existe mi_voz.wav (ver ../ajustes.py).
import json, sys, os, subprocess, asyncio, wave, time
import imageio_ffmpeg

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from guiones import GUIONES
import ajustes

WORK, NN = sys.argv[1], sys.argv[2]
WD = os.path.join(WORK, NN)
os.makedirs(WD, exist_ok=True)
G = dict(GUIONES.get(NN, {}))
if os.path.exists(os.path.join(WD, "guion.json")):
    G.update(json.load(open(os.path.join(WD, "guion.json"), encoding="utf-8")))
FF = imageio_ffmpeg.get_ffmpeg_exe()
LEAD = 0.35       # silencio antes de la voz
TAIL = 0.9        # cola con música al final


async def tts(txt, mp3):
    import edge_tts
    c = edge_tts.Communicate(txt, G["voz"], rate=G.get("rate", "+8%"), pitch=G.get("pitch", "+0Hz"),
                             boundary="WordBoundary")
    words = []
    with open(mp3, "wb") as fh:
        async for ch in c.stream():
            if ch["type"] == "audio":
                fh.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append((ch["text"], ch["offset"] / 1e7, ch["duration"] / 1e7))
    return words


mp3 = os.path.join(WD, "voz.mp3")
if ajustes.usar_mi_voz():
    words = ajustes.voz_clonada(G["texto"], os.path.join(WD, "voz_mia.wav"), velocidad=G.get("voz_speed"))
    mp3 = os.path.join(WD, "voz_mia.wav")
else:
  for k in range(6):
    try:
        words = asyncio.run(tts(G["texto"], mp3))
        break
    except Exception as e:
        print("reintento", e)
        time.sleep(2 + 2 * k)
  else:
    raise SystemExit("edge-tts no respondió. Revisa internet o:  pip install -U edge-tts")
wav = os.path.join(WD, "voz.wav")
subprocess.run([FF, "-loglevel", "error", "-y", "-i", mp3, "-ac", "1", "-ar", "44100", wav], check=True)
w = wave.open(wav)
dur = w.getnframes() / w.getframerate()
total = LEAD + dur + TAIL
words = [(t, round(o + LEAD, 3), round(d, 3)) for (t, o, d) in words]
json.dump(dict(texto=G["texto"], lead=LEAD, voz_dur=round(dur, 3), total=round(total, 3),
               frames=int(round(total * 30)), words=words),
          open(os.path.join(WD, "voz.json"), "w"), ensure_ascii=False, indent=1)
print(NN, "voz", round(dur, 2), "s  total", round(total, 2), "s  palabras", len(words))
for t, o, d in words:
    print(f"  {o:6.2f} {t}")
