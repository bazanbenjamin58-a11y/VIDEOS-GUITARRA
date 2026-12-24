"""252 Lo dieron vuelta para que viera los aplausos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=252, nombre='Lo dieron vuelta para que viera los aplausos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 60),
           texto='¡Lo tuvieron que dar vuelta para que viera los aplausos! En el estreno de la Novena, Beethoven ya estaba sordo. La sala explotó, y él seguía mirando a la orquesta. Una cantante lo tomó del brazo, y lo giró hacia la gente. No los escuchaba… pero los vio. ¿Ya tocaste para público?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x")
    P.tit(tp, w, "SILENCIO…" if k < 0.5 else "¡BRAVO!", (130, 110, 110) if k < 0.5 else AC)
    tp.poly([(190, 80), (310, 80), (372, 300), (128, 300)], fill=(255, 236, 190))
    tp.ellipse(130, 284, 370, 318, fill=(214, 170, 120), outline=TINTA, w=4)
    s = abs(1 - 2 * k)
    x, y = 250, 304
    for d in (-1, 1):
        tp.line([(x + d * 11 * s, y - 60), (x + d * 12 * s, y - 6)], 17, (36, 34, 46))
    tp.poly([(x - 36 * s - 3, y - 128), (x + 36 * s + 3, y - 128), (x + 44 * s + 3, y - 40), (x - 44 * s - 3, y - 40)], fill=(46, 48, 70), outline=TINTA, w=4)
    pelo = (150, 142, 138)
    for a, b, r in ((-26, -170, 17), (26, -170, 17), (-20, -188, 17), (20, -188, 17), (0, -194, 18), (-28, -152, 13), (28, -152, 13)):
        tp.circle(x + a * s, y + b, r, fill=pelo)
    if k < 0.5:
        tp.circle(x, y - 162, 27, fill=pelo)
        q = 26 * math.sin(t * 5)
        tp.line([(x + 34 * s, y - 116), (x + 78 * s, y - 138 + q)], 13, (46, 48, 70))
        tp.line([(x + 78 * s, y - 138 + q), (x + 104 * s, y - 164 + 1.6 * q)], 4, (90, 60, 36))
        tp.line([(x - 34 * s, y - 116), (x - 74 * s, y - 128 - q)], 13, (46, 48, 70))
    else:
        tp.ellipse(x - 23 * s, y - 188, x + 23 * s, y - 136, fill=(238, 194, 158), outline=TINTA, w=3)
        tp.poly([(x - 12 * s, y - 128), (x, y - 100), (x + 12 * s, y - 128)], fill=WHITE)
        for d in (-1, 1):
            tp.circle(x + d * 8 * s, y - 164, 3, fill=TINTA)
            tp.line([(x + d * 3 * s, y - 173), (x + d * 13 * s, y - 175)], 4, (120, 112, 108))
            tp.line([(x + d * 34 * s, y - 116), (x + d * 54 * s, y - 76)], 13, (46, 48, 70))
        tp.arc(x, y - 156, 9 * s + 1, 20, 160, 4, (140, 50, 50))
    for i in range(8):
        a = 66 + i * 50
        b = 344 + (5 if i % 2 else 0) - 6 * abs(math.sin(t * 8 + i))
        g = 9 * abs(math.sin(t * 11 + i * 1.3))
        for d in (-1, 1):
            f = P.giro(a + d * (5 + g), b, 1, d * 12)
            tp.poly([f(-8, 14), f(-9, -10), f(-5, -24), f(5, -24), f(9, -10), f(8, 14)], fill=((240, 196, 158), (150, 100, 70), (214, 160, 120))[i % 3], outline=TINTA, w=3)
        if g < 3:
            for q in (-50, 0, 50):
                f = P.giro(a, b - 26, 1, q)
                tp.line([f(0, -4), f(0, -13)], 4, AC)


SPEC = P.spec(
    252, "rojo", "epica", ['NO ESCUCHABA', 'LOS APLAUSOS', 'Y LO GIRARON'], 'estreno', 'aplausos', '¡SORDO!',
    fondos=[(None, 91), ('cantante', 90), ('Ya tocaste', 103)],
    poses=[(None, 'señala'), ('aplausos', 'susto'), ('estreno', 'explica'), ('cantante', 'explica'), ('vio', 'festeja'), ('Ya tocaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('estreno', 'cantante', 'BEETHOVEN DIRIGIÓ', 'SIN ESCUCHAR'), ('cantante', 'No los', 'UNA CANTANTE', 'LO DIO VUELTA'), ('No los', 'Ya tocaste', 'VIENA, 1824:', 'LA SALA DE PIE')],
    preg=('Ya tocaste', '¿Ya tocaste', 'para público?'),
    lado='der', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'lo giro'})
