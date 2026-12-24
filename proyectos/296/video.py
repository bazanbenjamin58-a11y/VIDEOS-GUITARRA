"""296 Lo subieron al escenario a escondidas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=296, nombre='Lo subieron al escenario a escondidas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 66),
           texto='¡Lo subieron al escenario a escondidas, y se quedó con el puesto! Era mil novecientos treinta y nueve. Benny Goodman no quería una guitarra eléctrica, y eligió un tema que él no iba a conocer. Cuentan que Charlie Christian improvisó más de cuarenta minutos. ¿Cuánto durás vos improvisando?')


def dibujo(tp, w, h, t, ki):
    m = 45 * (smooth(max(0, min(1, (t - TT["x"]) / 2.6))) if TT else smooth(min(1, ((t * 0.32) % 1) * 1.2)))
    P.tit(tp, w, "¡Y SEGUÍA!" if m > 1 else "¿LO CONOCERÁ?", AC, m=46 if m > 1 else 40)
    cx, cy, r = 148, 210, 98
    tp.circle(cx, cy, r, fill=(250, 246, 232), outline=AC, w=9)
    a = -math.pi / 2
    b = a + m / 60 * 2 * math.pi
    if m > 0.5:
        tp.poly([(cx, cy)] + [(cx + 78 * math.cos(a + (b - a) * k / 24), cy + 78 * math.sin(a + (b - a) * k / 24)) for k in range(25)], fill=(255, 208, 140))
    for i in range(12):
        q = i * math.pi / 6
        tp.line([(cx + 80 * math.cos(q), cy + 80 * math.sin(q)), (cx + 89 * math.cos(q), cy + 89 * math.sin(q))], 6 if i % 3 == 0 else 3, (40, 50, 46))
    tp.line([(cx, cy), (cx + 78 * math.cos(b), cy + 78 * math.sin(b))], 7, (200, 60, 40))
    tp.circle(cx, cy, 9, fill=(40, 50, 46))
    tp.text(cx, cy + 124, "%d MIN" % int(m), "arialblack", 30, WHITE)
    guitar(tp, 366, 288, 0.31, 14 + 6 * math.sin(t * 5), "acustica")
    pts = [(274 + i * 6, 108 + 20 * math.sin(i * 0.55 + t * 6) * math.sin(i * 0.23 + t * 2)) for i in range(29)]
    tp.line(pts, 7, AC)
    P.notas(tp, t, 270, 330, 260, 170, 3, WHITE, 0.6)


SPEC = P.spec(
    296, "pizarra", "vals", ['LO SUBIERON AL', 'ESCENARIO A', 'ESCONDIDAS'], 'Era', 'escondidas', '¡A ESCONDIDAS!',
    fondos=[(None, 91), ('Goodman', 102), ('Charlie', 89)],
    poses=[(None, 'señala'), ('escondidas', 'susto'), ('Era', 'explica'), ('eligio', 'explica'), ('Charlie', 'festeja'), ('Cuanto', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Benny', 'eligio', 'GOODMAN NO QUERÍA', 'UNA ELÉCTRICA'), ('eligio', 'Cuentan', 'LE ELIGIÓ UN TEMA', 'PARA COMPLICARLO'), ('Cuentan', 'Cuanto', 'CHARLIE CHRISTIAN:', '40 MINUTOS DE SOLO')],
    preg=('Cuanto', '¿Cuánto durás', 'improvisando?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'improviso'})
