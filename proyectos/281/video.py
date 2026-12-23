"""281 La canción que nadie puede aprender."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=281, nombre='La canción que nadie puede aprender', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 56),
           texto='¡Hay una canción que casi nadie puede aprender! Está en el Apocalipsis, en el capítulo catorce. Se escucha como un trueno, y como muchos arpistas tocando a la vez. Es un canto nuevo, y dice que solo lo podían aprender ciento cuarenta y cuatro mil. ¿Cuál es la canción que más te costó a vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CANTO NUEVO", COLOR)
    P.rayos(tp, 240, 224, 120, 134, 22, (150, 116, 50), t * 0.6, 5)
    f = P.giro(168, 214, 1, -6 + 1.5 * math.sin(t * 2))
    tp.poly([f(-104, -108), f(104, -108), f(104, 112), f(-104, 112)], fill=(250, 240, 212), outline=(120, 84, 34), w=5)
    for j in range(3):
        for i in range(5):
            tp.line([f(-86, -80 + j * 64 + i * 8), f(86, -80 + j * 64 + i * 8)], 2, (150, 124, 84))
        for i in range(5):
            a = -66 + i * 34
            b = -64 + j * 64 + 14 * math.sin(i * 1.9 + j * 2.3)
            tp.circle(*f(a, b), 7, fill=(70, 46, 24))
            tp.line([f(a + 6, b), f(a + 6, b - 27)], 3, (70, 46, 24))
    s = 6 * math.sin(t * 26) * max(0, math.sin(t * 2.2))
    x, y = 344 + s, 236
    tp.arc(x, y - 44, 42, 180, 360, 17, (190, 196, 208))
    for d in (-42, 42):
        tp.line([(x + d, y - 44), (x + d, y - 8)], 17, (190, 196, 208))
    tp.rect(x - 70, y - 16, x + 70, y + 98, fill=(240, 184, 60), outline=(120, 84, 24), w=6, r=14)
    tp.circle(x, y + 28, 17, fill=(70, 46, 24))
    tp.poly([(x - 9, y + 34), (x + 9, y + 34), (x + 14, y + 74), (x - 14, y + 74)], fill=(70, 46, 24))


SPEC = P.spec(
    281, "oro", "epica", ['LA CANCIÓN QUE', 'NADIE PUEDE', 'APRENDER'], 'Apocalipsis', 'aprender', '¡IMPOSIBLE!',
    fondos=[(None, 108), ('trueno', 105), ('nuevo', 95)],
    poses=[(None, 'señala'), ('aprender', 'susto'), ('Apocalipsis', 'explica'), ('trueno', 'susto'), ('nuevo', 'festeja'), ('Cual es', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Apocalipsis', 'nuevo', 'APOCALIPSIS 14:', 'COMO UN TRUENO'), ('nuevo', 'mil', 'UN CANTO', 'NUEVO'), ('mil', 'Cual es', 'SOLO', '144.000')],
    preg=('Cual es', '¿Qué canción te', 'costó más?'),
    lado='izq', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
