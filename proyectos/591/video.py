"""591 Las canciones escondidas en la abadía."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=591, nombre='Las canciones escondidas en la abadía', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 74),
           texto='¡Estas canciones pasaron más de quinientos años guardadas en una abadía! Las escribieron estudiantes vagabundos de la Edad Media: hablan de vino, de amor y de la mala suerte. Las encontraron en mil ochocientos tres, y en el treinta y seis Carl Orff les puso música nueva. ¡Es el Oh Fortuna de las películas! ¿Lo reconocés?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("s", "f"), 2.3)
    B = (26, 34, 60)
    P.tit(tp, w, ("¡SALUD, MUCHACHOS!", "LA RUEDA DE LA SUERTE", "¡OH FORTUNAAA!")[k], AC, m=38)
    s = math.sin(t * 3)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(110, 78, 70))
        for i in range(4):
            tp.line([(28, 128 + i * 52), (452, 128 + i * 52)], 3, (94, 66, 60))
        tp.circle(240, 128, 34, fill=(255, 210, 110), outline=B, w=5)
        tp.line([(240, 94), (240, 162)], 5, B)
        tp.line([(206, 128), (274, 128)], 5, B)
        for i, x in enumerate((96, 222, 348)):
            q = math.sin(t * 3 + i * 1.3)
            ma = P.figura(tp, x, 366, 0.92, ((130, 90, 60), (90, 110, 80), (110, 84, 120))[i], pelo=((90, 60, 40), (200, 150, 80), (60, 44, 40))[i], brazos=(30, 128 + 10 * q), codos=(50, 12), boca=0.9, falda="larga", largo=False, faja=(214, 180, 110), barba=((90, 60, 40), None, (60, 44, 40))[i], borde=B)
            hx, hy = ma[1]
            tp.rect(hx - 11, hy - 26, hx + 13, hy + 6, fill=(220, 224, 234), outline=B, w=3.4, r=4)
            tp.arc(hx + 14, hy - 10, 9, 270, 90, 4, B)
            for d in (-7, 2, 10):
                tp.circle(hx + d, hy - 28 - 2 * abs(q), 6, fill=WHITE, outline=B, w=2)
        tp.rect(40, 308, 440, 330, fill=(176, 116, 70), outline=B, w=5, r=4)
        for x in (70, 410):
            tp.line([(x, 330), (x, 360)], 12, B)
        z = P.giro(240, 300, 1, -3)
        tp.poly([z(-52, -20), z(52, -20), z(52, 12), z(-52, 12)], fill=(250, 236, 200), outline=B, w=3.4)
        for i in range(3):
            tp.line([z(-42, -12 + i * 8), z(42 - 14 * (i % 2), -12 + i * 8)], 2.4, (150, 60, 50))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(244, 226, 180))
        tp.rect(38, 92, 442, 350, outline=(190, 60, 50), w=4)
        a0 = t * 0.5
        tp.circle(240, 222, 92, outline=B, w=17)
        tp.circle(240, 222, 92, outline=(214, 160, 70), w=9)
        for i in range(8):
            a = a0 + i * math.pi / 4
            tp.line([(240, 222), (240 + 90 * math.cos(a), 222 + 90 * math.sin(a))], 9, B)
            tp.line([(240, 222), (240 + 90 * math.cos(a), 222 + 90 * math.sin(a))], 4, (214, 160, 70))
        tp.circle(240, 222, 17, fill=(190, 60, 50), outline=B, w=4)
        for i in range(4):
            a = a0 * 1.0 + i * math.pi / 2 + 0.39
            x, y = 240 + 100 * math.cos(a), 222 + 100 * math.sin(a)
            arr = -math.sin(a)
            tp.poly([(x - 16, y + 30), (x + 16, y + 30), (x + 11, y + 6), (x - 11, y + 6)], fill=((70, 110, 170), (170, 70, 70), (90, 140, 90), (150, 110, 60))[i], outline=B, w=3)
            tp.circle(x, y - 6, 15, fill=(244, 206, 170), outline=B, w=3)
            for d in (-5, 5):
                tp.circle(x + d, y - 8, 2, fill=B)
            if arr > 0:
                tp.arc(x, y - 4, 6, 10, 170, 2.6, B)
            else:
                tp.arc(x, y + 3, 6, 190, 350, 2.6, B)
            if arr > 0.3:
                tp.poly([(x - 13, y - 18), (x - 15, y - 33), (x - 6, y - 25), (x, y - 35), (x + 6, y - 25), (x + 15, y - 33), (x + 13, y - 18)], fill=(255, 214, 80), outline=B, w=2.6)
    else:
        tp.rect(28, 82, 452, 360, fill=(120, 34, 44))
        P.rayos(tp, 240, 214, 78, 124 + 8 * s, 20, (170, 56, 54), t, 13)
        for f_ in range(2):
            for i in range(6 - f_):
                x, y = 70 + f_ * 34 + i * 68, 296 + f_ * 58
                P.monigote(tp, x, y, 0.84, (40, 40, 60) if (i + f_) % 2 else (230, 226, 236), pelo=((60, 40, 30), (190, 130, 60), (110, 70, 50))[(i + f_) % 3], brazos=(20, 20), boca=0.7 + 0.3 * math.sin(t * 7 + i), borde=B)
        z = P.giro(240, 128, 1 + 0.04 * s, -3)
        tp.poly([z(-134, -32), z(134, -32), z(134, 32), z(-134, 32)], fill=(255, 226, 120), outline=B, w=5)
        tp.text(*z(0, 0), "¡OH FORTUNA!", "arialblack", 28, B)


SPEC = P.spec(
    591, "azul", "epica", ['500 AÑOS', 'ESCONDIDAS EN', 'UNA ABADÍA'], 'escribieron', 'guardadas', '¡500 AÑOS!',
    fondos=[(None, 157), ('Carl Orff', 91), ('peliculas', 104)],
    poses=[(None, 'señala'), ('guardadas', 'susto'), ('escribieron', 'explica'), ('Carl Orff', 'explica'), ('peliculas', 'festeja'), ('Lo reconoces', 'señala')],
    dibujo=dibujo,
    tarjetas=[('escribieron', 'encontraron', 'ESTUDIANTES', 'VAGABUNDOS'), ('encontraron', 'fortuna', 'CARL ORFF, 1936:', 'CARMINA BURANA'), ('fortuna', 'Lo reconoces', 'EL ¡OH FORTUNA!', 'DE LAS PELÍCULAS')],
    preg=('Lo reconoces', '¿Lo', 'reconocés?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'s': 'mala suerte', 'f': 'fortuna'})
