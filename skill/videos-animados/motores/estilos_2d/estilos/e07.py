"""07 Palito ámbar noir: noche lluviosa, una sola luz ámbar, siluetas, robo en el galpón."""
import math, random
import numpy as np
from PIL import Image
from palitos import *

CFG = dict(num=7, nombre="Palito ámbar noir", voz="es-MX-JorgeNeural", rate="-4%", pitch="-10Hz", max_voz=9.9, tail=0.6,
           texto="Llovía. Alguien forzó el candado del galpón y se llevó las herramientas. "
                 "La lección: luz con sensor de movimiento. Al ladrón no le gusta que lo vean.",
           sub=dict(font="typewriter", size=78, col=(235, 225, 205), hi=(255, 170, 50), stroke=6,
                    stroke_col=(0, 0, 0), y=1590, maxw=900, pop=0.0, maxwords=4, index=2))
BG = (9, 11, 17)
AMB = (255, 158, 40)
SIL = (6, 6, 9)
GROUND = 1330
fig = Figura(dict(col=SIL, w=0.042, head_fill=SIL, face=(255, 220, 160), nomouth=True))
rim = Figura(dict(col=AMB, w=0.042, head_fill=AMB, face=AMB, nomouth=True))


def setup(ctx):
    img = canvas(BG)
    p = Pen(img)
    # cielo con gradiente
    for i in range(40):
        y = i * 34
        p.rect(0, y, W, y + 34, fill=mix((22, 26, 40), BG, i / 40))
    # árboles lejanos en silueta
    rnd = random.Random(1)
    for i in range(9):
        x = rnd.uniform(-50, 1100)
        h = rnd.uniform(250, 420)
        p.poly([(x - 70, GROUND - 40), (x, GROUND - 40 - h), (x + 70, GROUND - 40)], fill=(14, 17, 26))
    # cerca de alambre
    for x in range(20, 1080, 140):
        p.line([(x, GROUND - 150), (x, GROUND)], 7, (18, 20, 28))
    for yy in (GROUND - 130, GROUND - 80):
        p.line([(0, yy), (1080, yy + 6)], 2, (30, 33, 44))
    # suelo
    p.rect(0, GROUND, W, H, fill=(12, 13, 18))
    ctx.bg = img
    ctx.T_lec = ctx.wt("lección") - 0.25
    rng = np.random.default_rng(4)
    ctx.grain = [rng.normal(0, 10, (H // 2, W // 2)).astype(np.float32) for _ in range(5)]


def shed(p, door_open, lit):
    base = mix((16, 16, 20), (70, 48, 26), lit)
    p.poly([(500, GROUND), (500, 860), (760, 760), (1020, 860), (1020, GROUND)], fill=base)
    # tablas
    for x in range(520, 1010, 40):
        p.line([(x, 880 - (0 if x > 760 else 0)), (x, GROUND)], 3, mix((24, 24, 30), (95, 66, 36), lit))
    # techo
    p.poly([(470, 875), (760, 740), (1050, 875), (1050, 895), (760, 765), (470, 895)], fill=mix((26, 26, 32), (110, 70, 34), lit))
    # puerta (se abre achicándose en perspectiva)
    dw = 200 * (1 - 0.75 * door_open)
    p.rect(660, 1010, 860, GROUND, fill=(4, 4, 6))
    p.poly([(660, 1010), (660 + dw, 1010 - 18 * door_open), (660 + dw, GROUND + 14 * door_open), (660, GROUND)],
           fill=mix((20, 20, 26), (88, 58, 30), lit), outline=mix((30, 30, 36), (130, 86, 44), lit), w=4)


def padlock(p, t, broken, lit, sc=1.0):
    x, y = 845, 1150
    sh = -22 * broken
    col = mix((60, 60, 66), (230, 170, 80), max(lit, 0.35))
    p.arc(x, y - 28 + sh, 20, 180, 360, 7, col)
    p.line([(x - 20, y - 28 + sh), (x - 20, y - 12 + sh)], 7, col)
    if broken < 0.5:
        p.line([(x + 20, y - 28), (x + 20, y - 12)], 7, col)
    p.rect(x - 28, y - 14, x + 28, y + 30, fill=col, r=6)
    p.circle(x, y + 6, 5, fill=(10, 10, 10))


def cone(p, x, y, x0, x1, gy, a, col=AMB):
    for k, al in ((1.0, 18), (0.75, 22), (0.5, 28), (0.3, 34)):
        p.poly([(x - 12, y), (x + 12, y), (x + (x1 - x) * k, gy), (x + (x0 - x) * k, gy)], fill=col + (int(al * a),))
    for r, al in ((240, 35), (140, 60), (60, 140)):
        p.circle(x, y, r, fill=col + (int(al * a),))
    p.ellipse(x + (x0 - x) * 0.9, gy - 30, x + (x1 - x) * 0.9, gy + 50, fill=col + (int(40 * a),))


def thief(p, x, s, ps, face, t, light_x, lit=1.0, carry=False):
    hip = GROUND - 0.43 * s
    d = 5 if light_x < x else -5
    # sombra proyectada
    if lit > 0:
        dirx = 1 if x > light_x else -1
        p.poly([(x - 30, GROUND + 4), (x + 30, GROUND + 4), (x + dirx * 420 + 40, GROUND + 60), (x + dirx * 380 - 40, GROUND + 70)],
               fill=(0, 0, 0, int(160 * lit)))
    if lit > 0:
        rim.draw(p, x - d * 1.2, hip, s, ps, facing=face, col=mix(BG, AMB, lit))
    J = fig.draw(p, x, hip, s, ps, facing=face, blink=blink_at(t, 7))
    hx, hy = J["head"]
    r = PROP["head"] * s
    p.poly([(hx - r * 1.1, hy - r * 0.2), (hx + r * 1.1, hy - r * 0.2), (hx + r * 0.7, hy - r * 1.3), (hx - r * 0.7, hy - r * 1.3)], fill=SIL)
    if carry:
        ax, ay = J["rha"]
        p.line([(ax - 120 * face, ay + 40), (ax + 110 * face, ay - 60)], 9, SIL)
        p.poly([(ax + 110 * face, ay - 60), (ax + 160 * face, ay - 110), (ax + 140 * face, ay - 40)], fill=SIL)
        p.line([(ax - 60, ay + 10), (ax + 70, ay + 20)], 7, SIL)
    return J


def rain(p, t, lights):
    rnd = random.Random(3)
    for i in range(170):
        x = rnd.uniform(0, 1100)
        sp = rnd.uniform(1600, 2100)
        y = (rnd.uniform(0, 1500) + t * sp) % 1500 - 80
        lit = 0
        for (lx, ly, x0, x1, a) in lights:
            if y > ly:
                u = (y - ly) / (GROUND - ly)
                if lerp(lx, x0, u) - 10 < x < lerp(lx, x1, u) + 10:
                    lit = max(lit, a)
        col = mix((50, 58, 78), (255, 200, 120), lit) + (int(lerp(110, 230, lit)),)
        p.line([(x, y), (x - 8, y + 44)], 2.4 if lit else 1.8, col)
    # salpicaduras
    for i in range(16):
        x = rnd.uniform(0, 1080)
        u = (t * 2 + rnd.random()) % 1
        p.ellipse(x - 18 * u, GROUND + 10 - 4 * u, x + 18 * u, GROUND + 10 + 4 * u, outline=(70, 80, 100, int(200 * (1 - u))), w=2)


def frame(ctx, t):
    img = ctx.bg.copy()
    p = Pen(img)
    T_lec = ctx.T_lec
    T_cand, T_galp, T_llev, T_mov, T_lad = ctx.wt("candado"), ctx.wt("galpón"), ctx.wt("llevó"), ctx.wt("movimiento"), ctx.wt("ladrón")
    s = 560
    if t < T_lec:
        # ESCENA A: farol lejano, robo
        a = 0.85 + 0.15 * math.sin(t * 17) * math.sin(t * 5)
        lx, ly = 300, 520
        p.line([(300, 520), (300, GROUND)], 12, (14, 14, 18))
        p.line([(300, 520), (360, 500)], 8, (14, 14, 18))
        cone(p, lx, ly, -150, 900, GROUND, a)
        broken = ramp(t, T_galp + 0.1, 0.12)
        door = ramp(t, T_galp + 0.35, 0.4)
        shed(p, door, 0.55)
        padlock(p, t, broken, 0.6)
        if 0 <= t - T_galp - 0.1 < 0.35:  # chispas
            u = (t - T_galp - 0.1) / 0.35
            for j in range(9):
                ang = j * 0.7
                p.line([(845 + math.cos(ang) * 70 * u, 1150 + math.sin(ang) * 70 * u - 30 * u),
                        (845 + math.cos(ang) * 95 * u, 1150 + math.sin(ang) * 95 * u - 30 * u)], 4, (255, 220, 140))
        rain(p, t, [(lx, ly, -150, 900, a)])
        t_in = ctx.wt("alguien") - 0.3
        if t < T_cand - 0.1:
            u = clamp((t - t_in) / (T_cand - 0.1 - t_in))
            x = lerp(-120, 760, u)
            ph = t * 1.4
            ps = walk(ph, 0.7)
            ps = dict(ps, lean=18, la=50, le=-60, ra=60, re=-70)
            face = 1
            carry = False
        elif t < T_llev - 0.15:
            x, face, carry = 760, 1, False
            ps = pose(lean=12, la=60, le=-30, ra=78 + 8 * math.sin(t * 40), re=-10, lt=-10, rt=12, rk=-15)
        else:
            u = clamp((t - T_llev + 0.15) / (T_lec - T_llev - 0.1))
            x = lerp(760, 1250, u)
            ps = walk(t * 2.6, 1.2)
            ps = dict(ps, lean=14)
            face, carry = 1, True
        thief(p, x, s, ps, face, t, lx, lit=0.7 * a, carry=carry)
        # cámara: se acerca al candado
        z = 1.08 + 0.22 * ramp(t, T_cand - 0.3, 0.6) - 0.22 * ramp(t, T_llev, 0.5)
        cx = lerp(540, 760, ramp(t, T_cand - 0.3, 0.6) * (1 - ramp(t, T_llev, 0.5)))
        cy = lerp(1040, 1100, ramp(t, T_cand - 0.3, 0.6) * (1 - ramp(t, T_llev, 0.5)))
        # relámpago inicial
        return img, (z, cx, cy)
    # ESCENA B: luz con sensor
    T_luz = ctx.wt("luz")
    on = ramp(t, T_mov + 0.1, 0.08)
    sx, sy = 760, 930
    shed(p, 0, 0.25 + 0.75 * on)
    padlock(p, t, 0, 0.3 + 0.7 * on)
    if on > 0:
        cone(p, sx, sy + 20, -200, 1080 + 300, GROUND, 1.9 * on * (0.95 + 0.05 * math.sin(t * 30)), col=(255, 190, 90))
        cone(p, sx, sy + 20, 150, 1100, GROUND, 2.6 * on, col=(255, 200, 110))
    # lámpara con sensor
    p.rect(sx - 46, sy - 30, sx + 46, sy + 14, fill=(40, 40, 46) if on < 0.5 else (255, 236, 190), r=8)
    p.circle(sx, sy + 34, 18, fill=(30, 30, 34))
    led = (255, 40, 30) if int(t * 4) % 2 == 0 else (90, 20, 20)
    p.circle(sx, sy + 34, 6, fill=led)
    kd = pop(t, T_luz, 0.3) * (1 - on)
    if kd > 0:  # ondas del sensor
        for j in range(3):
            u = ((t - T_luz) * 1.5 + j / 3) % 1
            p.arc(sx, sy + 34, 60 + u * 260, 100, 200, 4, (255, 60, 50, int(200 * (1 - u) * kd)))
    rain(p, t, [(sx, sy, 0, 1380, on)])
    if t < T_mov + 0.1:
        u = clamp((t - T_lec) / (T_mov + 0.1 - T_lec))
        x = lerp(-120, 380, u)
        ps = dict(walk(t * 1.4, 0.7), lean=18, la=50, le=-60, ra=60, re=-70)
        face = 1
    elif t < T_lad - 0.1:
        x, face = 380, 1
        ps = GESTOS["susto"]
        ps = dict(ps, head=ps["head"] + 5 * math.sin(t * 40))
    else:
        u = clamp((t - T_lad + 0.1) / 0.9)
        x = lerp(380, -250, u ** 1.3)
        ps = dict(walk(t * 2.8, 1.25), lean=16)
        face = -1
    J = thief(p, x, s, ps, face, t, sx, lit=on)
    if T_mov + 0.1 < t < T_lad + 0.3:
        hx, hy = J["head"]
        k = pop(t, T_mov + 0.15, 0.25)
        p.text(hx + 20, hy - 130, "!", "arialblack", 150 * k, (255, 220, 150))
    z = 1.1 + 0.02 * math.sin(t)
    cy = 1040
    if 0 <= t - T_mov - 0.1 < 0.25:
        cy += 12 * math.sin((t - T_mov) * 90)
    return img, (z, 540, cy)


def post(ctx, t, img):
    arr = np.asarray(img).astype(np.float32)
    g = ctx.grain[int(t * 24) % 5]
    g = np.repeat(np.repeat(g, 2, 0), 2, 1)[:H, :W]
    arr += g[..., None]
    # relámpago al inicio ("Llovía")
    for tl in (0.12, 0.3):
        if 0 <= t - tl < 0.08:
            arr = arr * 0.4 + np.array([170, 180, 210], np.float32) * 0.6
    # transición entre escenas
    T = ctx.T_lec
    if abs(t - T) < 0.12:
        arr *= abs(t - T) / 0.12
    arr[:120] = 0
    arr[-120:] = 0
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8))


def audio(ctx):
    d = ctx.dur
    # bajo de contrabajo + saxo grave (sintético)
    walkb = seq([hz("D2"), hz("F2"), hz("A2"), hz("G#2"), hz("G2"), hz("F2"), hz("D2"), hz("C2")], d, 0.42,
                lambda f: tone(f, 0.4, "tri", decay=0.25), vol=0.10)
    pad1 = pad([chord("D3", "F3", "C4"), chord("G2", "D3", "F3")], d, kind="saw", vol=0.05, cutoff=900)
    ev = [(0.0, sfx("rain", d), 0.20), (0.1, sfx("thunder"), 0.6),
          (ctx.wt("galpón") + 0.1, sfx("click"), 0.9), (ctx.wt("galpón") + 0.12, sfx("thud"), 0.4),
          (ctx.wt("galpón") + 0.35, sfx("scratch"), 0.25), (ctx.wt("llevó"), sfx("whoosh"), 0.3),
          (ctx.T_lec, sfx("boom", 1.0), 0.35), (ctx.wt("movimiento") + 0.1, sfx("click"), 1.0),
          (ctx.wt("movimiento") + 0.1, sfx("boom", 0.8), 0.4), (ctx.wt("ladrón"), sfx("whoosh"), 0.35)]
    for i in range(4):
        ev.append((ctx.wt("luz") + i * 0.2, sfx("tick"), 0.25))
    return walkb + pad1, ev
