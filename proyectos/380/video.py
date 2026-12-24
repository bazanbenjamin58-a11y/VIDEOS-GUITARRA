"""380 La chacarera cuenta dos cosas a la vez."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=380, nombre='La chacarera cuenta dos cosas a la vez', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 66),
           texto='¡La chacarera te hace contar dos cosas a la vez! En el mismo tiempo, la mano da tres golpes, y el pie da dos. Se cruzan, y por eso dan ganas de zapatear. Probá: palmeá tres parejos, y meté el pie en dos. ¡Tu cabeza va a protestar! ¿Te salen las dos juntas?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "3 CONTRA 2", AC)
    v = (t * 3.6) % 6
    n = int(v)
    f = v - n
    x = lambda k: 176 + k * 45
    cx = x(0) + 45 * v
    tp.line([(min(cx, x(5) + 28), 96), (min(cx, x(5) + 28), 268)], 5, TINTA)
    for fila, (y, marca, c, nom) in enumerate(((130, (0, 2, 4), (226, 60, 60), "MANO"), (232, (0, 3), (40, 110, 190), "PIE"))):
        tp.text(92, y, nom, "arialblack", 26, c)
        tp.line([(x(0), y), (x(5) + 30, y)], 4, (196, 180, 176))
        for k in range(6):
            fuerte = k in marca
            on = k == n
            r = (25 + 7 * (1 - f) if on else 21) if fuerte else 7
            tp.circle(x(k), y, r, fill=c if fuerte else (196, 180, 176), outline=TINTA if fuerte else None, w=4 if on else 3)
            if fuerte:
                tp.text(x(k), y, str(marca.index(k) + 1), "arialblack", 24, WHITE)
    p = 14 * max(0, 1 - f * 2.5) if n in (0, 2, 4) else 0
    a = 26 - p
    for s in (-1, 1):
        f2 = P.giro(176 + s * a, 320, 1, s * 14)
        tp.poly(P.suave([f2(-13, 26), f2(-15, -8), f2(-9, -30), f2(9, -30), f2(15, -8), f2(13, 26)]), fill=(240, 196, 160), outline=TINTA, w=3)
    if p > 6:
        for s in (-1, 1):
            tp.line([(176 + s * 44, 290), (176 + s * 58, 278)], 5, (226, 60, 60))
    al = 0 if (n in (0, 3) and f < 0.6) else 15
    P.zapatilla(tp, 318, 344, 0.95, -al, (120, 70, 40), TINTA)
    tp.line([(300, 348), (420, 348)], 6, TINTA)


SPEC = P.spec(
    380, "rojo", "folk", ['LA CHACARERA', 'TE HACE CONTAR', 'DOBLE'], 'En el mismo', 'dos', '¡A LA VEZ!',
    fondos=[(None, 138), ('Se cruzan', 93), ('Proba', 110)],
    poses=[(None, 'señala'), ('dos', 'susto'), ('En el mismo', 'explica'), ('Se cruzan', 'explica'), ('Tu cabeza', 'festeja'), ('Te salen', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En el mismo', 'Se cruzan', 'LA MANO: TRES', 'EL PIE: DOS'), ('Se cruzan', 'Proba', 'POR ESO DAN', 'GANAS DE ZAPATEAR'), ('Proba', 'Te salen', 'PALMAS EN 3,', 'PIE EN 2')],
    preg=('Te salen', '¿Te salen las', 'dos juntas?'),
    lado='izq', transicion='persiana', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
