"""Suaviza el cruce de la tela del parlante: velo.py CUADROS SALIDA
Al pasar por la tela el velo aparecía o se iba de un cuadro al otro (221→222 y 364→365). Se mide cuánto oscurece y cuánta bruma suma,
y se lo deja ir (o llegar) en unos cuadros. Los originales no se tocan: SALIDA tiene enlaces a los que no cambian."""
import sys, os, glob, numpy as np
from PIL import Image, ImageFilter
A, B = map(os.path.abspath, sys.argv[1:3]); os.makedirs(B, exist_ok=True)
ab = lambda n: np.asarray(Image.open(f'{A}/P_{n:03}.png').convert('RGB'), np.float32) / 255
bl = lambda a, r: np.asarray(Image.fromarray((a * 255 + .5).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
def velo(con, sin):  # con = sin * T + V, por canal, sin contar los brillos quemados
    x, y = bl(ab(sin), 6)[::8, ::8].reshape(-1, 3), bl(ab(con), 6)[::8, ::8].reshape(-1, 3); T, V = [], []
    for c in range(3):
        m = x[:, c] < .75; k = np.ones(m.sum())
        for _ in range(12): M = np.stack([x[m, c], np.ones(m.sum())], 1); p = np.linalg.lstsq(M * k[:, None], y[m, c] * k, rcond=None)[0]; r = np.abs(M @ p - y[m, c]); k = 1 / np.sqrt(np.maximum(r, .004))
        T.append(p[0]); V.append(p[1])
    print(con, sin, 'T', np.round(T, 3), 'V', np.round(V, 3)); return np.array(T, np.float32), np.array(V, np.float32)
s = lambda x: x * x * (3 - 2 * x)
Q = {}
T, V = velo(221, 222); N = 14
for i in range(N): Q[222 + i] = (T, V, s(1 - (i + .6) / (N + .6)))
T, V = velo(365, 364); N = 14
for i in range(N): Q[364 - i] = (T, V, s(1 - (i + .6) / (N + .6)))
for p in sorted(glob.glob(A + '/P_*.png')):
    n = int(p[-7:-4]); o = f'{B}/{os.path.basename(p)}'
    if os.path.lexists(o): os.remove(o)
    if n in Q:  # los filamentos están quemados: a través de la tela se siguen viendo encendidos
        T, V, k = Q[n]; a = ab(n); h = s(np.clip((a.max(-1, keepdims=True) - .62) / .33, 0, 1)); k = k * (1 - .8 * h)
        Image.fromarray((np.clip(a * (1 - k * (1 - T)) + V * k, 0, 1) * 255 + .5).astype(np.uint8)).save(o)
    else: os.symlink(p, o)
