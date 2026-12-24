"""506 Por qué ABBA se vestía tan raro."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=506, nombre='Por qué ABBA se vestía tan raro', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 70),
           texto='¡ABBA se vestía raro para pagar menos impuestos! En Suecia, la ropa de trabajo se podía descontar, pero solo si no servía para la calle. ¿La solución? Lentejuelas, capas, botas plateadas y hasta gatos gigantes en el vestido. ¡Nadie iba a ir así al súper! Lo contó Björn, uno de los cuatro. ¿Te lo pondrías?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x", dur=0.6)
    B = (26, 14, 44)
    P.tit(tp, w, "NO SIRVE PARA LA CALLE" if k > 0.5 else "¿SIRVE PARA LA CALLE?", COLOR, m=33)
    tp.rect(34, 82, 446, 360, fill=(44, 28, 78))
    for i in range(5):
        for j in range(3):
            q = 0.5 + 0.5 * math.sin(t * 5 + i * 1.3 + j * 2.1)
            x, y = 66 + i * 87, 106 + j * 88
            tp.poly([(x, y - 9 * q), (x + 3 * q, y - 3 * q), (x + 9 * q, y), (x + 3 * q, y + 3 * q), (x, y + 9 * q), (x - 3 * q, y + 3 * q), (x - 9 * q, y), (x - 3 * q, y - 3 * q)], fill=(150, 120, 210))
    # percha con el traje
    x, y = 160, 118
    s = 3 * math.sin(t * 2.4)
    f = P.giro(x, y, 1, s)
    tp.arc(*f(0, -14), 10, 120, 400, 5, (220, 220, 232))
    tp.line([f(0, -4), f(-56, 22)], 6, (220, 220, 232))
    tp.line([f(0, -4), f(56, 22)], 6, (220, 220, 232))
    if k < 0.5:
        tp.poly([f(-58, 18), f(58, 18), f(74, 92), f(48, 98), f(44, 74), f(46, 206), f(-46, 206), f(-44, 74), f(-48, 98), f(-74, 92)], fill=(150, 156, 170), outline=B, w=5)
        tp.poly([f(-14, 18), f(14, 18), f(0, 56)], fill=WHITE, outline=B, w=3)
        tp.poly([f(-5, 26), f(5, 26), f(7, 84), f(0, 94), f(-7, 84)], fill=(60, 70, 100), outline=B, w=2)
        for q in range(3):
            tp.circle(*f(16, 108 + q * 26), 4, fill=(60, 64, 80))
    else:
        for d in (-1, 1):
            tp.poly(P.suave([f(d * 50, 18), f(d * 104, 96), f(d * 96, 190), f(d * 40, 176)]), fill=(90, 60, 190), outline=B, w=4)
        tp.poly(P.suave([f(-46, 16), f(46, 16), f(40, 86), f(66, 206), f(-66, 206), f(-40, 86)]), fill=(250, 214, 70), outline=B, w=5)
        cx, cy = f(0, 118)
        tp.poly([(cx - 30, cy - 14), (cx - 32, cy - 44), (cx - 10, cy - 27)], fill=(70, 120, 230), outline=B, w=3)
        tp.poly([(cx + 30, cy - 14), (cx + 32, cy - 44), (cx + 10, cy - 27)], fill=(70, 120, 230), outline=B, w=3)
        tp.circle(cx, cy, 32, fill=(70, 120, 230), outline=B, w=4)
        for d in (-1, 1):
            tp.ellipse(cx + d * 13 - 7, cy - 12, cx + d * 13 + 7, cy + 4, fill=(250, 250, 210), outline=B, w=2)
            tp.rect(cx + d * 13 - 1.5, cy - 10, cx + d * 13 + 1.5, cy + 2, fill=B)
            for r in (-4, 3):
                tp.line([(cx + d * 8, cy + 10 + r * 0.4), (cx + d * 34, cy + 8 + r * 1.6)], 2, WHITE)
        tp.poly([(cx - 5, cy + 5), (cx + 5, cy + 5), (cx, cy + 11)], fill=(250, 130, 150))
        for q in range(16):
            a = f(-40 + (q * 37) % 82, 36 + (q * 53) % 160)
            if (a[0] - cx) ** 2 + (a[1] - cy) ** 2 > 1500 and int(t * 6 + q) % 3:
                tp.circle(a[0], a[1], 3.4, fill=WHITE)
        for d in (-1, 1):
            bx = x + d * 26
            tp.poly([(bx - 13, 320), (bx + 13, 320), (bx + 13, 346), (bx + d * 24 + 6, 354), (bx + d * 24 - 6 if d < 0 else bx - 13, 358), (bx - 13, 358)], fill=(214, 220, 236), outline=B, w=3)
    # formulario
    h = P.giro(354, 226, 1, 5)
    tp.poly([h(-72, -112), h(72, -112), h(72, 112), h(-72, 112)], fill=(250, 248, 240), outline=B, w=5)
    tp.text(*h(0, -88), "IMPUESTOS", "arialblack", 20, B)
    for i, l in enumerate(("TRAJE", "CAPA", "BOTAS")):
        yy = -50 + i * 34
        tp.poly([h(-60, yy - 11), h(-38, yy - 11), h(-38, yy + 11), h(-60, yy + 11)], fill=WHITE, outline=B, w=3)
        tp.text(*h(12, yy), l, "arialblack", 19, B)
        if k > 0.5:
            tp.line([h(-57, yy), h(-50, yy + 8), h(-36, yy - 13)], 6, (40, 160, 80))
    z = P.giro(*h(0, 76), 1 + 0.04 * math.sin(t * 6), -8)
    co = (40, 160, 80) if k > 0.5 else (210, 50, 60)
    tp.poly([z(-60, -20), z(60, -20), z(60, 20), z(-60, 20)], fill=(250, 248, 240), outline=co, w=5)
    tp.text(*z(0, 0), "DESCUENTA" if k > 0.5 else "NO VALE", "arialblack", 16 if k > 0.5 else 19, co)


SPEC = P.spec(
    506, "violeta", "pop", ['SE VESTÍAN', 'RARO PARA', 'PAGAR MENOS'], 'Suecia', 'impuestos', '¡NI AL SÚPER!',
    fondos=[(None, 99), ('Suecia', 101), ('super', 147)],
    poses=[(None, 'señala'), ('impuestos', 'susto'), ('Suecia', 'explica'), ('solucion', 'explica'), ('super', 'festeja'), ('pondrias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Suecia', 'solucion', 'SI SIRVE PARA LA', 'CALLE, NO DESCUENTA'), ('solucion', 'super', 'LENTEJUELAS, CAPAS', 'Y BOTAS PLATEADAS'), ('super', 'pondrias', 'LO CONTÓ BJÖRN,', 'DE ABBA')],
    preg=('pondrias', '¿Te lo', 'pondrías?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'solucion'})
