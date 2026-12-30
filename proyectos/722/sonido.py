"""Banda de sonido del 722, toda hecha acá: capas (golpes, yunque, guitarra al revés, cencerro), clima y voz. python3 sonido.py VOZ.wav SALIDA.wav"""
import sys, subprocess, numpy as np
SR = 44100; DUR = 28.3; N = int(DUR * SR); rng = np.random.default_rng(7)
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
M = np.zeros((2, N)); H = np.zeros((2, N))
def pon(x, t, g, pan=0, sala=.35):
    i = int(t * SR); x = x[:N - i]; l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    for c, k in ((0, l), (1, r)): M[c, i:i + len(x)] += x * g * k * 1.4; H[c, i:i + len(x)] += x * g * k * sala
# clima: un Mi grave que respira y pulsos muy suaves
t = np.arange(N) / SR; dr = sum(a * np.sin(2 * np.pi * f * t + 3 * np.sin(t * .11 * (i + 1))) for i, (f, a) in enumerate(((41.2, .8), (82.4, .5), (82.9, .4), (123.6, .22), (164.8, .1), (246.9, .05)))) * (.75 + .25 * np.sin(t * .7)); env = np.interp(t, [0, 1, 7, 13.6, 17.1, 19.3, 20, 23, 26.4, 26.8, DUR], [.5, .7, .6, .75, 1.1, 1.3, .6, .7, .8, .2, 0]); M += dr * env * .075
viento = filtra(rng.normal(size=N), 200, 900); M += viento / viento.std() * .006
for a in np.arange(0.0, 26, 1.7): pon(np.sin(2 * np.pi * (44 + 30 * np.exp(-T(.5) * 30)) * T(.5)) * np.exp(-T(.5) * 9), a, .16, 0, .1)
# escenas
pon(reves(1.6), 1.95, .11, -.2); pon(limpia, 3.6, .3, .1, .6)
pon(golpe(), 8.12, .62); pon(golpe(.88), 8.47, .72); g = T(1.6); pon(np.sin(2 * np.pi * (2500 + 700 * g) * g) * np.abs(np.sin(2 * np.pi * (5 + 7 * g ** 2) * g)) * np.exp(-g * 2.2) * .05, 8.75, .5, .2)
pon(golpe(.7), 11.62, .45); pon(yunque(.62), 11.62, .2, .1, .7)
pon(reves(3.3), 13.85, .42, -.1, .5); pon(limpia, 17.17, .34, .1, .7); pon(yunque(.31), 17.17, .06, 0, .8)
for a, v in ((20.55, .8), (21.55, .55), (22.6, .35)): pon(cencerro(), a, .13 * v, -.25 + v * .3, .5)
pon(limpia, 23.2, .2, 0, .6)
pon(golpe(), 26.75, .75); pon(golpe(.88), 27.08, .85); pon(yunque(.31), 27.08, .12, 0, .6); pon(reves(.95), 27.1, .5, 0, .6)
# sala
r = np.array([filtra(rng.normal(size=int(1.8 * SR)), 180, 4500) * np.exp(-T(1.8) * 3.2) for _ in 'lr']); r /= np.sqrt((r ** 2).sum(1))[:, None]; n = N + r.shape[1]
W = np.fft.irfft(np.fft.rfft(H, n) * np.fft.rfft(r, n), n)[:, :N]; M += W * 1.1
v = np.zeros(N); i = int(.3 * SR); v[i:i + len(voz)] = voz[:N - i]; v /= np.abs(v).max(); e = np.sqrt(np.convolve(v ** 2, np.ones(4000) / 4000, 'same')); duck = 1 - .5 * np.minimum(1, np.convolve(np.minimum(1, e * 9), np.ones(9000) / 9000, 'same'))
X = M * duck * .8 + v * .82; X *= np.minimum(1, (N - np.arange(N)) / (.12 * SR)); X = np.tanh(X * 1.05) / np.tanh(1.05); X *= min(1, .97 / np.abs(X).max())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=9', '-ar', str(SR), sys.argv[2]], input=X.T.astype(np.float32).tobytes(), check=True)
