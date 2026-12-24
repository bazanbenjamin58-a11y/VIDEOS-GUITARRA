"""658 La ruta que toca música."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=658, nombre='La ruta que toca música', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 78),
           texto='¡Esta ruta toca música cuando le pasás por arriba! En dos mil ocho, una marca de autos talló ranuras en el asfalto, en California. Las ruedas vibran, y a la velocidad justa suena Guillermo Tell. ¿El problema? ¡Sonaba todo el día, y desafinada! Los vecinos se quejaron, y a los dieciocho días la taparon. Después la rehicieron lejos. ¿Qué tema pondrías en tu calle?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "d"), 2.3)
    B = (20, 34, 20)
    P.tit(tp, w, ("¡LAS RUEDAS CANTAN!", "¡BASTA!", "LEJOS, MEJOR")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def auto(x, y, e, c):
        z = P.giro(x, y + 2 * math.sin(t * 24), e, 0)
        tp.poly([z(-92, 0), z(-92, -26), z(-58, -34), z(-34, -64), z(28, -64), z(56, -34), z(90, -26), z(94, 0)], fill=c, outline=B, w=5 * e)
        tp.poly([z(-46, -34), z(-28, -56), z(-6, -56), z(-6, -34)], fill=(190, 230, 246), outline=B, w=3 * e)
        tp.poly([z(4, -34), z(4, -56), z(24, -56), z(44, -34)], fill=(190, 230, 246), outline=B, w=3 * e)
        tp.circle(*z(86, -18), 7 * e, fill=(255, 240, 150), outline=B, w=2 * e)
        for d in (-52, 52):
            tp.circle(*z(d, 2), 20 * e, fill=(40, 40, 46), outline=B, w=4 * e)
            tp.circle(*z(d, 2), 9 * e, fill=(200, 206, 214))
            a = t * 9
            tp.line([z(d - 9 * math.cos(a), 2 - 9 * math.sin(a)), z(d + 9 * math.cos(a), 2 + 9 * math.sin(a))], 3 * e, B)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(150, 214, 240))
        tp.poly([(34, 262), (110, 196), (190, 250), (290, 180), (380, 244), (446, 206), (446, 290), (34, 290)], fill=(214, 170, 120))
        tp.rect(34, 284, 446, 360, fill=(90, 94, 104))
        o = (t * 120) % 80
        g = (10, 14, 8, 18, 10, 12, 8, 16)
        x = 34 - o
        i = 0
        while x < 446:
            if x > 38:
                tp.rect(x, 306, x + 5, 356, fill=(56, 58, 66))
            x += g[i % 8] + 3
            i += 1
        auto(214, 312, 1.3, (230, 70, 60))
        P.notas(tp, t, 60, 130, 124, 236, 3, (255, 90, 60), 1.0)
        P.notas(tp, t + 1.2, 350, 426, 130, 240, 3, (60, 110, 200), 1.0)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(40, 46, 90))
        tp.circle(406, 116, 20, fill=(255, 244, 200))
        for q, (x0, c) in enumerate(((48, (230, 150, 90)), (180, (200, 110, 110)), (312, (120, 160, 190)))):
            tp.rect(x0, 158, x0 + 120, 360, fill=c, outline=B, w=5)
            tp.poly([(x0 - 8, 160), (x0 + 60, 112), (x0 + 128, 160)], fill=(120, 60, 60), outline=B, w=5)
            tp.rect(x0 + 22, 178, x0 + 98, 262, fill=(255, 236, 160), outline=B, w=5)
            x, y = x0 + 60, 236 + 3 * math.sin(t * 7 + q)
            tp.rect(x - 22, y + 8, x + 22, 260, fill=((90, 160, 110), (90, 110, 190), (240, 240, 246))[q], outline=B, w=3, r=6)
            tp.circle(x, y - 12, 21, fill=(244, 206, 170), outline=B, w=4)
            tp.poly([(x - 21, y - 14), (x - 16, y - 32), (x, y - 38), (x + 16, y - 32), (x + 21, y - 14), (x + 10, y - 24), (x - 10, y - 24)], fill=((90, 60, 40), (214, 210, 204), (40, 30, 30))[q], outline=B, w=3)
            for d in (-1, 1):
                tp.line([(x + d * 13, y - 17), (x + d * 4, y - 13)], 4, B)
                tp.circle(x + d * 7, y - 9, 2.6, fill=B)
            tp.ellipse(x - 7, y - 3, x + 7, y + 5 + 3 * abs(s), fill=(120, 30, 40), outline=B, w=2)
        for i, (x, y) in enumerate(((108, 300), (240, 300), (372, 300))):
            tp.text(x, y + 4 * math.sin(t * 6 + i), ("¡SSSH!", "¡PARÁ!", "¡DORMÍ!")[i] if i != 2 else "¡UFA!", "arialblack", 25, WHITE)
        tp.text(240, 340, "DÍA 18", "arialblack", 22, (255, 220, 90))
    else:
        tp.rect(34, 82, 446, 360, fill=(255, 206, 140))
        tp.circle(384, 136, 28, fill=(255, 240, 170))
        tp.poly([(34, 246), (120, 186), (160, 186), (180, 226), (260, 226), (290, 170), (350, 170), (380, 240), (446, 220), (446, 300), (34, 300)], fill=(214, 120, 80))
        tp.rect(34, 280, 446, 360, fill=(236, 180, 110))
        tp.poly([(212, 280), (228, 280), (386, 360), (54, 360)], fill=(90, 94, 104))
        for i in range(7):
            u = ((i / 7) + t * 0.25) % 1
            u = u * u
            y = 282 + 78 * u
            tp.line([(212 - 158 * u, y), (228 + 158 * u, y)], 2 + 6 * u, (56, 58, 66))
        for x, e in ((82, 1.0), (404, 0.8)):
            tp.line([(x, 306), (x, 306 - 84 * e)], 17 * e, B)
            tp.line([(x, 306), (x, 306 - 84 * e)], 11 * e, (90, 160, 90))
            for d in (-1, 1):
                tp.line([(x, 306 - 34 * e - d * 7), (x + d * 24 * e, 306 - 34 * e - d * 7), (x + d * 24 * e, 306 - 62 * e - d * 7)], 13 * e, B)
                tp.line([(x, 306 - 34 * e - d * 7), (x + d * 24 * e, 306 - 34 * e - d * 7), (x + d * 24 * e, 306 - 62 * e - d * 7)], 8 * e, (90, 160, 90))
        P.notas(tp, t, 140, 340, 160, 250, 5, (200, 50, 60), 0.9)
        tp.text(160, 104, "SIN VECINOS", "arialblack", 22, (130, 50, 40))


SPEC = P.spec(
    658, "lima", "pop", ['ESTA RUTA', 'TOCA', 'MÚSICA'], 'En dos mil', 'por arriba', '¿¡LA RUTA!?',
    fondos=[(None, 106), ('El problema', 96), ('Despues', 130)],
    poses=[(None, 'señala'), ('por arriba', 'susto'), ('En dos mil', 'explica'), ('Las ruedas', 'explica'), ('El problema', 'susto'), ('la taparon', 'susto'), ('Despues', 'festeja'), ('Que tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En dos mil', 'El problema', 'RANURAS EN', 'EL ASFALTO, 2008'), ('El problema', 'Despues', '18 DÍAS DE', 'VECINOS FURIOSOS'), ('Despues', 'Que tema', 'LA MUDARON', 'LEJOS DE TODOS')],
    preg=('Que tema', '¿Qué tema pondrías', 'en tu calle?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'p': 'El problem', 'd': 'Despu'})
