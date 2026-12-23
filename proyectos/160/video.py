"""160 La guitarra que salió sin nombre."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=160, nombre='La guitarra que salió sin nombre', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 58),
           texto='Esta guitarra salió de fábrica… ¡sin nombre! Fender la llamó Broadcaster, pero Gretsch ya usaba ese nombre en sus baterías. ¿La solución? Recortarlo de la etiqueta y seguir vendiendo. Después la bautizaron Telecaster. A las que quedaron sin nombre les dicen Nocaster. ¿Team Tele o team Strato?')


def dibujo(tp, w, h, t, ki):
    u = t % 3.6
    corte = smooth(ramp(u, 0.8, 1.8))
    tp.text(w / 2, 46, "LA ETIQUETA", "arialblack", 42, AC)
    tp.rect(40, 110, 440, 185, fill=(250, 240, 215), r=8)
    tp.text(w / 2, 148, "FENDER", "arialblack", 46, (40, 40, 50))
    cae = 26 * corte + (70 * ramp(u, 1.8, 2.4) if u > 1.8 else 0)
    if u < 2.4:
        tp.rect(40, 188 + cae, 440, 258 + cae, fill=(250, 240, 215), r=8)
        tp.text(w / 2, 223 + cae, "BROADCASTER", "arialblack", 40, (190, 50, 50))
    else:
        tp.text(w / 2, 262, "¿Y EL NOMBRE?", "arialblack", 38, AC)
    if u < 1.9:
        x = 50 + 370 * corte
        a = 10 * math.sin(t * 22)
        for sg in (-1, 1):
            tp.line([(x - 50, 187 + sg * 20), (x, 187), (x + 40, 187 - sg * (6 + abs(a)))], 7, (200, 208, 220))
            tp.circle(x - 60, 187 + sg * 22, 14, outline=(225, 60, 60), w=6)
    tp.text(w / 2, 348, "AÑO 1951", "arialblack", 28, TINTA)


SPEC = P.spec(
    160, "pizarra", "rock", ['SALIÓ DE FÁBRICA', 'SIN NOMBRE', 'Y ES LEYENDA'], 'Fender', 'nombre', '¡SIN NOMBRE!',
    fondos=[(None, 88), ('Fender', 80), ('bautizaron', 83)],
    poses=[(None, 'señala'), ('nombre', 'susto'), ('Fender', 'explica'), ('Recortarlo', 'festeja'), ('bautizaron', 'explica'), ('Team', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Fender', 'Recortarlo', 'SE LLAMABA', 'BROADCASTER'), ('Recortarlo', 'bautizaron', 'RECORTARON', 'LA ETIQUETA'), ('bautizaron', 'Team', 'LA BAUTIZARON', 'TELECASTER')],
    preg=('Team', '¿Team Tele', 'o team Strato?'),
    lado='izq', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
