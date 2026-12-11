# Música de fondo y efectos sintetizados con numpy (sin archivos externos)
import numpy as np

NIVEL = dict(tierno=0.2, curioso=0.2, terror=0.32, saltarin=0.18, chip=0.16, ruta=0.2)
_rng = np.random.default_rng(11)


def nota(n):  # número MIDI -> Hz
    return 440.0 * 2 ** ((n - 69) / 12)


def tt(d, SR):
    return np.arange(int(d * SR)) / SR


def env(d, SR, a=0.005, dec=4.0):
    t = tt(d, SR)
    return np.minimum(1, t / a) * np.exp(-t * dec)


def pluck(f, d, SR, dec=5.0, brillo=0.5):
    t = tt(d, SR)
    s = sum((brillo ** (k - 1)) * np.sin(2 * np.pi * f * k * t) * np.exp(-t * dec * (1 + 0.6 * k)) for k in range(1, 7))
    return s * np.minimum(1, t / 0.003)


def marimba(f, d, SR):
    t = tt(d, SR)
    return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 18)) * np.exp(-t * 6) * np.minimum(1, t / 0.002)


def cuadrada(f, d, SR, duty=0.5, dec=3.0):
    t = tt(d, SR)
    ph = (f * t) % 1.0
    return (np.where(ph < duty, 1.0, -1.0)) * np.exp(-t * dec) * np.minimum(1, t / 0.002) * np.minimum(1, (d - t) / 0.01)


def triangulo(f, d, SR, dec=2.0):
    t = tt(d, SR)
    ph = (f * t) % 1.0
    return (4 * np.abs(ph - 0.5) - 1) * np.exp(-t * dec) * np.minimum(1, (d - t) / 0.01)


def lp(x, k):
    return np.convolve(x, np.ones(k) / k, "same")


def ruido(d, SR):
    return _rng.uniform(-1, 1, int(d * SR))


def poner(buf, s, t, SR, g=1.0):
    i = int(t * SR)
    n = min(len(s), len(buf) - i)
    if n > 0:
        buf[i:i + n] += g * s[:n]


def pista(kind, dur, SR):
    N = int((dur + 1) * SR)
    b = np.zeros(N)
    if kind == "tierno":          # ukelele + glockenspiel, Do mayor, 104 bpm
        bpm = 104
        beat = 60 / bpm
        prog = [(60, 64, 67), (55, 59, 62), (57, 60, 64), (53, 57, 60)]
        mel = [76, 79, 81, 79, 76, 74, 72, 74, 76, 79, 84, 81, 79, 76, 74, 72]
        t, k = 0.0, 0
        while t < dur + 1:
            ch = prog[(k // 4) % 4]
            for j, n in enumerate(ch if k % 2 == 0 else ch[::-1]):
                poner(b, pluck(nota(n), 0.9, SR, dec=4), t + j * 0.018, SR, 0.22)
            poner(b, pluck(nota(ch[0] - 12), 0.9, SR, dec=3), t, SR, 0.3 if k % 2 == 0 else 0.0)
            if k % 2 == 0:
                poner(b, marimba(nota(mel[(k // 2) % len(mel)]), 0.8, SR), t, SR, 0.16)
            t += beat / 1
            k += 1
    elif kind == "curioso":       # pizzicato misterioso + tic-tac, La menor
        bpm = 112
        beat = 60 / bpm
        seq = [57, 64, 60, 64, 57, 65, 60, 65, 56, 64, 59, 64, 57, 64, 60, 69]
        t, k = 0.0, 0
        while t < dur + 1:
            poner(b, pluck(nota(seq[k % 16]), 0.5, SR, dec=9, brillo=0.35), t, SR, 0.4)
            if k % 2 == 0:
                tic = np.sin(2 * np.pi * (2600 if k % 4 == 0 else 2000) * tt(0.03, SR)) * np.exp(-tt(0.03, SR) * 160)
                poner(b, tic, t, SR, 0.12)
            if k % 8 == 0:
                poner(b, pluck(nota(seq[k % 16] - 24), 1.6, SR, dec=1.5, brillo=0.2), t, SR, 0.35)
            t += beat / 2
            k += 1
    elif kind == "terror":        # dron grave, viento, latidos, nota disonante
        t = tt(dur + 1, SR)
        dr = (np.sin(2 * np.pi * 55 * t) + 0.7 * np.sin(2 * np.pi * 55.6 * t) + 0.4 * np.sin(2 * np.pi * 82.4 * t + 0.5 * np.sin(2 * np.pi * 0.2 * t)))
        b += dr * 0.28 * np.minimum(1, t / 1.5)
        w = lp(ruido(dur + 1, SR), 60) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.17 * t)) * 3
        b += w * 0.35
        hi = np.sin(2 * np.pi * 740 * t) * 0.05 * np.sin(np.pi * np.clip(t / 6.5, 0, 1)) + np.sin(2 * np.pi * 784 * t) * 0.04 * np.sin(np.pi * np.clip(t / 6.5, 0, 1))
        b += hi
        hb = np.sin(2 * np.pi * (48 + 30 * np.exp(-tt(0.18, SR) * 25)) * tt(0.18, SR)) * np.exp(-tt(0.18, SR) * 18)
        tb = 0.4
        while tb < 6.6:
            poner(b, hb, tb, SR, 0.9)
            poner(b, hb, tb + 0.24, SR, 0.6)
            tb += 0.95 - 0.04 * tb
    elif kind == "saltarin":      # chiptune alegre
        bpm = 128
        beat = 60 / bpm
        bass = [48, 48, 55, 55, 53, 53, 55, 55]
        arp = [[72, 76, 79], [71, 74, 79], [69, 72, 77], [71, 74, 79]]
        t, k = 0.0, 0
        while t < dur + 1:
            poner(b, triangulo(nota(bass[(k // 2) % 8]), beat * 0.45, SR, dec=3), t, SR, 0.5)
            a = arp[(k // 8) % 4]
            poner(b, cuadrada(nota(a[k % 3]), beat * 0.22, SR, duty=0.25, dec=8), t, SR, 0.12)
            if k % 4 == 2:
                poner(b, lp(ruido(0.05, SR), 2) * np.exp(-tt(0.05, SR) * 60), t, SR, 0.25)
            t += beat / 2
            k += 1
    elif kind == "chip":          # chiptune tranquilo de mundo de cubos
        bpm = 100
        beat = 60 / bpm
        mel = [67, 0, 72, 74, 76, 0, 74, 72, 69, 0, 72, 74, 72, 0, 67, 0]
        bass = [48, 43, 45, 41]
        t, k = 0.0, 0
        while t < dur + 1:
            if k % 4 == 0:
                poner(b, triangulo(nota(bass[(k // 8) % 4]), beat * 1.8, SR, dec=1.0), t, SR, 0.45)
            n = mel[k % 16]
            if n:
                poner(b, cuadrada(nota(n), beat * 0.4, SR, duty=0.5, dec=4), t, SR, 0.08)
                poner(b, triangulo(nota(n), beat * 0.45, SR, dec=4), t, SR, 0.15)
            t += beat / 2
            k += 1
    elif kind == "ruta":          # marimba + colchón suave
        bpm = 110
        beat = 60 / bpm
        prog = [(62, 66, 69), (59, 62, 66), (55, 59, 62), (57, 61, 64)]
        tq = tt(dur + 1, SR)
        t, k = 0.0, 0
        while t < dur + 1:
            ch = prog[(k // 8) % 4]
            poner(b, marimba(nota(ch[k % 3] + 12), 0.6, SR), t, SR, 0.22)
            if k % 8 == 0:
                for n in ch:
                    d = beat * 4.2
                    s = np.sin(2 * np.pi * nota(n) * tt(d, SR)) * np.sin(np.pi * tt(d, SR) / d)
                    poner(b, s, t, SR, 0.08)
                poner(b, pluck(nota(ch[0] - 12), 1.5, SR, dec=2), t, SR, 0.3)
            t += beat / 2
            k += 1
    b /= max(1e-6, np.abs(b).max())
    return b


def sfx(kind, SR):
    T = lambda d: tt(d, SR)
    if kind == "pop":
        return np.sin(2 * np.pi * (500 + 700 * np.exp(-T(.1) * 35)) * T(.1)) * np.exp(-T(.1) * 30)
    if kind == "whoosh":
        d = .45
        return lp(ruido(d, SR), 25) * np.sin(np.pi * T(d) / d) ** 2 * 3
    if kind == "paso":
        s = np.sin(2 * np.pi * (90 + 60 * np.exp(-T(.08) * 40)) * T(.08)) * np.exp(-T(.08) * 40) * .6
        poner(s, lp(ruido(.05, SR), 3) * np.exp(-T(.05) * 80), 0, SR, .3)
        return s
    if kind == "puerta":
        d = .7
        return np.sin(2 * np.pi * np.cumsum(300 + 250 * np.sin(2 * np.pi * 3 * T(d))) / SR) * np.sin(np.pi * T(d) / d) * .3 + lp(ruido(d, SR), 4) * .1
    if kind == "aire":
        d = 1.4
        return lp(ruido(d, SR), 12) * np.sin(np.pi * T(d) / d) * 1.6
    if kind == "ding":
        return (np.sin(2 * np.pi * 1568 * T(.6)) + .4 * np.sin(2 * np.pi * 3136 * T(.6))) * np.exp(-T(.6) * 7)
    if kind == "ok":
        return sum(np.sin(2 * np.pi * f * T(.5)) * np.exp(-np.maximum(0, T(.5) - d) * 9) * (T(.5) > d)
                   for f, d in ((1046.5, 0), (1318.5, .08), (1568, .16)))
    if kind == "agua":
        d = 1.6
        return lp(ruido(d, SR), 2) * np.minimum(1, T(d) / .2) * np.minimum(1, (d - T(d)) / .4) * .6
    if kind == "lluvia":
        d = 3.0
        return lp(ruido(d, SR), 2) * np.minimum(1, T(d) / .5) * np.minimum(1, (d - T(d)) / .6) * .5
    if kind == "sube":
        d = 1.2
        return np.sin(2 * np.pi * np.cumsum(250 + 700 * (T(d) / d) ** 2) / SR) * np.minimum(1, T(d) / .05) * np.exp(-np.maximum(0, T(d) - 1.0) * 20) * .5
    if kind == "boom":
        d = 1.2
        return (np.sin(2 * np.pi * (40 + 60 * np.exp(-T(d) * 8)) * T(d)) * np.exp(-T(d) * 3) + lp(ruido(d, SR), 6) * np.exp(-T(d) * 5) * .8)
    if kind == "thunk":
        return np.sin(2 * np.pi * (80 + 70 * np.exp(-T(.2) * 30)) * T(.2)) * np.exp(-T(.2) * 18)
    if kind == "crujido":
        d = .9
        s = np.zeros(int(d * SR))
        for k in range(14):
            i = int(_rng.uniform(0, d - .05) * SR)
            c = np.diff(ruido(.03, SR), prepend=0) * np.exp(-T(.03) * 120)
            s[i:i + len(c)] += c
        return s * .9 + np.sin(2 * np.pi * 70 * T(d)) * np.sin(np.pi * T(d) / d) * .3
    if kind == "bloque":
        return (np.diff(ruido(.09, SR), prepend=0) * np.exp(-T(.09) * 50) * .7 + np.sin(2 * np.pi * 160 * T(.09)) * np.exp(-T(.09) * 45))
    if kind == "click":
        return np.diff(ruido(.02, SR), prepend=0) * np.exp(-T(.02) * 300) * 1.5 + np.sin(2 * np.pi * 3000 * T(.02)) * np.exp(-T(.02) * 250) * .5
    if kind == "zumbido_luz":
        d = .5
        return np.sign(np.sin(2 * np.pi * 120 * T(d))) * .12 * np.exp(-T(d) * 4) + np.sin(2 * np.pi * 1200 * T(d)) * .2 * np.exp(-T(d) * 6)
    if kind == "susto":     # golpe orquestal disonante
        d = 1.4
        t = T(d)
        s = sum(np.sign(np.sin(2 * np.pi * f * t)) * .25 + np.sin(2 * np.pi * f * 2.01 * t) * .3 for f in (110, 116.5, 155.6, 233))
        return lp(s, 6) * np.exp(-t * 3) * np.minimum(1, t / .01) + np.sin(2 * np.pi * (45 + 50 * np.exp(-t * 10)) * t) * np.exp(-t * 3) * 1.2
    if kind == "chillido":
        d = .5
        return np.sin(2 * np.pi * np.cumsum(1800 + 900 * np.sin(2 * np.pi * 14 * T(d))) / SR) * np.sin(np.pi * T(d) / d) * .5
    if kind == "cometa":    # risa / sonido gracioso
        d = .6
        return sum(np.sin(2 * np.pi * f * T(d)) * (np.abs(np.sin(2 * np.pi * 8 * T(d)))) for f in (523, 659)) * np.exp(-T(d) * 3) * .4
    if kind == "brillo":
        d = .9
        s = np.zeros(int(d * SR))
        for k, f in enumerate((1568, 2093, 2637, 3136)):
            poner(s, np.sin(2 * np.pi * f * T(.4)) * np.exp(-T(.4) * 10), k * .07, SR, .5)
        return s
    if kind == "salto":
        d = .25
        return np.sign(np.sin(2 * np.pi * np.cumsum(300 + 900 * T(d) / d) / SR)) * np.exp(-T(d) * 6) * .25
    if kind == "balido":
        d = .7
        t = T(d)
        f = 330 * (1 + .04 * np.sin(2 * np.pi * 22 * t))
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * (.5 + .5 * np.sin(2 * np.pi * 22 * t)) * np.sin(np.pi * t / d) * .5
    if kind == "trazo":
        d = .5
        return np.sin(2 * np.pi * np.cumsum(600 + 900 * T(d) / d) / SR) * np.sin(np.pi * T(d) / d) * .25
    if kind == "pin":
        s = np.zeros(int(.35 * SR))
        poner(s, sfx("pop", SR), 0, SR, .8)
        poner(s, np.sin(2 * np.pi * 1760 * T(.3)) * np.exp(-T(.3) * 12), .03, SR, .4)
        return s
    if kind == "goteo":
        return np.sin(2 * np.pi * (900 + 900 * T(.08) / .08) * T(.08)) * np.exp(-T(.08) * 40)
    if kind == "uy":        # nota descendente de sorpresa
        d = .5
        return np.sin(2 * np.pi * np.cumsum(900 - 500 * T(d) / d) / SR) * np.exp(-T(d) * 4) * .4
    return np.sin(2 * np.pi * (500 + 700 * np.exp(-T(.1) * 35)) * T(.1)) * np.exp(-T(.1) * 30)
