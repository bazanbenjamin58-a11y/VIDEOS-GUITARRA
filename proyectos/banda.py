"""Banda con sonidos grabados (MuseScore_General, licencia MIT) tocada "con mano humana" para mastil_video.py.

Necesita:  apt-get install -y fluidsynth musescore-general-soundfont
"""
import math, os, struct, subprocess, tempfile, wave
import numpy as np
import cuerdas

SR = 44100
SF = "/usr/share/sounds/sf3/MuseScore_General_Full.sf3"
REALES = {25: ((("mic", 1.0), ("pas", 0.35)), 0), 26: ((("pas", 1.0), ("mic", 0.3)), 0), 27: ((("twang", 1.0),), 0),
          29: ((("twang", 1.0),), 3.0), 30: ((("twang", 1.0),), 5.0)}
AIRE = {6: 40, 5: 45, 4: 50, 3: 55, 2: 59, 1: 64}
# trastes de la 6ª a la 1ª y dedos
FORMAS = {
    "SOL": ((3, 2, 0, 0, 0, 3), (2, 1, 0, 0, 0, 3)), "DO": ((None, 3, 2, 0, 1, 0), (0, 3, 2, 0, 1, 0)),
    "RE": ((None, None, 0, 2, 3, 2), (0, 0, 0, 1, 3, 2)), "MI m": ((0, 2, 2, 0, 0, 0), (0, 2, 3, 0, 0, 0)),
    "LA m": ((None, 0, 2, 2, 1, 0), (0, 0, 2, 3, 1, 0)), "FA": ((1, 3, 3, 2, 1, 1), (1, 3, 4, 2, 1, 1)),
    "RE7": ((None, None, 0, 2, 1, 2), (0, 0, 0, 2, 1, 3)), "SOL7": ((3, 2, 0, 0, 0, 1), (3, 2, 0, 0, 0, 1)),
    "MI": ((0, 2, 2, 1, 0, 0), (0, 2, 3, 1, 0, 0)), "LA": ((None, 0, 2, 2, 2, 0), (0, 0, 1, 2, 3, 0)),
    "SI7": ((None, 2, 1, 2, 0, 2), (0, 2, 1, 3, 0, 4))}


def notas_acorde(nom):
    return [AIRE[6 - i] + f for i, f in enumerate(FORMAS[nom][0]) if f is not None]


def _var(n):
    b = [n & 127]
    while n > 127:
        n >>= 7
        b.insert(0, (n & 127) | 128)
    return bytes(b)


def toca(ev, programa, dur, canal=0):
    """ev: [(t, bytes)] -> wav mono/estéreo como numpy (N, 2)"""
    if canal == 0 and programa in REALES:          # las guitarras salen de grabaciones con varias tomas por nota
        b, dr = REALES[programa]
        return cuerdas.toca(ev, b, dur, programa, dr)
    ev = sorted([(0.0, bytes([0xC0 | canal, programa]))] * (canal != 9) + ev, key=lambda e: e[0])
    out, ult = b"", 0
    for t, m in ev:
        k = int(round(max(0, t) * 1000))
        out += _var(k - ult) + m
        ult = k
    out += _var(max(0, int(dur * 1000) - ult)) + b"\xff\x2f\x00"
    mid = b"MThd" + struct.pack(">IHHH", 6, 0, 1, 500) + b"MTrk" + struct.pack(">I", len(out) + 7) + b"\x00\xff\x51\x03\x07\xa1\x20" + out
    with tempfile.TemporaryDirectory() as d:
        open(d + "/a.mid", "wb").write(mid)
        subprocess.run(["fluidsynth", "-ni", "-q", "-R", "0", "-C", "0", "-g", "0.5", "-r", str(SR), "-F", d + "/a.wav", SF, d + "/a.mid"], check=True, capture_output=True)
        w = wave.open(d + "/a.wav")
        x = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, 2) / 32768
    n = int(dur * SR)
    return np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n]


def on(c, n, v):
    return bytes([0x90 | c, int(n), int(max(1, min(127, v)))])


def off(c, n):
    return bytes([0x80 | c, int(n), 0])


def bend(c, cents):
    q = int(max(0, min(16383, 8192 + cents * 40.96)))
    return bytes([0xE0 | c, q & 127, q >> 7])


def eq(x, f):
    n = len(x)
    return np.fft.irfft(np.fft.rfft(x, axis=0) * f(np.fft.rfftfreq(n, 1 / SR))[:, None], n, axis=0)


def agudos(fc):
    return lambda f: (f / fc) ** 2 / (1 + (f / fc) ** 2)


# por estilo: programa de la melodía, batería, nivel de cada parte en dB (respecto de la melodía)
ESTILOS = dict(
    balada=dict(mel=25, acomp="arpegio", pad=48, bat=None, niv=dict(gtr=-15, bajo=-12, pad=-24), sala=0.34, gira=0.03),
    pop=dict(mel=25, acomp="rasgueo", pad=89, bat="pop", niv=dict(gtr=-11, bajo=-8, pad=-23, bat=-10), sala=0.24, gira=0.0),
    gospel=dict(mel=26, acomp="contra", pad=17, bat="shuffle", niv=dict(gtr=-13, bajo=-5, pad=-14, bat=-9), sala=0.18, gira=0.0),
    rock=dict(mel=29, acomp="potencia", pad=None, bat="rock", niv=dict(gtr=-20, bajo=-10, bat=-10), sala=0.15, gira=0.0))


def sonido(v):
    c, r = v.c, np.random.default_rng(v.c["num"])
    e = ESTILOS[c.get("estilo", "balada")]
    acordes = c.get("tipo") == "acordes"
    T, dur, comp, tot = v.T, v.dur, c.get("compas", 4), v.total
    anac = c.get("anacrusa", 0)                 # pulsos antes del primer compás
    sw = lambda b: b + (0.16 if e["acomp"] == "contra" and abs(b % 1 - 0.5) < 0.01 else 0)
    j = lambda s=0.008: float(np.clip(r.normal(0, s), -2 * s, 2 * s))
    fuerte = lambda b: 10 if abs((b - anac) % comp) < 0.01 else 4 if abs((b - anac) % 1) < 0.01 else -5
    st = {}

    def rasga(ev, t, ns, vel, abajo=True, largo=1.0, paso=0.012):
        orden = ns if abajo else ns[::-1][:4]
        for i, n in enumerate(orden):
            q = t + i * paso * r.uniform(0.75, 1.25)
            ev += [(q, on(0, n, vel - i * 1.6 + r.normal(0, 3))), (q + largo, off(0, n))]

    # melodía
    if not acordes:
        ev, der = [], 0.0
        for i, n in enumerate(v.notas):
            der = 0.75 * der + r.normal(0, 0.007)
            largo = n["d"] > 1.6 * v.p
            t = T(sw(n["b"])) + 0.006 + float(np.clip(der + (0.012 if largo else 0), -0.022, 0.030))
            sig = [m for m in v.notas[i + 1:] if m["s"] == n["s"]]
            fin = min(n["t"] + n["d"] + 0.10, T(sw(sig[0]["b"])) - 0.012 if sig else 1e9, dur - 0.05)
            if i == len(v.notas) - 1:
                fin = dur - 0.1
            m = AIRE[n["s"]] + n["f"]
            fr = math.sin(math.pi * ((n["b"] - anac) % (4 * comp)) / (4 * comp)) * 8        # la frase crece y descansa
            ev += [(t, on(0, m, 72 + 1.3 * fuerte(n["b"]) + 1.6 * fr + (5 if largo else 0) + r.normal(0, 5))), (fin, off(0, m)), (t - 0.004, bend(0, 0))]
            if n["f"] >= 2 and n["d"] > 0.5 and r.random() < 0.6:       # llega apenas de abajo, como un dedo real
                for k in range(6):
                    ev.append((t + 0.012 * k, bend(0, -(70 if e["mel"] == 29 else 45) * (1 - k / 5) ** 1.3)))
            if n["d"] > 0.85:                      # vibrato que entra de a poco
                q = t + 0.32
                ra, va = r.uniform(4.3, 5.4), r.uniform(0.5, 1.2)
                while q < min(fin, n["t"] + n["d"]) - 0.03:
                    u = min(1, (q - t - 0.32) / 0.5)
                    ev.append((q, bend(0, ((16 if e["mel"] == 29 else 11) * va if n["f"] else 0) * u * math.sin(2 * math.pi * ra * (q - t)))))
                    q += 0.015
        x = toca(ev, e["mel"], dur)
        st["mel"] = eq(x, lambda f: agudos(85)(f) * (1 + 0.45 * np.exp(-((f - 2300) / 1300) ** 2)))

    fin_b = tot
    acs = [(b, n, (v.acs[i + 1][0] if i + 1 < len(v.acs) else fin_b)) for i, (b, n) in enumerate(v.acs)]
    en = lambda b: next((n for a, n, z in acs[::-1] if a <= b + 0.01), acs[0][1])

    # guitarra de acompañamiento
    ev = []
    if not acordes:                                # rasgueo de entrada
        rasga(ev, 0.06, notas_acorde(acs[0][1]), 74, True, v.T(0) - 0.1, 0.03)
    if acordes:
        for b, d in v.golpes:
            prox = next((q for q, _ in v.golpes if q > b), tot)
            rasga(ev, T(b) + j(0.006), notas_acorde(en(b)), (88 if d == "d" else 68) + fuerte(b), d == "d", max(0.15, T(prox) - T(b) - 0.01))
    elif e["acomp"] == "arpegio":
        b = anac
        while b < tot - 0.01:
            ns = notas_acorde(en(b))
            k = (b - anac) % comp
            alto = ns[-3:]
            if k < 0.01:
                n = [ns[0], alto[1]]
            else:
                if k == 0.5:
                    dib = [(0, 1, 2, 1, 0, 1, 2), (0, 2, 1, 2, 0, 2, 1), (1, 2, 0, 1, 2, 1, 0)][r.integers(3)]
                n = [alto[dib[(int(k * 2) - 1) % 7]]]
                if abs(k % 1 - 0.5) < 0.01 and r.random() < 0.22:      # a veces deja respirar
                    n = []
            for q in n:
                t = T(b) + j(0.009)
                ev += [(t, on(0, q, 58 + fuerte(b) + r.normal(0, 7))), (min(t + r.uniform(1.2, 2.2), dur), off(0, q))]
            b += 0.5
    elif e["acomp"] == "rasgueo":
        b = anac
        while b < tot - 0.01:
            for o, d in ((0, 1), (1, 1), (1.5, 0), (2.5, 0), (3, 1), (3.5, 0)):
                if o < comp and b + o < tot:
                    rasga(ev, T(b + o) + j(), notas_acorde(en(b + o)), (72 if d else 56) + fuerte(b + o), bool(d), 0.42)
            b += comp
    elif e["acomp"] == "contra":
        b = anac + 1
        while b < tot - 0.01:
            rasga(ev, T(b) + j(), notas_acorde(en(b))[-4:], 74 + r.normal(0, 5), True, 0.16, 0.006)
            b += 2
    else:                                          # rock: quintas en corcheas, con la mano apoyada
        b = anac
        while b < tot - 0.01:
            ra = notas_acorde(en(b))[0]
            lib = (b - anac) % 4 in (0, 2.5)
            rasga(ev, T(b) + j(0.006), [ra, ra + 7, ra + 12], (96 if lib else 74) + r.normal(0, 4), True, 0.42 if lib else 0.13, 0.004)
            b += 0.5
    if not acordes:
        rasga(ev, T(tot) if e["acomp"] in ("contra", "potencia") else T(tot) + 0.02, notas_acorde(acs[-1][1]), 78, True, dur - T(tot), 0.03)
    else:
        rasga(ev, T(tot), notas_acorde(acs[0][1]), 86, True, dur - T(tot), 0.03)
    x = toca(ev, 27 if acordes and e["acomp"] == "potencia" else 30 if e["acomp"] == "potencia" else 27 if e["acomp"] == "contra" else 25, dur)
    st["mel" if acordes else "gtr"] = eq(x, agudos(70 if acordes else 190 if e["acomp"] != "potencia" else 110))

    # bajo
    ev = []
    for i, (a, nom, z) in enumerate(acs):
        ra = notas_acorde(nom)[0]
        ra = ra - 12 if ra >= 40 else ra
        ra = ra + 12 if ra < 28 else ra
        b = max(a, anac)
        while b < z - 0.01:
            k = (b - anac) % comp
            if e["acomp"] == "potencia":
                ps, n = 0.5, ra
            elif e["acomp"] == "contra":
                ps, n = 1, ra + (0, 4, 7, 9)[int(k) % 4]
            elif e["bat"]:
                ps, n = (1.5 if k < 0.01 else 0.5 if abs(k - 1.5) < 0.01 else 2), ra
            else:
                ps, n = comp, ra
            ps = min(ps, z - b)
            t = T(b) + j(0.006)
            ev += [(t, on(0, n, 84 + fuerte(b) + r.normal(0, 4))), (T(b + ps) - 0.03, off(0, n))]
            b += ps
    ra = notas_acorde((acs[0] if acordes else acs[-1])[1])[0]
    ra = ra - 12 if ra >= 40 else ra
    ev += [(T(tot), on(0, ra, 86)), (dur - 0.3, off(0, ra))]
    st["bajo"] = eq(toca(ev, 32 if e["acomp"] in ("contra", "arpegio") else 33, dur), agudos(38))

    # colchón: cuerdas, sintetizador u órgano
    if e["pad"] is not None:
        ev = []
        for i, (a, nom, z) in enumerate(acs + [(tot, (acs[0] if acordes else acs[-1])[1], None)]):
            ns = sorted({60 + (m % 12) - (12 if m % 12 > 7 else 0) for m in notas_acorde(nom)})
            for n in ns:
                ev += [(T(max(a, 0)) + j(0.01) + 0.01, on(0, n, 62)), ((T(z) + 0.06 if z is not None else dur - 0.4), off(0, n))]
        st["pad"] = eq(toca(ev, e["pad"], dur), agudos(220))

    # batería
    if e["bat"]:
        ev = []
        g = lambda b, n, vel: ev.append((T(b) + j(0.005), on(9, n, vel + r.normal(0, 5))))
        ncomp = int(round((tot - anac) / comp))
        for m in range(ncomp):
            b0 = anac + m * comp
            relleno = m % 4 == 3 and m < ncomp - 1
            if m % 8 == 0:
                g(b0, 49, 78)
            for k in range(comp * 2):
                o = k / 2
                if e["bat"] == "shuffle":
                    if k % 2 == 0:
                        g(b0 + o, 51, 70 + (8 if k % 4 == 2 else 0))
                    elif k % 4 == 3:
                        g(b0 + o + 0.16, 51, 54)
                else:
                    g(b0 + o, 42, (74 if k % 2 == 0 else 52) + (10 if e["bat"] == "rock" else 0))
            if e["bat"] == "shuffle":
                g(b0, 36, 74); g(b0 + 2, 36, 66); g(b0 + 1, 37, 74); g(b0 + 3, 38, 66)
            elif e["bat"] == "rock":
                for o in (0, 1.5, 2) + ((2.5,) if m % 2 else ()):
                    g(b0 + o, 36, 100)
                g(b0 + 1, 38, 104); g(b0 + 3, 38, 106)
            else:
                for o in (0, 2.5):
                    g(b0 + o, 36, 86)
                g(b0 + 1, 38 if m >= ncomp // 2 else 37, 76); g(b0 + 3, 38 if m >= ncomp // 2 else 37, 78)
            if relleno:
                for o, n in ((3.25, 48), (3.5, 45), (3.75, 41)):
                    if o < comp:
                        g(b0 + o, n, 82)
        ev += [(T(tot), on(9, 49, 92)), (T(tot), on(9, 36, 96))]
        st["bat"] = toca(ev, 0, dur, 9)

    # mezcla: cada parte a su nivel, un poco de sala para todas
    def rms(x):
        q = x[:len(x) // 2048 * 2048].reshape(-1, 2048 * 2)
        p = np.sqrt((q ** 2).mean(1))
        return np.percentile(p[p > p.max() * 0.03], 70) + 1e-9
    nf = dur
    n = int(2.2 * SR)
    tt = np.arange(n) / SR
    ir = r.normal(0, 1, (n, 2)) * (np.exp(-tt * 3.1) * np.clip(tt / 0.012, 0, 1))[:, None]
    ir = eq(ir, lambda f: agudos(240)(f) / (1 + (f / 5200) ** 2))
    ir /= np.sqrt((ir ** 2).sum(0))
    N = int(dur * SR)
    F = 2 ** int(np.ceil(np.log2(N + n)))
    IR = np.fft.rfft(ir, F, axis=0)
    paneo = dict(mel=(1, 1), gtr=(0.82, 1.12), bajo=(1, 1), pad=(1.1, 0.95), bat=(1, 1))
    seca, sala = np.zeros((N, 2)), np.zeros((N, 2))
    for k, x in st.items():
        x = x / rms(x) * 10 ** (e["niv"].get(k, 0) / 20) * np.array(paneo[k])
        seca += x
        sala += x * dict(mel=1, gtr=0.8, bajo=0.1, pad=0.8, bat=0.5)[k]
    x = seca + e["sala"] * np.fft.irfft(np.fft.rfft(sala, F, axis=0) * IR, F, axis=0)[:N]
    f = np.ones(N)
    q = int(0.9 * SR)
    f[-q:] = np.linspace(1, 0, q) ** 1.4
    x *= f[:, None]
    x /= np.percentile(np.abs(x), 99.8)
    x = np.tanh(x * 0.9)
    return x / np.abs(x).max() * 0.9, st
