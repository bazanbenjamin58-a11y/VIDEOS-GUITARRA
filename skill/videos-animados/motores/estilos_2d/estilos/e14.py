"""14 Diagrama vivo: infografía animada sobre papel cuadriculado: cubo que se llena, balanza con contador, tanque elevado."""
import math, random
import numpy as np
from PIL import Image
from palitos import *

CFG = dict(num=14, nombre="Diagrama vivo", voz="es-MX-DaliaNeural", rate="+4%", pitch="+0Hz",
           texto="Mil litros de agua pesan una tonelada: lo mismo que unas catorce personas. "
                 "Por eso un tanque lleno, en alto, necesita una base muy firme.",
           sub=dict(font="helvb", index=9, size=84, col=(24, 40, 72), hi=(30, 130, 230), stroke=7,
                    stroke_col=(250, 249, 245), y=1700, maxw=940, pop=0.08, maxwords=4, upper=True))

INK = (24, 40, 72)
BLUE = (40, 140, 230)
BLUE_D = (24, 100, 190)
ORANGE = (255, 138, 36)
CORAL = (240, 90, 80)
GREEN = (36, 170, 110)
PAPER = (247, 245, 239)


def setup(ctx):
    T = {}
    for k, w in (("mil", "mil"), ("pesan", "pesan"), ("ton", "tonelada"), ("mismo", "mismo"), ("catorce", "catorce"),
                 ("personas", "personas"), ("eso", "eso"), ("tanque", "tanque"), ("alto", "alto"),
                 ("necesita", "necesita"), ("firme", "firme")):
        T[k] = ctx.wt(w, exact=True)
    T["personas_end"] = ctx.wt("personas", end=True, exact=True)
    ctx.T = T
    img = canvas(PAPER)
    p = Pen(img)
    for x in range(0, W + 1, 45):
        p.line([(x, 0), (x, H)], 1.2 if x % 225 else 2.2, (222, 226, 232), cap=False)
    for y in range(0, H + 1, 45):
        p.line([(0, y), (W, y)], 1.2 if y % 225 else 2.2, (222, 226, 232), cap=False)
    ctx.bg = img


def tag(p, x, y, txt, size, bg, fg=(255, 255, 255), k=1.0, pad=22):
    if k <= 0:
        return
    tw, th = p.textsize(txt, "helvb", size, 9)
    w2, h2 = (tw / 2 + pad) * k, (size * 0.62 + pad * 0.5) * k
    p.rect(x - w2 + 6, y - h2 + 8, x + w2 + 6, y + h2 + 8, fill=(0, 0, 0, 40), r=16 * k)
    p.rect(x - w2, y - h2, x + w2, y + h2, fill=bg, r=16 * k)
    p.text(x, y + 2, txt, "helvb", size * k, fg, index=9)


def dim(p, a, b, label, k, off=(0, 0), size=40):
    """línea de cota animada de a a b"""
    if k <= 0:
        return
    ax, ay = a[0] + off[0], a[1] + off[1]
    bx, by = lerp(ax, b[0] + off[0], k), lerp(ay, b[1] + off[1], k)
    p.line([(ax, ay), (bx, by)], 4, INK)
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    nx, ny = -uy, ux
    for (x, y) in ((ax, ay), (bx, by)):
        p.line([(x - nx * 14, y - ny * 14), (x + nx * 14, y + ny * 14)], 4, INK)
    if k > 0.6:
        mx, my = (ax + b[0] + off[0]) / 2, (ay + b[1] + off[1]) / 2
        p.rect(mx - 50, my - 28, mx + 50, my + 28, fill=PAPER)
        p.text(mx, my, label, "helvb", size, INK, index=9)


def fmt(n):
    return f"{int(n):,}".replace(",", ".")


# ------------------------------------------------------------------ escena 1: cubo de 1 m³
def scene1(p, ctx, t):
    T = ctx.T
    x0, y0, s, dx, dy = 230, 780, 500, 150, -150
    fill = smooth(clamp((t - 0.15) / (T["pesan"] + 0.2)))
    # caras traseras (vidrio)
    p.poly([(x0 + dx, y0 + dy), (x0 + s + dx, y0 + dy), (x0 + s + dx, y0 + s + dy), (x0 + dx, y0 + s + dy)], fill=(230, 238, 246))
    # agua
    if fill > 0:
        h = s * fill
        yt = y0 + s - h
        wav = 6 * math.sin(t * 5)
        p.poly([(x0, y0 + s), (x0 + s, y0 + s), (x0 + s + dx, y0 + s + dy), (x0 + s + dx, yt + dy), (x0 + s, yt)], fill=BLUE_D)
        p.rect(x0, yt, x0 + s, y0 + s, fill=BLUE)
        p.poly([(x0, yt + wav), (x0 + s, yt - wav), (x0 + s + dx, yt + dy - wav), (x0 + dx, yt + dy + wav)], fill=(120, 190, 250))
        for i in range(8):
            u = (t * 0.5 + i / 8) % 1
            bx = x0 + 60 + (i * 53) % (s - 100)
            by = y0 + s - 20 - u * h * 0.9
            if by > yt + 20:
                p.circle(bx, by, 6 + (i % 3) * 3, fill=(170, 215, 255))
    # chorro desde arriba
    if fill < 0.999 and t > 0.15:
        p.rect(x0 + s / 2 + dx / 2 - 16, 560, x0 + s / 2 + dx / 2 + 16, y0 + s - s * fill + dy / 2, fill=(120, 190, 250, 220))
        p.rect(x0 + s / 2 + dx / 2 - 40, 520, x0 + s / 2 + dx / 2 + 40, 570, fill=(150, 160, 172), outline=INK, w=4, r=8)
    # aristas del cubo
    pts = dict(a=(x0, y0), b=(x0 + s, y0), c=(x0 + s, y0 + s), d=(x0, y0 + s))
    q = {k: (v[0] + dx, v[1] + dy) for k, v in pts.items()}
    for (u, v) in (("a", "b"), ("b", "c"), ("c", "d"), ("d", "a")):
        p.line([pts[u], pts[v]], 7, INK)
        p.line([q[u], q[v]], 3, INK + (110,))
    for k in "abcd":
        p.line([pts[k], q[k]], 7 if k in "ab" or k == "c" else 3, INK if k in "abc" else INK + (110,))
    # cotas
    kd = ramp(t, 0.3, 0.5)
    dim(p, pts["d"], pts["c"], "1 m", kd, off=(0, 60))
    dim(p, pts["b"], pts["c"], "1 m", ramp(t, 0.5, 0.5), off=(dx + 60, dy))
    dim(p, pts["c"], q["c"], "1 m", ramp(t, 0.7, 0.5), off=(60, 40))
    # contador de litros
    lit = 1000 * fill
    p.text(540, 330, f"{fmt(round(lit / 10) * 10)} L", "helvb", 130, BLUE_D, index=9)
    p.text(540, 430, "1 m³ de agua", "helvb", 50, INK, index=10)
    # etiqueta peso
    kw = pop(t, T["ton"] - 0.1, 0.35)
    if kw > 0:
        yy = lerp(1200, 1450, back(clamp((t - T["ton"] + 0.1) / 0.35)))
        tag(p, 540, yy, "= 1.000 KG = 1 TONELADA", 64, ORANGE, k=kw)


# ------------------------------------------------------------------ escena 2: balanza
def person(p, x, y, s, col, t, i):
    fig = Figura(dict(col=col, w=0.07, head_fill=col, face=PAPER, eye="dot"))
    fig.draw(p, x, y - 0.43 * s, s, pose(la=-20 + 8 * math.sin(t * 6 + i), ra=20 - 8 * math.sin(t * 6 + i)), facing=0,
             blink=0, expr="feliz")


def scene2(p, ctx, t):
    T = ctx.T
    n = int(clamp((t - T["catorce"] + 0.05) / (T["personas_end"] + 0.5 - T["catorce"])) * 14 + 0.0001)
    n = min(14, n)
    if t > T["personas_end"] + 0.55:
        n = 14
    kin = ramp(t, T["mismo"] - 0.25, 0.4)
    target = 13 * (1 - n / 14) if n else 13
    if n == 0:
        target = 13 * kin
    ang = target
    # amortiguación (oscila un poco tras cada persona)
    last = T["catorce"] - 0.05 + (n / 14) * (T["personas_end"] + 0.5 - T["catorce"])
    ang += 2.0 * math.sin((t - last) * 18) * math.exp(-(t - last) * 5) if n else 0
    a = math.radians(ang)
    px, py = 540, 1000
    L = 330
    lx, ly = px - L * math.cos(a), py + L * math.sin(a)
    rx, ry = px + L * math.cos(a), py - L * math.sin(a)
    # base
    p.poly([(px, py), (px - 110, 1440), (px + 110, 1440)], fill=INK)
    p.rect(px - 230, 1430, px + 230, 1470, fill=INK, r=10)
    # cuerdas y platos
    PD = 300
    for (ex, ey) in ((lx, ly), (rx, ry)):
        p.line([(ex, ey), (ex - 140, ey + PD)], 4, INK)
        p.line([(ex, ey), (ex + 140, ey + PD)], 4, INK)
        p.rect(ex - 175, ey + PD - 6, ex + 175, ey + PD + 16, fill=INK, r=8)
    p.line([(lx, ly), (rx, ry)], 18, INK)
    p.circle(px, py, 22, fill=ORANGE, outline=INK, w=5)
    # aguja
    p.line([(px, py), (px + 150 * math.sin(-a), py - 150 * math.cos(a))], 6, CORAL)
    # cubo de agua (izquierda)
    cs = 200
    bx, by = lx - cs / 2, ly + PD - 6 - cs
    p.rect(bx, by, bx + cs, by + cs, fill=BLUE, outline=INK, w=6)
    p.rect(bx, by, bx + cs, by + 26, fill=(120, 190, 250))
    p.text(lx, by + cs / 2 + 10, "1.000 L", "helvb", 46, (255, 255, 255), index=9)
    tag(p, lx, by - 60, "1.000 KG", 50, BLUE_D)
    # personas (derecha) en 2 filas
    for i in range(n):
        row, col = divmod(i, 7)
        xx = rx - 135 + col * 45
        yy = ry + PD - 8 - row * 120
        drop = clamp((t - (T["catorce"] - 0.05 + (i + 1) / 14 * (T["personas_end"] + 0.5 - T["catorce"]))) / 0.15 + 1)
        yy -= (1 - drop) * 0
        person(p, xx, yy, 115, [CORAL, ORANGE, (120, 90, 200), GREEN][i % 4], t, i)
    # contador
    if n:
        tag(p, 540, 560, f"{n} × 70 KG = {fmt(n * 70)} KG", 54, CORAL)
    if t > T["personas_end"] + 0.55:
        k = pop(t, T["personas_end"] + 0.55, 0.35)
        tag(p, 540, 700, "14 PERSONAS ≈ 1 TONELADA", 60, GREEN, k=k)
    p.text(540, 330, "¿CUÁNTO PESA?", "helvb", 70 * kin, INK, index=9)


# ------------------------------------------------------------------ escena 3: tanque elevado
def scene3(p, ctx, t):
    T = ctx.T
    gy = 1380
    firm = ramp(t, T["firme"] - 0.1, 0.4)
    wob = (1 - firm) * 3.5 * math.sin(t * 9) * ramp(t, T["necesita"] - 0.4, 0.3)
    a = math.radians(wob)
    # base de concreto
    if firm > 0:
        h = 70 * back(firm)
        p.rect(250, gy - h, 830, gy, fill=(170, 172, 176), outline=INK, w=6)
        for i in range(12):
            p.circle(280 + (i * 97) % 520, gy - h * 0.5 + (i % 3 - 1) * 14, 6, fill=(140, 142, 148))
    p.rect(0, gy, W, gy + 10, fill=INK)
    for i in range(24):
        x = i * 46
        p.line([(x, gy + 10), (x - 22, gy + 40)], 3, INK + (120,))
    top = gy - (70 * firm) - 420
    cx = 540

    def R(x, y):  # rota alrededor del pie
        ox, oy = x - cx, y - (gy - 70 * firm)
        return (cx + ox * math.cos(a) - oy * math.sin(a), gy - 70 * firm + ox * math.sin(a) + oy * math.cos(a))
    # patas de torre
    base_y = gy - 70 * firm
    for (xa, xb) in ((330, 400), (750, 680)):
        p.line([R(xa, base_y), R(xb, top)], 16, INK)
    for k in range(3):
        y1 = base_y - (k + 0.5) * (base_y - top) / 3
        y2 = base_y - (k + 1) * (base_y - top) / 3
        p.line([R(lerp(330, 400, 1 - (y1 - top) / (base_y - top)), y1), R(lerp(750, 680, 1 - (y2 - top) / (base_y - top)), y2)], 7, INK)
        p.line([R(lerp(750, 680, 1 - (y1 - top) / (base_y - top)), y1), R(lerp(330, 400, 1 - (y2 - top) / (base_y - top)), y2)], 7, INK)
    p.poly([R(370, top), R(710, top), R(710, top + 22), R(370, top + 22)], fill=INK)
    # tanque
    tb = top
    p.poly([R(380, tb), R(700, tb), R(700, tb - 300), R(380, tb - 300)], fill=BLUE, outline=INK, w=6)
    p.poly([R(380, tb - 300), R(700, tb - 300), R(680, tb - 340), R(400, tb - 340)], fill=(120, 190, 250), outline=INK, w=6)
    tx, ty = R(540, tb - 150)
    p.text(tx, ty, "1.000 L", "helvb", 62, (255, 255, 255), index=9)
    # flecha de peso
    k = ramp(t, T["tanque"] - 0.1, 0.4)
    if k > 0:
        bounce = 14 * abs(math.sin(t * 5))
        ax, ay = 960, 720 + bounce
        p.rect(ax - 26, ay - 160 * k, ax + 26, ay + 120 * k, fill=ORANGE)
        p.poly([(ax - 66, ay + 120 * k), (ax + 66, ay + 120 * k), (ax, ay + 200 * k)], fill=ORANGE)
        p.text(ax, ay - 210 * k, "1 T", "helvb", 72 * k, ORANGE, index=9)
    # grietas / alerta mientras no hay base
    if t > T["necesita"] - 0.4 and firm < 1:
        kk = (1 - firm) * (0.5 + 0.5 * math.sin(t * 14))
        for xx in (330, 750):
            p.line([(xx - 30, gy + 5), (xx - 6, gy + 30), (xx - 20, gy + 60), (xx + 4, gy + 90)], 6, CORAL + (int(255 * kk),))
        tag(p, 540, 330, "¡SIN BASE SE HUNDE!", 56, CORAL, k=(1 - firm))
    if firm > 0:
        kb = pop(t, T["firme"] - 0.1, 0.35)
        tag(p, 510, 330, "BASE FIRME", 64, GREEN, k=kb)
        if kb > 0.5:
            p.circle(760, 330, 44, fill=GREEN)
            p.line([(738, 330), (754, 348), (784, 312)], 10, (255, 255, 255))
    # monito que observa
    worried = t < T["firme"] - 0.1
    fg = Figura(dict(col=INK, w=0.034, head_fill=(255, 255, 255), face=INK, hand=0.02, foot=0.05))
    ps = GESTOS["piensa"] if worried else dict(GESTOS["festeja"], la=-128 + 10 * math.sin(t * 12), ra=128 - 10 * math.sin(t * 12))
    if t < T["necesita"] - 0.4:
        ps = dict(GESTOS["señala_arriba"], ra=150, re=-10)
    fg.draw(p, 140, gy - 0.43 * 330, 330, ps, facing=1, mouth=0, blink=blink_at(t, 14),
            expr="preocupa" if worried and t > T["necesita"] - 0.4 else "feliz")
    # etiqueta altura
    dim(p, (840, base_y), (840, tb - 300), "", ramp(t, T["alto"] - 0.2, 0.4))
    if ramp(t, T["alto"] - 0.2, 0.4) > 0.6:
        tag(p, 840, (base_y + tb - 300) / 2, "EN ALTO", 40, INK)


def frame(ctx, t):
    T = ctx.T
    img = ctx.bg.copy()
    t1, t2 = T["mismo"] - 0.3, T["eso"] - 0.3
    D = 0.45
    scenes = []
    if t < t1 + D:
        scenes.append((scene1, -W * smooth((t - t1) / D) if t > t1 else 0))
    if t1 < t < t2 + D:
        scenes.append((scene2, W * (1 - smooth((t - t1) / D)) - (W * smooth((t - t2) / D) if t > t2 else 0)))
    if t > t2:
        scenes.append((scene3, W * (1 - smooth((t - t2) / D))))
    for fn, ox in scenes:
        p = Pen(img, ox=ox)
        fn(p, ctx, t)
    z = 1.0 + 0.03 * math.sin(t * 0.8)
    return img, (z, 540, 960)


def audio(ctx):
    d = ctx.dur
    T = ctx.T
    arp = seq([hz("A4"), hz("C5"), hz("E5"), hz("A5"), hz("F4"), hz("A4"), hz("C5"), hz("F5"),
               hz("C5"), hz("E5"), hz("G5"), hz("C6"), hz("G4"), hz("B4"), hz("D5"), hz("G5")], d, 0.125,
              lambda f: tone(f, 0.12, "sine", decay=0.05), vol=0.05)
    padm = pad([chord("A2", "E3", "A3"), chord("F2", "C3", "A3"), chord("C3", "G3", "E4"), chord("G2", "D3", "B3")], d,
               kind="tri", vol=0.07, bar=2.0)
    beat = drums(d, 120, "k.h.k.h.", vol=0.05)
    ev = [(0.15, sfx("splash", 2.0), 0.15), (T["ton"] - 0.1, sfx("thud"), 0.8), (T["ton"] - 0.05, sfx("ding"), 0.18),
          (T["mismo"] - 0.3, sfx("whoosh"), 0.35), (T["eso"] - 0.3, sfx("whoosh"), 0.35)]
    span = T["personas_end"] + 0.5 - T["catorce"]
    for i in range(14):
        ev.append((T["catorce"] - 0.05 + (i + 1) / 14 * span, sfx("pop"), 0.18))
    ev += [(T["personas_end"] + 0.55, sfx("chime"), 0.25), (T["necesita"] - 0.4, sfx("buzz"), 0.25),
           (T["firme"] - 0.1, sfx("thud"), 0.8), (T["firme"], sfx("ding"), 0.2)]
    for i in range(10):
        ev.append((0.2 + i * (T["pesan"] / 10), sfx("tick"), 0.08))
    return arp + padm + beat, ev
