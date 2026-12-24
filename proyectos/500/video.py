"""500 La canción que llegó desde Marte."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=500, nombre='La canción que llegó desde Marte', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 70),
           texto='¡Esta canción se transmitió desde Marte! En dos mil doce, el robot Curiosity la mandó a la Tierra. La escribió Will I Am, con una orquesta de verdad. Ojo: en Marte no sonó nada, porque el robot no tiene parlantes. ¡Viajó como datos, millones de kilómetros! ¿Qué tema mandarías vos al espacio?')


def dibujo(tp, w, h, t, ki):
    B = (14, 10, 30)
    k = P.paso(t, TT, "x", dur=0.4)
    tp.text(130, 46, "MARTE", "arialblack", 44, (255, 150, 100))
    tp.text(346, 46, "TIERRA", "arialblack", 44, (120, 200, 255))
    q = 5 * math.sin(t * 6)
    tp.line([(216 + q, 46), (240 + q, 46)], 7, WHITE)
    tp.poly([(238 + q, 34), (256 + q, 46), (238 + q, 58)], fill=WHITE)
    tp.rect(34, 82, 446, 360, fill=(20, 14, 46))
    for i in range(26):
        g = 0.5 + 0.5 * math.sin(t * 3 + i * 1.9)
        tp.circle(46 + (i * 97) % 392, 92 + (i * 61) % 200, 1.4 + 1.6 * g, fill=(230, 224, 255))
    # suelo de Marte
    tp.poly([(34 + k_ * 10.3, 292 + 8 * math.sin(k_ * 0.33) + 4 * math.sin(k_ * 0.9)) for k_ in range(41)] + [(446, 360), (34, 360)], fill=(206, 96, 56))
    for x, y, r in ((70, 336, 13), (300, 336, 17), (400, 326, 10)):
        tp.ellipse(x - r, y - r * 0.4, x + r, y + r * 0.4, fill=(160, 66, 40))
    # la Tierra
    ex, ey = 386, 138
    tp.circle(ex, ey, 42, fill=(70, 150, 230), outline=WHITE, w=3)
    d = 6 * math.sin(t * 0.8)
    tp.poly(P.suave([(ex - 24 + d, ey - 24), (ex - 2 + d, ey - 28), (ex + 4 + d, ey - 8), (ex - 10 + d, ey + 4), (ex - 24 + d, ey - 6)]), fill=(110, 200, 120))
    tp.poly(P.suave([(ex + 4 + d, ey + 6), (ex + 22 + d, ey + 2), (ex + 20 + d, ey + 20), (ex + 8 + d, ey + 28)]), fill=(110, 200, 120))
    # el robot
    x, y = 136 + 6 * math.sin(t * 1.2), 304
    for i in range(3):
        wx = x - 44 + i * 44
        tp.circle(wx, y + 12, 15, fill=(60, 60, 76), outline=B, w=4)
        for q in range(4):
            a = t * 2 + q * 1.57
            tp.line([(wx, y + 12), (wx + 11 * math.cos(a), y + 12 + 11 * math.sin(a))], 3, (180, 186, 200))
    tp.line([(x - 48, y - 6), (x + 46, y - 6)], 6, (180, 186, 200))
    tp.rect(x - 46, y - 44, x + 40, y - 12, fill=(236, 238, 244), outline=B, w=4, r=5)
    tp.rect(x - 38, y - 37, x - 8, y - 20, fill=(200, 160, 70), outline=B, w=2)
    tp.line([(x + 24, y - 44), (x + 24, y - 88)], 8, B)
    tp.line([(x + 24, y - 44), (x + 24, y - 88)], 4, (200, 206, 216))
    tp.rect(x + 4, y - 112, x + 48, y - 84, fill=(236, 238, 244), outline=B, w=4, r=6)
    tp.circle(x + 36, y - 98, 8, fill=(80, 190, 240), outline=B, w=3)
    tp.circle(x + 17, y - 98, 4, fill=(80, 90, 110))
    # antena
    a = P.giro(x - 26, y - 60, 1, 34)
    tp.line([(x - 28, y - 44), a(0, 0)], 5, (200, 206, 216))
    tp.poly(P.suave([a(-22, -10), a(0, 4), a(22, -10), a(14, -4), a(-14, -4)]), fill=(236, 238, 244), outline=B, w=3)
    # la canción viaja como unos y ceros
    p0, p1, p2 = (x - 10, y - 88), (230, 70), (ex - 46, ey + 6)
    for i in range(11):
        u = (t * 0.32 + i / 11) % 1
        px = (1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * p1[0] + u * u * p2[0]
        py = (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * p1[1] + u * u * p2[1]
        if i % 4 == 0 and u > 0.86:
            P.nota(tp, px, py, 0.55, COLOR)
        else:
            tp.text(px, py, "01"[(i * 7 // 3) % 2], "arialblack", 21, COLOR if i % 2 else WHITE)
    if TT and k > 0.5 and t < TT["x"] + 3.2:
        q = P.giro(256, 270, 1, 0)
        tp.poly([q(-26, -12), q(-12, -12), q(4, -26), q(4, 26), q(-12, 12), q(-26, 12)], fill=(200, 200, 216), outline=B, w=4)
        tp.line([q(-34, -32), q(24, 30)], 9, B)
        tp.line([q(-34, -32), q(24, 30)], 5, (250, 90, 100))


SPEC = P.spec(
    500, "violeta", "pop", ['ESTA CANCIÓN', 'LLEGÓ DESDE', 'MARTE'], 'Curiosity', 'Marte', '¿HOLA, TIERRA?',
    fondos=[(None, 125), ('orquesta', 87), ('Viajo', 78)],
    poses=[(None, 'señala'), ('Marte', 'susto'), ('Curiosity', 'explica'), ('Ojo', 'explica'), ('Viajo', 'festeja'), ('mandarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Curiosity', 'Ojo', 'EL ROBOT CURIOSITY,', 'AÑO 2012'), ('Ojo', 'Viajo', 'SIN PARLANTES:', 'NO SONÓ ALLÁ'), ('Viajo', 'mandarias', 'VIAJÓ COMO DATOS', 'HASTA LA TIERRA')],
    preg=('mandarias', '¿Qué tema', 'mandarías vos?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'no tiene parlantes'})
