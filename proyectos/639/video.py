"""639 El baile contra la araña."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=639, nombre='El baile contra la araña', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 70),
           texto='¡Este baile era el remedio para la picadura de una araña! En Tarento, al sur de Italia, creían que si te picaba la tarántula tenías que bailar hasta sudar el veneno. Llamaban a los músicos, y le daban al violín y al pandero hasta que el picado reaccionaba. ¿Curaba? No, era una creencia. Pero de ahí salió la tarantela. ¿La bailaste en un casamiento?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("m", "c"), 2.3)
    B = (64, 36, 24)
    P.tit(tp, w, ("¡AY! ¡ME PICÓ!", "¡MÁS RÁPIDO!", "¡LA TARANTELA!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(190, 226, 240))
        tp.circle(400, 120, 24, fill=(255, 214, 90))
        tp.rect(28, 290, 452, 360, fill=(230, 200, 110))
        for i in range(14):
            x = 38 + i * 31
            tp.line([(x, 300), (x + 4 * s, 268)], 4, (200, 160, 70))
            tp.ellipse(x + 4 * s - 5, 254, x + 4 * s + 5, 274, fill=(240, 206, 100), outline=(180, 130, 60), w=2)
        P.figura(tp, 346, 350 - 10 * abs(math.sin(t * 6)), 1.04, (236, 240, 244), pelo=(60, 40, 34), brazos=(140, 140), codos=(20, 20), boca=1.0, falda=None, largo=False, pant=(90, 110, 150), sombrero=(230, 190, 110), borde=B)
        x, y = 156, 296 + 3 * math.sin(t * 5)
        for d in (-1, 1):
            for i in range(4):
                a = (-62 + i * 34) + 5 * math.sin(t * 9 + i)
                r1 = math.radians(a)
                k1 = (x + d * (24 + 40 * math.cos(r1)), y - 20 + 46 * math.sin(r1) - 14)
                k2 = (x + d * (24 + 74 * math.cos(r1)), y + 36 + i * 5)
                tp.line([(x + d * 14, y - 4), k1, k2], 9, B)
                tp.line([(x + d * 14, y - 4), k1, k2], 4, (150, 96, 60))
        tp.ellipse(x - 38, y - 66, x + 38, y - 6, fill=(120, 74, 50), outline=B, w=5)
        for i in range(3):
            tp.arc(x, y - 30 - i * 11, 18 - i * 3, 200, 340, 4, (190, 130, 80))
        tp.circle(x, y + 4, 24, fill=(140, 90, 60), outline=B, w=5)
        for d in (-1, 1):
            tp.circle(x + d * 9, y - 1, 6.5, fill=WHITE, outline=B, w=2)
            tp.circle(x + d * 9 + 2, y - 1, 2.8, fill=B)
            tp.poly([(x + d * 4, y + 16), (x + d * 10, y + 14), (x + d * 7, y + 27)], fill=WHITE, outline=B, w=2)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 214, 160))
        tp.rect(28, 326, 452, 360, fill=(200, 130, 84))
        for i in range(3):
            tp.rect(56 + i * 140, 100, 146 + i * 140, 186, fill=(236, 186, 124), outline=(200, 140, 90), w=4)
        P.figura(tp, 94, 352, 0.98, (90, 60, 80), pelo=(50, 36, 34), brazos=(-60, 60), codos=(-30, 60), boca=0.6, falda=None, largo=False, pant=(60, 60, 80), borde=B)
        z = P.giro(128, 212, 1, -64)
        tp.ellipse(112, 196, 146, 230, fill=(170, 90, 50), outline=B, w=4)
        tp.line([(140, 208), (178, 190)], 7, B)
        o = 16 * math.sin(t * 12)
        tp.line([(108 + o, 178 + o * 0.5), (150 + o, 240 + o * 0.5)], 4, (250, 240, 214))
        P.figura(tp, 388, 352, 0.98, (190, 60, 60), pelo=(70, 44, 36), brazos=(150, 40), codos=(-10, 100), boca=0.8, borde=B)
        x, y = 336, 150 + 4 * math.sin(t * 12)
        tp.circle(x, y, 27, fill=(255, 240, 210), outline=B, w=5)
        for i in range(8):
            a = i * math.pi / 4 + t
            tp.circle(x + 27 * math.cos(a), y + 27 * math.sin(a), 5, fill=(255, 206, 70), outline=B, w=2)
        a = t * 5
        P.figura(tp, 240, 350 - 12 * abs(math.sin(t * 7)), 1.0, (236, 240, 244), pelo=(60, 40, 34), brazos=(120 + 24 * math.sin(a), 120 - 24 * math.sin(a)), codos=(30, 30), boca=0.9, falda=None, largo=False, pant=(90, 110, 150), paso_=9 * math.sin(a), borde=B)
        for i in range(5):
            u = (t * 0.9 + i / 5) % 1
            d = -1 if i % 2 else 1
            tp.poly(P.suave([(240 + d * (36 + 34 * u), 146 - 26 * u + 40 * u * u - 8), (240 + d * (36 + 34 * u) + 5, 146 - 26 * u + 40 * u * u + 2), (240 + d * (36 + 34 * u), 146 - 26 * u + 40 * u * u + 7), (240 + d * (36 + 34 * u) - 5, 146 - 26 * u + 40 * u * u + 2)]), fill=(90, 170, 230))
    else:
        tp.rect(28, 82, 452, 360, fill=(70, 70, 120))
        for i in range(9):
            x = 40 + i * 51
            y = 112 + 14 * math.sin(i * 0.8 + 0.4)
            if i:
                tp.line([(x - 51, 112 + 14 * math.sin((i - 1) * 0.8 + 0.4)), (x, y)], 3, B)
            tp.circle(x, y + 9, 8, fill=(255, 230, 140) if int(t * 3 + i) % 2 else (250, 190, 90), outline=B, w=2)
        tp.rect(28, 322, 452, 360, fill=(190, 120, 80))
        a = t * 5
        for j, x in enumerate((126, 330)):
            q = 10 * math.sin(a + j)
            y = 350 - 8 * abs(math.sin(a + j))
            P.figura(tp, x - 38, y, 0.92, ((250, 250, 252), (90, 160, 130))[j], pelo=((120, 70, 40), (50, 36, 34))[j], brazos=(150, 74), codos=(10, 0), boca=0.9, paso_=q, borde=B, falda="larga" if j == 0 else "corta")
            P.figura(tp, x + 42, y, 0.92, ((40, 40, 54), (200, 80, 70))[j], pelo=((40, 28, 28), (150, 100, 60))[j], brazos=(74, 150), codos=(0, 10), boca=0.9, falda=None, largo=False, pant=((40, 40, 54), (70, 80, 120))[j], paso_=-q, borde=B)
        P.notas(tp, t, 224, 242, 146, 196, 2, (255, 220, 120), 0.7)


SPEC = P.spec(
    639, "naranja", "folk", ['SE BAILABA PARA', 'CURAR UNA', 'PICADURA'], 'En Tarento', 'una arana', '¿¡BAILANDO!?',
    fondos=[(None, 100), ('Llamaban', 98), ('Curaba', 157)],
    poses=[(None, 'señala'), ('una arana', 'susto'), ('En Tarento', 'explica'), ('sudar', 'susto'), ('Llamaban', 'festeja'), ('Curaba', 'explica'), ('la tarantela', 'festeja'), ('La bailaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En Tarento', 'Llamaban', 'TARENTO: SUDAR', 'EL VENENO'), ('Llamaban', 'Curaba', 'VIOLÍN Y PANDERO', 'HASTA CURARSE'), ('Curaba', 'La bailaste', 'NO CURABA, PERO', '¡QUÉ BAILE!')],
    preg=('La bailaste', '¿La bailaste', 'alguna vez?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'m': 'Llamaban', 'c': 'Curaba'})
