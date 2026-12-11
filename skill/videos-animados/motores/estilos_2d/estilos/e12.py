"""12 Palito presentador: estudio limpio, pizarra blanca con checklist que se va marcando y cronómetro de cuenta regresiva."""
import math, random
import numpy as np
from PIL import Image
from palitos import *

CFG = dict(num=12, nombre="Palito presentador", voz="es-MX-DaliaNeural", rate="+6%", pitch="+0Hz",
           texto="¿Vas a comprar terreno? Revisa tres cosas antes de pagar: que tenga agua, "
                 "que entre un camión todo el año, y que los papeles estén en regla.",
           sub=dict(font="avenir", index=8, size=70, col=(28, 36, 64), hi=(255, 255, 255), hi_box=(240, 84, 79),
                    stroke=0, y=1712, maxw=900, pop=0.06, maxwords=4, box=(255, 255, 255, 235), box_pad=30, box_r=30))

GROUND = 1500
INK = (28, 36, 64)
CORAL = (240, 84, 79)
GREEN = (38, 166, 110)
BX0, BY0, BX1, BY1 = 400, 420, 1040, 1230  # pizarra
ITEMS_Y = (740, 925, 1110)
fig = Figura(dict(col=INK, w=0.034, head_fill=(255, 255, 255), face=INK, hand=0.022, foot=0.05))


def setup(ctx):
    ctx.T_rev = ctx.wt("revisa")
    ctx.T_items = [ctx.wt("tenga"), ctx.wt("entre"), ctx.wt("papeles")]
    ctx.T_check = [ctx.wt("agua", end=True), ctx.wt("año", end=True), ctx.wt("regla", end=True)]
    img = canvas()
    p = Pen(img)
    # pared con paneles
    p.rect(0, 0, W, GROUND, fill=(214, 228, 236))
    for i in range(7):
        x = i * 180 - 20
        p.rect(x, 0, x + 6, GROUND, fill=(200, 216, 226))
    p.rect(0, GROUND - 70, W, GROUND, fill=(196, 212, 222))
    p.rect(0, GROUND - 74, W, GROUND - 66, fill=(232, 240, 245))
    # piso de madera
    p.rect(0, GROUND, W, H, fill=(206, 168, 124))
    for j in range(8):
        y = GROUND + 30 + j * 60
        p.rect(0, y, W, y + 4, fill=(186, 146, 104))
    # maceta con planta (izquierda)
    for k, a in enumerate((-35, -15, 5, 22, 40)):
        ang = math.radians(a)
        L = 230 - abs(a) * 1.5
        bx, by = 90, GROUND - 120
        tip = (bx + math.sin(ang) * L, by - math.cos(ang) * L)
        mid = (bx + math.sin(ang) * L * 0.5 - 18, by - math.cos(ang) * L * 0.5)
        p.poly([(bx - 10, by), mid, tip, (mid[0] + 40, mid[1]), (bx + 10, by)], fill=(70 + k * 8, 150 + k * 6, 100))
    p.poly([(40, GROUND - 130), (140, GROUND - 130), (125, GROUND), (55, GROUND)], fill=CORAL)
    p.rect(34, GROUND - 140, 146, GROUND - 120, fill=(214, 70, 66), r=6)
    # sombra de la pizarra en la pared
    shadow(img, lambda q, c: q.rect(BX0, BY0, BX1, BY1, fill=c, r=18), dx=14, dy=18, blur=18, alpha=0.25)
    # patas
    p.line([(BX0 + 90, BY1), (BX0 + 50, GROUND + 10)], 16, (150, 160, 172))
    p.line([(BX1 - 90, BY1), (BX1 - 50, GROUND + 10)], 16, (150, 160, 172))
    p.rect(BX0 - 14, BY0 - 14, BX1 + 14, BY1 + 14, fill=(170, 180, 192), r=22)
    p.rect(BX0, BY0, BX1, BY1, fill=(252, 252, 250), r=12)
    # reflejo
    p.poly([(BX0 + 380, BY0), (BX0 + 470, BY0), (BX0 + 250, BY1), (BX0 + 160, BY1)], fill=(244, 246, 248))
    p.rect(BX0 + 120, BY1 + 6, BX1 - 120, BY1 + 30, fill=(150, 160, 172), r=8)
    for k, c in enumerate(((240, 84, 79), (38, 120, 210), (38, 166, 110))):
        p.rect(BX0 + 160 + k * 70, BY1 - 2, BX0 + 215 + k * 70, BY1 + 12, fill=c, r=6)
    ctx.bg = img


def draw_timer(p, t, ctx, cx, cy, r):
    left = max(0.0, 10.0 - t * 10.0 / (ctx.dur - 0.25))
    frac = left / 10.0
    p.circle(cx + 6, cy + 10, r + 12, fill=(0, 0, 0, 40))
    p.circle(cx, cy, r + 12, fill=(255, 255, 255))
    p.rect(cx - 22, cy - r - 40, cx + 22, cy - r - 4, fill=INK, r=6)
    p.circle(cx, cy, r, fill=(234, 238, 244))
    col = CORAL if left < 3.2 else (38, 120, 210)
    if frac > 0.002:
        n = max(2, int(80 * frac))
        pts = [(cx, cy)] + [(cx + r * math.sin(2 * math.pi * frac * i / n), cy - r * math.cos(2 * math.pi * frac * i / n)) for i in range(n + 1)]
        p.poly(pts, fill=col)
    p.circle(cx, cy, r * 0.68, fill=(255, 255, 255))
    pulse = 1 + 0.12 * math.exp(-((t * 10.0 / (ctx.dur - 0.25)) % 1) * 8)
    p.text(cx, cy + 2, f"{int(math.ceil(left - 1e-6))}", "avenir", 84 * pulse, INK, index=8)
    p.text(cx, cy + r + 46, "SEG", "avenir", 30, INK, index=0)


def icon(p, k, x, y, s):
    if k == 0:  # gota
        p.poly([(x, y - 34 * s), (x + 24 * s, y + 4 * s), (x, y + 30 * s), (x - 24 * s, y + 4 * s)], fill=(38, 120, 210))
        p.circle(x, y + 8 * s, 24 * s, fill=(38, 120, 210))
    elif k == 1:  # camión
        p.rect(x - 34 * s, y - 20 * s, x + 10 * s, y + 14 * s, fill=(240, 160, 40), r=4)
        p.rect(x + 10 * s, y - 8 * s, x + 34 * s, y + 14 * s, fill=(240, 120, 40), r=4)
        for wx in (-20, 22):
            p.circle(x + wx * s, y + 18 * s, 9 * s, fill=INK)
    else:  # documento
        p.rect(x - 24 * s, y - 32 * s, x + 24 * s, y + 32 * s, fill=(255, 255, 255), outline=INK, w=4, r=4)
        for j in range(3):
            p.line([(x - 13 * s, y - 14 * s + j * 14 * s), (x + 13 * s, y - 14 * s + j * 14 * s)], 4, INK)
        p.circle(x + 14 * s, y + 24 * s, 11 * s, fill=CORAL)


LABELS = ["Agua", "Entra camión", "Papeles"]


def frame(ctx, t):
    img = ctx.bg.copy()
    p = Pen(img)
    Ti, Tc = ctx.T_items, ctx.T_check
    # título de pizarra escrito a mano
    k0 = clamp((t - ctx.T_rev + 0.1) / 0.6)
    title = "ANTES DE PAGAR"
    if k0 > 0:
        p.text(BX0 + 50, 540, title[:int(len(title) * k0 + 0.999)], "marker", 66, INK, anchor="lm", index=1)
        if k0 >= 1:
            ku = ramp(t, ctx.T_rev + 0.5, 0.35)
            p.line([(BX0 + 50, 588), (BX0 + 50 + 470 * ku, 584 + 6 * math.sin(ku * 3))], 7, CORAL)
    p.text(BX1 - 70, 540, "3", "marker", 90 * pop(t, ctx.wt("tres") - 0.05, 0.35), CORAL, index=1)
    # ítems
    for k in range(3):
        y = ITEMS_Y[k]
        ka = pop(t, Ti[k] - 0.25, 0.3)
        if ka <= 0:
            continue
        bx = BX0 + 60
        p.rect(bx, y - 38 * ka, bx + 76 * ka, y + 38 * ka, fill=None, outline=INK, w=7, r=10)
        icon(p, k, bx + 140, y, ka)
        kt = clamp((t - Ti[k]) / 0.55)
        lab = LABELS[k]
        if kt > 0:
            p.text(bx + 195, y + 4, lab[:int(len(lab) * kt + 0.999)], "marker", 64, INK, anchor="lm", index=1)
        kc = clamp((t - Tc[k] + 0.05) / 0.28)
        if kc > 0:
            a, b, c = (bx + 10, y - 6), (bx + 34, y + 26), (bx + 96, y - 52)
            if kc < 0.4:
                pts = [a, (lerp(a[0], b[0], kc / 0.4), lerp(a[1], b[1], kc / 0.4))]
            else:
                u = (kc - 0.4) / 0.6
                pts = [a, b, (lerp(b[0], c[0], u), lerp(b[1], c[1], u))]
            p.line(pts, 15, GREEN)
            if kc >= 1:
                g = ramp(t, Tc[k], 0.5)
                p.rect(bx - 16, y - 54, BX1 - 40, y + 54, outline=GREEN + (int(160 * (1 - g)),), w=6, r=16)
    # sello final
    kf = pop(t, Tc[2] + 0.25, 0.35)
    if kf > 0:
        cx, cy = BX1 - 150, BY1 - 16
        ang = -12
        q = Pen(img)
        q.rect(cx - 120 * kf, cy - 42 * kf, cx + 120 * kf, cy + 42 * kf, fill=GREEN, r=14)
        q.text(cx, cy, "¡LISTO!", "avenir", 50 * kf, (255, 255, 255), index=8)
    # cronómetro
    draw_timer(p, t, ctx, 200, 470, 115)
    # presentador
    s = 700
    fx = 215
    ps = GESTOS["parado"]
    face = 1
    target = None
    if t < ctx.T_rev - 0.1:
        # entra caminando desde la izquierda y saluda
        u = ramp(t, 0.0, 0.8)
        fx = lerp(-60, 215, u)
        ps = walk(t * 1.7) if u < 1 else GESTOS["saluda"]
        if u >= 1:
            ps = blend(walk(0), dict(GESTOS["saluda"], re=48 + 22 * math.sin(t * 14)), ramp(t, 0.8, 0.2))
    else:
        cur = None
        for k in range(3):
            if t >= Ti[k] - 0.3:
                cur = k
        if cur is None:
            ps = blend(GESTOS["explica"], dict(GESTOS["explica"], ra=60 + 10 * math.sin(t * 5)), 1)
            target = None
        else:
            target = (BX0 + 120, ITEMS_Y[cur])
        if t > Tc[2] + 0.2:
            target = None
            ps = blend(GESTOS["explica"], dict(GESTOS["saluda"], re=40 + 25 * math.sin(t * 13), la=-40, le=-60), ramp(t, Tc[2] + 0.2, 0.3))
    hip = GROUND - 0.43 * s + (walk_bob(t * 1.7) * s if t < 0.8 else 0)
    if target is not None:
        J0 = fig.joints(fx, hip, s, pose(), 1)
        sx, sy = J0["sh"]
        dx, dy = target[0] - sx, target[1] - sy
        ang = math.degrees(math.atan2(dx, dy))
        wig = 3 * math.sin(t * 6)
        base = blend(ps, pose(la=-18, le=25, lean=3, head=-6), 1)
        ps = dict(base, ra=ang + wig, re=-4)
    def tie(pen, J, s_, f):
        nx, ny = J["neck"]
        hx, hy = J["hip"]
        pen.poly([(nx - 12, ny + 10), (nx + 12, ny + 10), (nx + 4, ny + 26), (nx - 4, ny + 26)], fill=CORAL)
        pen.poly([(nx - 5, ny + 24), (nx + 5, ny + 24), (nx + 13, ny + 110), (nx, ny + 128), (nx - 13, ny + 110)], fill=CORAL)
    J = fig.draw(p, fx, hip, s, ps, facing=face, mouth=ctx.mouth(t), blink=blink_at(t, 12),
                 expr="feliz", extra=tie)
    if target is not None:
        hx, hy = J["rha"]
        ex, ey = J["rel"]
        L = math.hypot(target[0] - hx, target[1] - hy)
        reach = min(L - 30, 230)
        ux, uy = (target[0] - hx) / L, (target[1] - hy) / L
        p.line([(hx - ux * 10, hy - uy * 10), (hx + ux * reach, hy + uy * reach)], 9, (120, 80, 50))
        p.circle(hx + ux * reach, hy + uy * reach, 8, fill=CORAL)
    # cámara: leve acercamiento hacia la pizarra
    z = 1.0 + 0.07 * ramp(t, ctx.T_rev, 1.2) - 0.07 * ramp(t, Tc[2] + 0.1, 0.6)
    cy = 960 - 40 * ramp(t, ctx.T_rev, 1.2)
    return img, (z, 545, cy)


def audio(ctx):
    d = ctx.dur
    bass = seq([hz("C3"), None, hz("G2"), None, hz("A2"), None, hz("F2"), None], d, 0.3125,
               lambda f: tone(f, 0.28, "tri", decay=0.12), vol=0.10)
    keys = seq([hz("E5"), hz("G5"), hz("C6"), None, hz("D5"), hz("G5"), hz("B5"), None], d, 0.3125,
               lambda f: tone(f, 0.25, "sine", decay=0.07), vol=0.05)
    beat = drums(d, 96, "k.h.s.h.", vol=0.06)
    ev = [(0.05, sfx("whoosh"), 0.25)]
    tt = 0.0
    while tt < d - 0.3:
        ev.append((tt, sfx("tick"), 0.10))
        tt += (d - 0.25) / 10
    for k in range(3):
        ev.append((ctx.T_items[k] - 0.2, sfx("pop"), 0.3))
        ev.append((ctx.T_items[k], sfx("pencil", 0.5, k), 0.4))
        ev.append((ctx.T_check[k], sfx("pencil", 0.25, 9 + k), 0.5))
        ev.append((ctx.T_check[k] + 0.1, sfx("ding", 0.6), 0.16))
    ev.append((ctx.T_rev, sfx("pencil", 0.6, 4), 0.35))
    ev.append((ctx.T_check[2] + 0.25, sfx("chime"), 0.3))
    return bass + keys + beat, ev
