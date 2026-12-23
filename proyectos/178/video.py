"""178 La guitarra que volvió 30 años después."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=178, nombre='La guitarra que volvió 30 años después', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 58),
           texto='Perdió su guitarra en un accidente de avión… ¡y volvió treinta años después! Era la Les Paul negra de Peter Frampton. En mil novecientos ochenta la creyeron quemada. Pero alguien la había rescatado, y apareció en la isla de Curazao, con marcas del fuego. ¿La restaurarías o la dejarías así?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "1980 - 2011", AC)
    k = smooth(ramp(t % 4.5, 0.4, 2.2))
    tp.rect(35, 85, 445, 345, fill=(200, 226, 240), r=12)
    tp.poly([(35, 345), (35, 270), (120, 250), (190, 290), (190, 345)], fill=(120, 180, 110))
    tp.poly([(445, 345), (445, 285), (380, 262), (320, 300), (320, 345)], fill=(230, 205, 140))
    tp.text(98, 322, "1980", "arialblack", 26, TINTA)
    tp.text(386, 322, "2011", "arialblack", 26, TINTA)
    pts = [(105 + 275 * i / 20, 250 - 54 * math.sin(math.pi * i / 20)) for i in range(21)]
    for i in range(0, 20, 2):
        tp.line([pts[i], pts[i + 1]], 5, (120, 140, 170))
    x, y = 105 + 275 * k, 250 - 54 * math.sin(math.pi * k)
    P.rayos(tp, x, y, 44, 58, 10, (255, 190, 60), t, 5)
    guitar(tp, x, y + 12, 0.22, 20 * math.sin(t * 2), "electrica")


SPEC = P.spec(
    178, "azul", "blues", ['LA CREYÓ PERDIDA', 'Y VOLVIÓ', '30 AÑOS DESPUÉS'], 'Peter', 'volvio', '¡VOLVIÓ!',
    fondos=[(None, 100), ('Peter', 91), ('aparecio', 92)],
    poses=[(None, 'señala'), ('volvio', 'susto'), ('Peter', 'explica'), ('rescatado', 'festeja'), ('aparecio', 'festeja'), ('restaurarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Peter', 'rescatado', 'LA LES PAUL DE', 'PETER FRAMPTON'), ('rescatado', 'marcas', 'ALGUIEN LA', 'RESCATÓ'), ('marcas', 'restaurarias', 'VOLVIÓ CON MARCAS', 'DEL FUEGO')],
    preg=('restaurarias', '¿La restaurarías', 'o la dejás así?'),
    lado='izq', transicion='fundido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
