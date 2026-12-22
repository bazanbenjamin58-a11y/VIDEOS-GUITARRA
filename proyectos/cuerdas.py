"""Guitarras reales nota por nota: 3-4 niveles de fuerza y 4 tomas por nota (Karoryfer, CC0). Lo usa banda.py.

La primera vez baja las grabaciones a ~/.cache/guitarras (1,8 GB, ~1 min).
"""
import os, re, struct, subprocess
from functools import lru_cache
import numpy as np

SR = 44100
DIR = os.path.expanduser("~/.cache/guitarras")
REPOS = dict(shiny="karoryfer.shinyguitar", gretsch="karoryfer.black-and-green-guitars")
NOM = dict(c=0, db=1, d=2, eb=3, e=4, f=5, gb=6, g=7, ab=8, a=9, bb=10, b=11)
FUERZA = dict(p=0, mf=1, f=2)


@lru_cache(None)
def wav(f):
    b = open(f, "rb").read()
    i, bits, canales, x = 12, 24, 1, None
    while i + 8 <= len(b):
        k, n = b[i:i + 4], struct.unpack("<I", b[i + 4:i + 8])[0]
        d = b[i + 8:i + 8 + n]
        if k == b"fmt ":
            forma, canales, sr, _, _, bits = struct.unpack("<HHIIHH", d[:16])
            assert sr == SR, f
        elif k == b"data":
            if bits == 24:
                q = np.frombuffer(d[:len(d) // 3 * 3], np.uint8).reshape(-1, 3).astype(np.int32)
                x = ((q[:, 0] << 8 | q[:, 1] << 16 | q[:, 2] << 24) >> 8) / 8388608
            else:
                x = np.frombuffer(d, "<i2" if bits == 16 else "<f4" if forma != 1 else "<i4") / (32768 if bits == 16 else 1 if forma != 1 else 2 ** 31)
        i += 8 + n + (n & 1)
    return x.reshape(-1, canales).mean(1).astype(np.float32)


@lru_cache(None)
def banco(nombre):
    """{midi: {nivel: [archivos]}}, {midi: [soltar]}, [roces]"""
    rep, sub, pat = dict(mic=("shiny", "Samples/acoustic", r"([a-g]b?)(\d)_vl(\d)_rr"), pas=("shiny", "Samples/electric", r"([a-g]b?)(\d)_vl(\d)_rr"),
                         twang=("gretsch", "Samples/green/ord", r"twang_([a-g]b?)(\d)_(p|mf|f)_rr"))[nombre]
    if not os.path.isdir(f"{DIR}/{rep}/Samples"):
        os.makedirs(DIR, exist_ok=True)
        subprocess.run(["git", "clone", "-q", "--depth", "1", "--no-checkout", f"https://github.com/sfzinstruments/{REPOS[rep]}", f"{DIR}/{rep}"], check=True)
        open(f"{DIR}/{rep}/.git/info/attributes", "w").write("* -text\n")      # si no, git rompe algunos audios
        subprocess.run(["git", "-C", f"{DIR}/{rep}", "checkout", "-q", "HEAD"], check=True)
    d = f"{DIR}/{rep}/{sub}"
    no, so, ro = {}, {}, []
    for f in sorted(os.listdir(d)):
        m = re.match(pat, f)
        s = re.match(r"([a-g]b?)(\d)_release", f)
        if m:
            k = NOM[m[1]] + 12 * int(m[2]) + 12
            no.setdefault(k, {}).setdefault(FUERZA.get(m[3], int(m[3]) - 1 if m[3].isdigit() else 0), []).append(f"{d}/{f}")
        elif s:
            so.setdefault(NOM[s[1]] + 12 * int(s[2]) + 12, []).append(f"{d}/{f}")
        elif re.match(r"mute_string\d", f):
            ro.append(f"{d}/{f}")
    return no, so, ro


@lru_cache(None)
def inicio(f):
    """muestra donde arranca la púa"""
    x = np.abs(wav(f)[:SR // 2])
    return max(0, int(np.argmax(x > x.max() * 0.08)) - 90)


@lru_cache(None)
def desafina(f, k):
    """cents de la toma respecto de su nota, para corregirla"""
    x = wav(f)[inicio(f) + 4000:][:SR]
    n = 2 ** 18
    s = np.abs(np.fft.rfft(x * np.hanning(len(x)), n))
    q, F = np.fft.rfftfreq(n, 1 / SR), 440 * 2 ** ((k - 69) / 12)
    c = []
    for h in (1, 2):
        z = (q > h * F * 0.965) & (q < h * F * 1.035)
        c.append((s[z].max(), 1200 * np.log2(q[z][s[z].argmax()] / F / h)))
    return float(np.clip(max(c)[1], -45, 45))


class Guitarra:
    def __init__(self, nombre, semilla):
        self.no, self.so, self.ro = banco(nombre)
        self.r = np.random.default_rng(semilla)
        self.ult = {}

    def nota(self, m, vel, dur, curva=None, ligada=False):
        r = self.r
        ks = sorted(self.no, key=lambda k: abs(k - m) + r.uniform(0, 0.4))
        k = ks[0]
        niv = self.no[k]
        l = float(np.clip((vel - 38) / 75, 0, 0.999)) * len(niv) + r.normal(0, 0.18)
        l = sorted(niv)[int(np.clip(l, 0, len(niv) - 1))]
        ops = [f for f in niv[l] if f != self.ult.get((k, l))] or niv[l]
        f = ops[r.integers(len(ops))]
        self.ult[(k, l)] = f
        x = wav(f)[inicio(f):]
        n = int((dur + 0.12) * SR)
        c = np.full(n, 100.0 * (m - k) - desafina(f, k) + r.normal(0, 2.2))
        if curva is not None and len(curva[0]):
            c += np.interp(np.arange(n) / SR, *curva)
        pos = np.concatenate([[0], np.cumsum(2 ** (c[:-1] / 1200))])
        if ligada:
            pos += 0.03 * SR                       # sin púa: entra después del ataque
        y = np.interp(pos, np.arange(len(x)), x, right=0.0)
        y /= np.sqrt((x[:SR // 3] ** 2).mean()) + 1e-9
        y *= (vel / 90) ** 1.5 * (0.72 if ligada else 1)
        a = int((0.012 if ligada else 0.0006) * SR)
        y[:a] *= np.linspace(0, 1, a)
        z = int(0.12 * SR)
        y[-z:] *= np.cos(np.linspace(0, np.pi / 2, z)) ** 2
        return y

    def soltar(self, m):
        k = min(self.so, key=lambda k: abs(k - m)) if self.so else None
        return None if k is None else wav(self.so[k][self.r.integers(len(self.so[k]))])

    def roce(self):
        return wav(self.ro[self.r.integers(len(self.ro))]) if self.ro else None


def filtro(x, f):
    return np.fft.irfft(np.fft.rfft(x) * f(np.fft.rfftfreq(len(x), 1 / SR)), len(x))


def ampli(x, dr):
    """preamplificador a válvulas y parlante de 12 pulgadas"""
    x = filtro(x, lambda f: (f / 120) ** 2 / (1 + (f / 120) ** 2) * (1 + 0.8 * np.exp(-((f - 900) / 700) ** 2)))
    x = x / (np.percentile(np.abs(x), 99.5) + 1e-9)
    n = len(x)
    up = np.interp(np.arange(4 * n) / 4, np.arange(n), x)
    up = np.tanh(up * dr + 0.12) - np.tanh(0.12)
    up = np.tanh(up * 1.6)
    x = np.fft.irfft(np.fft.rfft(up)[:n // 2 + 1], n) / 4
    return filtro(x, lambda f: (f / 90) ** 2 / (1 + (f / 90) ** 2) * (1 + 0.5 * np.exp(-((f - 2700) / 900) ** 2)) / (1 + (f / 4300) ** 6))


def toca(ev, bancos, dur, semilla=1, dr=0, roces=True):
    """eventos midi de banda.py -> guitarra real. bancos: ((nombre, volumen), ...) sumados (micrófono + pastilla)"""
    ev = sorted(ev, key=lambda e: e[0])
    n = int(dur * SR)
    notas, viva, bends = [], {}, []
    for t, b in ev:
        q = b[0] & 0xF0
        if q == 0xE0:
            bends.append((t, ((b[1] | b[2] << 7) - 8192) / 40.96))
        elif q == 0x90:
            if b[1] in viva:
                viva.pop(b[1])["z"] = t
            viva[b[1]] = dict(t=max(0, t), m=b[1], v=b[2], z=dur)
            notas.append(viva[b[1]])
        elif q == 0x80 and b[1] in viva:
            viva.pop(b[1])["z"] = t
    ini = sorted({x["t"] for x in notas})
    if bends:                                      # melodía: a veces liga (martillo o tirón) la nota que sigue
        rl = np.random.default_rng(semilla + 7)
        for a, b in zip(notas, notas[1:]):
            b["lig"] = not a.get("lig") and 0 < abs(b["m"] - a["m"]) <= 3 and b["t"] - a["t"] < 0.45 and rl.random() < 0.5
    out = np.zeros(n + SR)
    for ib, (nom, vol) in enumerate(bancos):
        g = Guitarra(nom, semilla)                 # misma semilla: micrófono y pastilla eligen la misma toma
        for i, x in enumerate(notas):
            sig = next((q for q in ini if q > x["t"] + 1e-6), dur)
            cu = [(t - x["t"], c) for t, c in bends if x["t"] - 0.005 <= t < min(sig, x["z"]) - 0.005]
            curva = ([a for a, _ in cu], [c for _, c in cu]) if cu else None
            y = g.nota(x["m"], x["v"], max(0.05, min(x["z"], dur) - x["t"]), curva, x.get("lig", False))
            a = int(x["t"] * SR)
            out[a:a + len(y)] += vol * y[:len(out) - a]
            if roces:
                e = g.soltar(x["m"])
                b = int(min(x["z"], dur) * SR)
                h = g.r.uniform(0.10, 0.28)
                if e is not None and b < n - 4000:
                    out[b:b + len(e)] += vol * h * (x["v"] / 90) * (e / (np.abs(e).max() + 1e-9))[:len(out) - b] * 0.5
    x = out[:n]
    if dr:
        x = ampli(x, dr)
    return np.stack([x, x], 1)
