"""302 Suena en casamientos y no es de amor."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=302, nombre='Suena en casamientos y no es de amor', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 64),
           texto='¡La ponen en los casamientos, y no es una canción de amor! Every Breath You Take habla de alguien obsesionado, que vigila cada paso que das. Lo contó el mismo Sting. Y la guitarra de Andy Summers salió en una sola toma. ¿Qué tema pondrías en tu casamiento?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "TE ESTÁ MIRANDO", AC)
    x = 240 + 130 * math.sin(t * 0.9)
    v = 130 * 0.9 * math.cos(t * 0.9)
    ab = 1 - 0.92 * max(0, 1 - abs((t % 3.1) - 2.9) / 0.13)
    cx, cy = 240, 156
    arr = [(cx - 118 + 236 * i / 24, cy - 62 * ab * math.sin(math.pi * i / 24)) for i in range(25)]
    aba = [(cx + 118 - 236 * i / 24, cy + 50 * ab * math.sin(math.pi * i / 24)) for i in range(25)]
    tp.poly(arr + aba, fill=(250, 246, 255), outline=AC, w=7)
    if ab > 0.55:
        ix, iy = cx + (x - 240) * 0.36, cy + 10
        tp.circle(ix, iy, 38, fill=(120, 70, 210), outline=(70, 34, 140), w=5)
        tp.circle(ix, iy, 19, fill=(18, 10, 30))
        tp.circle(ix + 12, iy - 12, 7, fill=WHITE)
    for i in range(5):
        a = math.pi * (0.2 + 0.15 * i)
        tp.line([(cx - 104 * math.cos(a), cy - 62 * ab * math.sin(a) - 7), (cx - 126 * math.cos(a), cy - 62 * ab * math.sin(a) - 24)], 6, AC)
    b = 3 * abs(math.sin(t * 7))
    P.monigote(tp, x - 24, 358 - b, 0.86, (34, 34, 48), pelo=(40, 28, 22), brazos=(24, 34), borde=(236, 220, 255), boca=0.0)
    tp.poly([(x + 14, 292 - b), (x + 38, 292 - b), (x + 58, 358 - b), (x - 4, 358 - b)], fill=WHITE, outline=(200, 180, 224), w=4)
    P.monigote(tp, x + 26, 358 - b, 0.86, (250, 250, 255), pelo=(150, 96, 50), brazos=(34, 24), borde=(120, 96, 150), pant=(240, 240, 250))
    P.corazon(tp, x + 1, 268 + 5 * math.sin(t * 5), 13, (240, 70, 110))


SPEC = P.spec(
    302, "violeta", "pop", ['SUENA EN LOS', 'CASAMIENTOS Y', 'NO ES DE AMOR'], 'Every', 'amor', '¡NO ES DE AMOR!',
    fondos=[(None, 121), ('Every', 113), ('Y la', 87)],
    poses=[(None, 'señala'), ('amor', 'susto'), ('Every', 'explica'), ('Lo conto', 'explica'), ('Y la', 'festeja'), ('Que tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Every', 'Lo conto', 'HABLA DE ALGUIEN', 'QUE VIGILA'), ('Lo conto', 'Y la', 'LO CONTÓ', 'EL PROPIO STING'), ('Y la', 'Que tema', 'ANDY SUMMERS:', 'UNA SOLA TOMA')],
    preg=('Que tema', '¿Qué tema pondrías', 'en tu casamiento?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
