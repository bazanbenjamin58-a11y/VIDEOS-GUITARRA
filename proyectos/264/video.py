"""264 La flauta hecha con un hueso de buitre."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=264, nombre='La flauta hecha con un hueso de buitre', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 64),
           texto='¡Esta flauta tiene más de treinta y cinco mil años! La encontraron en una cueva de Alemania, y está hecha con el hueso del ala de un buitre. Tiene cinco agujeros, como para tapar con los dedos. Antes de la rueda y de la escritura, ¡ya hacíamos música! ¿Qué habrán tocado?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "HUESO DE BUITRE", AC)
    f = P.giro(240, 160, 1, -8 + 2 * math.sin(t * 2))
    tp.poly([f(-196, -20), f(-176, -14), f(150, -15), f(178, -24), f(196, -14), f(190, 0), f(198, 16), f(176, 24), f(150, 15), f(-176, 14), f(-196, 20), f(-188, 0)], fill=(240, 226, 196), outline=TINTA, w=5)
    tp.line([f(-170, 7), f(146, 8)], 4, (206, 184, 144))
    n = int(t * 2.6) % 5
    for i in range(5):
        x = -104 + i * 54
        tp.circle(*f(x, -2), 10, fill=(70, 46, 30))
        if i <= n:
            tp.circle(*f(x, -5), 15, fill=AC, outline=TINTA, w=3)
    P.notas(tp, t, 60, 200, 140, 92, 3, COLOR, 0.8)
    tp.line([(50, 300), (430, 300)], 6, TINTA)
    k = (t * 0.45) % 1.3
    for x, a, b, q in ((64, "FLAUTA", "35.000 años", 0.05), (359, "RUEDA", "5.500", 0.84), (418, "HOY", "", 1.0)):
        on = k > q * 0.95
        tp.circle(x, 300, 13 if on else 9, fill=AC if on else (200, 190, 180), outline=TINTA, w=3)
        tp.text(82 if x < 100 else (336 if x < 400 else 424), 268, a, "arialblack", 21, TINTA if on else (170, 160, 150))
        if b:
            tp.text(100 if x < 100 else 352, 332, b, "arialblack", 21, AC if on else (170, 160, 150))
    x = 64 + 354 * min(1, k)
    tp.poly([(x - 9, 288), (x + 9, 288), (x, 302)], fill=ROJO)


SPEC = P.spec(
    264, "naranja", "folk", ['ESTA FLAUTA', 'TIENE', '35.000 AÑOS'], 'encontraron', 'mil años', '¡35.000 AÑOS!',
    fondos=[(None, 122), ('hueso', 85), ('rueda', 130)],
    poses=[(None, 'señala'), ('mil años', 'susto'), ('encontraron', 'explica'), ('hueso', 'explica'), ('rueda', 'festeja'), ('habran', 'señala')],
    dibujo=dibujo,
    tarjetas=[('encontraron', 'cinco agujeros', 'UNA CUEVA', 'DE ALEMANIA'), ('cinco agujeros', 'rueda', 'HUESO DE BUITRE', 'Y CINCO AGUJEROS'), ('rueda', 'habran', 'ANTES DE LA RUEDA', 'Y LA ESCRITURA')],
    preg=('habran', '¿Qué habrán', 'tocado?'),
    lado='izq', transicion='fundido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
