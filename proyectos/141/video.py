"""141 Todo el blues en 12 compases."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=141, nombre='Todo el blues en 12 compases', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 68),
           texto='Con tres acordes… ¡podés tocar un montón de blues! La, Re y Mi, en una vuelta de doce compases. Cuatro de La, dos de Re, dos de La, y cerrás con Mi, Re, La, Mi. Y vuelve a empezar. ¿Te animás a probarla hoy?')


def dibujo(tp, w, h, t, ki):
    vuelta = "LA LA LA LA RE RE LA LA MI RE LA MI".split()
    on = int(t * 2) % 12
    tp.text(w / 2, 46, "VUELTA DE BLUES", "arialblack", 40, AC)
    cols = {"LA": (90, 160, 230), "RE": (240, 150, 60), "MI": (225, 80, 80)}
    for i, a in enumerate(vuelta):
        x, y = 72 + (i % 4) * 112, 132 + (i // 4) * 92
        z = 50 if i == on else 45
        tp.rect(x - z, y - z * 0.8, x + z, y + z * 0.8, fill=cols[a] if i == on else CARD, outline=cols[a], w=5, r=12)
        tp.text(x, y, a, "arialblack", 36, WHITE)


SPEC = P.spec(
    141, "pizarra", "blues", ['CON 3 ACORDES', 'TOCÁS UN MONTÓN', 'DE BLUES'], 'vuelta', 'monton', '¡SOLO TRES!',
    fondos=[(None, 83), ('Cuatro', 161), ('cerras', 89)],
    poses=[(None, 'señala'), ('monton', 'festeja'), ('Cuatro', 'explica'), ('vuelve', 'festeja'), ('animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Cuatro', 'cerras', '4 DE LA, 2 DE RE', '2 DE LA'), ('cerras', 'vuelve', 'CERRÁS CON', 'MI, RE, LA, MI'), ('vuelve', 'animas', 'SON 12 COMPASES', 'Y VUELVE A EMPEZAR')],
    preg=('animas', '¿Te animás a', 'probarla hoy?'),
    lado='izq', transicion='persiana', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
