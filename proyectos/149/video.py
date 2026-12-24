"""149 Way Maker nació en Nigeria."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=149, nombre='Way Maker nació en Nigeria', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 60),
           texto='Esta canción se canta en iglesias de todo el mundo… ¡y nació en Nigeria! Way Maker la escribió Sinach, una cantante nigeriana. Con ese tema llegó al número uno de los compositores cristianos en Billboard, y fue la primera persona de África en lograrlo. ¿En tu iglesia la cantan?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "WAY MAKER", "arialblack", 46, AC)
    x0, y0, an, al = 60, 100, 360, 170
    for j in range(36):
        for i, c in enumerate(((0, 135, 81), (250, 250, 250), (0, 135, 81))):
            a = x0 + j * an / 36
            if int(j / 12) == i:
                dy = 9 * math.sin(j * 0.3 - t * 5)
                tp.rect(a, y0 + dy, a + an / 36 + 1, y0 + al + dy, fill=c)
    tp.line([(x0 - 6, y0 - 16), (x0 - 6, 350)], 9, (120, 90, 60))
    tp.text(255, 318, "SINACH", "arialblack", 42, TINTA)
    tp.text(255, 354, "NIGERIA · 2015", "arialblack", 24, AC)


SPEC = P.spec(
    149, "verde", "pop", ['WAY MAKER NO', 'NACIÓ DONDE', 'VOS CREÉS'], 'escribio', 'nacio', '¡DE NIGERIA!',
    fondos=[(None, 160), ('escribio', 87), ('Billboard', 103)],
    poses=[(None, 'señala'), ('nacio', 'susto'), ('escribio', 'explica'), ('numero', 'festeja'), ('primera', 'explica'), (('iglesia', 0, 'exact'), 'señala')],
    dibujo=dibujo,
    tarjetas=[('escribio', 'numero', 'LA ESCRIBIÓ SINACH', 'CANTANTE NIGERIANA'), ('numero', 'primera', 'NÚMERO UNO', 'DE COMPOSITORES'), ('primera', ('iglesia', 0, 'exact'), 'LA PRIMERA PERSONA', 'DE ÁFRICA EN LOGRARLO')],
    preg=(('iglesia', 0, 'exact'), '¿En tu iglesia', 'la cantan?'),
    lado='izq', transicion='barrido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
