"""Voz de un episodio, línea por línea -> WORK_DIR/timeline.json (lo que lee hacer.py).

Uso:  python voz.py LINEAS.json WORK_DIR        (normalmente lo llama  hacer.py NN voz)
Voz:  si existe tu muestra (mi_voz.wav + mi_voz.txt en la carpeta de trabajo) usa tu voz clonada con
      OmniVoice; si no, la voz gratuita de edge-tts. Fuerza una u otra con VOZ=mia o VOZ=sistema.
lineas.json:  {"name": "...", "voz": "es-MX-JorgeNeural", "rate": "+8%", "voz_speed": 1.0,
               "lines": [{"text": "Frase con *palabra clave* resaltada.", "pausa": 0.3}, ...]}
"""
import asyncio, hashlib, json, os, subprocess, sys, time, wave

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(AQUI)), "voz"))
import ajustes
from clonar_voz import alinear
from pop import marcados
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
SR = 44100
GAP = 0.18


async def _edge(txt, mp3, voz, rate):
    import edge_tts
    c = edge_tts.Communicate(txt, voz, rate=rate, boundary="WordBoundary")
    words = []
    with open(mp3, "wb") as fh:
        async for ch in c.stream():
            if ch["type"] == "audio":
                fh.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append((ch["text"], ch["offset"] / 1e7, ch["duration"] / 1e7))
    return words


def main():
    lineas, wd = sys.argv[1], sys.argv[2]
    EP = json.load(open(lineas, encoding="utf-8"))
    cache = ajustes.carpeta(wd, "voz_cache")
    mia = ajustes.usar_mi_voz()
    print("Voz:", "tu voz clonada (OmniVoice)" if mia else "voz gratuita (edge-tts)", flush=True)
    lines, t = [], 0.3
    for l in EP["lines"]:
        clean = l["text"].replace("*", "")
        clave = (clean + ("mia" + str(EP.get("voz_speed", 1.0)) if mia else EP.get("voz", "es-MX-JorgeNeural") + EP.get("rate", "+8%")))
        h = hashlib.md5(clave.encode()).hexdigest()[:12]
        wav, wj = f"{cache}/{h}.wav", f"{cache}/{h}.json"
        if not (os.path.exists(wj) and os.path.exists(wav)):
            if mia:
                ws = ajustes.voz_clonada(clean, wav, velocidad=EP.get("voz_speed", 1.0))
            else:
                mp3 = f"{cache}/{h}.mp3"
                for intento in range(6):
                    try:
                        ws = asyncio.run(_edge(clean, mp3, EP.get("voz", "es-MX-JorgeNeural"), EP.get("rate", "+8%")))
                        break
                    except Exception as e:
                        print("edge-tts reintento", intento + 1, e)
                        time.sleep(2 + intento * 2)
                else:
                    raise SystemExit("edge-tts no respondió. Revisa internet o:  pip install -U edge-tts")
                subprocess.run([FF, "-loglevel", "error", "-y", "-i", mp3, "-ac", "1", "-ar", str(SR), wav], check=True)
            with wave.open(wav) as w:
                d = w.getnframes() / w.getframerate()
            # pegar los tiempos a las mismas palabras que usa el motor (subtítulos y S.w('palabra'))
            tokens = [m[0] for m in marcados(l["text"])]
            wh = [dict(word=x, start=s, end=s + dd) for (x, s, dd) in ws]
            json.dump(alinear(tokens, wh, d), open(wj, "w", encoding="utf-8"), ensure_ascii=False)
            print("ok", clean[:60], flush=True)
        words = json.load(open(wj, encoding="utf-8"))
        with wave.open(wav) as w:
            d = w.getnframes() / w.getframerate()
        lines.append(dict(l, start=round(t, 3), dur=round(d, 3), wav=wav, words=words))
        t += d + GAP + l.get("pausa", 0)
    total = t + 1.5
    json.dump(dict(lines=lines, total=round(total, 3)), open(os.path.join(wd, "timeline.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("duración", round(total, 1), "s")


if __name__ == "__main__":
    main()
