"""687 El país que se liberó cantando."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=687, nombre='El país que se liberó cantando', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 80),
           texto='¡Este país se liberó cantando! Estonia era parte de la Unión Soviética, y sus canciones patrióticas estaban prohibidas. En mil novecientos ochenta y ocho, la gente se juntó de noche a cantarlas igual. Una vez fueron casi trescientos mil, ¡en un país de un millón y medio! Tres años después, Estonia era independiente. Le dicen la Revolución Cantada. ¿Qué canción une a tu país?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("n", "i"), 2.3)
    B = (24, 34, 70)
    P.tit(tp, w, ("¡PROHIBIDO!", "TODOS A CANTAR", "¡LIBRES!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def bandera(x, y, e, fase=0.0):
        tp.line([(x, y), (x, y - 118 * e)], 7 * e, B)
        n = 8
        for i, c in enumerate(((50, 120, 220), (30, 30, 36), WHITE)):
            a = [(x + j * 11 * e, y - (118 - i * 18) * e + 5 * e * math.sin(t * 5 + j * 0.8 + fase)) for j in range(n)]
            b = [(q, r + 18 * e) for q, r in a]
            tp.poly(a + b[::-1], fill=c)
        a = [(x + j * 11 * e, y - 118 * e + 5 * e * math.sin(t * 5 + j * 0.8 + fase)) for j in range(n)]
        b = [(q, r + 54 * e) for q, r in a]
        tp.poly(a + b[::-1], outline=B, w=4 * e)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(200, 206, 220))
        tp.rect(28, 330, 452, 360, fill=(150, 156, 176))
        P.figura(tp, 124, 354, 1.0, (70, 130, 200), pelo=(230, 200, 120), brazos=(-20, -20), codos=(-60, -60), boca=0.0, falda=None, largo=False, pant=(60, 70, 110), borde=B)
        x, y = 124, 354 - 157
        tp.poly([(x - 23, y + 1), (x + 23, y + 1), (x + 23, y + 17), (x - 23, y + 17)], fill=(220, 60, 60), outline=B, w=4)
        tp.poly([(238, 112), (408, 112), (408, 324), (238, 324)], fill=(255, 250, 236), outline=B, w=6)
        for i in range(4):
            y = 144 + i * 46
            for j in range(4):
                tp.line([(254, y + j * 7), (392, y + j * 7)], 2, (120, 130, 150))
            for j in range(4):
                tp.ellipse(266 + j * 34, y + 6 + (i * 3 + j * 5) % 14, 278 + j * 34, y + 15 + (i * 3 + j * 5) % 14, fill=B)
        tp.circle(323, 218, 76 + 3 * s, outline=(220, 50, 50), w=15)
        tp.line([(269, 164), (377, 272)], 15, (220, 50, 50))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(50, 60, 120))
        for i in range(16):
            tp.circle(40 + (i * 89.7) % 400, 90 + (i * 37.3) % 60, 2, fill=WHITE)
        tp.poly([(84, 208), (112, 146), (240, 118), (368, 146), (396, 208)], fill=(230, 226, 240), outline=B, w=6)
        tp.poly([(112, 208), (134, 164), (240, 142), (346, 164), (368, 208)], fill=(250, 220, 150))
        for i in range(9):
            P.monigote(tp, 140 + i * 25, 208, 0.21, ((220, 80, 90), (80, 150, 210), WHITE)[i % 3], (120, 80, 50), (244, 206, 170), brazos=(30, 30), boca=1, borde=B, pant=(60, 60, 90))
        for f in range(4):
            n = 15 - f
            e = 13 + f * 2.6
            for i in range(n):
                x = 28 + (i + 0.5) * 424 / n
                y = 238 + f * 30 + 3 * math.sin(t * 3 + i * 0.7 + f)
                tp.rect(x - e, y + e * 0.7, x + e, 360, fill=((220, 80, 90), (80, 150, 210), (250, 200, 90), (110, 180, 120), (180, 110, 190))[(i * 2 + f) % 5], outline=B, w=2, r=5)
                tp.circle(x, y, e * 0.86, fill=((244, 206, 170), (226, 180, 140))[(i + f) % 2], outline=B, w=3)
                tp.ellipse(x - e * 0.26, y + e * 0.1, x + e * 0.26, y + e * 0.56, fill=(120, 40, 50))
        P.notas(tp, t, 50, 430, 126, 200, 6, (255, 220, 110), 0.8)
    else:
        tp.rect(28, 82, 452, 360, fill=(190, 226, 250))
        tp.circle(372, 140, 30, fill=(255, 220, 90))
        P.rayos(tp, 372, 140, 38, 52, 12, (255, 220, 90), t)
        tp.rect(28, 320, 452, 360, fill=(120, 190, 110))
        bandera(230, 330, 1.8)
        for i, (x, c, p_) in enumerate(((86, (220, 80, 90), (120, 80, 50)), (164, (250, 200, 90), (230, 200, 120)), (330, (110, 180, 120), (70, 50, 40)), (400, (180, 110, 190), (200, 150, 90)))):
            y = 354 - 8 * abs(math.sin(t * 5 + i))
            P.monigote(tp, x, y, 0.9, c, p_, (244, 206, 170), brazos=(150, 150), boca=1, borde=B, pant=(60, 70, 110))


SPEC = P.spec(
    687, "azul", "epica", ['ESTE PAÍS', 'SE LIBERÓ', '¡CANTANDO!'], 'Estonia', 'libero cantando', '¿¡CANTANDO!?',
    fondos=[(None, 103), ('En mil nov', 89), ('Tres anos', 112)],
    poses=[(None, 'señala'), ('libero cantando', 'susto'), ('Estonia', 'explica'), ('prohibidas', 'susto'), ('En mil nov', 'explica'), ('Una vez', 'festeja'), ('Tres anos', 'festeja'), ('Que cancion', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Estonia', 'En mil nov', 'CANCIONES', 'PROHIBIDAS'), ('En mil nov', 'Tres anos', '1988: CASI', '300 MIL VOCES'), ('Tres anos', 'Que cancion', 'LA REVOLUCIÓN', 'CANTADA')],
    preg=('Que cancion', '¿Qué canción', 'une a tu país?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'n': 'En mil nov', 'i': 'Tres a'})
