"""Banda del 724: python3 sonido.py VOZ.wav SALIDA.wav   (música y estaciones propias: no es la grabación, ni sus acordes, ni su melodía)"""
import os; AQ = os.path.dirname(os.path.abspath(__file__)); exec(open(AQ + '/../../herramientas/adulto_sonido.py').read())
t = np.arange(N) / SR; caja_ = T(.35); IR = sum(a * np.sin(2 * np.pi * f * caja_ + i) * np.exp(-caja_ * d) for i, (f, a, d) in enumerate(((98, 1, 26), (196, .9, 32), (287, .5, 38), (392, .45, 44), (540, .3, 55), (780, .22, 70), (1150, .14, 90))))
IR /= np.sqrt((IR ** 2).sum()); CACHE = {}
def nota(n, d=3.2):  # cuerda de acero con caja de madera y toque de púa
    k = (round(n, 2), d)
    if k not in CACHE:
        c = cuerda(n, d); m = len(c) + len(IR); cj = np.fft.irfft(np.fft.rfft(c, m) * np.fft.rfft(IR, m), m)[:len(c)]; p = filtra(rng.normal(size=900), 1800, 9000) * np.exp(-np.arange(900) / 90); c = c * .75 + cj * .32; c[:900] += p * .1; c[-3000:] *= np.linspace(1, 0, 3000); CACHE[k] = c
    return CACHE[k]
def suma(B, x, s, g):
    i = int(s * SR); x = x[:max(0, len(B) - i)]; B[i:i + len(x)] += x * g
def doce(B, n, s, g):  # doce cuerdas: cada una con su octava o su gemela
    suma(B, nota(n), s, g); suma(B, nota(n + 12.03 if n < 55 else n + .06), s + .009, g * .55)
# la guitarra de la radio: Re 9, Si m7, Sol 9, La 6 en arpegio (propio)
AC4 = [(38, 57, 62, 66, 64, 69), (35, 54, 57, 62, 66, 61), (43, 55, 59, 62, 69, 66), (45, 52, 57, 61, 66, 64)]; PA = .27; GR_ = np.zeros(N)
for j in range(17):
    A = AC4[j % 4]; s0 = 4.55 + j * PA * 6
    if s0 > 30.5: break
    for i, k in enumerate((0, 2, 3, 1, 4, 5)): doce(GR_, A[k], s0 + i * PA + rng.normal() * .006, (.5 if i == 0 else .34) * (1 + rng.normal() * .08))
GR_ /= np.abs(GR_).max()
# estaciones que se cruzan mientras la aguja busca
E1 = np.zeros(N); [suma(E1, sum(np.sin(2 * np.pi * 440 * 2 ** ((n - 69) / 12) * T(.42) + 5 * np.sin(2 * np.pi * 5.5 * T(.42)) * .06) for n in ac) * np.hanning(int(.42 * SR)) ** .4 / 4, s, 1) for s, ac in ((.42, (60, 64, 67, 72)), (.78, (67, 71, 74, 77)))]  # valsecito
E2 = np.zeros(N); [suma(E2, filtra(rng.normal(size=5000), 2000, 9000) * np.exp(-np.arange(5000) / 700), s, .5) for s in (1.5, 1.68, 1.86, 2.04)]; [suma(E2, np.sin(2 * np.pi * f * T(.2)) * np.exp(-T(.2) * 9), s, .9) for s, f in ((1.5, 98), (1.68, 123), (1.86, 147), (2.04, 165))]  # jazz
E3 = np.zeros(N); suma(E3, voz[int(9 * SR):int(9.75 * SR)][::-1] / np.abs(voz).max(), 2.66, 1.)  # un locutor que no se entiende
sint = np.interp(t, [0, .35, .55, 1.1, 1.3, 1.5, 2.1, 2.35, 2.65, 3.4, 3.6, 4.4, 4.75, 29.4, 30.2, DUR], [0, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0])  # 1 = bien sintonizada
rui = filtra(rng.normal(size=N), 300, 3600); rui /= rui.std(); rui *= 1 + .7 * np.repeat(rng.normal(size=N // 2205 + 1), 2205)[:N] * .5; cr = np.zeros(N); cr[rng.integers(0, N, 420)] = rng.normal(size=420) * 9; rui += filtra(cr, 500, 5000) * 3
sil = np.interp(t, [0, .3, .5, 1.2, 1.45, 2.2, 2.6, 3.5, 3.7, 4.65, 4.8, 29.4, 29.9, 31.6], [2300, 900, 200, 600, 180, 1900, 240, 500, 2600, 160, 90, 90, 1300, 2300]); chif = np.sin(2 * np.pi * np.cumsum(sil) / SR) * (1 - sint) * .1
RA = GR_ * 1.25 * np.interp(t, [0, 4.3, 4.75, 29.5, 30.3, DUR], [0, .1, 1, 1, .12, 0]) + .5 * E1 / np.abs(E1).max() + .6 * E2 / np.abs(E2).max() + .55 * E3 / max(1e-6, np.abs(E3).max()); RA = RA * (.35 + .65 * sint) + rui * (.018 + .085 * (1 - sint)) + chif
lej = filtra(np.tanh(RA * 1.5), 420, 2700); lej += .5 * filtra(lej, 900, 1500); den = filtra(np.tanh(RA * 1.3), 230, 4300); den += .4 * filtra(den, 400, 900)  # chiquita y lejos · adentro de la radio, más cerca
u = np.interp(t, [0, 6.9, 7.6, 11.8, 12.6, DUR], [0, 0, 1, 1, 0, 0]); lej /= np.abs(lej).max(); den /= np.abs(den).max(); rad = lej * (1 - u) + den * u
vol = np.interp(t, [0, 4.4, 4.7, 7, 7.6, 11.8, 12.8, 18.8, 19.6, 21.6, 27.5, 29.5, DUR], [.34, .42, .8, .78, .6, .55, .42, .4, .24, .17, .17, .36, .34]); pan = np.interp(t, [0, 12.2, 14, 16.5, 28.4, 31], [0, 0, -.1, -.7, -.7, 0]); an_ = (pan + 1) * np.pi / 4; sa = np.interp(t, [0, 12.4, 14, 28.5, 30.5], [.05, .05, .4, .4, .05])
for c_, k_ in ((0, np.cos(an_)), (1, np.sin(an_))): M[c_] += rad * vol * k_ * 1.25; H[c_] += rad * vol * sa * .5
# adentro: zumbido de las válvulas · pieza: lluvia en el vidrio
zu = (np.sin(2 * np.pi * 100 * t) + .5 * np.sin(2 * np.pi * 200 * t + 1) + .25 * np.sin(2 * np.pi * 300 * t)) * .02 * u; M += zu
ll = np.interp(t, [0, 11.9, 13.6, 28.6, 30.8, DUR], [.12, .12, 1, 1, .12, .12])
for c_ in (0, 1): x = filtra(rng.normal(size=N), 500, 7000); x /= x.std(); y = np.zeros(N); q = rng.integers(0, N, 900); y[q] = rng.random(900) ** 3 * 9; M[c_] += (x * .0125 + filtra(y, 1200, 6500) * .16) * ll; g = filtra(rng.normal(size=N), 60, 260); M[c_] += g / g.std() * .006 * ll
def pasa(s, d, g): x = T(d); q = filtra(rng.normal(size=len(x)), 90, 900); pon(q / q.std() * np.sin(np.pi * x / d) ** 2 * .14, s, g, 0, .3)
pasa(6.5, 1.5, .8); pasa(11.5, 1.5, .7); pasa(28.3, 2.6, .6)
clima([0, 1, 4.4, 6.8, 7.6, 11.6, 13, 18.6, 19.2, 24.8, 28.5, 31, DUR], [.25, .3, .2, .2, .8, .7, .3, .35, .75, .9, .6, .3, .25], 36.71)
[pon(filtra(rng.normal(size=1400), 900, 6500) * np.exp(-np.arange(1400) / 130), s, g, .45, .5) for s, g in ((18.72, .3), (18.79, .16))]  # la llave de la lámpara
# la segunda guitarra: acá, cerca, con todo el cuerpo (frase propia)
def cerca(n, s, g, pan_=.1, d=3.2): pon(nota(n, d), s, g, pan_, .45)
for i, n in enumerate((38, 50, 57, 62, 66, 69)): cerca(n, 19.1 + i * .03, .2, -.25 + .12 * i, 5.)
def liga(n0, n1, s, g):  # nota que sube estirando la cuerda
    a_, b_ = nota(n0), nota(n1); k = int(.13 * SR); w_ = np.clip((np.arange(len(a_)) - k) / (.05 * SR), 0, 1); pon(a_ * (1 - w_) + np.concatenate([np.zeros(k), b_[:-k]]) * w_, s, g, .1, .5)
for n, s, g in ((74, 19.75, .25), (76, 20.02, .21), (78, 20.29, .28), (74, 20.7, .21), (71, 20.97, .21), (69, 21.24, .24)): cerca(n, s, g)
liga(76, 78, 22.05, .2); [cerca(n, s, g) for n, s, g in ((73, 22.6, .17), (71, 23.1, .17), (69, 23.6, .18), (66, 24.3, .15), (50, 24.9, .24), (57, 24.96, .2), (62, 25.02, .2))]
liga(73, 74, 26.45, .28); [cerca(n, s, g) for n, s, g in ((69, 26.75, .2), (66, 27.3, .15), (62, 27.9, .14), (50, 28.1, .14))]
termina()
