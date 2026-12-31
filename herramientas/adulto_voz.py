"""Voz y tiempos de un reel adulto: PY_WHISPER herramientas/adulto_voz.py NUM SALIDA.wav [VELOCIDAD=1.08]
Lee proyectos/NUM/voz.py (TEXTO y estilo_voz), pide la voz (Charon, queda guardada), la deja en SALIDA y escribe proyectos/NUM/palabras.json: [palabra, desde, hasta] del texto real."""
import sys, os, json, re, subprocess, difflib, unicodedata
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); num, sal = sys.argv[1:3]; vel = float(sys.argv[3]) if len(sys.argv) > 3 else 1.08; P = f'{R}/proyectos/{num}'
sys.path[:0] = [R + '/herramientas']; sys.argv = ['x', P + '/voz.py', 'Charon']
import numpy as np, gemini_voz as G
ns = {}; exec(open(P + '/voz.py').read(), ns); T = ns['TEXTO']; pcm = G.gemini_pcm(T, 'Charon', R + '/trabajo/estilos_2d')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', '24000', '-ac', '1', '-i', pcm, '-af', f'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=stop_periods=-1:stop_duration=0.4:stop_threshold=-40dB,atempo={vel}', '-ar', '44100', sal], check=True)
from faster_whisper import WhisperModel
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sal, '-ar', '16000', '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
W = [(w.word.strip(), float(w.start), float(w.end)) for x in WhisperModel('small', compute_type='int8').transcribe(a, language='es', word_timestamps=True)[0] for w in x.words]
nor = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode()); tx = T.split(); A = [nor(x) for x in tx]; B = [nor(w[0]) for w in W]; t = [None] * len(tx)
for op, i, j, k, l in difflib.SequenceMatcher(None, A, B, False).get_opcodes():
    if op == 'equal':
        for q in range(j - i): t[i + q] = W[k + q][1:]
    elif op == 'replace':  # oyó otra cosa: reparte ese tramo según el largo de cada palabra
        d, h = W[k][1], W[l - 1][2]; n = [len(x) + 1 for x in A[i:j]]; c = d
        for q in range(i, j): f = (h - d) * n[q - i] / sum(n); t[q] = (c, c + f); c += f
print('OÍDO:', ' '.join(w[0] for w in W)); print('SIN TIEMPO:', [tx[i] for i in range(len(tx)) if t[i] is None])
for i in range(len(tx)):
    if t[i] is None: p = t[i - 1][1] if i else 0; t[i] = (p, p + .12)
json.dump([[w, round(x, 2), round(y, 2)] for w, (x, y) in zip(tx, t)], open(P + '/palabras.json', 'w'), ensure_ascii=False)
print('DURA', round(len(a) / 16000, 2)); print(' '.join(f'{w}@{x:.2f}-{y:.2f}' for w, (x, y) in zip(tx, t)))
