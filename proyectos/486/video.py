"""486 Lo que nunca le tenés que poner a la guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=486, nombre='Lo que nunca le tenés que poner a la guitarra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 66),
           texto='¡No le pongas aceite de cocina a tu guitarra! Se pone rancio, queda pegajoso, y junta mugre. Si el diapasón es de madera oscura, usá aceite para diapasón: dos gotitas, un trapo, y sacás lo que sobra. Si es claro y laqueado, ¡alcanza un trapito! ¿Cada cuánto limpiás la tuya?')


def dibujo(tp, w, h, t, ki):
    c = P.tramo(t, TT, "x", 2.76, 6) / 6
    b_ = c >= 0.46
    P.tit(tp, w, "¡PUAJ, PEGAJOSO!" if not b_ else "¡COMO NUEVO!", (200, 60, 30) if not b_ else (40, 140, 70), m=40)
    B = (60, 36, 20)
    tp.rect(28, 80, 452, 362, fill=(255, 238, 206))
    y0, y1 = 236, 330
    tp.rect(28, y0, 452, y1, fill=(74, 46, 36) if not b_ else (92, 56, 40), outline=B, w=5)
    if b_:
        g = 40 + ((t * 170) % 460)
        for d in (0, 22):
            a = g + d
            if 34 < a < 430:
                tp.poly([(a, y0 + 4), (a + 10, y0 + 4), (max(32, a - 24), y1 - 4), (max(32, a - 34), y1 - 4)], fill=(134, 88, 62))
    for i in range(5):
        x = 66 + i * 88
        tp.rect(x, y0, x + 8, y1, fill=(220, 224, 232), outline=B, w=2)
    for i in (1, 3):
        tp.circle(26 + 44 + i * 88 - 44 + 40, (y0 + y1) / 2, 9, fill=(240, 236, 222))
    for s in range(6):
        y = y0 + 10 + s * 15
        tp.line([(30, y), (450, y)], 1.6 + s * 0.5, (206, 206, 210))
    if not b_:
        k = min(1, c / 0.3)
        for i, (x, y, r) in enumerate(((116, 262, 22), (170, 296, 26), (236, 268, 24), (300, 300, 22), (356, 262, 20))):
            if k > i / 6:
                e = smooth(min(1, (k - i / 6) * 4))
                tp.ellipse(x - r * 1.3 * e, y - r * 0.7 * e, x + r * 1.3 * e, y + r * 0.7 * e, fill=(214, 190, 60), outline=(150, 126, 30), w=3)
                tp.circle(x - r * 0.5 * e, y - r * 0.2 * e, 4 * e, fill=(250, 240, 160))
        z = P.giro(300 + 6 * math.sin(t * 2), 150, 1, -112)
        tp.poly([z(-24, -20), z(24, -20), z(24, 58), z(-24, 58)], fill=(196, 206, 80), outline=B, w=5)
        tp.poly([z(-24, -20), z(24, -20), z(10, -42), z(10, -60), z(-10, -60), z(-10, -42)], fill=(196, 206, 80), outline=B, w=5)
        tp.poly([z(-24, -2), z(24, -2), z(24, 40), z(-24, 40)], fill=WHITE, outline=B, w=3)
        tp.ellipse(z(0, 19)[0] - 11, z(0, 19)[1] - 8, z(0, 19)[0] + 11, z(0, 19)[1] + 8, fill=(110, 150, 50), outline=B, w=3)
        px, py = z(0, -62)
        tp.line([(px, py), (px - 5, py + 22), (px - 6, 262)], 10, (206, 190, 60))
        for i in range(3):
            q = t * 5 + i * 2.1
            fx, fy = 150 + 70 * math.cos(q * 0.7 + i), 150 + 26 * math.sin(q)
            tp.ellipse(fx - 9, fy - 11, fx - 1, fy - 1, fill=(210, 226, 236), outline=B, w=1.5)
            tp.ellipse(fx + 1, fy - 11, fx + 9, fy - 1, fill=(210, 226, 236), outline=B, w=1.5)
            tp.ellipse(fx - 8, fy - 5, fx + 8, fy + 5, fill=(50, 50, 56))
        tp.line([(376, 104), (430, 158)], 12, (220, 50, 40))
        tp.line([(430, 104), (376, 158)], 12, (220, 50, 40))
    else:
        u = (c - 0.46) / 0.54
        tp.rect(66, 122, 118, 212, fill=(150, 90, 40), outline=B, w=5, r=8)
        tp.rect(80, 100, 104, 124, fill=(50, 46, 50), outline=B, w=4, r=3)
        tp.rect(70, 146, 114, 190, fill=WHITE, outline=B, w=3)
        z = P.giro(92, 176, 0.13, 40)
        tp.text(92, 160, "PARA", "arialblack", 9, B)
        tp.text(92, 174, "DIAPA-", "arialblack", 9, B)
        tp.text(92, 184, "SÓN", "arialblack", 9, B)
        for i in range(2):
            v_ = (t * 0.9 + i * 0.5) % 1
            gx, gy = 158 + i * 26, 124 + 106 * v_
            tp.poly(P.suave([(gx, gy - 12), (gx - 8, gy + 2), (gx, gy + 9), (gx + 8, gy + 2)]), fill=(236, 170, 60), outline=B, w=2)
        tp.text(171, 104, "2 GOTITAS", "arialblack", 15, B)
        x = 300 + 78 * math.sin(t * 3.6)
        tp.line([(x + 26, 236), (min(440, x + 74), 150)], 33, B)
        tp.line([(x + 26, 236), (min(440, x + 74), 150)], 24, (240, 196, 160))
        tp.poly(P.suave([(x - 40, 252), (x - 22, 232), (x + 12, 226), (x + 42, 240), (x + 46, 268), (x + 14, 280), (x - 24, 276)]), fill=(120, 190, 240), outline=B, w=4)
        for i in range(4):
            tp.line([(x + 2 + i * 10, 236), (x - 4 + i * 11, 258)], 12, B)
            tp.line([(x + 2 + i * 10, 236), (x - 4 + i * 11, 258)], 8, (240, 196, 160))
        for i, (sx, sy) in enumerate(((210, 206), (258, 178), (406, 214))):
            r = 7 + 5 * abs(math.sin(t * 4 + i * 1.3))
            tp.poly([(sx, sy - r), (sx + r * 0.28, sy - r * 0.28), (sx + r, sy), (sx + r * 0.28, sy + r * 0.28), (sx, sy + r), (sx - r * 0.28, sy + r * 0.28), (sx - r, sy), (sx - r * 0.28, sy - r * 0.28)], fill=(255, 190, 50))


SPEC = P.spec(
    486, "naranja", "pop", ['ESTO DE TU', 'COCINA ARRUINA', 'LA GUITARRA'], 'rancio', 'cocina', '¡ESE NO!',
    fondos=[(None, 120), ('oscura', 80), ('claro', 102)],
    poses=[(None, 'señala'), ('cocina', 'susto'), ('rancio', 'explica'), ('oscura', 'explica'), ('trapito', 'festeja'), ('Cada cuanto', 'señala')],
    dibujo=dibujo,
    tarjetas=[('rancio', 'oscura', 'SE PONE RANCIO', 'Y PEGAJOSO'), ('oscura', 'claro', 'DOS GOTITAS DE', 'ACEITE PARA DIAPASÓN'), ('claro', 'Cada cuanto', 'CLARO Y LAQUEADO:', 'SOLO UN TRAPITO')],
    preg=('Cada cuanto', '¿Cada cuánto', 'la limpiás?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'usa aceite'})
