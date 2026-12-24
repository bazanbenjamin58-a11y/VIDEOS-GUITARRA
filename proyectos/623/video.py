"""623 Caminito no quedaba en La Boca."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=623, nombre='Caminito no quedaba en La Boca', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 78),
           texto='¡El Caminito del tango no quedaba en La Boca! La letra es de Gabino Coria Peñaloza, y habla de un sendero de Olta, en La Rioja, donde perdió un amor. Años después se la dio a Filiberto, que ya tenía la melodía, inspirada en su barrio. Y el pasaje de La Boca se quedó con el nombre… ¡y con los turistas! ¿Lo conocés?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("f", "p"), 2.3)
    B = (40, 60, 70)
    P.tit(tp, w, ("OLTA, LA RIOJA", "LA MELODÍA", "LA BOCA")[k], AC, m=46)
    s = math.sin(t * 2)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 214, 160))
        tp.circle(376, 128, 28, fill=(255, 170, 90))
        tp.poly([(44, 236), (110, 160), (176, 210), (250, 142), (330, 214), (400, 172), (446, 216), (446, 262), (44, 262)], fill=(200, 120, 90), outline=B, w=4)
        tp.rect(44, 246, 446, 360, fill=(224, 176, 110))
        iz = [(197, 249), (190, 268), (166, 288), (143, 308), (134, 330), (142, 358)]
        de = [(213, 249), (229, 268), (226, 288), (206, 308), (214, 330), (250, 358)]
        tp.poly(iz + de[::-1], fill=(250, 226, 180))
        tp.line(iz, 4, B)
        tp.line(de, 4, B)
        for x, y, e in ((80, 330, 1.0), (404, 300, 0.7)):
            tp.line([(x, y), (x, y - 74 * e)], 19 * e, B)
            tp.line([(x, y - 2), (x, y - 72 * e)], 12 * e, (90, 150, 90))
            for d, h in ((-1, 34), (1, 46)):
                tp.line([(x, y - h * e), (x + d * 22 * e, y - h * e), (x + d * 22 * e, y - (h + 26) * e)], 15 * e, B)
                tp.line([(x, y - h * e), (x + d * 22 * e, y - h * e), (x + d * 22 * e, y - (h + 25) * e)], 9 * e, (90, 150, 90))
        P.figura(tp, 306, 350, 0.98, (90, 110, 150), pelo=(50, 36, 34), brazos=(20, 60), codos=(10, 84), boca=-0.7, falda=None, largo=False, pant=(80, 70, 66), sombrero=(110, 76, 50), borde=B)
        P.corazon(tp, 366, 250 + 4 * s, 15, (210, 70, 80))
        tp.line([(366, 238 + 4 * s), (360, 248 + 4 * s), (370, 254 + 4 * s), (364, 264 + 4 * s)], 4, (255, 214, 160))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(236, 224, 206))
        tp.rect(44, 322, 446, 360, fill=(170, 120, 90))
        P.teclado(tp, 206, 256, 430, 300, 10, [int(t * 3) % 10, (int(t * 3) + 4) % 10], (90, 200, 190), B)
        tp.rect(200, 196, 436, 256, fill=(120, 74, 50), outline=B, w=5, r=4)
        tp.rect(200, 300, 436, 324, fill=(120, 74, 50), outline=B, w=4)
        for x in (214, 422):
            tp.rect(x - 9, 324, x + 9, 352, fill=(120, 74, 50), outline=B, w=4)
        tp.rect(268, 142, 372, 200, fill=(255, 252, 240), outline=B, w=4)
        for i in range(3):
            tp.line([(276, 156 + i * 14), (364, 156 + i * 14)], 2, (150, 140, 140))
            P.nota(tp, 288 + i * 28, 172 + (i % 2) * 12, 0.44, B)
        P.figura(tp, 136, 352, 1.04, (110, 80, 120), pelo=(70, 60, 60), brazos=(22, 80 + 6 * s), codos=(12, -4), boca=0.5, falda=None, largo=False, pant=(60, 56, 70), borde=B)
        P.notas(tp, t, 220, 430, 108, 140, 5, (190, 80, 70), 0.66)
    else:
        tp.rect(44, 82, 446, 360, fill=(150, 210, 240))
        cs = ((240, 90, 80), (250, 200, 70), (70, 170, 130), (70, 130, 210), (240, 140, 170))
        for i in range(5):
            x = 44 + i * 80.4
            h = (190, 214, 176, 206, 184)[i]
            tp.rect(x, 316 - h, x + 80, 318, fill=cs[i], outline=B, w=4)
            for j in range(3):
                tp.line([(x + 4, 316 - h + 26 + j * 62), (x + 76, 316 - h + 26 + j * 62)], 2, tuple(int(c * 0.82) for c in cs[i]))
            for r_ in range(2):
                for q in range(2):
                    xx, yy = x + 10 + q * 34, 316 - h + 34 + r_ * 62
                    if yy + 34 < 270:
                        tp.rect(xx, yy, xx + 25, yy + 34, fill=cs[(i + 2 + q) % 5], outline=B, w=3)
                        tp.line([(xx + 12, yy), (xx + 12, yy + 34)], 2, B)
            tp.rect(x + 26, 272, x + 54, 318, fill=cs[(i + 3) % 5], outline=B, w=3)
        tp.rect(44, 316, 446, 360, fill=(190, 184, 180))
        for i in range(12):
            tp.line([(48 + i * 34, 318), (40 + i * 36, 358)], 2, (160, 154, 152)) if 44 < 40 + i * 36 < 446 else None
        q = 8 * s
        P.figura(tp, 214, 352, 0.92, (40, 38, 50), pelo=(40, 30, 32), brazos=(66, 78), codos=(40, 16), boca=0.0, falda=None, largo=False, pant=(40, 38, 50), sombrero=(40, 38, 50), paso_=q, borde=B)
        P.figura(tp, 276, 352, 0.92, (210, 40, 60), pelo=(50, 30, 32), brazos=(78, 66), codos=(16, 40), boca=0.0, paso_=-q, borde=B)
        P.notas(tp, t, 330, 430, 126, 250, 3, WHITE, 0.9)


SPEC = P.spec(
    623, "turquesa", "milonga", ['CAMINITO', 'NO QUEDABA', 'EN LA BOCA'], 'La letra', 'La Boca', '¿¡CÓMO QUE NO!?',
    fondos=[(None, 98), ('Olta', 79), ('Y el pasaje', 115)],
    poses=[(None, 'señala'), ('La Boca', 'susto'), ('La letra', 'explica'), ('un amor', 'susto'), ('Filiberto', 'explica'), ('Y el pasaje', 'festeja'), ('Lo conoces', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La letra', 'Años despues', 'LA LETRA:', 'OLTA, LA RIOJA'), ('Años despues', 'Y el pasaje', 'LA MÚSICA:', 'FILIBERTO'), ('Y el pasaje', 'Lo conoces', 'LA BOCA SE QUEDÓ', 'CON EL NOMBRE')],
    preg=('Lo conoces', '¿Vos lo', 'conocés?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'f': 'Años despu', 'p': 'Y el pasaje'})
