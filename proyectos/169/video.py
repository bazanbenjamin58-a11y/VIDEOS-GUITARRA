"""169 Un papel entre las cuerdas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=169, nombre='Un papel entre las cuerdas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 60),
           texto='¿Un papel entre las cuerdas? ¡Johnny Cash lo hacía! En su banda no había baterista. Entonces pasaba un papel entre las cuerdas de su guitarra, y al rasguear sonaba seco, como un redoblante. Se escucha en I Walk the Line. Probá: pasá un papel doblado, y rasgueá. ¿Te animás?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CHIC - A - CHIC", AC)
    u = (t * 2.2) % 1
    for i in range(6):
        y = 105 + i * 38
        tp.line([(25, y), (455, y)], 2 + i * 0.7, (225, 215, 180))
    pts = []
    for i in range(13):
        pts.append((190 + 5 * math.sin(i * 1.4 + t * 20) * math.exp(-u * 4), 80 + i * 20))
    tp.poly(pts + [(x + 74, y) for x, y in reversed(pts)], fill=(250, 246, 230), outline=(120, 110, 90), w=4)
    for i in range(6):
        if i % 2 == 0:
            y = 105 + i * 38
            tp.line([(180, y), (275, y)], 2 + i * 0.7, (225, 215, 180))
    x = 360
    P.pua(tp, x, 100 + 190 * u, 1.1, (255, 170, 60), WHITE, 0)
    P.tit(tp, w, "GUITARRA CON BATERÍA", TINTA, y=354, m=28)


SPEC = P.spec(
    169, "pizarra", "folk", ['UN PAPEL', 'ENTRE LAS', 'CUERDAS'], 'banda', 'papel', '¡UN PAPEL!',
    fondos=[(None, 97), ('banda', 106), ('Proba', 91)],
    poses=[(None, 'señala'), ('papel', 'susto'), ('Johnny', 'festeja'), ('banda', 'explica'), ('redoblante', 'festeja'), ('Proba', 'explica'), ('animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('banda', 'pasaba', 'NO TENÍAN', 'BATERISTA'), ('pasaba', 'Proba', 'SONABA SECO COMO', 'UN REDOBLANTE'), ('Proba', 'animas', 'PASÁ EL PAPEL', 'Y RASGUEÁ')],
    preg=('animas', '¿Te animás', 'a probarlo?'),
    lado='der', transicion='barrido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
