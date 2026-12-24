"""680 La murga nació de un fracaso."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=680, nombre='La murga nació de un fracaso', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 76),
           texto='¡La murga uruguaya nació de un fracaso! Eso cuentan: hacia mil novecientos nueve llegó a Montevideo una compañía de zarzuela, de Cádiz. No iba nadie, y se quedaron sin plata para volver. ¿Qué hicieron? Salieron a cantar por la calle, con humor y pasando la gorra. Al carnaval siguiente, ¡los uruguayos los imitaron! ¿Bombo, platillo o redoblante?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "m"), 2.3)
    B = (30, 16, 56)
    P.tit(tp, w, ("¿Y EL PÚBLICO?", "¡A LA GORRA!", "¡MURGA, MURGA!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(70, 30, 50))
        for d in (0, 1):
            for i in range(4):
                x0 = 34 + i * 17 if d == 0 else 446 - i * 17
                x1 = x0 + 17 if d == 0 else x0 - 17
                tp.rect(min(x0, x1), 82, max(x0, x1), 262, fill=((190, 40, 60), (160, 30, 50))[i % 2])
        tp.rect(34, 246, 446, 262, fill=(200, 140, 80), outline=B, w=4)
        P.figura(tp, 180, 250, 0.6, (250, 206, 90), pelo=(50, 30, 30), brazos=(70, 96), codos=(40, 30), boca=0.9, falda="larga", borde=B)
        P.figura(tp, 298, 250, 0.6, (90, 60, 150), pelo=(40, 30, 40), barba=(40, 30, 40), brazos=(96, 70), codos=(30, 40), boca=0.9, falda=None, largo=False, pant=(40, 30, 60), sombrero=(60, 40, 90), borde=B)
        for f in range(2):
            for i in range(8 - f):
                x = 66 + i * 50 + f * 25
                y = 292 + f * 40
                tp.rect(x - 19, y - 16, x + 19, y + 24 if f == 0 else 360, fill=((200, 60, 80), (176, 44, 66))[f], outline=B, w=4, r=7)
        tp.line([(400, 262), (424, 282), (446, 268)], 2, (220, 210, 230))
        tp.line([(424, 282), (420, 262)], 2, (220, 210, 230))
        tp.text(240, 104, "CRI… CRI…", "arialblack", 20, (230, 210, 250))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(180, 220, 240))
        for i, (x0, c, h) in enumerate(((34, (240, 200, 150), 210), (172, (230, 160, 150), 236), (310, (190, 210, 170), 200))):
            tp.rect(x0, 330 - h + 0, x0 + 137, 330, fill=c, outline=B, w=4)
            for j in range(2):
                tp.rect(x0 + 22 + j * 56, 330 - h + 24, x0 + 56 + j * 56, 330 - h + 74, fill=(120, 150, 180), outline=B, w=4)
        tp.rect(34, 326, 446, 360, fill=(150, 140, 150))
        P.figura(tp, 112, 352, 0.92, (250, 206, 90), pelo=(50, 30, 30), brazos=(26, 62), codos=(30, 60), boca=1.0, falda="larga", borde=B)
        P.figura(tp, 226, 352, 0.92, (90, 60, 150), pelo=(40, 30, 40), barba=(40, 30, 40), brazos=(60, 60), codos=(66, 66), boca=1.0, falda=None, largo=False, pant=(40, 30, 60), borde=B)
        x, y = 356, 306
        tp.poly([(x - 34, y), (x - 27, y + 40), (x + 27, y + 40), (x + 34, y)], fill=(60, 40, 90), outline=B, w=5)
        tp.ellipse(x - 52, y - 10, x + 52, y + 10, fill=(60, 40, 90), outline=B, w=5)
        tp.ellipse(x - 32, y - 6, x + 32, y + 6, fill=(30, 18, 50))
        for i in range(4):
            u = (t * 0.8 + i / 4) % 1
            yy = 190 + 112 * u * u
            tp.circle(x - 20 + i * 13, yy, 11, fill=(255, 206, 70), outline=B, w=3)
            tp.text(x - 20 + i * 13, yy, "$", "arialblack", 12, B)
        P.notas(tp, t, 150, 320, 126, 190, 4, (150, 50, 170), 0.9)
    else:
        tp.rect(34, 82, 446, 360, fill=(250, 190, 90))
        for i in range(26):
            x = 44 + (i * 61) % 396
            y = 86 + (i * 47 + t * 60) % 240
            tp.rect(x, y, x + 8, y + 5, fill=((230, 60, 110), (60, 160, 200), (90, 180, 90), WHITE)[i % 4])
        tp.rect(34, 330, 446, 360, fill=(150, 90, 110))
        for i, (x, c1, c2) in enumerate(((108, (220, 50, 110), (255, 226, 90)), (240, (60, 110, 200), (250, 250, 250)), (372, (60, 160, 100), (255, 150, 60)))):
            y = 352 - 5 * abs(math.sin(t * 5 + i))
            P.figura(tp, x, y, 0.94, c1, pelo=(40, 30, 40), piel=(250, 244, 240), brazos=((34, 34), (34, 34), (34, 34))[i], codos=((-74, -74), (-84, -84), (-74, -74))[i], boca=1.0, falda=None, largo=False, pant=c2, borde=B)
            h = y - 165
            for d in (-1, 1):
                tp.poly([(x + d * 9, h - 4), (x + d * 18, h - 14), (x + d * 24, h + 2), (x + d * 15, h + 8)], fill=c1)
            tp.poly([(x - 28, h - 24), (x - 40, h - 60), (x - 14, h - 44), (x, h - 76), (x + 14, h - 44), (x + 40, h - 60), (x + 28, h - 24)], fill=c2, outline=B, w=4)
            for a, b in ((-40, -62), (0, -78), (40, -62)):
                tp.circle(x + a, h + b, 6, fill=c1, outline=B, w=2)
            if i == 0:
                tp.circle(x + 4, y - 74, 40, fill=(250, 240, 220), outline=B, w=6)
                tp.circle(x + 4, y - 74, 30, outline=c1, w=4)
                a = 14 * abs(math.sin(t * 7))
                tp.line([(x + 46, y - 112 - a), (x + 20, y - 82 - a * 0.4)], 6, B)
                tp.circle(x + 20, y - 82 - a * 0.4, 9, fill=(220, 60, 60), outline=B, w=3)
            elif i == 1:
                a = 13 * abs(math.sin(t * 7))
                for d in (-1, 1):
                    tp.ellipse(x + d * (5 + a) - 7, y - 122, x + d * (5 + a) + 7, y - 58, fill=(255, 206, 70), outline=B, w=4)
            else:
                tp.rect(x - 34, y - 88, x + 34, y - 50, fill=(230, 60, 60), outline=B, w=5)
                tp.ellipse(x - 34, y - 98, x + 34, y - 78, fill=(250, 246, 236), outline=B, w=4)
                for d in (-1, 1):
                    a = 10 * abs(math.sin(t * 14 + d))
                    tp.line([(x + d * 40, y - 116 - a), (x + d * 6, y - 90 - a * 0.3)], 5, B)


SPEC = P.spec(
    680, "violeta", "folk", ['UN FRACASO', 'INVENTÓ LA', 'MURGA URUGUAYA'], 'Eso cuentan', 'fracaso', '¿¡DE UN FRACASO!?',
    fondos=[(None, 91), ('Que hicieron', 98), ('Al carnaval', 128)],
    poses=[(None, 'señala'), ('fracaso', 'susto'), ('Eso cuentan', 'explica'), ('No iba nadie', 'susto'), ('Que hicieron', 'explica'), ('la gorra', 'festeja'), ('Al carnaval', 'festeja'), ('Bombo', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Eso cuentan', 'Que hicieron', 'DE CÁDIZ A', 'MONTEVIDEO'), ('Que hicieron', 'Al carnaval', 'A LA CALLE,', 'CON LA GORRA'), ('Al carnaval', 'Bombo', '¡Y LOS URUGUAYOS', 'LOS COPIARON!')],
    preg=('Bombo', '¿Bombo, platillo', 'o redoblante?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'Qué hicieron', 'm': 'Al carnaval'})
