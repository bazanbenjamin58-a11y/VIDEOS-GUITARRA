"""119 Afiná sin afinador — práctica de guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=119, nombre="Afiná sin afinador", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 74),
           texto='Sin afinador también podés afinar… ¡con el quinto traste! Apretá la sexta cuerda ahí: esa nota es la quinta cuerda al aire. Repetí con las demás. ¡Ojo! De la tercera a la segunda es el traste cuatro. ¿Vos afinás de oído?')


def dibujo(tp, w, h, t, ki):
    pares = ((6, 5), (5, 5), (4, 5), (3, 4), (2, 5))
    if t < TT["r"] - 0.1:
        n = 0
    elif t < TT["o"] - 0.1:
        n = min(2, 1 + int((t - TT["r"]) / 0.6))
    elif t < TT["o"] + 2.6:
        n = 3
    else:
        n = 4
    s, f = pares[n]
    tp.text(w / 2, 46, f"{s}ª, TRASTE {f} = {s - 1}ª AL AIRE", "arialblack", 26, ROJO if n == 3 else AC)
    P.mastil(tp, w, [(a, b, "", (90, 95, 115)) for a, b in pares if a != s], TINTA)
    r = 19 + 4 * math.sin(t * 10)
    dx = (w - 25 - 45) / 5
    tp.circle(45 + (f - 0.5) * dx, 105 + (s - 1) * 36, r, fill=ROJO, outline=WHITE, w=4)
    y = 105 + (s - 2) * 36
    tp.line([(45 + j * (w - 70) / 24, y + 5 * math.sin(t * 60 + j) * math.sin(math.pi * j / 24)) for j in range(25)], 6, COLOR)


SPEC = P.spec(
    119, "cian", "blues", ['AFINÁ SIN AFINADOR', 'CON EL TRUCO', 'DEL TRASTE 5'], 'Apreta', 'quinto', '¡TRASTE 5!',
    fondos=[(None, 102), ('Repeti', 90)],
    poses=[(None, 'señala'), ('quinto', 'festeja'), ('Apreta', 'explica'), ('Repeti', 'explica'), ('Ojo', 'señala_arriba'), ('oido', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Apreta', 'Repeti', '6ª EN EL TRASTE 5', '= 5ª AL AIRE'), ('Repeti', 'Ojo', 'REPETÍ', 'CON LAS DEMÁS'), ('Ojo', 'oido', 'OJO: DE 3ª A 2ª', 'ES EL TRASTE 4')],
    preg=('oido', '¿Vos afinás', 'de oído?'),
    lado='der', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'o': 'Ojo', 'r': 'Repeti'})
