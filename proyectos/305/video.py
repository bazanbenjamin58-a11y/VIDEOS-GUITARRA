"""305 El clásico que sale de un salmo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=305, nombre='El clásico que sale de un salmo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 68),
           texto='¡Este clásico de amor sale de la Biblia! Ben E. King se inspiró en un viejo canto de iglesia. Y cuando dice que no tendrá miedo, aunque las montañas se caigan al mar, está usando el Salmo cuarenta y seis. ¡Stand By Me tiene raíz de góspel! ¿Vos lo sabías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SALMO 46:2", AC)
    d = 62 * P.ida_vuelta(t, 0.6, 1.4)
    te = 3 * math.sin(t * 40) * (1 if 2 < d < 60 else 0)
    tp.poly([(30 + te, 330 + d), (128 + te, 116 + d), (236 + te, 330 + d)], fill=(124, 112, 140), outline=TINTA, w=5)
    tp.poly([(128 + te, 116 + d), (100 + te, 178 + d), (118 + te, 170 + d), (130 + te, 186 + d), (142 + te, 168 + d), (160 + te, 180 + d)], fill=WHITE)
    tp.poly([(130 + te, 330 + d), (204 + te, 196 + d), (286 + te, 330 + d)], fill=(96, 86, 116), outline=TINTA, w=5)
    for j in range(8):
        u = (t * 1.3 + j / 8) % 1
        tp.circle(64 + j * 28 + 14 * (u - 0.5), 286 - 54 * u * (1 - u) * (d / 26), 6 + 3 * u, fill=(150, 210, 250))
    for j, c in enumerate(((104, 188, 240), (56, 140, 220), (28, 96, 186))):
        yb = 286 + j * 24
        tp.poly([(22, 362)] + [(22 + i * 14.5, yb + 8 * math.sin(i * 0.62 + t * (2.4 + j) + j * 2)) for i in range(31)] + [(457, 362)], fill=c)
    tp.poly([(296, 362), (312, 308), (350, 290), (420, 290), (446, 312), (457, 362)], fill=(150, 120, 90), outline=TINTA, w=5)
    P.monigote(tp, 358, 294, 0.92, (214, 60, 60), pelo=(44, 30, 24), piel=(150, 104, 76), brazos=(20, 50), boca=0.3)
    P.monigote(tp, 412, 294, 0.92, (255, 190, 60), pelo=(30, 22, 20), piel=(176, 124, 90), brazos=(50, 20), boca=0.3)
    P.corazon(tp, 385, 156 + 5 * math.sin(t * 4), 17, (226, 50, 80))


SPEC = P.spec(
    305, "azul", "pop", ['ESTE CLÁSICO', 'DE AMOR SALE', 'DE LA BIBLIA'], 'Ben', 'Biblia', '¡DE UN SALMO!',
    fondos=[(None, 89), ('Y cuando', 105), ('Stand', 81)],
    poses=[(None, 'señala'), ('Biblia', 'susto'), ('Ben', 'explica'), ('Y cuando', 'explica'), ('Stand', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Ben', 'Y cuando', 'BEN E. KING:', 'UN CANTO DE IGLESIA'), ('Y cuando', 'Stand', 'SALMO 46:2', 'MONTAÑAS AL MAR'), ('Stand', 'Vos', 'STAND BY ME:', 'RAÍZ DE GÓSPEL')],
    preg=('Vos', '¿Vos', 'lo sabías?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
