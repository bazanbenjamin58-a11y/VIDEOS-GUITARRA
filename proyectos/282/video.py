"""282 Wonderwall con dos dedos quietos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=282, nombre='Wonderwall con dos dedos quietos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 64),
           texto='¡Wonderwall se toca con dos dedos que no se mueven! Dejá el anular y el meñique clavados en el tercer traste, en las dos cuerdas finitas. Los otros dos hacen los cambios: Mi menor siete, Sol, Re sus cuatro y La siete sus cuatro. ¡Ya suena a Oasis! ¿Te sale?')


def dibujo(tp, w, h, t, ki):
    ac = (("Mim7", ((5, 2, "1"), (4, 2, "2")), ((6, "O"), (3, "O"))),
          ("SOL", ((6, 3, "2"), (5, 2, "1")), ((4, "O"), (3, "O"))),
          ("REsus4", ((3, 2, "1"),), ((6, "X"), (5, "X"), (4, "O"))),
          ("LA7sus4", ((4, 2, "1"), (3, 2, "2")), ((6, "X"), (5, "O"))))
    i = P.fase(t, TT, ("b", "c", "d"), 1.1) if not TT or t < TT["e"] else int((t - TT["e"]) * 1.2) % 4
    u = (t * 0.9) % 1
    n, mov, arr = ac[i]
    P.tit(tp, w, n, COLOR)
    P.diagrama(tp, [(s, f, l, (60, 150, 230)) for s, f, l in mov], WHITE, x0=70, y0=128, dx=42, dy=54, arriba=[(s, m, (200, 220, 200)) for s, m in arr])
    for s, l in ((2, "3"), (1, "4")):
        x, y = 70 + (6 - s) * 42, 128 + 2.5 * 54
        z = 1 + 0.14 * max(0, 1 - u * 4)
        tp.circle(x, y, 23 * z, fill=ROJO, outline=WHITE, w=4)
        tp.text(x, y, l, "arialblack", 25, WHITE)
    for j, s in enumerate(("NO SE", "MUEVEN")):
        tp.text(382, 236 + j * 34, s, "arialblack", 25, (255, 120, 110))
    tp.line([(322, 262), (308, 262)], 6, (255, 120, 110))
    tp.poly([(312, 250), (312, 274), (294, 262)], fill=(255, 120, 110))
    for j in range(4):
        tp.circle(338 + j * 30, 150, 11 if j == i else 7, fill=COLOR if j == i else (90, 110, 90))


SPEC = P.spec(
    282, "lima", "pop", ['WONDERWALL CON', 'DOS DEDOS', 'QUIETOS'], 'Deja', 'mueven', '¡CLAVADOS!',
    fondos=[(None, 86), ('Los otros', 102), ('Oasis', 123)],
    poses=[(None, 'señala'), ('mueven', 'susto'), ('Deja', 'explica'), ('Los otros', 'explica'), ('Oasis', 'festeja'), ('sale', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Deja', 'Los otros', 'ANULAR Y MEÑIQUE:', 'NO SE LEVANTAN'), ('Los otros', 'Ya suena', 'SOLO SE MUEVEN', 'ÍNDICE Y MAYOR'), ('Ya suena', 'sale', 'CON CAPO EN EL 2', 'SUENA IGUAL')],
    preg=('sale', '¿Te', 'sale?'),
    lado='der', transicion='barrido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'Sol', 'c': 'Re sus', 'd': 'La siete', 'e': 'Ya suena'})
