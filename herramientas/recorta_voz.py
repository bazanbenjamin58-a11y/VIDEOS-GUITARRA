#!/usr/bin/env python3
"""Saca la instrucción cuando el modelo de voz la lee en voz alta antes del guion.

gemini-3.8-flash-lite-tts suele leer "Read this Spanish text..." y recién después el guion: la toma dura el doble.
Reconoce las palabras con faster-whisper (pip install faster-whisper), busca dónde arranca el guion y corta en la pausa.
Uso: recorta_voz.py entrada.pcm salida.pcm "texto del guion"   (PCM mono 24 kHz 16 bits)
Sale con error si no encuentra el arranque; nunca adivina.
"""
import os
import re
import sys
import unicodedata

import numpy as np
from faster_whisper import WhisperModel


def norma(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9ñ]", "", s)


def oye(pcm, idioma):
    x = pcm.astype(np.float32) / 32768
    x = np.interp(np.arange(0, len(x), 1.5), np.arange(len(x)), x).astype(np.float32)
    return [w for s in M.transcribe(x, language=idioma, word_timestamps=True)[0] for w in s.words]


ent, sal, texto = sys.argv[1:4]
M = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2, download_root=os.environ.get("WHISPER_DIR"))
a = np.fromfile(ent, "<i2")
# 1. la instrucción está en inglés y termina en "...nothing else": se busca ahí
fin = [w for w in oye(a[:24000 * 25], "en") if norma(w.word) == "else"]
if not fin:
    sys.exit("no leyó la instrucción completa: no se puede recortar")
# 2. corta en la pausa más larga que sigue a esa palabra
H = 240
e = np.sqrt(np.convolve(a.astype(float) ** 2, np.ones(H) / H, "same"))[::H]
k0 = int((fin[-1].start + .15) * 100)
q, mejor, i = e[k0:k0 + 140] < 220, (0, 0), 0
while i < len(q):
    j = i
    while j < len(q) and q[j]:
        j += 1
    mejor = max(mejor, (j - i, i))
    i = j + 1
largo, ini = mejor
if largo < 12:
    sys.exit("no hay una pausa clara antes del guion")
b = a[int((k0 + ini + largo) / 100 * 24000) - int(.05 * 24000):]
# 3. comprueba que lo que queda sea el guion entero, desde la primera palabra
oido = [norma(w.word) for w in oye(b, "es")]
guion = [norma(p) for p in texto.split() if norma(p)]
ok = sum(g in oido for g in guion) / len(guion)
if ok < .6 or not set(guion[:4]) & set(oido[:5]) or not set(guion[-3:]) & set(oido[-4:]):
    sys.exit(f"lo que queda no parece el guion ({ok:.0%}): {' '.join(oido[:12])}")
b.tofile(sal)
print(f"instrucción recortada: quedan {len(b) / 24000:.1f}s, coincide {ok:.0%} del guion")
