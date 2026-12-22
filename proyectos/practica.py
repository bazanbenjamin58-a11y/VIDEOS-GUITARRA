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
)


def sub(pal, size=74):
    o, c = PALETAS[pal][:2]
    return dict(comun.SUB, size=size, hi=c, stroke_col=o, shadow=o)


def spec(num, pal, musica, gancho, hasta, error, sello, fondos, poses, dibujo, tarjetas, preg, sfx="chime",
         lado="izq", transicion="barrido", ambiente="luces"):
    o, c, card, tinta, ac, est = PALETAS[pal]
    sello_col = ac if est in ("blanca", "cuaderno") else (200, 60, 40)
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
        tema=dict(barra=o, num=c, num_txt=o, gancho_borde=o, card=card, borde=o if est in ("blanca", "cuaderno") else c,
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
