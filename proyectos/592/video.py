"""592 El estreno con gato incluido."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=592, nombre='El estreno con gato incluido', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 78),
           texto='¡Este estreno fue un desastre, y encima se metió un gato! Rossini había escrito El barbero de Sevilla en unas tres semanas. Esa noche el público silbaba, un cantante tropezó y se golpeó la nariz, y el gato se paseó por el escenario. ¿Se rindió? ¡La segunda noche la ovacionaron! ¿Cuál fue tu peor papelón?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("n", "o"), 2.3)
    B = (58, 30, 22)
    P.tit(tp, w, ("FÍGARO, FÍGARO…", "¡BUUU! ¡MIAU!", "¡BRAVO! ¡BRAVO!")[k], AC, m=46)
    s = math.sin(t * 3)
    tp.rect(28, 82, 452, 360, fill=(150, 200, 214) if k != 1 else (120, 150, 170))
    tp.rect(196, 130, 284, 316, fill=(250, 226, 180), outline=B, w=4)
    for i in range(4):
        y = 140 + i * 40
        tp.line([(196, y + 22), (284, y)], 9, (214, 60, 56) if i % 2 else (60, 90, 170))
    for d in (-1, 1):
        tp.poly([(240 + d * 212, 82), (240 + d * 128, 82), (240 + d * 156, 220), (240 + d * 178, 320), (240 + d * 212, 320)], fill=(190, 50, 60), outline=B, w=4)
        for j in (1, 2):
            tp.line([(240 + d * (212 - j * 26), 86), (240 + d * (212 - j * 12), 316)], 3, (150, 36, 48))
    tp.rect(28, 314, 452, 360, fill=(206, 146, 96), outline=B, w=4)
    if k == 1:
        c = 1 - abs((t * 0.5) % 2 - 1)
        z = P.giro(168, 296, 1, 76)
        P.figura(tp, 184, 330, 0.94, (70, 120, 170), pelo=(90, 54, 36), brazos=(98, 96 + 14 * s), codos=(20, 24), boca=-0.9, falda=None, largo=False, pant=(240, 226, 200), borde=B, gira=-4)
        tp.circle(184, 330 - 168 * 0.94, 9 + 1.5 * abs(s), fill=(240, 70, 60), outline=B, w=2.6)
        for i in range(3):
            a = t * 3 + i * 2.1
            tp.text(184 + 44 * math.cos(a), 116 + 12 * math.sin(a), "*", "arialblack", 32, (255, 224, 90))
        x = 420 - 172 * ((t * 0.32) % 1)
        y = 330
        p = t * 9
        for j, dx in enumerate((-24, -14, 14, 24)):
            tp.line([(x + dx, y - 18), (x + dx + 6 * math.sin(p + j * 1.6), y + 4)], 9, B)
        tp.line(P.suave([(x + 30, y - 30), (x + 50, y - 40), (x + 48 + 5 * s, y - 66), (x + 60, y - 74)])[:-6], 9, B)
        tp.ellipse(x - 36, y - 42, x + 36, y - 10, fill=(60, 56, 74), outline=B, w=4)
        tp.circle(x - 38, y - 44, 20, fill=(60, 56, 74), outline=B, w=4)
        for d in (-1, 1):
            tp.poly([(x - 38 + d * 5, y - 60), (x - 38 + d * 17, y - 76), (x - 38 + d * 19, y - 52)], fill=(60, 56, 74), outline=B, w=3)
            tp.ellipse(x - 38 + d * 8 - 4, y - 51, x - 38 + d * 8 + 4, y - 41, fill=(190, 240, 120))
            tp.line([(x - 38 + d * 8, y - 50), (x - 38 + d * 8, y - 42)], 2, B)
        for i in range(3):
            u = (t * 0.7 + i / 3) % 1
            tp.text(330 + 34 * i - 20 * u, 176 - 50 * u, "BUU", "arialblack", 17 + 10 * u, (190, 40, 46))
    else:
        P.figura(tp, 240, 336, 1.06, (200, 60, 60), pelo=(90, 54, 36), brazos=(96 + 10 * s, 96 - 10 * s) if k == 2 else (34, 116 + 10 * s), codos=(24, 24) if k == 2 else (60, 10), boca=0.9 if k == 2 or s > -0.3 else 0.4, falda=None, largo=False, pant=(250, 240, 220), faja=(255, 214, 90), borde=B, sombrero=None)
        if k == 0:
            P.notas(tp, t, 300, 380, 120, 210, 4, (255, 246, 220), 0.9)
        else:
            for i in range(7):
                u = (t * 0.55 + i / 7) % 1
                x, y = 60 + i * 60, 112 + 210 * u
                for j in range(5):
                    tp.circle(x + 7 * math.cos(j * 1.257 + t), y + 7 * math.sin(j * 1.257 + t), 6, fill=((255, 120, 130), (255, 220, 110), WHITE)[i % 3])
                tp.circle(x, y, 4.4, fill=(240, 150, 50))
            for i in range(8):
                x = 57 + i * 52
                q = 5 + 9 * abs(math.sin(t * 7 + i))
                for d in (-1, 1):
                    tp.line([(x + d * 15, 350), (x + d * q, 312)], 11, B)
                    tp.line([(x + d * 15, 350), (x + d * q, 312)], 6, ((90, 110, 170), (180, 80, 90), (90, 150, 110))[i % 3])
                    tp.circle(x + d * q, 309, 6, fill=((244, 206, 170), (200, 150, 110))[i % 2], outline=B, w=2.4)
                tp.circle(x, 341, 16, fill=((70, 46, 36), (200, 150, 80), (40, 30, 34), (150, 90, 50))[i % 4], outline=B, w=3)


SPEC = P.spec(
    592, "naranja", "vals", ['UN GATO', 'ARRUINÓ', 'EL ESTRENO'], 'Rossini', 'gato', '¡MIAU!',
    fondos=[(None, 91), ('Esa noche', 98), ('segunda noche', 91)],
    poses=[(None, 'señala'), ('gato', 'susto'), ('Rossini', 'explica'), ('tropezo', 'explica'), ('ovacionaron', 'festeja'), ('tu peor', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Rossini', 'Esa noche', 'EL BARBERO DE', 'SEVILLA, 1816'), ('Esa noche', 'Se rindio', 'SILBIDOS, CAÍDAS', '¡Y UN GATO!'), ('Se rindio', 'tu peor', '2ª NOCHE:', '¡OVACIÓN!')],
    preg=('tu peor', '¿Tu peor', 'papelón?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'n': 'silbaba', 'o': 'ovacionaron'})
