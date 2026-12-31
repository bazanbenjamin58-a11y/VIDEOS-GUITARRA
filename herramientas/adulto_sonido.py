"""Sonidos de los reels adultos, todos sintetizados acá. Se usa con exec desde proyectos/NUM/sonido.py, después de definir AQ (su carpeta). python3 sonido.py VOZ.wav SALIDA.wav
Hay: golpe, yunque, cuerda, sucia/limpia (acorde), reves, cencerro, castigo (cuerdas apagadas con distorsión) · pon(sonido, segundo, volumen, paneo, sala) · clima(tiempos, niveles, nota) · termina(). Respeta VOZ y DUR de montaje.py"""
import sys, subprocess, numpy as np
exec(open(AQ + '/montaje.py').read()); SR = 44100; N = int(DUR * SR); rng = np.random.default_rng(7)
voz = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-af', 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,equalizer=f=180:t=q:w=1:g=1.5', '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
T = lambda d: np.arange(int(d * SR)) / SR
def filtra(x, lo=0, hi=20000):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F * (1 / (1 + (f / hi) ** 4)) * (1 - 1 / (1 + (f / max(lo, 1)) ** 4) if lo else 1), len(x))
def golpe(k=1.):  # nudillo de metal contra madera hueca
    t = T(.6); x = sum(a * np.sin(2 * np.pi * f * k * t + p) * np.exp(-t * d) for f, a, d, p in ((92, 1, 16, 0), (171, .7, 22, 1), (318, .35, 34, 2), (640, .16, 60, 0), (3900, .1, 130, 1)))
    return x + filtra(rng.normal(size=len(t)), 900, 5000) * np.exp(-t * 170) * .7
def yunque(lento=1.):
    t = T(4.2); return sum(a * np.sin(2 * np.pi * f * lento * t + i) * np.exp(-t * d) for i, (f, a, d) in enumerate(((311, .5, 1.1), (742, .6, 1.4), (1187, .5, 1.9), (1733, .35, 2.6), (2391, .22, 3.6), (3310, .14, 5)))) * (1 - np.exp(-t * 900))
def cuerda(n, d=4.):
    fr = 440 * 2 ** ((n - 69) / 12); P = SR / fr - .5; L = int(P); fz = P - L; z = filtra(rng.uniform(-1, 1, 4096), 0, 5200)[:L + 1].copy(); o = np.zeros(int(d * SR)); p = 0; an = 0.
    for i in range(len(o)): y = z[p] * fz + z[(p + 1) % (L + 1)] * (1 - fz); y = z[p] + (z[(p + 1) % (L + 1)] - z[p]) * (1 - fz); o[i] = y; z[p] = .4993 * (y + an); an = y; p = (p + 1) % (L + 1)
    return o / np.abs(o).max()
AC = [40, 47, 52, 55, 59, 66]  # Mi menor 9
acorde = sum(np.concatenate([np.zeros(int(i * .012 * SR)), cuerda(n)])[:4 * SR] for i, n in enumerate(AC)); sucia = np.tanh(filtra(acorde, 90, 3400) * 1.5); sucia = filtra(sucia, 80, 4200); sucia /= np.abs(sucia).max(); limpia = acorde / np.abs(acorde).max()
reves = lambda d: sucia[:int(d * SR)][::-1] * np.minimum(1, np.arange(int(d * SR))[::-1] / (.03 * SR))
def cencerro():
    t = T(1.3); return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((562, .8, 7), (845, .7, 6), (1310, .3, 10), (2140, .2, 15))) * (1 - np.exp(-t * 1500))
def castigo(k=1., largo=.13, sem=1):  # golpe seco sobre cuerdas apagadas, con mucha ganancia
    r = np.random.default_rng(sem); t = T(.55); x = np.zeros(len(t))
    for i, f in enumerate((82.4, 110, 146.8, 196, 246.9)):
        d = int((.004 + .003 * r.random()) * i * SR); q = T(.55 - d / SR); e = sum(np.sin(2 * np.pi * f * k * h * (1 + .0006 * h * h) * q[:len(x) - d] + r.uniform(0, 6)) / h ** .7 for h in range(1, 9)) * np.exp(-q[:len(x) - d] / (largo * .3)); x[d:d + len(e)] += e
    x += filtra(r.normal(size=len(t)), 700, 6500) * np.exp(-t * 60) * 2.2; x = np.tanh(filtra(x, 110, 7000) * 5); x = filtra(np.tanh(x * 1.6) * np.exp(-t / largo * .55), 95, 4300); x += .55 * filtra(x, 1700, 3400)
    return x / np.abs(x).max() + .5 * np.sin(2 * np.pi * (58 + 60 * np.exp(-t * 40)) * t) * np.exp(-t * 13)
def doble(t, g, k=1., largo=.13, sala=.3, f=lambda x: x): [pon(f(castigo(k * q, largo, z)), t + d, g, p, sala) for q, z, d, p in ((1, 1, 0, -.75), (1.006, 2, .009, .75), (.997, 3, .003, 0))]
M = np.zeros((2, N)); H = np.zeros((2, N))
def pon(x, t, g, pan=0, sala=.35):
    i = int(t * SR); x = x[:N - i]; l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    for c, k in ((0, l), (1, r)): M[c, i:i + len(x)] += x * g * k * 1.4; H[c, i:i + len(x)] += x * g * k * sala
def clima(ts, ns, f0=41.2):
    global M
    t = np.arange(N) / SR; M += sum(a * np.sin(2 * np.pi * f0 * f * t + 3 * np.sin(t * .11 * (i + 1))) for i, (f, a) in enumerate(((1, .8), (2, .5), (2.012, .4), (3, .22), (4, .1), (5.993, .05)))) * (.75 + .25 * np.sin(t * .7)) * np.interp(t, ts, ns) * .075
    v = filtra(rng.normal(size=N), 200, 900); M += v / v.std() * .006
def termina():
    global M
    # sala
    r = np.array([filtra(rng.normal(size=int(1.8 * SR)), 180, 4500) * np.exp(-T(1.8) * 3.2) for _ in 'lr']); r /= np.sqrt((r ** 2).sum(1))[:, None]; n = N + r.shape[1]
    W = np.fft.irfft(np.fft.rfft(H, n) * np.fft.rfft(r, n), n)[:, :N]; M += W * 1.1
    v = np.zeros(N)
    for q, (a, d) in enumerate(VOZ): b = VOZ[q + 1][0] if q + 1 < len(VOZ) else 1e9; z = voz[int(a * SR):int(min(b * SR, len(voz)))].copy(); k = int(.008 * SR); z[:k] *= np.linspace(0, 1, k); z[-k:] *= np.linspace(1, 0, k); i = int((a + d) * SR); z = z[:N - i]; v[i:i + len(z)] += z
    v /= np.abs(v).max(); e = np.sqrt(np.convolve(v ** 2, np.ones(4000) / 4000, 'same')); duck = 1 - .5 * np.minimum(1, np.convolve(np.minimum(1, e * 9), np.ones(9000) / 9000, 'same'))
    X = M * duck * .8 + v * .82; X *= np.minimum(1, (N - np.arange(N)) / (.12 * SR)); X = np.tanh(X * 1.05) / np.tanh(1.05); X *= min(1, .97 / np.abs(X).max())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=9', '-ar', str(SR), sys.argv[2]], input=X.T.astype(np.float32).tobytes(), check=True)
