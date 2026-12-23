"""176 La guitarra de trece metros."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=176, nombre='La guitarra de trece metros', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 62),
           texto='La guitarra más grande del mundo mide trece metros… ¡y se puede tocar! Es una copia gigante de una Flying V, doce veces más grande que la original. La armaron estudiantes de Texas, y pesa más de novecientos kilos. ¡Imaginate la púa! ¿Qué tema tocarías ahí?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "13,29 METROS", AC)
    tp.poly([(238, 268), (160, 352), (112, 352), (196, 210), (222, 200), (258, 200), (284, 210), (368, 352), (320, 352), (242, 268)], fill=(214, 40, 57), outline=TINTA, w=6)
    tp.rect(228, 96, 252, 240, fill=(105, 65, 40), outline=TINTA, w=4)
    tp.poly([(224, 98), (240, 72), (256, 98)], fill=(40, 34, 40))
    for i in range(6):
        tp.line([(230, 108 + i * 18), (250, 108 + i * 18)], 3, (225, 225, 230))
    for i in range(4):
        a = 2.5 * math.sin(t * 40 + i) * (1 if t % 1.4 < 0.8 else 0)
        tp.line([(233 + i * 5, 96), (233 + i * 5 + a, 180), (233 + i * 5, 262)], 2, (245, 245, 250))
    x = 418
    tp.circle(x, 302, 9, fill=TINTA)
    tp.line([(x, 312), (x, 334)], 6, TINTA)
    tp.line([(x, 334), (x - 8, 352)], 5, TINTA)
    tp.line([(x, 334), (x + 8, 352)], 5, TINTA)
    b = 8 * math.sin(t * 6)
    tp.line([(x - 14, 308 - b), (x, 318), (x + 14, 308 + b)], 5, TINTA)
    tp.text(x, 276, "¡VOS!", "arialblack", 24, ROJO)
    tp.line([(62, 74), (62, 352)], 5, AC)
    for y in (74, 352):
        tp.line([(48, y), (76, y)], 5, AC)


SPEC = P.spec(
    176, "azul", "pop", ['MIDE 13 METROS', 'Y SE PUEDE', 'TOCAR'], 'copia', 'tocar', '¡SÍ, SUENA!',
    fondos=[(None, 84), ('copia', 106), ('pesa', 79)],
    poses=[(None, 'señala'), ('tocar', 'festeja'), ('copia', 'explica'), ('pesa', 'susto'), ('Imaginate', 'festeja'), ('tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('copia', 'armaron', '12 VECES MÁS', 'GRANDE'), ('armaron', 'Imaginate', 'LA HICIERON', 'ESTUDIANTES'), ('Imaginate', 'tema', 'PESA MÁS DE', '900 KILOS')],
    preg=('tema', '¿Qué tema', 'tocarías ahí?'),
    lado='izq', transicion='barrido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
