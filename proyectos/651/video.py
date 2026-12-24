"""651 El piano con nueve teclas de más."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=651, nombre='El piano con nueve teclas de más', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 70),
           texto='¡Este piano tiene nueve teclas de más! Un piano normal tiene ochenta y ocho. El Imperial de Bösendorfer tiene noventa y siete: ¡ocho octavas enteras! La idea fue del pianista Busoni, que quería tocar a Bach con los graves de un órgano. ¿Y para no confundirse? ¡Las pintan de negro! Casi nadie las toca, pero hacen vibrar todo el piano. ¿Te animás a probarlas?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("b", "v"), 2.3)
    B = (34, 24, 14)
    P.tit(tp, w, ("¡NUEVE DE MÁS!", "¡GRAVES DE ÓRGANO!", "¡VIBRA TODO!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(120, 40, 44))
        x0, a = 48, 32
        tp.rect(x0 - 8, 178, x0 + 12 * a + 8, 346, fill=(24, 20, 20), outline=(255, 214, 120), w=4)
        h = int(t * 3) % 5
        for i in range(12):
            x = x0 + i * a
            c = ((92, 84, 80) if i == h else (54, 48, 46)) if i < 5 else (252, 248, 238)
            tp.rect(x, 188, x + a, 336 + (5 if i == h else 0), fill=c, outline=(150, 130, 100) if i < 5 else B, w=3)
        for i in (0, 1, 3, 4, 5, 7, 8, 10):
            x = x0 + (i + 1) * a
            tp.rect(x - 10, 188, x + 10, 276, fill=(12, 10, 10), outline=(150, 130, 100) if i < 5 else B, w=3)
        tp.line([(x0 + 4, 168), (x0 + 4, 152), (x0 + 5 * a, 152), (x0 + 5 * a, 168)], 5, (255, 214, 90))
        tp.line([(x0 + 2.5 * a, 152), (x0 + 2.5 * a, 138)], 5, (255, 214, 90))
        tp.text(x0 + 2.5 * a, 114 + 4 * s, "+9", "arialblack", 40, (255, 214, 90))
        tp.text(326, 128, "LAS 88 DE", "arialblack", 20, (255, 236, 200))
        tp.text(326, 152, "SIEMPRE →", "arialblack", 20, (255, 236, 200))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(230, 214, 186))
        tp.rect(34, 334, 446, 360, fill=(150, 110, 80))
        H = (240, 212, 186, 162, 186, 212, 240)
        for i, h_ in enumerate(H):
            x = 60 + i * 27
            y0 = 334 - h_
            u = 2.5 * math.sin(t * 9 + i) if i in (0, 6) else 0
            tp.rect(x - 11 + u, y0, x + 11 + u, 306, fill=(206, 210, 220), outline=B, w=4, r=5)
            tp.poly([(x - 11 + u, 270), (x + 11 + u, 270), (x + 6 + u, 286), (x - 6 + u, 286)], fill=(70, 60, 56), outline=B, w=2)
            tp.poly([(x - 11 + u, 306), (x + 11 + u, 306), (x + u, 334)], fill=(170, 174, 190), outline=B, w=3)
        P.figura(tp, 346, 352, 1.12, (40, 40, 50), pelo=(120, 84, 50), barba=(120, 84, 50), brazos=(108 + 5 * s, 60), codos=(20, 40), boca=0.7, falda=None, largo=False, pant=(50, 50, 62), borde=B)
        tp.text(411, 108, "¡ESO!", "arialblack", 21, (180, 50, 40))
        tp.text(266, 268, "10 m", "arialblack", 23, (180, 50, 40))
    else:
        tp.rect(34, 82, 446, 360, fill=(150, 96, 60))
        for i in range(6):
            tp.line([(34, 100 + i * 50), (446, 100 + i * 50)], 3, (130, 80, 50))
        C = [(112, 316), (368, 316), (368, 262), (356, 224), (320, 200), (282, 178), (254, 146), (232, 112), (196, 96), (150, 96), (118, 108), (112, 130)]
        tp.poly(C, fill=(26, 22, 24), outline=(255, 214, 120), w=5)
        tp.poly([(124, 306), (356, 306), (356, 264), (346, 232), (314, 210), (272, 186), (244, 152), (222, 120), (192, 108), (152, 108), (128, 118), (124, 134)], fill=(214, 164, 80))
        T_ = [(124, 118), (152, 112), (192, 112), (222, 124), (244, 156), (272, 190), (314, 214), (346, 236), (356, 266)]
        for i in range(18):
            x = 132 + i * 12.8
            y1 = next((a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) for a, b in zip(T_, T_[1:]) if a[0] <= x <= b[0]), 266) + 6
            am = 4.6 if i < 4 else 2.4
            tp.line([(x + am * math.sin(math.pi * j / 8) * math.sin(t * 22 + i * 1.1), 300 + (y1 - 300) * j / 8) for j in range(9)], 4 if i < 4 else 2, (120, 60, 30) if i < 4 else (250, 244, 230))
        tp.rect(112, 316, 368, 348, fill=(26, 22, 24), outline=(255, 214, 120), w=4)
        for i in range(24):
            x = 118 + i * 10.2
            tp.rect(x, 322, x + 10.2, 344, fill=(60, 52, 50) if i < 3 else (252, 248, 238), outline=B, w=1.6)
        P.notas(tp, t, 276, 430, 128, 172, 3, (255, 224, 140), 1.0)
        for i in range(3):
            r = 26 + i * 16 + 4 * s
            tp.arc(108, 214, r, 130, 230, 5, (255, 224, 140))


SPEC = P.spec(
    651, "oro", "vals", ['ESTE PIANO', 'TIENE 9 TECLAS', 'DE MÁS'], 'Un piano', 'de mas', '¿¡PARA QUÉ!?',
    fondos=[(None, 91), ('La idea', 108), ('Casi nadie', 90)],
    poses=[(None, 'señala'), ('de mas', 'susto'), ('Un piano', 'explica'), ('ocho octavas', 'festeja'), ('La idea', 'explica'), ('Las pintan', 'susto'), ('Casi nadie', 'explica'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Un piano', 'La idea', 'NORMAL: 88', 'IMPERIAL: 97'), ('La idea', 'Casi nadie', 'BUSONI QUERÍA', 'GRAVES DE ÓRGANO'), ('Casi nadie', 'Te animas', 'NO SE TOCAN,', 'PERO RESUENAN')],
    preg=('Te animas', '¿Te animás', 'a probarlas?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'La idea', 'v': 'Casi nadie'})
