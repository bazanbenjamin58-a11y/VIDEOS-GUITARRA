"""Banda del 723: python3 sonido.py VOZ.wav SALIDA.wav   (acordes y golpes propios, no es la grabación ni la melodía original)"""
import os; AQ = os.path.dirname(os.path.abspath(__file__)); exec(open(AQ + '/../../herramientas/adulto_sonido.py').read())
clima([0, 1, 4.3, 9.8, 12.3, 12.5, 14.5, 17, 22.4, 25.4, 28.6, 29.0, DUR], [.3, .5, .6, .8, 1.3, .3, .3, .5, .6, .8, 1.3, .2, 0], 43.65)
doble(.15, .5); doble(.45, .56, 1.0, .17, .5)                       # A
def arpegio(ns, t, g, paso=.3, f=lambda x: x, sala=.6):
    for i, n in enumerate(ns): x = f(cuerda(n, 2.6)); x[-6000:] *= np.linspace(1, 0, 6000); pon(x, t + i * paso, g * (1 - .05 * (i % 2)), -.3 + .12 * i, sala)
arpegio((41, 53, 57, 60, 64, 60), 4.4, .2); arpegio((38, 50, 57, 60, 65, 64), 6.4, .15); arpegio((46, 53, 58, 62, 57), 8.3, .13)   # tema lento
g = T(2.6); zu = np.sign(np.sin(2 * np.pi * 50 * g)) * .5 + .4 * np.sin(2 * np.pi * 150 * g) + .3 * np.sin(2 * np.pi * 350 * g); so = filtra(rng.normal(size=len(g)), 1500, 7000)
pon((filtra(zu, 60, 2600) * .05 + so * .045) * np.clip((g - .5) / 1.9, 0, 1) ** 1.6, 9.85, 1, 0, .1)                             # la ganancia sube
[pon(filtra(rng.normal(size=300), 1800, 7000) * np.exp(-np.arange(300) / 50), 10.45 + q, .05, .2, .1) for q in np.arange(0, 1.7, .17)]
doble(13.78, .44); doble(14.08, .5, 1.0, .2, .6)                   # K
doble(15.28, .47, .97, .2, .55); doble(16.36, .54, .94, .3, .8)     # I
g = T(5.5); cin = filtra(rng.normal(size=len(g)), 2500, 9000) * .02 + .012 * np.sin(2 * np.pi * 100 * g) * (1 + .3 * np.sin(2 * np.pi * 1.6 * g)); cin[:2000] *= np.linspace(0, 1, 2000); cin[-4000:] *= np.linspace(1, 0, 4000); pon(cin, 17.0, .8, 0, .05)
lata = lambda x: filtra(x, 380, 2300)                                # suena desde la cinta
arpegio((41, 53, 57, 60, 64, 60, 57, 53), 17.1, .2, .36, lata, .15); doble(20.77, .3, 1, .13, .1, lata); doble(21.07, .34, 1, .2, .1, lata); doble(21.85, .26, 1, .2, .1, lata)
[pon(cuerda(n, 3.4) * np.minimum(1, np.arange(int(3.4 * SR))[::-1] / 20000), 23.62 + .015 * i, .16, -.4 + .16 * i, .7) for i, n in enumerate((41, 48, 53, 57, 60, 64))]; pon(golpe(.6), 23.62, .3)
arpegio((38, 50, 57, 60), 25.6, .09, .34); g = T(2.7); pon(filtra(rng.normal(size=len(g)), 500, 5000) * (g / 2.7) ** 7 * .13, 26.45, 1, 0, .1); pon(reves(2.6) * .5, 26.55, .2, 0, .2)
termina()
