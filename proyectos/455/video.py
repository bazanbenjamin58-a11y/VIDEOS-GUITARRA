"""455 La guitarra que nadie encontró."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=455, nombre='La guitarra que nadie encontró', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 66),
           texto='¡Hay una guitarra famosa que nadie pudo encontrar! En mil novecientos cincuenta y siete, Gibson registró tres modelos futuristas: la Flying V, la Explorer y la Moderne. De las dos primeras quedaron ejemplares, y valen una fortuna. De la Moderne original… ¡nunca apareció ninguna! ¿Vos qué creés? ¿Existe?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¿DÓNDE ESTÁ?", AC, m=42)
    B = (22, 14, 40)
    tp.rect(34, 82, 446, 360, fill=(48, 34, 76))
    for i in range(9):
        tp.line([(34, 100 + i * 32), (446, 100 + i * 32)], 2, (58, 42, 90))
    def fv(z, c):
        tp.line([z(0, -20), z(0, -104)], 13, B)
        tp.line([z(0, -20), z(0, -102)], 8, (120, 76, 44))
        tp.poly([z(0, -124), z(9, -102), z(-9, -102)], fill=c, outline=B, w=2)
        tp.poly([z(0, -34), z(14, -26), z(44, 46), z(24, 50), z(0, 4), z(-24, 50), z(-44, 46), z(-14, -26)], fill=c, outline=B, w=4)
    def ex(z, c):
        tp.line([z(6, -20), z(6, -104)], 13, B)
        tp.line([z(6, -20), z(6, -102)], 8, (120, 76, 44))
        tp.poly([z(-2, -102), z(16, -102), z(20, -126), z(8, -120)], fill=c, outline=B, w=2)
        tp.poly([z(-10, -30), z(42, -36), z(30, 14), z(44, 40), z(-50, 50), z(-22, 0), z(-14, -18)], fill=c, outline=B, w=4)
    for k, (x, y, fn, n) in enumerate(((92, 164, fv, "FLYING V"), (92, 306, ex, "EXPLORER"))):
        tp.rect(42, y - 74, 146, y + 50, fill=(246, 240, 250), outline=B, w=4, r=8)
        fn(P.giro(x + 4, y + 2, 0.56, 0), ((226, 150, 60), (206, 120, 50))[k])
        tp.text(x + 2, y + 40, n, "arialblack", 14, B)
        tp.circle(136, y - 64, 13, fill=(60, 180, 100), outline=B, w=3)
        tp.line([(129, y - 64), (134, y - 58), (143, y - 70)], 4, WHITE)
    g = P.giro(300, 222, 1, -2 + 1.2 * math.sin(t * 1.6))
    tp.poly([g(-126, -128), g(126, -128), g(126, 128), g(-126, 128)], fill=(240, 214, 160), outline=(110, 70, 36), w=5)
    for a, b_ in ((-116, -118), (116, -118), (-116, 118), (116, 118)):
        tp.circle(*g(a, b_), 4, fill=(110, 70, 36))
    tp.text(300, 118, "SE BUSCA", "arialblack", 35, (110, 50, 30))
    z = P.giro(300, 246, 1.0, 0)
    mo = [z(-12, -30), z(8, -38), z(16, -24), z(48, -8), z(34, 6), z(30, 26), z(46, 54), z(-44, 54), z(-30, 22), z(-22, -4)]
    der = mo + [mo[0]]
    pts = []
    for (x0, y0), (x1, y1) in zip(der, der[1:]):
        m = max(2, int(math.hypot(x1 - x0, y1 - y0) / 5))
        pts += [(x0 + (x1 - x0) * i / m, y0 + (y1 - y0) * i / m) for i in range(m)]
    des = int(t * 9)
    for i in range(0, len(pts) - 1):
        if (i + des) % 4 < 2:
            tp.line([pts[i], pts[i + 1]], 5, (110, 50, 30))
    cu = [z(-4, -36 - i * 5) for i in range(13)]
    for i in range(0, 12):
        if (i + des) % 4 < 2:
            tp.line([cu[i], cu[i + 1]], 9, (110, 50, 30))
    tp.text(302, 262, "?", "arialblack", 50 + 5 * math.sin(t * 5), (200, 40, 60))
    tp.text(300, 334, "MODERNE, 1957", "arialblack", 21, (110, 50, 30))
    lx, ly = 300 + 74 * math.sin(t * 1.3), 226 + 40 * math.sin(t * 1.9)
    tp.circle(lx, ly, 33, outline=B, w=9)
    tp.circle(lx, ly, 33, outline=(200, 210, 230), w=5)
    tp.line([(lx + 24, ly + 24), (lx + 48, ly + 48)], 13, B)
    tp.line([(lx + 24, ly + 24), (lx + 48, ly + 48)], 8, AC)


SPEC = P.spec(
    455, "violeta", "lofi", ['LA GUITARRA QUE', 'NADIE PUDO', 'ENCONTRAR'], 'En mil', 'encontrar', '¡SE BUSCA!',
    fondos=[(None, 114), ('Explorer', 88), ('original', 122)],
    poses=[(None, 'señala'), ('encontrar', 'susto'), ('En mil', 'explica'), ('Explorer', 'explica'), ('nunca', 'susto'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En mil', 'Explorer', 'TRES MODELOS', 'FUTURISTAS DE 1957'), ('Explorer', 'original', 'FLYING V Y EXPLORER:', 'UNA FORTUNA'), ('original', 'Vos', 'LA MODERNE ORIGINAL', 'NUNCA APARECIÓ')],
    preg=('Vos', '¿Existe', 'o es un mito?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
