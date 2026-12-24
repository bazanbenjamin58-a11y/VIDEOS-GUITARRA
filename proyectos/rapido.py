"""Cuadro rápido (desde el #179): el mismo aspecto que comun.base + tarjetas + cámara, compuesto directo en 1080x1920 con OpenCV.

Antes cada cuadro se armaba entero a 2160x3840 (fondo, sombra, personaje, tarjetas) y recién ahí se achicaba. Acá cada pieza se
dibuja igual que siempre a doble tamaño, pero en un lienzo chico, y se pega ya ubicada por la cámara. Tarda unas 8 veces menos.
Lo usa formato36.modulo() solo si está OpenCV (`pip install opencv-python-headless`); con LENTO=1 se fuerza el camino viejo.
"""
import math, os
import numpy as np
from PIL import Image
from palitos import *
import comun
from personajes import personaje

try:
    import cv2
    cv2.setNumThreads(1)
except ImportError:
    cv2 = None
ACTIVO = cv2 is not None and not os.environ.get("LENTO")
GRANO = 1.6     # grano de película (antes 3.0: Instagram lo volvía ruido y gastaba bits)


# ---------------------------------------------------------------- composición
def encima(img, fg, x, y):
    """pega fg (RGBA con el color ya multiplicado por el alfa) sobre img (RGB) en (x, y)"""
    h, w = fg.shape[:2]
    roi = img[y:y + h, x:x + w]
    inv = cv2.bitwise_not(fg[..., 3])
    cv2.add(cv2.multiply(roi, cv2.merge((inv, inv, inv)), scale=1 / 255), fg[..., :3], dst=roi)


def sombreado(fg, f):
    """volumen de comun.volumen (borde claro, borde oscuro y contornos), calculado ya en el tamaño final. f = escala"""
    a = fg[..., 3]
    lleno = cv2.threshold(a, 0, 255, cv2.THRESH_BINARY)[1]
    b7 = cv2.GaussianBlur(a, (0, 0), 3.5 * f)
    b5 = cv2.GaussianBlur(a, (0, 0), 2.5 * f)

    def corre(m, d):
        return cv2.warpAffine(m, np.float32([[1, 0, d], [0, 1, d]]), (m.shape[1], m.shape[0]), flags=cv2.INTER_LINEAR)
    sombra, brillo = cv2.subtract(lleno, corre(b7, 7 * f)), cv2.subtract(lleno, corre(b5, -4.2 * f))
    quita = cv2.addWeighted(cv2.addWeighted(sombra, 0.5, cv2.subtract(lleno, b7), 0.22, 0), 1, brillo, 0.45, 0)
    m = cv2.bitwise_not(quita)
    n = cv2.multiply(cv2.convertScaleAbs(brillo, alpha=0.45), a, scale=1 / 255)
    rgb = cv2.add(cv2.multiply(fg[..., :3], cv2.merge((m, m, m)), scale=1 / 255), cv2.merge((n, n, n)))
    return cv2.merge((*cv2.split(cv2.min(rgb, cv2.merge((a, a, a)))), a))


def pega(img, tile, cx, cy, q, ang=0.0, alfa=1.0, f=1.0):
    """tile: imagen PIL RGBA a doble tamaño. (cx, cy): centro en pantalla. q: escala. ang: grados, sentido antihorario"""
    if tile.mode != "RGBa":
        tile = tile.convert("RGBa")
    src = np.asarray(tile)
    th, tw = src.shape[:2]
    c, s = math.cos(math.radians(ang)) * q, math.sin(math.radians(ang)) * q
    hw, hh = (abs(c) * tw + abs(s) * th) / 4, (abs(s) * tw + abs(c) * th) / 4
    x0, x1 = max(0, int(cx - hw) - 1), min(W, int(math.ceil(cx + hw)) + 1)
    y0, y1 = max(0, int(cy - hh) - 1), min(H, int(math.ceil(cy + hh)) + 1)
    if x1 <= x0 or y1 <= y0:
        return
    ux, uy = 0.5 - tw / 2, 0.5 - th / 2
    M = np.float64([[c, s, c * ux + s * uy + 2 * (cx - x0) - 0.5], [-s, c, -s * ux + c * uy + 2 * (cy - y0) - 0.5]])
    g = cv2.warpAffine(src, M, ((x1 - x0) * 2, (y1 - y0) * 2), flags=cv2.INTER_LINEAR if q >= 1 else cv2.INTER_AREA)
    g = cv2.resize(g, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    g = sombreado(g, f * q)
    if alfa < 1:
        g = cv2.convertScaleAbs(g, alpha=alfa)
    encima(img, g, x0, y0)


# ---------------------------------------------------------------- fondo
def preparar(ctx):
    ya = {}
    ctx.fnp = [(a, ya[id(im)] if id(im) in ya else ya.setdefault(id(im), np.asarray(im))) for a, im in ctx.fondos]
    ctx.fondos = [(a, None) for a, _ in ctx.fondos]
    # sombra en el piso: una sola vez
    x = ctx.SPEC.get("pos_x", 250)
    som = Image.new("L", (440 * 2, 200 * 2), 0)
    Pen(som, 2, ox=220 - x, oy=100 - comun.GROUND).ellipse(x - 120, comun.GROUND - 14, x + 120, comun.GROUND + 22, fill=140)
    m = cv2.GaussianBlur(np.asarray(som), (0, 0), 18)
    ctx.sombra = cv2.merge([cv2.multiply(m, k / 255.0) for k in (10, 6, 20)] + [m])
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ctx.yy, ctx.xx = yy, xx
    r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.46) / (H * 0.62)) ** 2)
    v = ((1 - 0.32 * np.clip(r - 0.45, 0, 1) ** 1.4) * 255 + 0.5).astype(np.uint8)
    ctx.vin = cv2.merge((v, v, v))
    g = np.random.default_rng(1).normal(0, GRANO, (H + 64, W + 64))
    mas, men = np.clip(np.rint(g), 0, 255).astype(np.uint8), np.clip(np.rint(-g), 0, 255).astype(np.uint8)
    ctx.grano = cv2.merge((mas, mas, mas)), cv2.merge((men, men, men))


def vista(ctx, cam):
    z, cx, cy = cam
    hw, hh = W / 2 / z, H / 2 / z
    return z, clamp(cx, hw, W - hw) - hw, clamp(cy, hh, H - hh) - hh


def encuadre(ctx, im, t, v):
    z, vx, vy = v
    a = 2 * math.pi * t / ctx.dur
    x = (im.shape[1] - W * SS) * (0.5 + 0.48 * math.sin(a))
    y = (im.shape[0] - H * SS) * (0.5 + 0.3 * math.sin(a * 2))
    k = SS / z
    M = np.float64([[k, 0, x + SS * vx + k / 2 - 0.5], [0, k, y + SS * vy + k / 2 - 0.5]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)


def transicion(ctx, tipo, a, b, k):
    k = smooth(k)
    if tipo == "fundido":
        return cv2.addWeighted(a, 1 - k, b, k, 0)
    if tipo == "circulo":
        m = k * math.hypot(W, H) * 0.62 - np.sqrt((ctx.xx - W / 2) ** 2 + (ctx.yy - H / 2) ** 2)
    elif tipo == "persiana":
        m = k * H / 9 + 0.5 - ctx.yy % (H / 9)
    else:
        m = -H * 0.25 + k * (W + H * 0.25) + H * 0.25 * (1 - ctx.yy / H) - ctx.xx
    m = (np.clip(m + 0.5, 0, 1) * 255).astype(np.uint8)
    m3, i3 = cv2.merge((m, m, m)), cv2.bitwise_not(m)
    return cv2.add(cv2.multiply(b, m3, scale=1 / 255), cv2.multiply(a, cv2.merge((i3, i3, i3)), scale=1 / 255))


def mancha(img, x, y, r, col, alfa, dibuja):
    """mezcla una forma chica: dibuja(mascara, punto) con punto -> coordenadas en 1/16 de pixel"""
    x0, y0 = int(x - r) - 2, int(y - r) - 2
    n = int(2 * r) + 5
    x1, y1 = x0 + n, y0 + n
    if x1 <= 0 or y1 <= 0 or x0 >= W or y0 >= H or alfa <= 0:
        return
    m = np.zeros((n, n), np.uint8)
    dibuja(m, lambda px, py: (int(round((px - x0 - 0.5) * 16)), int(round((py - y0 - 0.5) * 16))))
    a, b, c, d = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    m = m[b - y0:d - y0, a - x0:c - x0, None].astype(np.float32) * (alfa / 65025)
    roi = img[b:d, a:c]
    roi[:] = (roi + (np.float32(col) - roi) * m + 0.5).astype(np.uint8)


def ambiente(img, tipo, t, v):
    """las mismas partículas de comun.ambiente"""
    z, vx, vy = v
    for i in range(16):
        r1, r2, r3 = (i * 0.618) % 1, (i * 0.377 + 0.2) % 1, (i * 0.739 + 0.5) % 1
        u = (r2 + t * (0.05 + 0.05 * r3)) % 1
        x = (1080 * r1 + 40 * math.sin(t * (0.8 + r3) + i) - vx) * z
        a = int(190 * math.sin(math.pi * u))
        if tipo == "hojas":
            y, s, q = (1500 * u - vy) * z, (9 + 8 * r3) * z, t * 2 + i
            c, sn = math.cos(q) * s, math.sin(q) * s
            pts = [(x + 1.6 * c, y + 1.6 * sn), (x - 0.6 * sn, y + 0.6 * c), (x - 1.6 * c, y - 1.6 * sn), (x + 0.6 * sn, y - 0.6 * c)]
            mancha(img, x, y, 1.7 * s, ((250, 190, 80), (240, 130, 70), (150, 200, 90))[i % 3], a,
                   lambda m, P: cv2.fillPoly(m, [np.int32([P(*p) for p in pts])], 255, cv2.LINE_AA, 4))
        elif tipo == "notas":
            if i % 2:
                continue
            y, s = (1400 * (1 - u) - vy) * z, (13 + 7 * r3) * z

            def nota(m, P, x=x, y=y, s=s):
                g = max(1, int(round(s * 0.45)))
                cv2.circle(m, P(x, y), int(s * 16), 255, -1, cv2.LINE_AA, 4)
                cv2.line(m, P(x + s * 0.8, y), P(x + s * 0.8, y - s * 3.6), 255, g, cv2.LINE_AA, 4)
                cv2.line(m, P(x + s * 0.8, y - s * 3.6), P(x + s * 2.3, y - s * 2.6), 255, g, cv2.LINE_AA, 4)
            mancha(img, x, y, 4 * s, (255, 255, 255), a, nota)
        else:
            y, s = (1450 * (1 - u) - vy) * z, (4 + 7 * r3) * z
            for r, col, al in ((s * 2.2, (255, 210, 130), a // 4), (s, (255, 232, 170), a)):
                mancha(img, x, y, r, col, al, lambda m, P, r=r: cv2.circle(m, P(x, y), int(r * 16), 255, -1, cv2.LINE_AA, 4))


# ---------------------------------------------------------------- personaje
def actor(ctx, t):
    """pose del momento (la misma cuenta de comun.base) y dibujo en un lienzo chico; devuelve (tile, centro x, centro y)"""
    s = 560
    x = ctx.SPEC.get("pos_x", 250)
    facing = 1
    for tf, f in ctx.gira:
        if t >= tf:
            facing = f
    G = comun.GESTOS
    ps = G["saluda"]
    first = ctx.poses[0][0] if ctx.poses else 1e9
    if t < first - 0.2:
        ps = dict(ps, re=25 + 30 * math.sin(t * 14))
    for tp_, g in ctx.poses:
        if t > tp_ - 0.2:
            ps = blend(ps, G[g], ramp(t, tp_ - 0.2, 0.25))
            if g == "explica":
                ps = dict(ps, re=ps["re"] + 18 * math.sin(t * 6))
    holding, bob = None, 0
    for a, b, kind in ctx.toca:
        if a - 0.2 < t < b:
            k = ramp(t, a - 0.2, 0.3) * (1 - ramp(t, b - 0.3, 0.3))
            ps = blend(ps, G["carga"], k)
            ps = dict(ps, re=ps["re"] + 22 * math.sin(t * 16) * k)
            bob = -abs(math.sin((t - a) * 5)) * 12 * k
            if k > 0.5:
                holding = kind
    expr = "neutral"
    for a, b, e in ctx.caras:
        if a <= t < b:
            expr = e
    ps = dict(ps, head=ps["head"] + 4 * math.sin(t * 3))
    hip = comun.GROUND - 0.43 * s + bob
    esp = ctx.SPEC.get("espejo")
    xd = W - x if esp else x
    for ax, ar in ((360, 700), (900, 1300)):
        rx, ry, w, h = xd - ax, comun.GROUND + 45 - ar, ax * 2, ar
        capa = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
        personaje(Pen(capa, SS, ox=-rx, oy=-ry), "vos", xd, hip, s, ps, facing, ctx.mouth(t), blink_at(t, 3), expr, holding=holding, t=t)
        bb = capa.getbbox()
        if bb[0] > 0 and bb[1] > 0 and bb[2] < w * SS and bb[3] < h * SS:
            break
    if esp:
        capa = capa.transpose(Image.FLIP_LEFT_RIGHT)
        bb = (w * SS - bb[2], bb[1], w * SS - bb[0], bb[3])
        rx = W - rx - w
    pad = 24
    bb = (max(0, bb[0] - pad), max(0, bb[1] - pad), min(w * SS, bb[2] + pad), min(h * SS, bb[3] + pad))
    return capa.crop(bb), rx + (bb[0] + bb[2]) / 2 / SS, ry + (bb[1] + bb[3]) / 2 / SS


# ---------------------------------------------------------------- cuadro completo
def cuadro(ctx, t, cam, kr=1.0):
    v = z, vx, vy = vista(ctx, cam)
    fs = ctx.fnp
    i = 0
    for n in range(len(fs)):
        if t >= fs[n][0] - 0.3:
            i = n
    img = encuadre(ctx, fs[i][1], t, v)
    if i > 0:
        k = ramp(t, fs[i][0] - 0.3, 0.4)
        if k < 1:
            img = transicion(ctx, ctx.SPEC.get("transicion", "fundido"), encuadre(ctx, fs[i - 1][1], t, v), img, k)
    if ctx.SPEC.get("ambiente"):
        ambiente(img, ctx.SPEC["ambiente"], t, v)
    # sombra en el piso
    sx, sy = (ctx.SPEC.get("pos_x", 250) - 220 - vx) * z, (comun.GROUND - 100 - vy) * z
    x0, y0 = max(0, int(sx)), max(0, int(sy))
    w, h = min(W, int(sx + 440 * z)) - x0, min(H, int(sy + 200 * z)) - y0
    k = SS / z
    encima(img, cv2.warpAffine(ctx.sombra, np.float64([[k, 0, (x0 - sx) * k + k / 2 - 0.5], [0, k, (y0 - sy) * k + k / 2 - 0.5]]), (w, h),
                               flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP), x0, y0)
    tile, cx, cy = actor(ctx, t)
    pega(img, tile, (cx - vx) * z, (cy - vy) * z, z)
    if kr > 0:
        comun.draw_cards(ctx, t, (img, v, kr))
    # viñeta y grano
    ox, oy = int(t * 997) % 64, int(t * 613) % 64
    mas, men = ctx.grano
    img = cv2.multiply(img, ctx.vin, scale=1 / 255)
    img = cv2.subtract(cv2.add(img, mas[oy:oy + H, ox:ox + W]), men[oy:oy + H, ox:ox + W])
    return Image.fromarray(img)
