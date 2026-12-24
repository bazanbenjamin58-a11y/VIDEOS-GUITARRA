"""121 Improvisá con cinco notas — práctica de guitarra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=121, nombre="Improvisá con cinco notas", voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 64),
           texto='Con cinco notas… ¡podés improvisar un solo! Se llama escala pentatónica. En el traste cinco tenés la de La menor: dos notas por cuerda y nada más. Poné una base y jugá con esas notas. ¿Vos ya improvisaste alguna vez?')


def dibujo(tp, w, h, t, ki):
    caja = [(6, 5), (6, 8), (5, 5), (5, 7), (4, 5), (4, 7), (3, 5), (3, 7), (2, 5), (2, 8), (1, 5), (1, 8)]
    orden = caja + caja[-2:0:-1]
    on = orden[int(t * 6) % len(orden)]
    tp.text(w / 2, 46, "LA MENOR PENTATÓNICA", "arialblack", 31, AC)
    P.mastil(tp, w, [(s, f, "", ROJO if (s, f) == on else (30, 105, 60)) for s, f in caja], TINTA, primero=5, trastes=4)


SPEC = P.spec(
    121, "verde", "blues", ['CON 5 NOTAS', 'PODÉS IMPROVISAR', '¡UN SOLO!'], 'pentatonica', 'improvisar', '¡5 NOTAS!',
    fondos=[(None, 89), ('traste', 87)],
    poses=[(None, 'señala'), ('improvisar', 'festeja'), ('pentatonica', 'explica'), ('traste', 'explica'), ('base', 'festeja'), ('improvisaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('pentatonica', 'traste', 'SE LLAMA ESCALA', 'PENTATÓNICA'), ('traste', 'base', 'TRASTE 5', '2 NOTAS POR CUERDA'), ('base', 'improvisaste', 'PONÉ UNA BASE', 'Y JUGÁ')],
    preg=('improvisaste', '¿Ya improvisaste', 'alguna vez?'),
    lado='der', transicion='persiana', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
