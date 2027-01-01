"""Banda del 725: python3 sonido.py VOZ.wav SALIDA.wav   (música propia). Cada guitarra es una nota: suenan cuando gira cada una. En las notas, seis tonos suben y terminan casi iguales: el "casi empate" también se escucha."""
import os; AQ = os.path.dirname(os.path.abspath(__file__)); exec(open(AQ + '/../../herramientas/adulto_sonido.py').read())
caja_ = T(.35); IR = sum(a * np.sin(2 * np.pi * f * caja_ + i) * np.exp(-caja_ * d) for i, (f, a, d) in enumerate(((98, 1, 26), (196, .9, 32), (287, .5, 38), (392, .45, 44), (540, .3, 55), (780, .22, 70), (1150, .14, 90)))); IR /= np.sqrt((IR ** 2).sum()); CACHE = {}
def conv(c, h): m = len(c) + len(h); return np.fft.irfft(np.fft.rfft(c, m) * np.fft.rfft(h, m), m)[:len(c)]
def nota(n, d=3.):  # cuerda de acero con caja de madera y toque de dedo
    if (n, d) not in CACHE: c = cuerda(n, d); c = c * .75 + conv(c, IR) * .32; c[:900] += filtra(rng.normal(size=900), 1500, 7000) * np.exp(-np.arange(900) / 90) * .07; c[-3000:] *= np.linspace(1, 0, 3000); CACHE[n, d] = c * .17 / np.sqrt((c[:SR // 2] ** 2).mean())  # parejas: la caja agranda mucho el Sol grave
    return CACHE[n, d]
def apagada(n): c = nota(n)[:int(.5 * SR)].copy(); return filtra(c, 60, 2200) * np.exp(-T(.5) * 13)
def tapa_(g=1., k=1.):  # toque con los dedos en la tapa
    x = filtra(rng.normal(size=int(.35 * SR)), 300, 3800) * np.exp(-T(.35) * 190); return conv(x, IR) * 1.6 * g + golpe(.8 * k)[:len(x)] * .35 * g
def aire(s, d, g, pan=0.):  # el aire que mueve cada guitarra al girar
    x = T(d); q = filtra(rng.normal(size=len(x)), 250, 2600); pon(q / q.std() * np.sin(np.pi * x / d) ** 3 * .1, s, g, pan, .3)
def taco(s, g, k=1.): x = T(.16); pon((np.sin(2 * np.pi * 1180 * k * x) + .6 * np.sin(2 * np.pi * 1890 * k * x)) * np.exp(-x * 46), s, g, .15, .35)
G0 = [43, 47, 50, 55, 59, 62]; ORD = (0, 1, 2, 1, 2, 3); PX = (-.6, 0, .6, -.6, 0, .6)  # una nota por guitarra: Sol mayor abierto
def vuelta(t0, g, NO=G0, desde=0.):
    for k in range(6):
        s = t0 + .13 * ORD[k]
        if s + .1 >= desde: aire(s + .1, .95, g * .8, PX[k])
        elif s + .9 > 0: aire(0, .55, g * .6, PX[k])
        if 0 <= s + .72 + .045 * (k > 2) < DUR - .05: pon(nota(NO[k]), s + .72 + .045 * (k > 2), g * .34, PX[k] * .7, .45)
def rasgueo(NO, s, g, paso=.022, d=5.): [pon(nota(n, d), s + paso * i, g * (1 - .06 * i), -.35 + .14 * i, .45) for i, n in enumerate(NO)]
CO = .3  # corchea
def ritmo(s0, s1, AC, g):  # bajo, dedos y tapa
    n = 0
    while s0 + n * CO < s1 - .05:
        s, A, q = s0 + n * CO + rng.normal() * .004, AC[(n // 8) % len(AC)], n % 8
        if q in (0, 3, 6): pon(nota(A[0] if q != 3 else A[1], 1.6), s, g * (.3 if q == 0 else .2), -.15, .2)
        if q in (2, 5, 7): [pon(apagada(m), s + .006 * i, g * .3, .25, .25) for i, m in enumerate(A[2:])]
        elif q in (1, 4): pon(nota(A[2 + (n // 4) % 3], 1.4), s, g * .15, .35, .35)
        if q in (2, 6): pon(tapa_(1., 1 + .1 * (q == 6)), s, g * .34, .05, .3)
        elif q % 2: pon(filtra(rng.normal(size=1600), 4500, 12000) * np.exp(-np.arange(1600) / 210), s, g * .05, -.3, .1)
        n += 1
# A: terminan de girar, cartel, a elegir
pon(tapa_(1.2, .8), .03, .5); vuelta(-.62, .9); pon(reves(.3) * .25, 0, .1)
ritmo(1.2, 4.2, [(43, 50, 55, 59, 62), (40, 47, 55, 59, 64)], 1.15)
[taco(4.42 + .24 * i, .1 if i < 3 else .15, 1 if i < 3 else 1.33) for i in range(4)]; pon(tapa_(.9, .7), 4.25, .3); pon(tapa_(.9, .9), 4.95, .2)
ritmo(5.4, 9.05, [(48, 55, 60, 64, 67), (50, 57, 60, 66, 69)], 1.25)
vuelta(T_GIRO, 1.1); rasgueo([43, 50, 55, 59, 62, 67], 10.62, .2)
# B: la cinco, cálido y quieto
pon(tapa_(1, .6), 11.25, .3); rasgueo([40, 47, 52, 55, 59, 66], 11.3, .2, .05, 5.)
[pon(nota(n, 4.), s, .13, p, .7) for n, s, p in ((71, 12.45, .4), (67, 13.05, .2), (66, 13.65, .35), (64, 14.55, .1), (59, 15.15, -.1), (62, 15.75, .2))]; pon(nota(36.0 + 4, 5.), 13.95, .2, 0, .4)
# C: se va la luz
clima([0, 10.9, 11.6, 16.2, 16.6, 19.3, 20.6, 23.4, 24.6, 24.9, DUR], [0, 0, .45, .45, .6, .8, 1.3, 1.2, .5, 0, 0], 41.2)
pon(tapa_(1, .6), 16.45, .35); [pon(apagada(n), 16.5 + .6 * i, .16, (-1) ** i * .3, .6) for i, n in enumerate((40, 47, 40, 52, 40))]
def llave(s, g, k=1.): pon(filtra(rng.normal(size=1800), 700, 5200) * np.exp(-np.arange(1800) / 150), s, g, .1, .6); pon(golpe(1.3 * k), s + .012, g * .8, 0, .7)
llave(16.45 + T_NOCHE, .4); x = T(1.3); pon(np.sin(2 * np.pi * np.cumsum(np.interp(x, [0, 1.3], [210, 46])) / SR) * np.exp(-x * 1.6) * .5, 16.45 + T_NOCHE, .28, 0, .5)
# D: seis tonos que suben y llegan casi iguales
D0 = 21.95; x = T(2.9); FIN_ = [392 * 2 ** (c / 1200) for c in (0, -34, 9, -17, 2, 26)]
for k, f1 in enumerate(FIN_):
    s = .1 + .05 * k; q = np.clip((x - s) / (T_EMPATE + .1 * np.sin(k * 2.4) - s), 0, 1); q = q * q * (3 - 2 * q) + .05 * np.sin(k * 1.9 + 5 * q) * np.sin(np.pi * q); fr = 98 * (f1 / 98) ** np.clip(q, 0, 1.1); ph = 2 * np.pi * np.cumsum(fr) / SR
    y = (np.sin(ph) + .35 * np.sin(2 * ph) + .2 * np.sin(3 * ph)) * np.clip((x - s) / .08, 0, 1) * np.interp(x, [0, T_EMPATE, T_EMPATE + .1, 2.55, 2.85], [.5, .75, 1, .8, 0]); pon(y, D0, .04, PX[k], .5); pon(filtra(rng.normal(size=700), 2500, 9000) * np.exp(-np.arange(700) / 60), D0 + s, .09, PX[k], .3)
pon(golpe(.7), D0 + T_EMPATE, .5, 0, .7); [pon(nota(n, 3.), D0 + T_EMPATE + .01 * i, .16, -.3 + .2 * i, .6) for i, n in enumerate((43, 55, 62, 67))]
# E: vuelve la luz
llave(24.7, .34, 1.2); rasgueo([43, 50, 55, 59, 62, 67], 24.75, .24); ritmo(25.35, 30.2, [(48, 55, 60, 64, 67), (43, 50, 55, 59, 62)], 1.2); vuelta(24.7 + T_VUELVE, 1.5)
termina()
