"""153 Una canción sin púa ni rasgueo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=153, nombre='Una canción sin púa ni rasgueo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 62),
           texto='Una canción entera… ¡sin púa y sin rasguear! Es un arpegio: cada dedo tiene su cuerda. El pulgar toca los bajos, el índice la tercera, el mayor la segunda y el anular la primera. Subí y bajá, siempre parejo. ¡Y un acorde ya suena a canción! ¿Dedos o púa?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "ARPEGIO", "arialblack", 46, AC)
    orden = [0, 1, 2, 3, 2, 1]
    u = t * 3.2
    act = orden[int(u) % 6]
    vib = math.exp(-(u % 1) * 2.5)
    nom = ("PULGAR", "ÍNDICE", "MAYOR", "ANULAR")
    num = ("4ª", "3ª", "2ª", "1ª")
    for i in range(4):
        y = 122 + i * 66
        on = i == act
        a = 11 * vib if on else 0
        tp.text(105, y, nom[i], "arialblack", 29, ROJO if on else TINTA)
        tp.line([(195 + j * 4, y + a * math.sin(j * 0.6 + t * 40) * math.sin(math.pi * j / 48)) for j in range(49)], 7 - i, ROJO if on else (150, 156, 170))
        tp.circle(428, y, 27, fill=ROJO if on else TINTA)
        tp.text(428, y, num[i], "arialblack", 24, WHITE)


SPEC = P.spec(
    153, "azul", "lofi", ['UNA CANCIÓN', 'SIN PÚA', 'NI RASGUEO'], 'arpegio', 'pua', '¡CON LOS DEDOS!',
    fondos=[(None, 85), ('arpegio', 88), ('Subi', 89)],
    poses=[(None, 'señala'), ('pua', 'festeja'), ('arpegio', 'explica'), ('Subi', 'explica'), ('acorde', 'festeja'), ('Dedos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('arpegio', 'Subi', 'CADA DEDO TIENE', 'SU CUERDA'), ('Subi', 'acorde', 'SUBÍ Y BAJÁ', 'SIEMPRE PAREJO'), ('acorde', 'Dedos', 'UN SOLO ACORDE', 'YA ES CANCIÓN')],
    preg=('Dedos', '¿Dedos', 'o púa?'),
    lado='izq', transicion='fundido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
