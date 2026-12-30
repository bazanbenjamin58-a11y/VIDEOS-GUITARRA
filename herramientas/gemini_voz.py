"""Adaptador: reemplaza la voz edge-tts del motor "Videos animados" por Gemini TTS (Kore / Charon).

Uso:  python3 herramientas/gemini_voz.py proyectos/NN/video.py Charon   (mejor: herramientas/render.sh NN)
El motor original pide los tiempos de cada palabra a edge-tts; Gemini no los da,
así que se reparten a lo largo del audio real según el largo de cada palabra.
"""
import sys, os, json, base64, hashlib, subprocess, urllib.request, urllib.error

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(REPO, "skill", "videos-animados")
os.environ.setdefault("VIDEOS_ANIMADOS", REPO)
sys.path.insert(0, os.path.join(SKILL, "motores", "estilos_2d"))
sys.path.insert(0, os.path.join(SKILL, "motores"))
import numpy as np
import palitos

VOZ = sys.argv[2] if len(sys.argv) > 2 else "Kore"
BASE = "https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent"
# si un modelo agota su cupo diario (429) se pasa al siguiente; todos tienen la voz Charon/Kore
MODELOS = ["gemini-3.1-flash-tts-preview", "gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts",
           "gemini-2.5-flash-preview-tts"]


# estilo de voz opcional: CFG(estilo_voz="energica") en el video.py (desde el #58)
ESTILOS = {
    "documental": "Read this Spanish text from Argentina aloud, in a Rioplatense accent, like the narrator of a premium film documentary: "
                  "warm, close to the microphone, calm and confident, a little mysterious, natural pace, short pauses at the full stops, "
                  "never shouting and never salesy. Read only the text after the colon, nothing else:\n",
    "energica": "Read this Spanish text from Argentina aloud, in a Rioplatense accent, like an enthusiastic, "
                "high-energy viral short-video narrator: fast pace, lively and expressive, punchy emphasis on key "
                "words, short dramatic pause before the reveal, sounding excited and talking directly to the viewer. "
                "Read only the text after the colon, nothing else:\n",
}


def estilo_del_video(path):
    import re
    m = re.search(r'estilo_voz\s*=\s*"([a-z_]+)"', open(path, encoding="utf-8").read())
    return ESTILOS.get(m.group(1), "") if m else ""


ESTILO = estilo_del_video(sys.argv[1]) if len(sys.argv) > 1 else ""
LENTO = 0.60 if ESTILO and "documentary" in ESTILO else 0.50   # el documental habla más pausado


def gemini_pcm(text, voice, cache_dir):
    if ESTILO:
        text = ESTILO + text
    key = hashlib.sha1(f"{voice}|{text}".encode()).hexdigest()[:16]
    path = os.path.join(cache_dir, f"gemini_{voice}_{key}.pcm")
    n_pal = max(1, len(text[len(ESTILO):].split()) if ESTILO else len(text.split()))
    if os.path.exists(path) and os.path.getsize(path) > 0:
        if 0.22 <= os.path.getsize(path) / 48000 / n_pal <= LENTO:
            return path
        print("   la toma guardada tiene un ritmo raro: se pide de nuevo", flush=True)
    body = {"contents": [{"parts": [{"text": text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    last = None
    # control de ritmo: a veces un modelo devuelve una toma el doble de lenta (o atropellada).
    # Se espera ~0,35 s por palabra; fuera de 0,22-0,50 s/palabra se descarta y se prueba otro modelo.
    tomas = []
    for m in MODELOS * 4:
        req = urllib.request.Request(BASE.format(m), data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json"})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=180))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503):
                last = e
                if m == MODELOS[-1]:
                    import time
                    time.sleep(40)
                continue
            raise
        part = r["candidates"][0]["content"]["parts"][0]["inlineData"]
        data = base64.b64decode(part["data"])
        if "wav" in part.get("mimeType", ""):
            import io, wave
            with wave.open(io.BytesIO(data)) as wv:
                assert wv.getsampwidth() == 2 and wv.getnchannels() == 1, "formato wav inesperado"
                sr = wv.getframerate()
                data = wv.readframes(wv.getnframes())
            if sr != 24000:
                data = subprocess.run([palitos.FF, "-loglevel", "error", "-f", "s16le", "-ar", str(sr), "-ac", "1",
                                       "-i", "-", "-ar", "24000", "-f", "s16le", "-"], input=data,
                                      capture_output=True, check=True).stdout
        spp = len(data) / 48000 / n_pal
        if spp > LENTO and ESTILO and os.environ.get("RECORTA_PY"):
            # toma el doble de larga: casi siempre es que leyó la instrucción en voz alta antes del guion
            larga = path + ".larga"
            open(larga, "wb").write(data)
            r2 = subprocess.run([os.environ["RECORTA_PY"], os.path.join(os.path.dirname(os.path.abspath(__file__)), "recorta_voz.py"),
                                 larga, larga + "2", text[len(ESTILO):]], capture_output=True, text=True)
            print("   " + (r2.stdout.strip() or r2.stderr.strip()[-160:]), flush=True)
            if r2.returncode == 0:
                data = open(larga + "2", "rb").read()
                spp = len(data) / 48000 / n_pal
                os.remove(larga + "2")
            os.remove(larga)
        if not 0.22 <= spp <= LENTO:
            print(f"   toma descartada de {m}: {len(data) / 48000:.1f}s para {n_pal} palabras", flush=True)
            tomas.append((abs(spp - 0.35), data, m))
            if m == MODELOS[-1]:
                import time
                time.sleep(40)  # los modelos rápidos suelen volver tras el límite por minuto
            continue
        print(f"   voz generada con {m}", flush=True)
        break
    else:
        if not tomas:
            raise last
        _, data, m = min(tomas)
        print(f"   ninguna toma normal: uso la más cercana ({m}, {len(data) / 48000:.1f}s)", flush=True)
    with open(path, "wb") as fh:
        fh.write(data)
    return path


def tts_gemini(text, voice, rate, pitch, base):
    raw = gemini_pcm(text, VOZ, os.path.dirname(base))
    try:
        speed = 1 + int(str(rate).replace("%", "")) / 100
    except ValueError:
        speed = 1.0
    speed = max(0.75, min(1.6, speed))
    f32 = base + "_g.f32"
    subprocess.run([palitos.FF, "-y", "-loglevel", "error", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", raw,
                    "-af", f"atempo={speed:.3f}", "-ac", "1", "-ar", str(palitos.SR), "-f", "f32le", f32], check=True)
    a = np.fromfile(f32, np.float32)
    thr = 0.01 * np.abs(a).max()
    idx = np.where(np.abs(a) > thr)[0]
    a = a[max(0, idx[0] - int(0.02 * palitos.SR)): idx[-1] + int(0.08 * palitos.SR)]
    dur = len(a) / palitos.SR
    toks = [t for t in text.split() if palitos._norm(t)]
    # peso por letras + pausa extra tras puntuación
    weights = [len(palitos._norm(t)) + 2 + (4 if t[-1] in ".,;:!?" else 0) for t in toks]
    total = sum(weights)
    words, t = [], 0.0
    for tok, w in zip(toks, weights):
        d = dur * w / total
        words.append(dict(w=tok, t0=t, t1=t + d * 0.85))
        t += d
    return a, words


if __name__ == "__main__":
    palitos.tts = tts_gemini
    palitos.render(sys.argv[1])
