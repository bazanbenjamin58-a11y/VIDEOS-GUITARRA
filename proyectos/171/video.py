"""171 El concierto de alguien que no tocaba."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=171, nombre='El concierto de alguien que no tocaba', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 58),
           texto='Una de las obras más famosas para guitarra… ¡la escribió alguien que no tocaba la guitarra! Joaquín Rodrigo era pianista, y había perdido la vista a los tres años. Se inspiró en los jardines de un palacio, y compuso el Concierto de Aranjuez. ¿Lo escuchaste alguna vez?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ARANJUEZ", AC)
    tp.rect(35, 95, 445, 345, fill=(48, 34, 80), r=10)
    tp.circle(385, 140, 26, fill=(255, 220, 130))
    for i in range(5):
        x = 80 + i * 80
        h = 34 + 8 * math.sin(t * 1.4 + i)
        tp.line([(x, 330), (x, 270)], 8, (130, 90, 70))
        tp.circle(x, 262, h * 0.8, fill=(70, 150, 100))
        tp.circle(x + 14, 246, h * 0.55, fill=(96, 184, 120))
    tp.line([(240, 300), (240, 180)], 10, (210, 205, 230))
    tp.ellipse(170, 288, 310, 326, fill=(120, 190, 240), outline=(210, 205, 230), w=5)
    for j in range(8):
        a = -1 + j * 2 / 7
        pts = [(240 + a * 74 * k / 8, 180 - 40 * (k / 8) * (2 - 3.4 * k / 8) + 0) for k in range(9)]
        tp.line(pts, 4, (150, 215, 255))
    P.notas(tp, t, 60, 420, 300, 105, 4, COLOR, 0.8)


SPEC = P.spec(
    171, "violeta", "folk", ['COMPUSO PARA', 'GUITARRA Y', 'NO TOCABA'], 'Joaquin', 'tocaba', '¡NO TOCABA!',
    fondos=[(None, 95), ('Joaquin', 90), ('inspiro', 92)],
    poses=[(None, 'señala'), ('tocaba', 'susto'), ('Joaquin', 'explica'), ('inspiro', 'festeja'), ('Concierto', 'festeja'), ('escuchaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Joaquin', 'inspiro', 'JOAQUÍN RODRIGO', 'ERA PIANISTA'), ('inspiro', 'Concierto', 'LOS JARDINES', 'DE UN PALACIO'), ('Concierto', 'escuchaste', 'CONCIERTO DE', 'ARANJUEZ')],
    preg=('escuchaste', '¿Lo escuchaste', 'alguna vez?'),
    lado='der', transicion='circulo', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
