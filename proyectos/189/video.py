"""189 El estribillo que suena 26 veces."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=189, nombre='El estribillo que suena 26 veces', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 58),
           texto='¿El estribillo más repetido de la Biblia? ¡Suena veintiséis veces! Es el Salmo ciento treinta y seis. Todos los versículos terminan igual: porque para siempre es su misericordia. Se cree que uno cantaba, y el pueblo respondía. ¡Como en un recital de hoy! ¿Qué estribillo cantás siempre?')


def dibujo(tp, w, h, t, ki):
    n = min(26, int((t % 6.5) * 5) + 1)
    P.tit(tp, w, "SALMO 136", AC)
    s = 1 + 0.18 * math.exp(-((t * 5) % 1) * 5)
    tp.text(118, 200, str(n), "arialblack", 108 * s, ROJO)
    tp.text(118, 285, "VECES", "arialblack", 34, TINTA)
    for i in range(26):
        x, y = 232 + (i % 6) * 40, 112 + (i // 6) * 54
        on = i < n
        tp.circle(x, y, 15, fill=(35, 130, 50) if on else (214, 222, 210))
        if on:
            P.nota(tp, x - 4, y + 5, 0.32, WHITE)


SPEC = P.spec(
    189, "verde", "folk", ['EL ESTRIBILLO QUE', 'SUENA 26 VECES', 'EN LA BIBLIA'], 'Salmo', 'veintiseis', '¡26 VECES!',
    fondos=[(None, 153), ('Salmo', 108), ('recital', 103)],
    poses=[(None, 'señala'), ('veintiseis', 'susto'), ('Salmo', 'explica'), ('respondia', 'festeja'), ('recital', 'festeja'), (('que', 1, 'exact'), 'señala')],
    dibujo=dibujo,
    tarjetas=[('Salmo', 'cree', 'SALMO 136: TODOS', 'TERMINAN IGUAL'), ('cree', 'recital', 'UNO CANTABA', 'TODOS RESPONDÍAN'), ('recital', 'cantas', 'IGUAL QUE EN', 'UN RECITAL')],
    preg=('cantas', '¿Qué estribillo', 'cantás siempre?'),
    lado='der', transicion='persiana', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
