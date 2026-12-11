"""10 Palito TV retro: televisor de tubo, líneas de barrido, ruido VHS, colores setenteros."""
import math, random
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter
from palitos import *

CFG = dict(num=10, nombre="Palito TV retro", voz="es-MX-JorgeNeural", rate="+6%", pitch="+4Hz",
           texto="¡Atención, amigos del campo! Un tanque de agua negro u opaco evita que crezcan algas, "
                 "porque las algas necesitan luz. ¡Tanque oscuro, agua limpia!",
           sub=dict(font="rockwell", size=76, col=(250, 236, 205), hi=(255, 196, 40), stroke=8,
                    stroke_col=(60, 30, 14), y=1630, maxw=900, pop=0.08, maxwords=4, index=2, upper=True))
CREAM = (246, 232, 200)
ORANGE = (232, 108, 40)
MUST = (228, 170, 48)
BROWN = (96, 52, 26)
TEAL = (38, 140, 138)
INKR = (50, 30, 20)
SX0, SY0, SX1, SY1 = 110, 330, 970, 1160
SW, SH = SX1 - SX0, SY1 - SY0
fig = Figura(dict(col=INKR, w=0.04, head_fill=CREAM, face=INKR, cheek=(240, 140, 110)))


def setup(ctx):
    room = canvas((150, 82, 40))
    p = Pen(room)
    # papel tapiz setentero
    for i, x in enumerate(range(-60, 1140, 120)):
        p.rect(x, 0, x + 60, H, fill=(170, 96, 46))
        for y in range(40, H, 160):
            p.circle(x + 90, y + (i % 2) * 80, 26, fill=(205, 130, 55))
            p.circle(x + 90, y + (i % 2) * 80, 12, fill=(150, 82, 40))
    # mueble del TV
    p.rect(40, 1450, 1040, 1920, fill=(84, 46, 22))
    p.rect(40, 1450, 1040, 1475, fill=(120, 70, 34))
    # gabinete
    p.rect(50, 250, 1030, 1420, fill=(110, 62, 30), r=60)
    for y in range(270, 1410, 22):
        p.line([(70, y), (1010, y + 4)], 3, (98, 54, 26))
    p.rect(80, 290, 1000, 1200, fill=(40, 30, 26), r=70)
    # panel de control
    p.rect(80, 1225, 1000, 1395, fill=(196, 170, 130), r=24)
    for x in range(110, 600, 22):
        p.line([(x, 1250), (x, 1370)], 7, (150, 125, 92))
    p.rect(120, 1240, 590, 1380, outline=(130, 105, 80), w=4, r=14)
    ctx.knobs = [(720, 1310), (880, 1310)]
    # patas
    for x in (180, 900):
        p.poly([(x - 30, 1420), (x + 30, 1420), (x + 18, 1455), (x - 18, 1455)], fill=(60, 34, 16))
    # planta y lámpara a los lados (decoración)
    ctx.room = room
    # mapa de distorsión de barril para la pantalla
    yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
    nx, ny = (xx - SW / 2) / (SW / 2), (yy - SH / 2) / (SH / 2)
    r2 = nx * nx + ny * ny
    k = 0.08
    ctx.mapx = ((nx * (1 + k * r2)) * (SW / 2) + SW / 2).astype(np.float32)
    ctx.mapy = ((ny * (1 + k * r2)) * (SH / 2) + SH / 2).astype(np.float32)
    vig = np.clip(1.15 - 0.55 * r2, 0.35, 1)
    scan = (0.78 + 0.22 * (np.arange(SH) % 3 != 0))[:, None]
    ctx.shade = (vig * scan).astype(np.float32)[..., None]
    m = Image.new("L", (SW, SH), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, SW - 1, SH - 1), radius=70, fill=255)
    ctx.smask = m
    ctx.rng = np.random.default_rng(10)


def burst(p, cx, cy, r0, r1, n, t, col1, col2):
    for i in range(n):
        a0 = 2 * math.pi * i / n + t * 0.6
        a1 = a0 + math.pi / n
        p.poly([(cx, cy), (cx + r1 * math.cos(a0), cy + r1 * math.sin(a0)), (cx + r1 * math.cos(a1), cy + r1 * math.sin(a1))],
               fill=col1 if i % 2 == 0 else col2)
    p.circle(cx, cy, r0, fill=col1)


def tank(p, x, base, dark, algae, t, k=1.0):
    w, h = 210 * k, 300 * k
    x0, x1, y0 = x - w / 2, x + w / 2, base - h
    if dark:
        p.rect(x0, y0, x1, base, fill=(34, 34, 40), outline=INKR, w=7, r=24)
        for j in range(3):
            p.line([(x0 + 8, y0 + 70 * k + j * 80 * k), (x1 - 8, y0 + 70 * k + j * 80 * k)], 4, (70, 70, 80))
    else:
        p.rect(x0, y0, x1, base, fill=(200, 232, 236), outline=INKR, w=7, r=24)
        p.rect(x0 + 10, y0 + 60 * k, x1 - 10, base - 10, fill=(150, 205, 210), r=16)
        rnd = random.Random(4)
        for j in range(int(16 * algae)):
            ax, ay = rnd.uniform(x0 + 30, x1 - 30), rnd.uniform(y0 + 90 * k, base - 30)
            r = (14 + rnd.uniform(0, 22)) * clamp(algae * 1.5 - j / 16) * k
            p.circle(ax + 4 * math.sin(t * 2 + j), ay, r, fill=(70, 150, 50))
            p.circle(ax + 4 * math.sin(t * 2 + j) - r * 0.3, ay - r * 0.3, r * 0.35, fill=(120, 190, 70))
    p.rect(x0 + w * 0.3, y0 - 26 * k, x1 - w * 0.3, y0 + 4, fill=INKR, r=6)


def screen(ctx, t):
    img = Image.new("RGB", (SW * 2, SH * 2), TEAL)
    p = Pen(img, ss=2)
    T_at, T_tan, T_alg, T_luz, T_osc = ctx.wt("atención"), ctx.wt("tanque"), ctx.wt("algas"), ctx.wt("luz"), ctx.wt("oscuro")
    # fondo: rayas retro
    for i, c in enumerate((MUST, ORANGE, (200, 80, 40))):
        p.rect(0, SH - 260 + i * 30, SW, SH - 230 + i * 30, fill=c)
    p.rect(0, SH - 170, SW, SH, fill=(225, 205, 160))
    kb = pop(t, 0.45, 0.4) * (1 - ramp(t, T_tan - 0.2, 0.3)) + pop(t, T_osc - 0.1, 0.4)
    if kb > 0:
        burst(p, SW / 2 if t < T_osc else SW * 0.66, 300, 150 * kb, 900 * kb, 20, t, MUST, CREAM)
    if t < T_tan - 0.1:
        kt = pop(t, 0.5, 0.35)
        if kt > 0:
            p.text(SW / 2, 175, "¡ATENCIÓN!", "rockwell", 100 * kt, ORANGE, stroke=6, stroke_fill=INKR, index=2)
    # sol
    ks = pop(t, T_alg - 0.4, 0.4)
    if ks > 0:
        sx, sy = 140, 150
        for i in range(10):
            a = i * math.pi / 5 + t
            p.line([(sx + 75 * math.cos(a), sy + 75 * math.sin(a)), (sx + 105 * math.cos(a), sy + 105 * math.sin(a))], 10, MUST)
        p.circle(sx, sy, 60 * ks, fill=MUST, outline=INKR, w=5)
    # tanques
    base = SH - 150
    kd = pop(t, T_tan - 0.1, 0.4)
    if kd > 0:
        x = lerp(SW + 200, SW - 170, kd) if t < T_osc else SW - 170
        tank(p, x, base, True, 0, t)
        p.rect(x - 85, base - 380, x + 85, base - 320, fill=CREAM, outline=INKR, w=4, r=12)
        p.text(x, base - 350, "OPACO", "rockwell", 40, INKR, index=2)
    kc = pop(t, T_alg - 0.5, 0.4)
    if kc > 0:
        x = 430
        tank(p, x, base, False, ramp(t, T_alg - 0.2, 1.4), t, kc)
        if t > T_luz - 0.2:  # rayos de luz
            kl = ramp(t, T_luz - 0.2, 0.3)
            for j in range(4):
                u = (t * 1.2 + j / 4) % 1
                a = (180, 200, 90)
                p.line([(140 + 60 * j / 4, 150 + 40), (lerp(140, 400 + j * 30, u), lerp(190, 700, u))], 6, MUST + (int(230 * kl),))
            # rayo bloqueado por el tanque oscuro
            p.line([(190, 160), (SW - 270, 520)], 8, MUST + (int(200 * kl),))
            p.text(SW - 270, 470, "X", "rockwell", 70 * kl, (220, 50, 30), index=2)
    # check final
    kk = pop(t, T_osc + 0.4, 0.4)
    if kk > 0:
        x = SW - 170
        p.circle(x, base - 470, 60 * kk, fill=(90, 170, 70), outline=INKR, w=5)
        p.line([(x - 28, base - 470), (x - 6, base - 445), (x + 30, base - 500)], 12, CREAM)
        for j in range(5):
            a = j * 1.25 + t * 3
            p.text(x + 130 * math.cos(a), base - 200 + 100 * math.sin(a), "✦", "/System/Library/Fonts/Supplemental/Arial Unicode.ttf", 36, CREAM)
    # presentador con moño
    s = 430
    x = 230 if t > T_alg - 0.5 else 330
    if T_alg - 0.5 < t < T_alg:
        x = lerp(330, 230, ramp(t, T_alg - 0.5, 0.4))
    x = 240
    ps = GESTOS["saluda"]
    ps = dict(ps, ra=95, re=25 + 25 * math.sin(t * 12))
    face = 1
    if t > T_tan - 0.2:
        ps = blend(ps, GESTOS["señala"], ramp(t, T_tan - 0.2, 0.3))
    if t > T_alg - 0.3:
        ps = blend(ps, GESTOS["explica"], ramp(t, T_alg - 0.3, 0.3))
        ps = dict(ps, re=ps["re"] + 15 * math.sin(t * 6))
    if t > T_osc - 0.2:
        ps = blend(ps, GESTOS["festeja"], ramp(t, T_osc - 0.2, 0.3))
    bob = -abs(math.sin(t * 6)) * 8
    hip = base - 0.43 * s + bob
    show = pop(t, 0.5, 0.4)
    if show > 0:
        def tie(pen, J, s_, f):
            nx, ny = J["neck"]
            pen.poly([(nx, ny + 6), (nx - 26, ny - 8), (nx - 26, ny + 20)], fill=(220, 50, 30))
            pen.poly([(nx, ny + 6), (nx + 26, ny - 8), (nx + 26, ny + 20)], fill=(220, 50, 30))
            hx, hy = J["head"]
            r = PROP["head"] * s_
            pen.rect(hx - r * 1.05, hy - r * 1.05, hx + r * 1.05, hy - r * 0.75, fill=INKR, r=6)  # pelo engominado
        fig.draw(p, x, hip + (1 - show) * 400, s, ps, facing=face, mouth=ctx.mouth(t), blink=blink_at(t, 10),
                 expr="feliz", extra=tie)
    return img.reduce(2)


def frame(ctx, t):
    return ctx.room, None


def post(ctx, t, img):
    img = img.copy()
    p = Pen(img, ss=1)
    # perillas (giran al encender)
    for i, (kx, ky) in enumerate(ctx.knobs):
        p.circle(kx, ky, 58, fill=(70, 50, 36))
        p.circle(kx, ky, 46, fill=(160, 150, 140))
        a = math.radians(-60 + 140 * ramp(t, 0.0, 0.3) if i == 0 else 30)
        p.line([(kx, ky), (kx + 40 * math.cos(a), ky + 40 * math.sin(a))], 7, (50, 40, 30))
    p.circle(980 - 20, 1360, 9, fill=(255, 60, 40) if t > 0.05 else (80, 20, 20))
    # contenido de pantalla
    if t < 0.3:  # encendido: línea blanca
        arr = np.zeros((SH, SW, 3), np.float32)
        h = int(SH * (t / 0.3) ** 2 * 0.5) + 2
        arr[SH // 2 - h // 2: SH // 2 + h // 2 + 2, :, :] = 255
        w2 = int(SW * min(1, t / 0.12) / 2)
        arr[:, :SW // 2 - w2] = 0
        arr[:, SW // 2 + w2:] = 0
    elif t < 0.5:  # estática
        arr = np.repeat(ctx.rng.random((SH // 3, SW // 3, 1)) * 255, 3, 2).astype(np.float32)
        arr = cv2.resize(arr, (SW, SH), interpolation=cv2.INTER_NEAREST)
    else:
        arr = np.asarray(screen(ctx, t)).astype(np.float32)
        # aberración cromática
        arr[..., 0] = np.roll(arr[..., 0], 3, 1)
        arr[..., 2] = np.roll(arr[..., 2], -3, 1)
        # temblor horizontal leve + banda de tracking
        band_y = int(((t * 0.35) % 1.2) * SH) - 60
        for y0 in range(max(0, band_y), min(SH, band_y + 50), 2):
            arr[y0:y0 + 2] = np.roll(arr[y0:y0 + 2], int(ctx.rng.integers(-14, 14)), 1)
        if 0 <= band_y < SH:
            arr[max(0, band_y):band_y + 50] += ctx.rng.normal(0, 40, arr[max(0, band_y):band_y + 50].shape)
        arr += ctx.rng.normal(0, 9, (SH, SW, 1))
        arr = arr * 0.92 + 18
    arr = cv2.remap(arr, ctx.mapx, ctx.mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    arr = arr * ctx.shade
    scr = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    # brillo (bloom) suave
    scr = Image.blend(scr, scr.filter(ImageFilter.GaussianBlur(6)), 0.25)
    # OSD
    if t >= 0.5:
        d = ImageDraw.Draw(scr)
        f = font("courier_b", 44)
        if int(t * 2) % 2 == 0 or t > 2:
            d.text((60, 50), "PLAY ►", font=f, fill=(120, 255, 120), stroke_width=2, stroke_fill=(0, 60, 0))
        d.text((SW - 60, 50), "CH 03", font=f, fill=(120, 255, 120), anchor="ra", stroke_width=2, stroke_fill=(0, 60, 0))
        d.text((60, SH - 80), f"0:0{int(t)}:{int((t % 1) * 60):02d}", font=font("courier_b", 34), fill=(230, 230, 230))
    img.paste(scr, (SX0, SY0), ctx.smask)
    # reflejo del vidrio
    p.poly([(SX0 + 60, SY0 + 30), (SX0 + 320, SY0 + 30), (SX0 + 120, SY0 + 420), (SX0 + 30, SY0 + 420)], fill=(255, 255, 255, 18))
    return img


def audio(ctx):
    d = ctx.dur
    # jingle setentero: órgano + bajo
    mus = seq([hz("C5"), hz("E5"), hz("G5"), hz("A5"), hz("G5"), hz("E5"), hz("F5"), hz("D5")], d, 0.24,
              lambda f: tone(f, 0.22, "square", decay=0.12), vol=0.045)
    mus += seq([hz("C3"), hz("C3"), hz("G2"), hz("G2"), hz("A2"), hz("A2"), hz("F2"), hz("G2")], d, 0.48,
               lambda f: tone(f, 0.4, "tri", decay=0.2), vol=0.08)
    mus += drums(d, 125, "k.h.s.h.", vol=0.06)
    mus = fft_filter(mus, 200, 5000)
    ev = [(0.0, sfx("click"), 0.8), (0.02, tone(np.linspace(15000, 15500, int(0.5 * SR)), 0.5, "sine") * 0.08, 1),
          (0.3, fft_filter(noise(0.22), 500, 9000) * 0.3, 1), (0.0, sfx("hiss", d), 0.06),
          (0.5, sfx("chime"), 0.2), (ctx.wt("tanque") - 0.1, sfx("whoosh"), 0.25), (ctx.wt("algas"), sfx("boing"), 0.2),
          (ctx.wt("luz") - 0.2, sfx("ding"), 0.12), (ctx.wt("oscuro") - 0.1, sfx("chime"), 0.3)]
    return mus, ev
