"""139 Por qué el rock suena pesado."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=139, nombre='Por qué el rock suena pesado', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 62),
           texto='¿Por qué el rock suena tan pesado? ¡Por el canto de tu mano! Apoyalo apenas sobre las cuerdas, justo al lado del puente, y tocá: la nota sale corta y gorda. Se llama palm mute. Si se apaga del todo, corré la mano hacia el puente. ¿Ya lo usabas?')


def dibujo(tp, w, h, t, ki):
    u = t % 2.4
    mute = u > 1.2
    tp.text(w / 2, 46, "CON LA MANO" if mute else "SIN LA MANO", "arialblack", 40, AC)
    n = 60
    fase = (u % 1.2)
    for g in range(3):
        x0 = 35 + g * 138
        dur, amp = (0.35, 62) if mute else (1.0, 62)
        pts = [(x0 + i * 128 / n, 190 + amp * math.exp(-i / n / (0.16 if mute else 0.9)) * math.sin(i * 0.9 - t * 22)) for i in range(n + 1)]
        tp.line(pts, 6, ROJO if mute else (120, 230, 255))
    tp.text(w / 2, 300, "CORTA Y GORDA" if mute else "LARGA Y ABIERTA", "arialblack", 34, TINTA)
    tp.text(w / 2, 344, "PALM MUTE", "arialblack", 24, AC)


SPEC = P.spec(
    139, "cian", "rock", ['POR ESTO EL ROCK', 'SUENA TAN', '¡PESADO!'], 'Apoyalo', 'canto', '¡LA MANO!',
    fondos=[(None, 96), ('Apoyalo', 99), ('apaga', 103)],
    poses=[(None, 'señala'), ('canto', 'susto'), ('Apoyalo', 'explica'), ('llama', 'festeja'), ('apaga', 'explica'), ('usabas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Apoyalo', 'llama', 'CANTO DE LA MANO', 'AL LADO DEL PUENTE'), ('llama', 'apaga', 'SE LLAMA', 'PALM MUTE'), ('apaga', 'usabas', '¿NO SUENA NADA?', 'CORRELA AL PUENTE')],
    preg=('usabas', '¿Ya lo', 'usabas?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
