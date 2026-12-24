"""654 El canto de cancha que nació en Venezuela."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=654, nombre='El canto de cancha que nació en Venezuela', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡Este canto de cancha nació en Venezuela! Moliendo café es una canción de mil novecientos cincuenta y ocho, sobre un hombre que muele café de noche. La hinchada de Boca le cambió la letra. Después la copió un club chiquito de Italia, la Cavese, alguien subió el video, ¡y hoy la canta media Europa! ¿En qué cancha la escuchaste?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("b", "e"), 2.3)
    B = (20, 34, 70)
    P.tit(tp, w, ("MUELE QUE MUELE", "¡A LA TRIBUNA!", "¡SE COPIAN TODOS!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(30, 40, 90))
        tp.circle(394, 126, 27, fill=(255, 244, 200))
        for i in range(12):
            tp.circle(46 + (i * 71) % 320, 94 + (i * 37) % 80, 2, fill=WHITE)
        tp.poly([(28, 270), (120, 190), (210, 260), (320, 180), (452, 268), (452, 330), (28, 330)], fill=(44, 70, 110))
        tp.rect(28, 318, 452, 360, fill=(110, 76, 56))
        P.figura(tp, 160, 352, 1.12, (250, 246, 236), pelo=(34, 26, 28), piel=(150, 98, 70), brazos=(24, 74), codos=(30, 34), boca=0.4, falda=None, largo=False, pant=(90, 110, 150), sombrero=(230, 190, 110), borde=B)
        x, y = 296, 330
        tp.poly([(x - 48, y - 62), (x + 48, y - 62), (x + 54, y), (x - 54, y)], fill=(170, 110, 66), outline=B, w=5)
        tp.rect(x - 20, y - 30, x + 20, y - 8, fill=(110, 66, 40), outline=B, w=4)
        tp.poly([(x - 40, y - 96), (x + 40, y - 96), (x + 18, y - 62), (x - 18, y - 62)], fill=(200, 206, 216), outline=B, w=5)
        a = t * 3.4
        tp.line([(x, y - 98), (x, y - 114)], 7, B)
        tp.line([(x, y - 114), (x + 44 * math.cos(a), y - 114 + 12 * math.sin(a))], 8, B)
        tp.circle(x + 44 * math.cos(a), y - 120 + 12 * math.sin(a), 9, fill=(214, 60, 50), outline=B, w=3)
        for i in range(7):
            xx, yy = 366 + (i % 4) * 20, 340 - (i // 4) * 13
            tp.ellipse(xx - 10, yy - 7, xx + 10, yy + 7, fill=(100, 56, 36), outline=B, w=2.5)
            tp.line([(xx - 6, yy + 1), (xx + 6, yy - 1)], 2, B)
        P.notas(tp, t, 352, 436, 180, 280, 3, (255, 220, 130), 0.9)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(120, 190, 240))
        for j in (2, 1, 0):
            y = 330 - j * 56
            tp.rect(28, y - 6, 452, y + 34, fill=(150, 160, 180), outline=B, w=2)
            for i in range(9 - j % 2):
                x = 56 + i * 47 + (j % 2) * 23
                h = 7 * abs(math.sin(t * 5 + i * 0.7 + j))
                c = ((30, 60, 160), (255, 206, 50))[(i + j) % 2]
                for d in (-1, 1):
                    tp.line([(x + d * 10, y - 22 - h), (x + d * 17, y - 46 - h)], 9, B)
                    tp.line([(x + d * 10, y - 22 - h), (x + d * 17, y - 46 - h)], 5, c)
                tp.rect(x - 14, y - 26 - h, x + 14, y + 6 - h, fill=c, outline=B, w=3, r=5)
                tp.circle(x, y - 36 - h, 12, fill=((244, 206, 170), (206, 150, 110), (150, 98, 70))[(i * 2 + j) % 3], outline=B, w=3)
                tp.ellipse(x - 4, y - 34 - h, x + 4, y - 27 - h, fill=(120, 30, 40))
        for i, (x, d) in enumerate(((92, 1), (318, 1))):
            tp.line([(x, 206), (x, 92)], 6, B)
            for q in range(3):
                tp.poly([(x + 2, 94 + q * 18), (x + 50, 94 + q * 18 + 5 * math.sin(t * 5 + i)), (x + 98, 94 + q * 18 - 4 * math.sin(t * 5 + i)), (x + 98, 112 + q * 18 - 4 * math.sin(t * 5 + i)), (x + 50, 112 + q * 18 + 5 * math.sin(t * 5 + i)), (x + 2, 112 + q * 18)], fill=((30, 60, 160), (255, 206, 50), (30, 60, 160))[q], outline=B, w=2)
    else:
        tp.rect(28, 82, 452, 360, fill=(170, 214, 240))
        tp.poly(P.suave([(150, 330), (120, 296), (150, 270), (176, 276), (186, 238), (224, 216), (236, 176), (262, 160), (282, 118), (318, 108), (330, 150), (318, 190), (360, 196), (410, 214), (408, 260), (366, 276), (350, 316), (322, 300), (300, 280), (276, 276), (298, 306), (312, 336), (290, 332), (262, 292), (232, 290), (206, 318)]), fill=(150, 206, 130), outline=B, w=4)
        q = (t * 0.45) % 1
        P0 = (284, 306)
        for i, (x, y) in enumerate(((166, 298), (222, 246), (262, 190), (306, 136), (362, 236), (314, 236))):
            a = (0.15 + i * 0.12)
            if q > a or TT:
                tp.line([P0, (x, y)], 3, (230, 70, 60))
                P.nota(tp, x, y + 6 + 3 * math.sin(t * 5 + i), 0.75, (230, 70, 60))
        tp.circle(*P0, 13 + 3 * s, fill=(230, 70, 60), outline=B, w=4)
        tp.text(388, 330, "CAVESE", "arialblack", 21, B)
        tp.line([(338, 326), (302, 312)], 4, B)
        tp.rect(44, 112, 134, 262, fill=(40, 44, 60), outline=B, w=5, r=12)
        tp.rect(52, 128, 126, 246, fill=(80, 170, 100))
        for i in range(9):
            x, y = 64 + (i % 3) * 25, 176 + (i // 3) * 26 - 4 * abs(math.sin(t * 6 + i))
            tp.circle(x, y, 9, fill=((30, 60, 160), (255, 255, 255), (30, 60, 160))[(i + i // 3) % 3], outline=B, w=2)
        tp.poly([(80, 136), (80, 156), (98, 146)], fill=WHITE)


SPEC = P.spec(
    654, "azul", "pop", ['ESTE CANTO DE', 'CANCHA NACIÓ EN', 'VENEZUELA'], 'Moliendo', 'en Venezuela', '¿¡DE VENEZUELA!?',
    fondos=[(None, 103), ('Moliendo', 98), ('La hinchada', 103)],
    poses=[(None, 'señala'), ('en Venezuela', 'susto'), ('Moliendo', 'explica'), ('La hinchada', 'explica'), ('Despues', 'explica'), ('media Europa', 'festeja'), ('En que cancha', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Moliendo', 'La hinchada', 'MOLIENDO CAFÉ,', 'AÑO 1958'), ('La hinchada', 'Despues', 'BOCA LE CAMBIÓ', 'LA LETRA'), ('Despues', 'En que cancha', 'DE LA CAVESE', 'A TODA EUROPA')],
    preg=('En que cancha', '¿En qué cancha', 'la escuchaste?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'La hinchada', 'e': 'Despu'})
