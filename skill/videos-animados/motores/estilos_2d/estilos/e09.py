"""09 Palito a mano coloreado: lápiz tembloroso (boil), crayón, textura de papel."""
import math, random
import numpy as np
from PIL import Image, ImageChops, ImageDraw
from palitos import *

CFG = dict(num=9, nombre="Palito a mano coloreado", voz="es-MX-DaliaNeural", rate="+2%", pitch="+0Hz",
           texto="¡Ojo! Antes de construir, mira dónde se encharca tu terreno después de llover. "
                 "Ahí no va la casa: el agua siempre vuelve al mismo lugar.",
           sub=dict(font="marker", size=80, col=(50, 50, 58), hi=(50, 50, 58), hi_box=(255, 214, 70, 210),
                    stroke=0, y=1620, maxw=880, pop=0.0, maxwords=4, index=1))
PAPER = (250, 246, 236)
GRAPH = (58, 58, 66)
BLUE = (70, 140, 230)
GREEN = (90, 180, 80)
BROWN = (190, 135, 85)
YEL = (255, 200, 40)
RED = (230, 60, 50)
FPS_BOIL = 8


def ground_y(x):
    # terreno: bajo a la izquierda, loma a la derecha
    return 1170 + 80 * math.exp(-((x - 300) / 170) ** 2) - 120 * (1 / (1 + math.exp(-(x - 760) / 90)))


def setup(ctx):
    import cv2
    rng = np.random.default_rng(9)
    # papel
    g = noise2d(W, H, 3, 1, 2) * 0.5 + noise2d(W, H, 80, 2, 3) * 0.5
    paper = np.array(PAPER, np.float32) * (0.93 + 0.07 * g[..., None])
    ctx.paper = Image.fromarray(paper.clip(0, 255).astype(np.uint8)).resize((W * SS, H * SS), Image.BILINEAR)
    # textura de crayón: trazos diagonales
    n = rng.random((H * SS // 3, W * SS // 30)).astype(np.float32)
    n = cv2.resize(n, (W * SS, H * SS), interpolation=cv2.INTER_LINEAR)
    M = np.float32([[1, 0.35, 0], [0, 1, 0]])
    n = cv2.warpAffine(n, M, (W * SS, H * SS), borderMode=cv2.BORDER_REFLECT)
    fine = cv2.resize(rng.random((H * SS // 2, W * SS // 2)).astype(np.float32), (W * SS, H * SS))
    tex = np.clip((n * 0.7 + fine * 0.3 - 0.22) * 1.9, 0.12, 1.0)
    ctx.crayon = Image.fromarray((tex * 255).astype(np.uint8))
    # fondos con boil: 3 variantes
    ctx.bgs = []
    for v in range(3):
        img = ctx.paper.copy()
        pts = [(x, ground_y(x)) for x in range(-20, 1101, 30)]
        crayon_fill(ctx, img, [(pts + [(1100, 1480), (-20, 1480)], BROWN)], v)
        band = pts + [(x, ground_y(x) + 34) for x in range(1100, -21, -30)]
        crayon_fill(ctx, img, [(band, GREEN)], v + 5)
        p = Pen(img, wob=2.4, seed=v * 13)
        for k in range(2):
            p.seed = v * 13 + k
            p.line(pts, 3.2, GRAPH)
        # piedritas y pasto
        rnd = random.Random(v)
        for i in range(26):
            x = rnd.uniform(0, 1080)
            y = ground_y(x)
            p.line([(x, y + 2), (x - 6, y - 22)], 2.4, GRAPH)
            p.line([(x, y + 2), (x + 8, y - 18)], 2.4, GRAPH)
        for i in range(14):
            x = rnd.uniform(0, 1080)
            y = ground_y(x) + rnd.uniform(70, 260)
            p.ellipse(x - 14, y - 8, x + 14, y + 8, outline=GRAPH, w=2.5)
        # sol garabateado arriba a la derecha
        crayon_fill(ctx, img, [([(880 + 70 * math.cos(a / 10), 300 + 70 * math.sin(a / 10)) for a in range(63)], YEL)], v + 9)
        p.circle(880, 300, 72, outline=GRAPH, w=3)
        ctx.bgs.append(img)


def crayon_fill(ctx, img, shapes, seed=0):
    """shapes: [(pts, color)] — relleno con textura de crayón"""
    for pts, col in shapes:
        m = Image.new("L", img.size, 0)
        rnd = random.Random(seed)
        ImageDraw.Draw(m).polygon([((x + rnd.uniform(-3, 3)) * SS, (y + rnd.uniform(-3, 3)) * SS) for x, y in pts], fill=225)
        img.paste(col, (0, 0), ImageChops.multiply(m, ctx.crayon))


def ellipse_pts(cx, cy, rx, ry, n=36):
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]


def frame(ctx, t):
    bi = int(t * FPS_BOIL)
    img = ctx.bgs[bi % 3].copy()
    p = Pen(img, wob=2.4, seed=bi)
    T_ench, T_llov, T_ahi, T_casa, T_agua, T_lug = (ctx.wt("encharca"), ctx.wt("llover"), ctx.wt("ahí"), ctx.wt("casa"),
                                                    ctx.wt("agua"), ctx.wt("lugar"))
    # nube y lluvia (hasta "Ahí")
    kc = pop(t, 0.15, 0.4)
    gone = ramp(t, T_ahi - 0.3, 0.7)
    if kc > 0 and gone < 1:
        cx, cy = 330 + 15 * math.sin(t * 1.3) - 750 * gone ** 2, 430 - 60 * (1 - kc)
        cl = []
        for (dx, dy, r) in ((-120, 20, 75), (-30, -35, 100), (80, -5, 85), (150, 35, 60), (20, 45, 75)):
            cl.append((ellipse_pts(cx + dx, cy + dy, r * kc, r * kc * 0.9, 20), (150, 170, 200)))
        crayon_fill(ctx, img, cl, bi)
        for (dx, dy, r) in ((-120, 20, 75), (-30, -35, 100), (80, -5, 85), (150, 35, 60), (20, 45, 75)):
            p.arc(cx + dx, cy + dy, r * kc, 160, 380, 3, GRAPH)
        rnd = random.Random(2)
        for i in range(int(36 * kc * (1 - gone))):
            x = rnd.uniform(170, 520)
            sp = rnd.uniform(700, 900)
            y = (rnd.uniform(0, 700) + t * sp) % 700 + cy + 60
            if y < ground_y(x) - 10:
                p.line([(x, y), (x - 6, y + 26)], 3, BLUE)
    # charco que crece
    kp = ramp(t, T_ench - 0.5, 1.6)
    pulse = 1 + 0.06 * math.sin(t * 5) * ramp(t, T_agua, 0.4)
    if kp > 0:
        rx, ry = 190 * kp * pulse, 34 * kp * pulse
        crayon_fill(ctx, img, [(ellipse_pts(300, ground_y(300) - 6, rx, ry), BLUE)], bi + 20)
        p.ellipse(300 - rx, ground_y(300) - 6 - ry, 300 + rx, ground_y(300) - 6 + ry, outline=GRAPH, w=3)
        for j in range(2):
            u = (t * 0.9 + j / 2) % 1
            p.ellipse(300 - 60 * u * kp, ground_y(300) - 6 - 10 * u * kp, 300 + 60 * u * kp, ground_y(300) - 6 + 10 * u * kp,
                      outline=(40, 90, 170), w=2)
    # flechas: el agua siempre baja al mismo lugar
    ka = ramp(t, T_agua - 0.1, 0.4)
    if ka > 0:
        for j, x0 in enumerate((620, 700, 120)):
            for k in range(3):
                u = ((t * 0.8 + k / 3 + j * 0.2) % 1)
                xa = lerp(x0, 300 + (60 if x0 > 300 else -60), u)
                p.circle(xa, ground_y(xa) - 14, 9 * ka, fill=BLUE)
            xa, xb = x0, lerp(x0, 300, 0.45)
            p.line([(xa, ground_y(xa) - 50), (xb, ground_y(xb) - 50)], 4, (40, 90, 170))
            d = -1 if x0 > 300 else 1
            p.line([(xb + 18 * -d, ground_y(xb) - 64), (xb, ground_y(xb) - 50), (xb + 18 * -d, ground_y(xb) - 36)], 4, (40, 90, 170))
    # casa: aparece sobre el charco, X roja, salta a la loma
    kh = pop(t, T_ahi - 0.1, 0.35)
    if kh > 0:
        hop = ramp(t, T_agua + 0.15, 0.55)
        hx = lerp(300, 880, hop)
        hb = lerp(ground_y(300) - 10, ground_y(880) + 4, hop) - 220 * math.sin(math.pi * hop)
        sc = kh * 0.9
        wall = [(hx - 110 * sc, hb), (hx - 110 * sc, hb - 170 * sc), (hx + 110 * sc, hb - 170 * sc), (hx + 110 * sc, hb)]
        roof = [(hx - 140 * sc, hb - 165 * sc), (hx, hb - 290 * sc), (hx + 140 * sc, hb - 165 * sc)]
        crayon_fill(ctx, img, [(wall, (255, 220, 170)), (roof, RED)], bi + 30)
        p.poly(wall, outline=GRAPH, w=3.5)
        p.poly(roof, outline=GRAPH, w=3.5)
        p.rect(hx - 25 * sc, hb - 90 * sc, hx + 25 * sc, hb, outline=GRAPH, w=3)
        p.rect(hx + 45 * sc, hb - 140 * sc, hx + 90 * sc, hb - 95 * sc, outline=GRAPH, w=3)
        kx = clamp((t - T_casa + 0.05) / 0.22) * (1 - hop)
        if kx > 0:
            q = Pen(img, wob=3, seed=bi + 7)
            q.line([(300 - 150, 880), (300 - 150 + 300 * kx, 880 + 360 * kx)], 16, RED)
            if kx > 0.5:
                k2 = (kx - 0.5) * 2
                q.line([(300 + 150, 880), (300 + 150 - 300 * k2, 880 + 360 * k2)], 16, RED)
        kk = ramp(t, T_agua + 0.7, 0.3)
        if kk > 0:
            q = Pen(img, wob=2.5, seed=bi + 9)
            q.line([(820, 700), (860, 750), (960, 610)][:2 + int(kk > 0.5)], 14, GREEN)
    # monito con paraguas
    s = 430
    x = 600
    gy = ground_y(x)
    face = -1
    ps = GESTOS["parado"]
    ps = dict(ps, ra=150, re=10)  # sostiene paraguas
    if t > 0.2:
        ps = dict(ps, la=-100 + 20 * math.sin(t * 6) * (1 - ramp(t, 0.9, 0.3)), le=-30)  # "¡ojo!"
    if t > T_ench - 0.3:
        ps = blend(ps, dict(ps, la=-80, le=0), ramp(t, T_ench - 0.3, 0.3))
    if t > T_ahi - 0.2:
        ps = blend(ps, dict(ps, la=-60, le=-80, lean=-4), ramp(t, T_ahi - 0.2, 0.3))
        ps = dict(ps, le=ps["le"] + 18 * math.sin(t * 6))
    if t > T_agua + 0.3:
        face = 1
        ps = blend(ps, dict(GESTOS["festeja"], ra=150, re=10), ramp(t, T_agua + 0.3, 0.3))
    hip = gy - 0.43 * s - 6
    fig = Figura(dict(col=GRAPH, w=0.026, head_fill=PAPER, face=GRAPH, cheek=(255, 150, 150, 160)))
    J = fig.draw(p, x, hip, s, ps, facing=face, mouth=ctx.mouth(t), blink=blink_at(t, 9),
                 expr="feliz" if t > T_agua + 0.3 else "neutral")
    # paraguas
    ux, uy = J["rha"]
    top = (ux, uy - 150)
    dome = [(top[0] + 170 * math.cos(math.radians(a)), top[1] - 110 * math.sin(math.radians(a))) for a in range(0, 181, 12)]
    crayon_fill(ctx, img, [(dome, YEL)], bi + 40)
    p.line(dome + [dome[0]], 3.5, GRAPH)
    p.line([(ux, uy + 10), top], 4, GRAPH)
    p.arc(ux - 12, uy + 10, 12, 0, 180, 4, GRAPH)
    z = 1.02 + 0.03 * math.sin(t * 0.7)
    return img, (z, 540, 960)


def audio(ctx):
    d = ctx.dur
    mus = seq([hz("C5"), hz("E5"), hz("G5"), hz("E5"), hz("F5"), hz("A5"), hz("G5"), None], d, 0.25,
              lambda f: pluck(f, 0.5, int(f)), vol=0.08)
    mus += seq([hz("C3"), None, hz("G2"), None, hz("F2"), None, hz("G2"), None], d, 0.5,
               lambda f: tone(f, 0.45, "tri", decay=0.2), vol=0.07)
    ev = [(0.05, sfx("pencil", 0.5), 0.35), (0.1, sfx("boing"), 0.3),
          (0.2, sfx("rain", d)[:int((ctx.wt("ahí") + 1.0) * SR)], 0.10),
          (ctx.wt("encharca"), sfx("splash"), 0.35), (ctx.wt("ahí") - 0.1, sfx("pop"), 0.4),
          (ctx.wt("casa") + 0.1, sfx("pencil", 0.4, 2), 0.5), (ctx.wt("agua") - 0.2, sfx("boing"), 0.35),
          (ctx.wt("agua") + 0.4, sfx("ding"), 0.18)]
    return mus, ev
