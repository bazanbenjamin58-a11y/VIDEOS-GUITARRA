"""162 La guitarra que no necesita correa."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=162, nombre='La guitarra que no necesita correa', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 62),
           texto='Esta guitarra no necesita correa… ¡porque flota! Llegó a la Estación Espacial en dos mil uno. El astronauta Chris Hadfield la tocaba ahí arriba, y en dos mil trece grabó con ella Space Oddity, de David Bowie. ¡Un video desde el espacio! ¿Qué tema tocarías vos ahí?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "SIN GRAVEDAD", "arialblack", 42, AC)
    for j in range(26):
        x, y = (j * 97) % 430 + 25, (j * 61 + 30) % 250 + 85
        tp.circle(x, y, 2 + (1.8 if (int(t * 3) + j) % 5 == 0 else 0), fill=(200, 220, 255))
    tp.circle(410, 320, 70, fill=(40, 120, 210))
    tp.circle(392, 300, 24, fill=(70, 170, 100))
    tp.circle(440, 335, 18, fill=(70, 170, 100))
    tp.poly([(478, 240), (496, 240), (496, 400), (330, 400), (330, 384), (478, 384)], fill=CARD)
    guitar(tp, 200 + 26 * math.sin(t * 0.9), 220 + 18 * math.sin(t * 1.4), 0.55, 40 + 26 * math.sin(t * 0.7), "acustica")
    for j in range(3):
        q = t * 1.2 + j * 2.1
        tp.circle(90 + 40 * math.cos(q), 290 + 22 * math.sin(q * 1.3), 7, fill=COLOR)


SPEC = P.spec(
    162, "cian", "lofi", ['ESTA GUITARRA', 'NO NECESITA', 'CORREA'], 'Llego', 'flota', '¡FLOTA!',
    fondos=[(None, 78), ('astronauta', 89), ('grabo', 87)],
    poses=[(None, 'señala'), ('flota', 'festeja'), ('Llego', 'explica'), ('astronauta', 'explica'), ('video', 'festeja'), ('tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Llego', 'astronauta', 'ESTÁ EN LA', 'ESTACIÓN ESPACIAL'), ('astronauta', 'grabo', 'LA TOCABA', 'CHRIS HADFIELD'), ('grabo', 'tema', 'GRABÓ SPACE ODDITY', 'DE DAVID BOWIE')],
    preg=('tema', '¿Qué tema tocarías', 'en el espacio?'),
    lado='izq', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
