"""173 El rock argentino nació en un baño."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=173, nombre='El rock argentino nació en un baño', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 58),
           texto='El tema que abrió el rock argentino… ¡se terminó en un baño! Fue en el bar La Perla, en Once, en mil novecientos sesenta y siete. Litto Nebbia y Tanguito estaban ahí de madrugada, con una guitarra. Así nació La Balsa. Vendió más de doscientos mil discos. ¿La conocías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LA BALSA", AC)
    m = 6 * math.sin(t * 2)
    a = 0.05 * math.sin(t * 1.6)
    for j in range(3):
        y = 262 + j * 32
        tp.poly([(25, 350)] + [(25 + i * 43, y + 9 * math.sin(i * 1.1 + t * (2.4 - j * 0.5) + j)) for i in range(11)] + [(455, 350)], fill=((90, 170, 220), (60, 140, 200), (36, 108, 172))[j])
        if j == 0:
            def R(px, py):
                return (240 + px * math.cos(a) - py * math.sin(a), 262 + m + px * math.sin(a) + py * math.cos(a))
            tp.line([R(0, 0), R(0, -160)], 9, (110, 70, 40))
            tp.poly([R(8, -156), R(8, -40), R(92, -50)], fill=(250, 240, 215), outline=TINTA, w=4)
            for i in range(6):
                tp.line([R(-115, -4 + i * 5), R(115, -4 + i * 5)], 7, ((176, 116, 66), (142, 88, 48))[i % 2])
            guitar(tp, *R(-62, -52), 0.24, 14, "criolla")


SPEC = P.spec(
    173, "rojo", "folk", ['EL ROCK ARGENTINO', 'NACIÓ EN', 'UN BAÑO'], 'Perla', 'bano', '¡EN EL BAÑO!',
    fondos=[(None, 102), ('Perla', 98), ('Balsa', 100)],
    poses=[(None, 'señala'), ('bano', 'susto'), ('Perla', 'explica'), ('Litto', 'explica'), ('Balsa', 'festeja'), ('conocias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Perla', 'Litto', 'BAR LA PERLA', 'ONCE, 1967'), ('Litto', 'Balsa', 'LITTO NEBBIA', 'Y TANGUITO'), ('Balsa', 'conocias', 'MÁS DE 200.000', 'DISCOS VENDIDOS')],
    preg=('conocias', '¿La', 'conocías?'),
    lado='der', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
