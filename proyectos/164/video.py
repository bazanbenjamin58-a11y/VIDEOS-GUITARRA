"""164 Canta al Señor nació en un piano desafinado."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=164, nombre='Canta al Señor nació en un piano desafinado', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 60),
           texto='Canta al Señor nació… ¡en un piano viejo y desafinado! Darlene, su autora, lo tenía desde los cinco años. En mil novecientos noventa y tres pasaba un momento difícil. Se sentó a tocar, y salió esta canción. Hoy se canta en todo el mundo. ¿La cantaste?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "EL PIANO VIEJO", "arialblack", 42, AC)
    tp.rect(55, 90, 425, 345, fill=(132, 80, 48), outline=TINTA, w=6, r=12)
    tp.rect(80, 110, 400, 180, fill=(104, 60, 36), r=8)
    x0, dx = 75, 330 / 11
    act = int(t * 3) % 11
    for i in range(11):
        tp.rect(x0 + i * dx, 205 + (6 if i == act else 0), x0 + (i + 1) * dx - 2, 312, fill=COLOR if i == act else (250, 246, 232), outline=TINTA, w=2)
    for i in (0, 1, 3, 4, 5, 7, 8):
        x = x0 + (i + 1) * dx
        tp.rect(x - 9, 205, x + 9, 268, fill=(30, 30, 40))
    for j in range(3):
        u = (t * 0.6 + j / 3) % 1
        x, y = 130 + j * 100 + 12 * math.sin(u * 9), 180 - 90 * u
        tp.circle(x, y, 10, fill=COLOR)
        tp.line([(x + 9, y), (x + 9, y - 34), (x + 24, y - 24)], 5, COLOR)


SPEC = P.spec(
    164, "azul", "pop", ['CANTA AL SEÑOR', 'NACIÓ EN UN PIANO', 'DESAFINADO'], 'Darlene', 'desafinado', '¡DESAFINADO!',
    fondos=[(None, 90), ('momento', 89), ('Hoy', 81)],
    poses=[(None, 'señala'), ('desafinado', 'susto'), ('Darlene', 'explica'), ('sento', 'festeja'), ('Hoy', 'explica'), ('cantaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Darlene', 'momento', 'LO TENÍA DESDE', 'LOS 5 AÑOS'), ('momento', 'Hoy', 'UN MOMENTO DIFÍCIL', 'EN 1993'), ('Hoy', 'cantaste', 'HOY SE CANTA', 'EN TODO EL MUNDO')],
    preg=('cantaste', '¿La cantaste', 'en tu iglesia?'),
    lado='izq', transicion='fundido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
