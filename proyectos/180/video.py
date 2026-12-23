"""180 El secreto de Paganini."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=180, nombre='El secreto de Paganini', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 58),
           texto='El violinista más temido de su época… ¡tenía un secreto con seis cuerdas! Niccolò Paganini tocaba la guitarra en privado, casi nunca en público. Y compuso más de cien piezas para guitarra sola. Le regaló una a Berlioz, ¡y los dos la firmaron! ¿Sabías que tocaba las dos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "PAGANINI", AC)
    k = P.ida_vuelta(t, 1.0, 0.5)
    tp.rect(35, 88, 445, 345, fill=(30, 52, 42), outline=TIZA, w=4, r=8)

    def violin(x, y, s, al):
        c = (170, 84, 36)
        for dy, r in ((38, 42), (-30, 33)):
            tp.circle(x, y + dy * s, r * s, fill=c, outline=(60, 26, 12), w=4)
        tp.rect(x - 20 * s, y - 14 * s, x + 20 * s, y + 18 * s, fill=c)
        tp.rect(x - 8 * s, y - 142 * s, x + 8 * s, y + 10 * s, fill=(36, 22, 16), outline=(176, 128, 84), w=3)
        for q in (-1, 1):
            tp.line([(x + q * 17 * s, y - 8 * s), (x + q * 13 * s, y + 4 * s), (x + q * 19 * s, y + 18 * s)], 4, (40, 18, 10))
        b = 34 * math.sin(al * 6)
        tp.line([(x - 90 * s + b, y + 26 * s), (x + 96 * s + b, y - 26 * s)], 6, (240, 225, 190))
    violin(135, 262, 0.95, t)
    guitar(tp, 345, 280, 0.34, 4 * math.sin(t * 2.2), "criolla")
    x = lerp(135, 345, k)
    tp.poly([(x - 15, 93), (x + 15, 93), (x, 115)], fill=(255, 170, 60))


SPEC = P.spec(
    180, "pizarra", "folk", ['EL GENIO DEL VIOLÍN', 'TOCABA EN SECRETO', 'LA GUITARRA'], 'Niccolo', 'secreto', '¡GUITARRISTA!',
    fondos=[(None, 132), ('Niccolo', 80), ('Berlioz', 107)],
    poses=[(None, 'señala'), ('secreto', 'susto'), ('Niccolo', 'explica'), ('cien', 'festeja'), ('Berlioz', 'explica'), ('Sabias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Niccolo', 'compuso', 'LA TOCABA', 'EN PRIVADO'), ('compuso', 'Berlioz', 'MÁS DE 100 PIEZAS', 'PARA GUITARRA'), ('Berlioz', 'Sabias', 'UNA QUEDÓ FIRMADA', 'POR LOS DOS')],
    preg=('Sabias', '¿Sabías que', 'tocaba las dos?'),
    lado='izq', transicion='fundido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
