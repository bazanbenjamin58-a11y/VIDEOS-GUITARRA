# Texturas pixel-art 16x16 originales para el mundo de cubos (numpy -> materiales Closest)
import numpy as np
from comun import M_pix

R = np.random.default_rng(42)


def hx(c):
    return np.array([int(c.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)], np.float32)


def ruido(base, var=0.1, n=16, motas=()):
    a = np.tile(hx(base), (n, n, 1)) * (1 + R.uniform(-var, var, (n, n, 1)))
    for c, p in motas:
        mk = R.random((n, n)) < p
        a[mk] = hx(c) * (1 + R.uniform(-var, var, (int(mk.sum()), 1)))
    return np.clip(a, 0, 255)


def pasto_top(base="#5DAA3A", osc=1.0):
    return ruido(base, 0.12, motas=(("#4C9530", 0.18), ("#72BF4A", 0.15))) * osc


def tierra(base="#8A5A3A", osc=1.0):
    return ruido(base, 0.1, motas=(("#6E4428", 0.2), ("#A0704A", 0.12), ("#7A7A7A", 0.03))) * osc


def pasto_lado(base="#5DAA3A", tb="#8A5A3A", osc=1.0):
    a = tierra(tb)
    g = pasto_top(base)
    for x in range(16):
        d = 3 + int(R.integers(0, 3))
        a[:d, x] = g[:d, x]
    return a * osc


def piedra(base="#8C8C8C", osc=1.0):
    return ruido(base, 0.12, motas=(("#6F6F6F", 0.25), ("#A3A3A3", 0.12))) * osc


def tronco_lado(base="#6B4A2B", osc=1.0):
    a = ruido(base, 0.08)
    for x in range(16):
        if x % 4 == 0 or R.random() < 0.15:
            a[:, x] *= 0.75
    return np.clip(a, 0, 255) * osc


def tronco_top(base="#A07A4A", osc=1.0):
    a = ruido(base, 0.06)
    yy, xx = np.mgrid[0:16, 0:16]
    r = np.maximum(abs(yy - 7.5), abs(xx - 7.5))
    a[(r.astype(int) % 3) == 0] *= 0.82
    a[r > 6.5] = hx("#6B4A2B")
    return np.clip(a, 0, 255) * osc


def hojas(base="#3E8A2E", osc=1.0):
    a = ruido(base, 0.18, motas=(("#2F6E22", 0.25), ("#58A840", 0.12)))
    return a * osc


def tablas(base="#B08850", osc=1.0):
    a = ruido(base, 0.07)
    for y in (3, 7, 11, 15):
        a[y, :] *= 0.7
    for (y0, x) in ((0, 5), (4, 12), (8, 3), (12, 9)):
        a[y0:y0 + 4, x] *= 0.75
    return np.clip(a, 0, 255) * osc


def agua(base="#2F7FE0"):
    a = ruido(base, 0.06)
    for y in range(0, 16, 4):
        a[y, ::3] = hx("#5FA8F0")
    return a


def panel_solar():
    a = np.tile(hx("#1C3A78"), (16, 16, 1))
    a[::4, :] = hx("#C8CCD4")
    a[:, ::4] = hx("#C8CCD4")
    a[1:3, 1:3] = hx("#3A62B8")
    return a


def mat(nombre, arr, rough=0.9, emit=0.0):
    return M_pix(nombre, np.clip(arr, 0, 255), rough=rough, emit=emit)
