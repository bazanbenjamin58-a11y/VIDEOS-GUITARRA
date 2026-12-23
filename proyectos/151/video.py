"""151 Fa sin cejilla."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=151, nombre='Fa sin cejilla', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 62),
           texto='¿El Fa con cejilla no te sale? ¡Tocalo con tres dedos! Índice en la segunda cuerda, mayor en la tercera y anular en la cuarta: trastes uno, dos y tres. Tocá solo las cuatro cuerdas finitas. Suena a Fa, y queda hermoso. ¿Te animás a cambiar desde Do?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "FA FÁCIL", "arialblack", 46, AC)
    u = (t * 0.9) % 2.4
    pts = [(2, 1, "1", ROJO), (3, 2, "2", AC), (4, 3, "3", TINTA)]
    P.diagrama(tp, pts, TINTA, arriba=[(6, "X", ROJO), (5, "X", ROJO), (1, "O", VERDE)])
    k = int(u / 0.3)
    if k < 4:
        x = 130 + (2 + k) * 44
        tp.line([(x, 115), (x, 347)], 9, (255, 190, 60))


SPEC = P.spec(
    151, "verde", "pop", ['¿EL FA NO TE SALE?', 'TOCALO CON', '3 DEDOS'], 'Indice', 'tres', '¡SIN CEJILLA!',
    fondos=[(None, 83), ('Indice', 88), ('Suena', 84)],
    poses=[(None, 'señala'), ('tres', 'festeja'), ('Indice', 'explica'), ('Suena', 'festeja'), ('animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Indice', 'solo', 'DEDOS 1, 2 Y 3', 'EN TRASTES 1, 2 Y 3'), ('solo', 'Suena', 'SOLO LAS 4', 'CUERDAS FINITAS'), ('Suena', 'animas', 'SE LLAMA FA', 'MAYOR SIETE')],
    preg=('animas', '¿Te animás a', 'cambiar desde Do?'),
    lado='izq', transicion='circulo', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
