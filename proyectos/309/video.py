"""309 El nene que corrigió al maestro."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=309, nombre='El nene que corrigió al maestro', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 58),
           texto='¡Un nene le dijo a un maestro de la guitarra que estaba desafinado! Eduardo Falú estaba tocando, y el chico lo corrigió. Falú se fijó, ¡y tenía razón! El nene tenía oído absoluto: sabía cada nota con solo escucharla. ¡Era Charly García! ¿Vos tenés buen oído?')


def dibujo(tp, w, h, t, ki):
    u = P.paso(t, TT, "x")
    ok = u > 0.9
    col = (130, 220, 120) if ok else (255, 120, 90)
    P.tit(tp, w, "¡AHORA SÍ!" if ok else "DESAFINADA", col)
    cx, cy, r = 236, 268, 128
    for i in range(21):
        q = math.radians(200 + i * 7)
        m = i % 5 == 0
        c = (130, 220, 120) if 9 <= i <= 11 else (250, 246, 232)
        tp.line([(cx + (r - (24 if m else 14)) * math.cos(q), cy + (r - (24 if m else 14)) * math.sin(q)), (cx + r * math.cos(q), cy + r * math.sin(q))], 7 if m else 4, c)
    a = 270 - 46 * (1 - u) + 1.6 * math.sin(t * 13) * (1 - u * 0.7)
    q = math.radians(a)
    tp.line([(cx, cy), (cx + 100 * math.cos(q), cy + 100 * math.sin(q))], 8, col)
    tp.circle(cx, cy, 14, fill=col, outline=(30, 44, 38), w=4)
    tp.text(cx, cy + 40, "LA" if ok else "LA -40", "arialblack", 30, WHITE)
    P.monigote(tp, 88, 354, 0.88, (70, 130, 220), pelo=(30, 22, 20), brazos=(20, 108 + 10 * math.sin(t * 8)), boca=0.5 + 0.4 * math.sin(t * 10) if not ok else 0.0, borde=(20, 28, 24))
    guitar(tp, 402, 296, 0.27, -8 + 2 * math.sin(t * 6), "criolla")


SPEC = P.spec(
    309, "pizarra", "folk", ['UN NENE LE DIJO', 'AL MAESTRO:', 'ESTÁS DESAFINADO'], 'Eduardo', 'desafinado', '¡DESAFINADO!',
    fondos=[(None, 93), ('El nene', 90), ('Era Charly', 103)],
    poses=[(None, 'señala'), ('desafinado', 'susto'), ('Eduardo', 'explica'), ('El nene', 'explica'), ('Era Charly', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Eduardo', 'El nene', 'EDUARDO FALÚ', 'REVISÓ, Y ERA CIERTO'), ('El nene', 'Era Charly', 'OÍDO ABSOLUTO:', 'SABE CADA NOTA'), ('Era Charly', 'Vos', 'ESE NENE ERA', 'CHARLY GARCÍA')],
    preg=('Vos', '¿Vos tenés', 'buen oído?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'razon'})
