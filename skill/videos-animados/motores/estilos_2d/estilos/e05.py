"""05 Palito acogedor: interior cálido (lámpara, té), paleta suave, líneas redondeadas; corte a la bodega."""
import math, random
import numpy as np
from PIL import Image
from palitos import *

CFG = dict(num=5, nombre="Palito acogedor", voz="es-MX-DaliaNeural", rate="+0%", pitch="-2Hz",
           texto="Un consejo para tu casa: una bodega bajo tierra se mantiene fresca todo el año, "
                 "porque a dos metros la temperatura casi no cambia.",
           sub=dict(font="rounded", size=70, col=(255, 246, 232), hi=(255, 196, 120), stroke=0,
                    box=(92, 62, 46, 225), box_pad=30, box_r=40, y=1620, maxw=860, pop=0.0, maxwords=5))
WH = 2900
FLOOR = 1480
INK = (92, 66, 50)
WALL = (246, 222, 200)
CREAM = (255, 246, 232)
WOOD = (186, 128, 86)
SOIL1, SOIL2 = (150, 104, 72), (112, 76, 54)
fig = Figura(dict(col=INK, w=0.036, head_fill=CREAM, face=INK, cheek=(240, 160, 150), eye="oval"))
STAIR0, STAIR1 = (300, FLOOR + 40), (700, 2480)


def setup(ctx):
    img = Image.new("RGB", (W * SS, WH * SS), WALL)
    p = Pen(img)
    # papel tapiz: puntitos y rayas suaves
    for x in range(0, 1100, 90):
        p.rect(x, 0, x + 40, FLOOR, fill=(250, 230, 210))
    for y in range(60, FLOOR, 120):
        for x in range(45, 1100, 180):
            p.circle(x + (y // 120 % 2) * 90, y, 7, fill=(235, 190, 170))
    # zócalo
    p.rect(0, FLOOR - 70, 1080, FLOOR, fill=(214, 160, 120))
    # ventana
    p.rect(600, 280, 960, 720, fill=(255, 250, 240), r=40)
    p.rect(625, 305, 935, 695, fill=(60, 70, 120), r=28)
    ctx.win = (625, 305, 935, 695)
    # cuadro
    p.rect(120, 330, 330, 560, fill=(255, 250, 240), outline=INK, w=8, r=16)
    p.ellipse(150, 420, 300, 560, fill=(140, 180, 130))
    p.circle(250, 400, 30, fill=(255, 190, 110))
    # repisa con libros
    p.rect(100, 760, 420, 785, fill=WOOD, r=10)
    for i, c in enumerate([(200, 110, 90), (110, 150, 160), (230, 180, 100), (150, 120, 170), (120, 160, 110)]):
        h = 110 + (i * 23) % 40
        p.rect(130 + i * 46, 760 - h, 168 + i * 46, 760, fill=c, r=8)
    p.rect(370, 690, 400, 760, fill=(200, 120, 100), r=8)
    # alfombra y piso
    p.rect(0, FLOOR, 1080, FLOOR + 70, fill=WOOD)
    for x in range(0, 1100, 160):
        p.line([(x, FLOOR + 6), (x, FLOOR + 64)], 3, (150, 100, 66))
    p.ellipse(420, FLOOR - 30, 1060, FLOOR + 30, fill=(210, 120, 110))
    p.ellipse(460, FLOOR - 20, 1020, FLOOR + 20, fill=(230, 150, 130))
    # sillón
    p.rect(640, 1130, 960, 1440, fill=(120, 150, 140), r=60)
    p.rect(600, 1250, 690, 1440, fill=(100, 130, 122), r=40)
    p.rect(910, 1250, 1000, 1440, fill=(100, 130, 122), r=40)
    p.rect(680, 1300, 920, 1400, fill=(140, 170, 158), r=30)
    p.rect(660, 1440, 690, 1475, fill=INK, r=8)
    p.rect(910, 1440, 940, 1475, fill=INK, r=8)
    # mesita
    p.rect(470, 1250, 600, 1275, fill=WOOD, r=10)
    p.rect(525, 1275, 545, 1470, fill=WOOD)
    p.ellipse(490, 1460, 580, 1480, fill=WOOD)
    # tierra
    p.rect(0, FLOOR + 70, 1080, WH, fill=SOIL1)
    rnd = random.Random(3)
    for i in range(160):
        x, y = rnd.uniform(0, 1080), rnd.uniform(FLOOR + 90, WH)
        p.ellipse(x - 14, y - 8, x + 14, y + 8, fill=SOIL2)
    # bodega (corte)
    p.rect(140, 1640, 1010, 2500, fill=(196, 176, 150), r=50)
    for y in range(1660, 2500, 70):
        off = 0 if (y // 70) % 2 else 60
        for x in range(150 + off, 1000, 120):
            p.rect(x, y, min(x + 112, 1000), y + 62, fill=(206, 188, 162), r=14)
    p.rect(140, 2480, 1010, 2520, fill=(140, 110, 84), r=10)
    # repisas con frascos
    for k, y in enumerate((1880, 2100, 2320)):
        p.rect(780, y, 990, y + 18, fill=WOOD, r=8)
        for j in range(4):
            c = [(220, 90, 80), (240, 180, 70), (140, 170, 90), (200, 120, 160)][(j + k) % 4]
            x = 800 + j * 48
            p.rect(x, y - 92, x + 38, y, fill=(250, 250, 245), r=12)
            p.rect(x + 4, y - 66, x + 34, y - 4, fill=c, r=10)
            p.rect(x + 2, y - 104, x + 36, y - 90, fill=(170, 120, 80), r=4)
    # escalera
    n = 12
    for i in range(n):
        x0 = lerp(STAIR0[0], STAIR1[0], i / n)
        y0 = lerp(STAIR0[1], STAIR1[1], (i + 1) / n)
        p.rect(x0 - 40, y0 - 14, x0 + 70, y0 + 6, fill=WOOD, r=6)
    p.line([STAIR0, STAIR1], 10, (150, 100, 66))
    # trampilla abierta (hueco)
    p.rect(250, FLOOR, 470, FLOOR + 70, fill=(80, 56, 40))
    ctx.world = img
    ctx.T_baja = ctx.wt("bodega") - 0.2


def lamp_glow(p, t):
    x, y = 300, 900
    fl = 1 + 0.03 * math.sin(t * 7) + 0.02 * math.sin(t * 13)
    for r, a in ((520, 22), (360, 30), (220, 40)):
        p.circle(x, y, r * fl, fill=(255, 210, 140, a))


def frame(ctx, t):
    T_b = ctx.T_baja
    T_anio = ctx.wt("año")
    T_dos = ctx.wt("dos")
    # trayectoria del monito
    s = 470
    sit = t < T_b
    if sit:
        x, ybase, face = 800, 1300, -1
    else:
        u_walk = clamp((t - T_b) / 0.9)
        u_down = clamp((t - T_b - 0.9) / 1.8)
        if u_walk < 1:
            x, ybase, face = lerp(800, STAIR0[0], smooth(u_walk)), FLOOR, -1
        elif u_down < 1:
            x = lerp(STAIR0[0], STAIR1[0], u_down)
            ybase = lerp(STAIR0[1] - 40, STAIR1[1], u_down)
            face = 1
        else:
            x, ybase, face = STAIR1[0] + lerp(0, 80, ramp(t, T_b + 2.7, 0.4)), 2480, -1
    # cámara: sigue al monito al bajar
    cam_y = 960 + (WH - H - 0) * smooth(clamp((t - T_b - 0.6) / 2.2))
    oy = int(cam_y - 960)
    img = ctx.world.crop((0, oy * SS, W * SS, (oy + H) * SS))
    p = Pen(img, oy=-oy)
    # ventana: noche con estrellas / estaciones
    wx0, wy0, wx1, wy1 = ctx.win
    for i in range(8):
        sx = wx0 + 30 + (i * 73) % (wx1 - wx0 - 60)
        sy = wy0 + 40 + (i * 51) % 200
        p.circle(sx, sy, 3 + 2 * math.sin(t * 3 + i), fill=(255, 250, 220))
    p.circle(860, 400, 40, fill=(255, 240, 200))
    rnd = random.Random(1)
    for i in range(18):  # nieve suave
        sx = wx0 + rnd.uniform(10, wx1 - wx0 - 10)
        sy = wy0 + (rnd.uniform(0, 400) + t * 60) % (wy1 - wy0 - 10)
        p.circle(sx + 6 * math.sin(t * 2 + i), sy, 5, fill=(255, 255, 255, 200))
    p.line([(780, wy0), (780, wy1)], 14, (255, 250, 240))
    p.line([(wx0, 500), (wx1, 500)], 14, (255, 250, 240))
    # cortinas que se mecen
    for side, x0 in ((-1, 590), (1, 970)):
        sw = 12 * math.sin(t * 1.3 + side)
        p.poly([(x0 - 40 * side * -1, 260), (x0 + 50 * side * -1 if False else x0, 260),
                (x0 + sw, 760), (x0 - 70 * side * -1 + sw, 760)], fill=(230, 140, 120))
    # lámpara de pie con luz
    lamp_glow(p, t)
    p.line([(300, 960), (300, FLOOR - 10)], 12, INK)
    p.ellipse(240, FLOOR - 20, 360, FLOOR + 4, fill=INK)
    p.poly([(220, 960), (380, 960), (340, 840), (260, 840)], fill=(255, 200, 130), outline=INK, w=6)
    # té en la mesita (si el monito se fue, queda la taza)
    # monito
    if sit:
        ps = pose(lean=-8, lt=80, lk=-85, rt=75, rk=-80, la=40, le=-40, ra=35, re=-115 + 10 * math.sin(t * 1.5), head=-4)
        hip = ybase + 60
        if t > 1.0:
            ps = dict(ps, ra=lerp(35, 75, ramp(t, 1.0, 0.3)), re=lerp(-115, -60, ramp(t, 1.0, 0.3)))
    else:
        u_walk = clamp((t - T_b) / 0.9)
        u_down = clamp((t - T_b - 0.9) / 1.8)
        if u_walk < 1 or u_down < 1:
            ph = (t - T_b) * 1.8
            ps = walk(ph, 0.8)
            ps = dict(ps, ra=40, re=-110)
            hip = ybase - 0.43 * s + walk_bob(ph) * s
        else:
            ps = GESTOS["señala"] if t < T_dos - 0.3 else GESTOS["explica"]
            if t > T_dos - 0.3:
                ps = dict(ps, re=ps["re"] + 15 * math.sin(t * 5))
            ps = dict(ps, la=40, le=-110)
            hip = ybase - 0.43 * s
    J = fig.draw(p, x, hip, s, ps, facing=face, mouth=ctx.mouth(t), blink=blink_at(t, 5), expr="feliz" if t < 1.2 else "neutral")
    # taza en la mano (la de té siempre va con el monito)
    hx, hy = J["rha"]
    p.rect(hx - 26, hy - 34, hx + 22, hy + 10, fill=(240, 120, 100), outline=INK, w=5, r=10)
    p.arc(hx + 26 * face, hy - 12, 14, -90 if face > 0 else 90, 90 if face > 0 else 270, 5, INK)
    for j in range(3):
        u = (t * 0.6 + j / 3) % 1
        p.line([(hx - 8 + j * 9 + 10 * math.sin(u * 8 + j), hy - 40 - u * 120),
                (hx - 8 + j * 9 + 10 * math.sin(u * 8 + j + 1), hy - 60 - u * 120)], 6, (255, 255, 255, int(200 * (1 - u))))
    # termómetro de la bodega
    kt = pop(t, ctx.wt("fresca") - 0.2, 0.4)
    if kt > 0:
        tx, ty = 225, 1990
        p.rect(tx - 70, ty - 180 * kt, tx + 70, ty + 200 * kt, fill=CREAM, outline=INK, w=6, r=40)
        p.rect(tx - 14, ty - 140 * kt, tx + 14, ty + 110 * kt, fill=(255, 255, 255), outline=INK, w=4, r=14)
        lvl = 0.45 + 0.02 * math.sin(t * 2)
        p.rect(tx - 7, ty + 110 * kt - 230 * lvl * kt, tx + 7, ty + 110 * kt, fill=(110, 170, 210), r=7)
        p.circle(tx, ty + 130 * kt, 30 * kt, fill=(110, 170, 210), outline=INK, w=4)
        p.text(tx, ty - 230 * kt, "15 °C", "rounded", 60 * kt, INK)
    # cota de 2 m
    kd = ramp(t, T_dos - 0.2, 0.5)
    if kd > 0:
        x0 = 75
        y0, y1 = FLOOR + 70, lerp(FLOOR + 70, 2480, kd)
        p.line([(x0, y0), (x0, y1)], 7, CREAM)
        p.line([(x0 - 22, y0), (x0 + 22, y0)], 7, CREAM)
        if kd >= 1:
            p.line([(x0 - 22, y1), (x0 + 22, y1)], 7, CREAM)
        p.rect(x0 - 58, (y0 + y1) / 2 - 46, x0 + 58, (y0 + y1) / 2 + 46, fill=CREAM, outline=INK, w=4, r=24)
        p.text(x0, (y0 + y1) / 2, "2 m", "rounded", 48, INK)
    # viñeta cálida
    return img, (1.0 + 0.04 * math.sin(t * 0.6), 540, 960)


def post(ctx, t, img):
    # insignia de afuera: verano/invierno (espacio de pantalla)
    T_anio = ctx.wt("año")
    k = pop(t, ctx.wt("todo") - 0.2, 0.4) * (1 - ramp(t, ctx.dur - 0.4, 0.3))
    if k <= 0:
        return img
    p = Pen(img, ss=1)
    summer = int((t - ctx.wt("todo")) / 0.75) % 2 == 0
    x, y = 830, 230
    col = (255, 190, 110) if summer else (170, 205, 235)
    p.rect(x - 190 * k, y - 80 * k, x + 190 * k, y + 80 * k, fill=CREAM, outline=INK, w=5, r=60)
    p.circle(x - 110 * k, y, 52 * k, fill=col)
    if summer:
        for i in range(8):
            a = i * math.pi / 4 + t
            p.line([(x - 110 * k + 62 * k * math.cos(a), y + 62 * k * math.sin(a)), (x - 110 * k + 76 * k * math.cos(a), y + 76 * k * math.sin(a))], 6, (255, 170, 80))
    else:
        for i in range(3):
            a = i * math.pi / 3
            p.line([(x - 110 * k - 34 * k * math.cos(a), y - 34 * k * math.sin(a)), (x - 110 * k + 34 * k * math.cos(a), y + 34 * k * math.sin(a))], 6, (255, 255, 255))
    p.text(x + 50 * k, y - 22 * k, "Afuera", "rounded", 34 * k, INK)
    p.text(x + 50 * k, y + 26 * k, "35 °C" if summer else "-5 °C", "rounded", 52 * k, (210, 90, 60) if summer else (60, 120, 180))
    return img


def audio(ctx):
    d = ctx.dur
    seqn = [hz("E4"), hz("G4"), hz("B4"), hz("D5"), hz("C5"), hz("A4"), hz("G4"), None]
    mus = seq(seqn, d, 0.42, lambda f: pluck(f, 1.2, int(f)), vol=0.08)
    mus += pad([chord("C3", "E3", "B3"), chord("A2", "E3", "G3"), chord("F2", "A2", "E3"), chord("G2", "D3", "B3")], d, vol=0.06, cutoff=1200)
    # crepitar suave + reloj
    ev = [(0.0, sfx("fire", d, 5), 0.06)]
    for i in range(int(d)):
        ev.append((i + 0.1, sfx("tick"), 0.05))
    ev += [(ctx.T_baja + 0.9, sfx("whoosh", 1.6), 0.18), (ctx.wt("fresca") - 0.2, sfx("pop"), 0.3),
           (ctx.wt("todo"), sfx("chime"), 0.18), (ctx.wt("dos") - 0.2, sfx("whoosh"), 0.15)]
    return mus, ev
