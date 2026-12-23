"""177 Slash no soportaba su riff."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=177, nombre='Slash no soportaba su riff', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 60),
           texto="¡Slash no soportaba uno de sus riffs más famosos! El de Sweet Child O' Mine. Decía que parecía música de circo. Pero Izzy le puso los acordes, Axl le escribió la letra, y fue número uno en Estados Unidos. ¿Qué tema tuyo no te gusta, y a los demás sí?")


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¿MÚSICA DE CIRCO?", AC)
    for i in range(8):
        x0, x1 = 60 + i * 45, 105 + i * 45
        tp.poly([(240, 82), (x0, 190), (x1, 190)], fill=(225, 50, 55) if i % 2 else (252, 244, 228))
        tp.rect(x0, 206, x1, 345, fill=(180, 34, 44) if i % 2 else (238, 226, 204))
        tp.circle((x0 + x1) / 2, 196, 23, fill=(225, 50, 55) if i % 2 else (252, 244, 228))
    tp.poly([(178, 345), (205, 222), (275, 222), (302, 345)], fill=(58, 20, 32))
    m = 3 * math.sin(t * 3)
    tp.line([(240, 84), (240, 66)], 4, TINTA)
    tp.poly([(240, 66), (272, 72 + m), (240, 80)], fill=(255, 200, 60))
    guitar(tp, 240, 300, 0.27, 6 * math.sin(t * 8), "electrica")
    for j in range(3):
        q = t * 2.4 + j * 2.094
        tp.circle(240 + 128 * math.cos(q), 262 + 46 * math.sin(q), 13, fill=((255, 200, 60), (70, 170, 230), (90, 200, 110))[j], outline=TINTA, w=3)


SPEC = P.spec(
    177, "rojo", "rock", ['SLASH NO', 'SOPORTABA', 'ESTE RIFF'], 'Sweet', 'soportaba', '¡LO ODIABA!',
    fondos=[(None, 103), ('Sweet', 104), ('numero', 91)],
    poses=[(None, 'señala'), ('soportaba', 'susto'), ('Sweet', 'explica'), ('circo', 'festeja'), ('numero', 'festeja'), ('tuyo', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Sweet', 'Izzy', 'PARECÍA MÚSICA', 'DE CIRCO'), ('Izzy', 'numero', 'LA BANDA LE SUMÓ', 'ACORDES Y LETRA'), ('numero', 'tuyo', 'NÚMERO UNO', 'EN 1988')],
    preg=('tuyo', '¿Qué tema tuyo', 'no te gusta?'),
    lado='der', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
