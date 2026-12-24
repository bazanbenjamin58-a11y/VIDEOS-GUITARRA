"""664 El laúd más alto que vos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=664, nombre='El laúd más alto que vos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 76),
           texto='¡Este laúd es más alto que vos! La tiorba puede medir casi dos metros, y tiene dos clavijeros en el mismo mástil. ¿Para qué tan larga? En Italia, hacia mil quinientos noventa, querían graves más profundos. La solución: ¡cuerdas larguísimas! Esas no se pisan: se tocan al aire, como un arpa. ¿Cómo la subirías al colectivo?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("g", "a"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("¡DOS METROS!", "LARGAS = GRAVES", "¡NO ENTRA!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def tiorba(x, y, e, a):
        z = P.giro(x, y, e, a)
        tp.poly([z(-5, -60), z(5, -60), z(4, -306), z(-4, -306)], fill=(110, 64, 40), outline=B, w=3)
        tp.poly([z(-9, -300), z(9, -300), z(7, -332), z(-7, -332)], fill=(150, 90, 56), outline=B, w=3)
        tp.poly([z(-9, -60), z(9, -60), z(8, -158), z(-8, -158)], fill=(70, 40, 30), outline=B, w=3)
        tp.poly([z(-11, -156), z(11, -156), z(10, -186), z(-10, -186)], fill=(150, 90, 56), outline=B, w=3)
        for i in range(3):
            for d in (-1, 1):
                tp.line([z(d * 8, -162 - i * 9), z(d * 19, -162 - i * 9)], 4 * e, B)
                tp.line([z(d * 7, -306 - i * 9), z(d * 17, -306 - i * 9)], 4 * e, B)
        tp.poly(P.suave([z(0, 66), z(36, 54), z(50, 20), z(42, -18), z(22, -52), z(9, -70), z(-9, -70), z(-22, -52), z(-42, -18), z(-50, 20), z(-36, 54)]), fill=(226, 166, 90), outline=B, w=4)
        tp.circle(*z(0, -8), 14 * e, fill=(90, 50, 34), outline=B, w=2)
        tp.line([z(-17, 34), z(17, 34)], 6 * e, (90, 50, 34))
        for i in range(5):
            tp.line([z(-9 + i * 3, 34), z(-5 + i * 2, -156)], 1.2, (250, 244, 225))
        for i in range(4):
            tp.line([z(5 + i * 3, 34), z(-3 + i * 2, -302)], 1.2, (250, 244, 225))
        return z
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 230, 196))
        tp.rect(44, 330, 446, 360, fill=(190, 130, 90))
        tiorba(296, 306, 0.66, 0)
        P.figura(tp, 170, 352, 1.02, (120, 50, 90), pelo=(90, 60, 40), barba=(90, 60, 40), brazos=(26, 78), codos=(20, 0), boca=0.6, falda=None, largo=False, pant=(70, 50, 80), sombrero=(120, 50, 90), borde=B)
        x = 394
        tp.line([(x, 92), (x, 348)], 5, (200, 40, 50))
        for y, d in ((92, 1), (348, -1)):
            tp.line([(x - 13, y + 15 * d), (x, y), (x + 13, y + 15 * d)], 5, (200, 40, 50))
        tp.rect(x - 42, 200, x + 42, 240, fill=(255, 250, 240), outline=B, w=4, r=6)
        tp.text(x, 220, "2 m", "arialblack", 27, (200, 40, 50))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(250, 240, 214))
        for j, (y, x1, n, a, c, m_) in enumerate(((152, 232, "CORTA", 9, (60, 110, 190), 3.2), (270, 424, "LARGA", 20, (200, 40, 50), 1.4))):
            tp.rect(60, y - 28, 76, y + 28, fill=(90, 50, 34), outline=B, w=4, r=3)
            tp.rect(x1 - 6, y - 28, x1 + 10, y + 28, fill=(90, 50, 34), outline=B, w=4, r=3)
            tp.line([(76 + (x1 - 82) * i / 30, y + a * math.sin(math.pi * i / 30) * math.sin(t * 7 * m_)) for i in range(31)], 7 if j else 4, c)
            tp.text((218, 262)[j], y + (48, 58)[j], n, "arialblack", 24, c)
        tp.text(344, 138, "¡PIN!", "arialblack", 27, (60, 110, 190))
        tp.text(344, 170, "AGUDO", "arialblack", 19, (60, 110, 190))
        tp.text(124, 334 + 3 * s, "¡BOOOM!", "arialblack", 25, (200, 40, 50))
        tp.text(384, 334, "GRAVE", "arialblack", 22, (200, 40, 50))
    else:
        tp.rect(44, 82, 446, 360, fill=(170, 214, 236))
        tp.rect(44, 328, 446, 360, fill=(110, 114, 126))
        o = 2 * abs(math.sin(t * 9))
        tp.rect(188, 146 - o, 446, 318 - o, fill=(230, 180, 60), outline=B, w=6, r=14)
        tp.rect(188, 250 - o, 446, 270 - o, fill=(200, 60, 50), outline=B, w=3)
        tp.rect(204, 166 - o, 264, 312 - o, fill=(90, 70, 80), outline=B, w=5)
        for i in range(3):
            tp.rect(278 + i * 56, 168 - o, 324 + i * 56, 226 - o, fill=(210, 236, 246), outline=B, w=4, r=4)
        for i, x in enumerate((302, 358, 412)):
            tp.circle(x, 212 - o, 13, fill=((244, 206, 170), (150, 98, 70), (244, 206, 170))[i], outline=B, w=3)
            tp.circle(x - 4, 210 - o, 2, fill=B)
            tp.circle(x + 4, 210 - o, 2, fill=B)
            tp.ellipse(x - 4, 215 - o, x + 4, 221 - o, fill=(120, 30, 40))
        for x in (300, 402):
            tp.circle(x, 322, 25, fill=(50, 46, 54), outline=B, w=5)
            tp.circle(x, 322, 10, fill=(200, 206, 214))
        P.figura(tp, 118, 354, 1.0, (120, 50, 90), pelo=(90, 60, 40), barba=(90, 60, 40), brazos=(30, 96), codos=(40, 0), boca=-0.8, falda=None, largo=False, pant=(70, 50, 80), borde=B)
        tiorba(118, 232, 0.62, 58 + 2 * s)
        tp.text(108, 112, "¡PERMISO!", "arialblack", 20, (200, 40, 50))


SPEC = P.spec(
    664, "rojo", "vals", ['ESTE LAÚD', 'ES MÁS ALTO', 'QUE VOS'], 'La tiorba', 'mas alto', '¿¡MÁS ALTO!?',
    fondos=[(None, 91), ('Para que tan', 157), ('Esas no', 155)],
    poses=[(None, 'señala'), ('mas alto', 'susto'), ('La tiorba', 'explica'), ('Para que tan', 'explica'), ('larguisimas', 'festeja'), ('Esas no', 'explica'), ('Como la', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La tiorba', 'Para que tan', 'LA TIORBA:', 'CASI DOS METROS'), ('Para que tan', 'Esas no', 'MÁS LARGO,', 'MÁS GRAVE'), ('Esas no', 'Como la', 'LAS GRAVES VAN', 'AL AIRE')],
    preg=('Como la', '¿Cómo la subirías', 'al colectivo?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'g': 'Para qu', 'a': 'Esas no'})
