"""120 Con dos dedos ya tocás rock — práctica de guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=120, nombre="Con dos dedos ya tocás rock", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 74),
           texto='Con dos dedos… ¡ya tocás rock! El índice en la sexta cuerda y el anular en la quinta, dos trastes más adelante. Eso se llama power chord. Y la misma forma se mueve por todo el mástil. ¿Qué riff tocarías primero?')


def dibujo(tp, w, h, t, ki):
    if t < TT["m"] - 0.2:
        f = 1 + P.ida_vuelta(t, 1.1, 0.35) * 2
    else:
        f = (3, 1, 4, 2)[int((t - TT["m"]) * 2.5) % 4]
    nom = {1: "FA", 2: "FA#", 3: "SOL", 4: "SOL#"}.get(int(round(f)), "")
    tp.text(w / 2, 46, "POWER CHORD: " + nom, "arialblack", 34, AC)
    P.mastil(tp, w, [(6, f, "1", (200, 40, 150)), (5, f + 2, "3", (200, 40, 150))], TINTA, trastes=6)


SPEC = P.spec(
    120, "violeta", "rock", ['CON 2 DEDOS', 'YA TOCÁS', '¡ROCK!'], 'indice', 'rock', '¡ROCK!',
    fondos=[(None, 66), ('Eso', 64)],
    poses=[(None, 'señala'), ('rock', 'festeja'), ('indice', 'explica'), ('Eso', 'explica'), ('mueve', 'festeja'), ('tocarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('indice', 'Eso', 'ÍNDICE EN LA 6ª', 'ANULAR EN LA 5ª'), ('Eso', 'mueve', 'SE LLAMA', 'POWER CHORD'), ('mueve', 'tocarias', 'LA MISMA FORMA', 'EN TODO EL MÁSTIL')],
    preg=('tocarias', '¿Qué riff', 'tocarías primero?'),
    lado='izq', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'m': 'mueve'})
