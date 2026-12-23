"""Piezas para los videos de práctica (desde el #110): diagramas de acorde, mástil y armado del SPEC."""
import math
from palitos import *
import comun, formato36 as F
from comun import WHITE

ROJO = (225, 45, 55)
VERDE = (45, 175, 85)
TIZA = (240, 240, 230)
#             oscuro          color          tarjeta         tinta          acento          estilo
PALETAS = dict(
    azul=((15, 35, 80), (255, 205, 60), WHITE, (20, 30, 60), (30, 100, 220), "blanca"),
    pizarra=((40, 70, 55), (255, 170, 60), (40, 70, 55), TIZA, (255, 170, 60), "pizarra"),
    cian=((14, 16, 24), (70, 220, 255), (22, 24, 34), WHITE, (70, 220, 255), "neon"),
    rojo=((90, 20, 30), (255, 135, 105), (255, 250, 240), (60, 20, 25), (210, 45, 45), "cuaderno"),
    verde=((18, 60, 45), (170, 240, 60), WHITE, (20, 40, 30), (35, 130, 50), "blanca"),
    violeta=((30, 16, 55), (255, 130, 230), (32, 20, 52), WHITE, (255, 130, 230), "neon"),
    naranja=((74, 32, 10), (255, 176, 66), WHITE, (54, 26, 12), (226, 96, 22), "blanca"),
    turquesa=((8, 54, 62), (122, 240, 226), (255, 253, 245), (10, 48, 56), (0, 136, 142), "cuaderno"),
    oro=((30, 23, 12), (255, 208, 96), (32, 27, 20), WHITE, (255, 208, 96), "neon"),
    lima=((18, 32, 22), (190, 255, 86), (22, 32, 26), WHITE, (190, 255, 86), "neon"),
    lacre=((62, 34, 14), (255, 190, 92), (244, 226, 184), (66, 38, 18), (176, 58, 34), "pergamino"),
)


def sub(pal, size=74):
    o, c = PALETAS[pal][:2]
    return dict(comun.SUB, size=size, hi=c, stroke_col=o, shadow=o)


def spec(num, pal, musica, gancho, hasta, error, sello, fondos, poses, dibujo, tarjetas, preg, sfx="chime",
         lado="izq", transicion="barrido", ambiente="luces"):
    o, c, card, tinta, ac, est = PALETAS[pal]
    sello_col = ac if est in ("blanca", "cuaderno", "pergamino") else (200, 60, 40)
    der = lado == "der"
    s = -1 if der else 1

    def tarj(a, b, l1, l2):
        s1, s2 = (min(m, 520 / (0.68 * len(l))) for m, l in ((46, l1), (42, l2)))
        return F.tarjeta(a, b, l1, l2, ac, s1=s1, s2=s2, w=620, h=180, x=540 + 40 * s, ang=-2 * s)
    fin = F.pregunta_card(*preg)
    fin.update(x=540 + 40 * s, ang=2 * s)
    return dict(
        num=num, acabado=True, musica=musica, vivo=True, transicion=transicion, ambiente=ambiente,
        pos_x=830 if der else 250, espejo=der,
        tema=dict(barra=o, num=c, num_txt=o, gancho_borde=o, card=card, borde=o if est in ("blanca", "cuaderno", "pergamino") else c,
                  tinta=tinta, estilo=est, acento=ac),
        gancho=[(g, c if i == 1 else WHITE) for i, g in enumerate(gancho)],
        gancho_hasta=hasta, error=error, sello=(sello, sello_col), sello_sfx=sfx,
        fondos=fondos, poses=poses, caras=[(None, None, "feliz")],
        cards=[F.heroe(dibujo, preg[0], x=540 + 165 * s, w=480, h=380, y=1050, ang=-2 * s)]
        + [tarj(*x) for x in tarjetas] + [fin])


def ida_vuelta(t, quieto=0.9, viaje=0.45):
    """0 -> 1 -> 0 con pausas"""
    c = 2 * (quieto + viaje)
    u = t % c
    if u < quieto:
        return 0.0
    if u < quieto + viaje:
        return smooth((u - quieto) / viaje)
    if u < 2 * quieto + viaje:
        return 1.0
    return 1 - smooth((u - 2 * quieto - viaje) / viaje)


def diagrama(tp, puntos, tinta, x0=130, y0=115, dx=44, dy=58, trastes=4, arriba=None):
    """diagrama de acorde: 6ª a la izquierda. puntos: (cuerda, traste, letra, color)"""
    x1, y1 = x0 + 5 * dx, y0 + trastes * dy
    for i in range(trastes + 1):
        tp.line([(x0, y0 + i * dy), (x1, y0 + i * dy)], 10 if i == 0 else 3, tinta)
    for i in range(6):
        tp.line([(x0 + i * dx, y0), (x0 + i * dx, y1)], 5 - i * 0.5, tinta)
    for s, m, col in arriba or ():
        x = x0 + (6 - s) * dx
        if m == "X":
            tp.line([(x - 11, y0 - 36), (x + 11, y0 - 14)], 6, col)
            tp.line([(x + 11, y0 - 36), (x - 11, y0 - 14)], 6, col)
        else:
            tp.circle(x, y0 - 25, 11, outline=col, w=5)
    for s, f, l, col in puntos:
        x, y = x0 + (6 - s) * dx, y0 + (f - 0.5) * dy
        tp.circle(x, y, 21, fill=col)
        tp.text(x, y, l, "arialblack", 24, WHITE)


def mastil(tp, w, puntos, tinta, primero=1, trastes=5, y0=105, dy=36, x0=45):
    """mástil acostado: 1ª cuerda arriba, 6ª abajo. puntos: (cuerda, traste, letra, color)"""
    x1, y1 = w - 25, y0 + 5 * dy
    dx = (x1 - x0) / trastes
    tp.rect(x0, y0 - 14, x1, y1 + 14, fill=(105, 65, 40), r=6)
    for i in range(trastes + 1):
        x = x0 + i * dx
        tp.line([(x, y0 - 14), (x, y1 + 14)], 9 if i == 0 and primero == 1 else 5, (225, 225, 230))
        if i < trastes:
            tp.text(x + dx / 2, y1 + 40, str(primero + i), "arialblack", 26, tinta)
    for s in range(6):
        tp.line([(x0, y0 + s * dy), (x1, y0 + s * dy)], 2 + s * 0.7, (235, 215, 170))
    for s, f, l, col in puntos:
        x, y = x0 + (f - primero + 0.5) * dx, y0 + (s - 1) * dy
        tp.circle(x, y, 19, fill=col, outline=WHITE, w=3)
        if l:
            tp.text(x, y, l, "arialblack", 21, WHITE)


# ---------- piezas sueltas para los dibujos (desde el #166) ----------
def tit(tp, w, s, col, y=46, m=46):
    """título de la tarjeta: se achica solo para entrar"""
    tp.text(w / 2, y, s, "arialblack", min(m, (w - 46) / (0.7 * len(s))), col)


def nota(tp, x, y, s, col):
    """corchea; x, y = cabeza"""
    tp.circle(x, y, 13 * s, fill=col)
    tp.line([(x + 11 * s, y), (x + 11 * s, y - 52 * s), (x + 30 * s, y - 36 * s)], max(3, 6 * s), col)


def notas(tp, t, x0, x1, y0, y1, n, col, s=0.8):
    """notas que suben y se van"""
    for j in range(n):
        u = (t * 0.45 + j / n) % 1
        k = s * min(1, u * 5, (1 - u) * 5)
        if k > 0.1:
            nota(tp, x0 + (x1 - x0) * ((j * 0.62) % 1) + 14 * math.sin(u * 7 + j), y0 + (y1 - y0) * u, k, col)


def vibra(tp, x0, x1, y, a, t, g, col, v=42):
    """cuerda acostada que vibra con amplitud a"""
    tp.line([(x0 + (x1 - x0) * j / 40, y + a * math.sin(math.pi * j / 40) * math.sin(j * 0.7 + t * v)) for j in range(41)], g, col)


def onda(tp, x0, x1, y, a, t, col, g=6, freq=0.06, corte=0):
    pts = []
    for x in range(int(x0), int(x1) + 1, 4):
        s = math.sin((x - x0) * freq - t * 9)
        if corte:
            s = max(-corte, min(corte, s)) / corte
        pts.append((x, y + a * s))
    tp.line(pts, g, col)


def corazon(tp, x, y, r, col):
    tp.poly([(x + r * 0.0625 * 16 * math.sin(a) ** 3,
              y - r * 0.0625 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)))
             for a in [i * math.pi / 24 for i in range(48)]], fill=col)


def pua(tp, x, y, s, col, borde=None, ang=0):
    pts = [(0, 34), (-15, 12), (-28, -14), (-24, -27), (0, -32), (24, -27), (28, -14), (15, 12)]
    q = math.radians(ang)
    tp.poly([(x + s * (a * math.cos(q) - b * math.sin(q)), y + s * (a * math.sin(q) + b * math.cos(q))) for a, b in pts],
            fill=col, outline=borde, w=4)


def rollo(tp, x0, y0, x1, y1, lineas, col=(60, 40, 20), size=34):
    """pergamino con texto"""
    papel, sombra = (244, 226, 184), (205, 175, 120)
    tp.rect(x0, y0, x1, y1, fill=papel)
    for y in (y0, y1):
        tp.rect(x0 - 16, y - 15, x1 + 16, y + 15, fill=sombra, outline=(120, 85, 45), w=4, r=14)
    dy = (y1 - y0 - 40) / max(1, len(lineas))
    for i, s in enumerate(lineas):
        tp.text((x0 + x1) / 2, y0 + 20 + dy * (i + 0.5), s, "arialblack", min(size, (x1 - x0 - 24) / (0.7 * len(s))), col)


def trompeta(tp, x, y, s, col, borde, ang=0):
    q = math.radians(ang)

    def p(a, b):
        return (x + s * (a * math.cos(q) - b * math.sin(q)), y + s * (a * math.sin(q) + b * math.cos(q)))
    tp.line([p(-110, 0), p(70, 0)], 18 * s, borde)
    tp.poly([p(40, -8), p(95, -20), p(125, -46), p(125, 46), p(95, 20), p(40, 8)], fill=col, outline=borde, w=5)
    tp.line([p(-108, 0), p(60, 0)], 9 * s, col)
    tp.circle(*p(-114, 0), 12 * s, fill=col, outline=borde, w=4)


def rayos(tp, x, y, r0, r1, n, col, t, g=6):
    for j in range(n):
        q = 2 * math.pi * j / n + t * 0.6
        tp.line([(x + r0 * math.cos(q), y + r0 * math.sin(q)), (x + r1 * math.cos(q), y + r1 * math.sin(q))], g, col)


def carita(tp, x, y, r, col, feliz=1.0, borde=(30, 30, 40)):
    """feliz de -1 a 1"""
    tp.circle(x, y, r, fill=col, outline=borde, w=5)
    for s in (-1, 1):
        tp.circle(x + s * r * 0.36, y - r * 0.2, r * 0.11, fill=borde)
    tp.line([(x + r * 0.5 * k / 6, y + r * 0.38 + feliz * r * 0.26 * (1 - (k / 6) ** 2) - feliz * r * 0.08) for k in range(-6, 7)], r * 0.1, borde)


def lerp3(a, b, k):
    k = max(0, min(1, k))
    return tuple(int(x + (y - x) * k) for x, y in zip(a, b))
