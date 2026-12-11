"""Habla un texto con TU voz clonada (OmniVoice, gratis y local) y saca el tiempo de cada palabra.

Uso:
  python clonar_voz.py --texto "Hola, esto es una prueba." --salida prueba.wav
  python clonar_voz.py --archivo guion.txt --salida voz.wav --velocidad 1.05

Necesita (en el mismo python):  pip install omnivoice openai-whisper soundfile imageio-ffmpeg
Y tu muestra de voz en la carpeta de trabajo (o pásala con --ref):
  mi_voz.wav  -> 5 a 10 segundos de TU voz, sin música ni ruido
  mi_voz.txt  -> exactamente lo que dices en ese audio
Salida: el .wav (mono 44,1 kHz) y un .palabras.json con [[palabra, inicio_s, duracion_s], ...]

Cómo funciona: OmniVoice genera la frase imitando tu muestra; luego Whisper la escucha y la compara
con el guion. Si se parece menos de 0,8 (se comió o cambió palabras), se repite (hasta 4 veces) y se
queda con el mejor intento. Los tiempos de Whisper se pegan a las palabras del guion (para subtítulos).
Sólo clona tu propia voz o una voz con permiso por escrito de su dueño.
"""
import argparse, difflib, json, os, re, subprocess, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "motores"))
import ajustes  # noqa: E402

SR = 44100
UMBRAL = 0.8   # Whisper escribe números con cifras y confunde b/v: por eso no se pide 1.0


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9ñ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def parecido(a, b):
    return difflib.SequenceMatcher(None, [norm(x) for x in a.split()], [norm(x) for x in b.split()]).ratio()


def alinear(tokens, wh, fin):
    """A cada palabra del guion le pone el tiempo de la palabra de Whisper que le corresponde (o interpola)."""
    a = [norm(t) for t in tokens]
    b = [norm(w["word"]) for w in wh]
    t0 = [None] * len(tokens)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            w = wh[blk.b + k]
            t0[blk.a + k] = (w["start"], max(0.05, w["end"] - w["start"]))
    known = [i for i, v in enumerate(t0) if v]
    for i in range(len(tokens)):
        if t0[i]:
            continue
        prev = max([k for k in known if k < i], default=None)
        nxt = min([k for k in known if k > i], default=None)
        ta = t0[prev][0] + t0[prev][1] if prev is not None else 0.0
        tb = t0[nxt][0] if nxt is not None else fin
        n = (nxt if nxt is not None else len(tokens)) - (prev if prev is not None else -1)
        j = i - (prev if prev is not None else -1)
        t0[i] = (ta + (tb - ta) * (j - 1) / n, max(0.05, (tb - ta) / n))
    return [[tok, round(s, 3), round(d, 3)] for tok, (s, d) in zip(tokens, t0)]


def ffmpeg():
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        return "ffmpeg"


def a_mono(wav_in, wav_out, sr):
    subprocess.run([ffmpeg(), "-loglevel", "error", "-y", "-i", wav_in, "-ac", "1", "-ar", str(sr), wav_out], check=True)


def leer_16k(wav):
    import numpy as np
    raw = subprocess.run([ffmpeg(), "-loglevel", "error", "-i", wav, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def dispositivo():
    import torch
    if torch.backends.mps.is_available():
        return "mps", torch.float16          # Mac con chip M1/M2/M3/M4
    if torch.cuda.is_available():
        return "cuda", torch.float16         # Windows/Linux con tarjeta NVIDIA
    return "cpu", torch.float32              # sin GPU: funciona, pero bastante más lento


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--texto")
    ap.add_argument("--archivo")
    ap.add_argument("--salida", required=True)
    ap.add_argument("--json")
    ap.add_argument("--ref", default=ajustes.MI_VOZ_WAV)
    ap.add_argument("--ref-txt")
    ap.add_argument("--velocidad", type=float, default=1.0)
    ap.add_argument("--intentos", type=int, default=4)
    o = ap.parse_args()
    texto = o.texto if o.texto is not None else open(o.archivo, encoding="utf-8").read()
    texto = " ".join(texto.replace("*", "").split())
    ref_txt_path = o.ref_txt or os.path.splitext(o.ref)[0] + ".txt"
    if not os.path.exists(o.ref) or not os.path.exists(ref_txt_path):
        raise SystemExit(f"Falta tu muestra de voz: {o.ref} y {ref_txt_path}")
    ref_txt = open(ref_txt_path, encoding="utf-8").read().strip()
    salida = os.path.abspath(o.salida)
    os.makedirs(os.path.dirname(salida), exist_ok=True)
    js = o.json or os.path.splitext(salida)[0] + ".palabras.json"

    import soundfile as sf
    from omnivoice import OmniVoice
    dev, dt = dispositivo()
    print("Cargando OmniVoice en", dev, "(la primera vez descarga el modelo, puede tardar)...", flush=True)
    model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map=dev, dtype=dt)
    try:
        import whisper
        asr = whisper.load_model("small", device="cuda" if dev == "cuda" else "cpu")
    except ImportError:
        asr = None
        print("AVISO: sin openai-whisper; los tiempos de palabra serán aproximados y no se verifica la voz.")

    tmp = salida + ".24k.wav"
    mejor = None
    for intento in range(max(1, o.intentos)):
        a = model.generate(text=texto, ref_audio=o.ref, ref_text=ref_txt, speed=o.velocidad)[0]
        sf.write(tmp, a, 24000)
        a_mono(tmp, salida + f".int{intento}.wav", SR)
        if asr is None:
            mejor = (1.0, None, intento)
            break
        r = asr.transcribe(leer_16k(tmp), language="es", word_timestamps=True)
        p = parecido(texto, r["text"])
        print(f"  intento {intento + 1}: parecido {p:.2f} | {r['text'].strip()[:70]}", flush=True)
        if mejor is None or p > mejor[0]:
            mejor = (p, r, intento)
        if p >= UMBRAL:
            break
    os.remove(tmp)
    p, r, k = mejor
    os.replace(salida + f".int{k}.wav", salida)
    for f in os.listdir(os.path.dirname(salida)):
        if f.startswith(os.path.basename(salida) + ".int"):
            os.remove(os.path.join(os.path.dirname(salida), f))

    import wave
    with wave.open(salida) as w:
        dur = w.getnframes() / w.getframerate()
    tokens = texto.split()
    if r is not None:
        wh = [w for s in r["segments"] for w in s.get("words", [])]
        palabras = alinear(tokens, wh, dur)
    else:  # reparto proporcional al largo de cada palabra
        tot = sum(len(t) + 1 for t in tokens) or 1
        t, palabras = 0.1, []
        for tok in tokens:
            d = (dur - 0.2) * (len(tok) + 1) / tot
            palabras.append([tok, round(t, 3), round(d, 3)])
            t += d
    json.dump(palabras, open(js, "w", encoding="utf-8"), ensure_ascii=False)
    if p < UMBRAL:
        print(f"AVISO: el mejor intento sólo se parece {p:.2f} al guion; escúchalo antes de usarlo.")
    print(f"OK {salida}  ({dur:.1f} s, parecido {p:.2f})")


if __name__ == "__main__":
    main()
