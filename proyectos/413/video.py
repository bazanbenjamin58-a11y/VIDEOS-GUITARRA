"""413 El apellido falso de los Ramones."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=413, nombre='El apellido falso de los Ramones', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 68),
           texto='¡Los Ramones no eran hermanos, y ninguno se llamaba Ramón! El nombre salió de Paul McCartney: para que no lo reconocieran en los hoteles, se anotaba como Paul Ramon. A la banda le gustó, y todos se pusieron ese apellido. ¿Qué apellido falso usarías vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "HOLA, SOY RAMONE", AC, m=40)
    B = (10, 10, 16)
    tp.rect(28, 80, 452, 362, fill=(128, 64, 54))
    for r in range(8):
        y = 80 + r * 36
        tp.line([(28, y), (452, y)], 3, (92, 42, 36))
        for j in range(7):
            x = 58 + j * 66 + (33 if r % 2 else 0)
            if x < 450:
                tp.line([(x, y), (x, min(362, y + 36))], 3, (92, 42, 36))
    tp.rect(28, 338, 452, 362, fill=(70, 72, 84))
    for i, x in enumerate((82, 187, 293, 398)):
        m = 2.5 * math.sin(t * 8 + i * 1.5)
        s = (1.16, 1.3, 1.12, 1.2)[i]
        y = 356 - 116 * s
        P.monigote(tp, x, 356, s, (34, 34, 42), pelo=(38, 26, 24), piel=(240, 200, 166), brazos=(12 + 2 * m, 12 - 2 * m), pant=(70, 104, 160))
        r = 20 * s
        tp.poly([(x - 9 * s, y + 21 * s), (x + 9 * s, y + 21 * s), (x + 4 * s, y + 76 * s), (x - 4 * s, y + 76 * s)], fill=WHITE)
        for d in (-1, 1):
            tp.line([(x + d * 11 * s, y + 22 * s), (x + d * 5 * s, y + 46 * s), (x + d * 5 * s, y + 74 * s)], 3, (120, 122, 136))
        tp.poly(P.suave([(x - r - 5, y + 16 * s), (x - r - 6, y - 8 * s), (x - 12 * s, y - 25 * s), (x + 12 * s, y - 25 * s), (x + r + 6, y - 8 * s), (x + r + 5, y + 16 * s), (x + r - 5, y + 14 * s), (x + r - 5, y - 5 * s), (x - r + 5, y - 5 * s), (x - r + 5, y + 14 * s)], 3), fill=(38, 26, 24), outline=B, w=3)
        if i % 2:
            for d in (-1, 1):
                tp.circle(x + d * 8 * s, y + 1, 7 * s, fill=(20, 20, 26))
            tp.line([(x - 6, y), (x + 6, y)], 3, (20, 20, 26))
        k = (t * 0.7 - i * 0.22) % 2.4
        e = smooth(min(1, max(0, k / 0.2))) if k < 1.9 else 0
        if e > 0.05:
            f = P.giro(x, 122 + (8 if i % 2 == 0 else 0), e, (-6, 4, -4, 6)[i])
            tp.poly([f(-46, -26), f(46, -26), f(46, 28), f(-46, 28)], fill=WHITE, outline=B, w=4)
            tp.poly([f(-46, -26), f(46, -26), f(46, -6), f(-46, -6)], fill=(222, 46, 50))
            tp.text(*f(0, -16), "HOLA, SOY", "arialblack", 11 * e, WHITE)
            tp.text(*f(0, 11), "RAMONE", "arialblack", 18.5 * e, B)


SPEC = P.spec(
    413, "cian", "rock", ['NINGÚN RAMONE', 'SE LLAMABA', 'RAMONE'], 'nombre', 'hermanos', '¡NO ERAN!',
    fondos=[(None, 134), ('anotaba', 143), ('banda', 103)],
    poses=[(None, 'señala'), ('hermanos', 'susto'), ('nombre', 'explica'), ('anotaba', 'explica'), ('banda', 'festeja'), ('Que apellido', 'señala')],
    dibujo=dibujo,
    tarjetas=[('nombre', 'anotaba', 'EL NOMBRE SALIÓ DE', 'PAUL McCARTNEY'), ('anotaba', 'banda', 'EN LOS HOTELES ERA', 'PAUL RAMON'), ('banda', 'Que apellido', 'TODOS SE PUSIERON', 'ESE APELLIDO')],
    preg=('Que apellido', '¿Qué apellido', 'falso usarías?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
