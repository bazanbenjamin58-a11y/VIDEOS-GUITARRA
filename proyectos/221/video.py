"""221 El señor Gibson nunca la escuchó."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=221, nombre='El señor Gibson nunca la escuchó', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 60),
           texto='El señor Gibson… ¡nunca escuchó una guitarra eléctrica! Orville Gibson hacía mandolinas y guitarras talladas a mano, como si fueran violines. Murió en mil novecientos dieciocho, y la primera eléctrica de su marca salió casi veinte años después. ¿Te imaginás su cara si escuchara una Les Paul?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LA LÍNEA DE TIEMPO", COLOR, m=36)
    tp.line([(50, 290), (430, 290)], 5, TIZA)
    k = P.ida_vuelta(t, 0.7, 1.3)
    x = 60 + 360 * k
    for a, s in ((60, "1902"), (240, "1918"), (420, "1936")):
        tp.line([(a, 278), (a, 302)], 5, TIZA)
        tp.text(a, 326, s, "arialblack", 26, COLOR if abs(x - a) < 60 else TIZA)
    tp.circle(x, 290, 13, fill=COLOR)
    f = P.giro(98, 190, 0.92, -14)
    pts = [f(46 * math.sin(a) * (1 - 0.42 * (math.cos(a) > 0) * math.cos(a)), 12 - 56 * math.cos(a)) for a in [i * math.pi / 16 for i in range(33)]]
    tp.poly([f(-7, -40), f(-7, -98), f(7, -98), f(7, -40)], fill=(120, 74, 40), outline=TIZA, w=3)
    tp.poly([f(-14, -96), f(-10, -126), f(10, -126), f(14, -96)], fill=(120, 74, 40), outline=TIZA, w=3)
    tp.poly(pts, fill=(214, 140, 70), outline=TIZA, w=4)
    tp.circle(*f(0, 6), 13, fill=(50, 30, 20))
    q = 6 * math.sin(t * 6)
    tp.line([f(26 + q, 74), f(66 + q, 34)], 9, (220, 220, 225))
    tp.line([f(66 + q, 34), f(86 + q, 14)], 15, (170, 110, 60))
    tp.rect(196, 118, 284, 236, fill=(120, 84, 48), outline=TIZA, w=5, r=6)
    tp.rect(208, 130, 272, 224, fill=(232, 220, 190), r=3)
    tp.poly([(214, 224), (218, 206), (240, 198), (262, 206), (266, 224)], fill=(50, 50, 60))
    tp.circle(240, 174, 22, fill=(236, 194, 156))
    tp.poly([(218, 172), (220, 156), (240, 148), (260, 156), (262, 172), (252, 160), (228, 160)], fill=(70, 50, 36))
    for d in (-1, 1):
        tp.circle(240 + d * 8, 172, 2.6, fill=(40, 34, 30))
        tp.line([(240, 183), (240 + d * 13, 187), (240 + d * 19, 181)], 5, (70, 50, 36))
    tp.line([(240, 238), (240, 276)], 3, TIZA)
    if k > 0.86:
        guitar(tp, 382, 230, 0.29, 14, "electrica")
        P.rayos(tp, 390, 192, 68, 82, 9, COLOR, t, 5)
    else:
        for i in range(9):
            a = i * math.pi / 4.5 + t * 0.4
            tp.arc(396, 186, 58, math.degrees(a), math.degrees(a) + 22, 5, TIZA)
        tp.text(396, 188, "?", "arialblack", 62, TIZA)


SPEC = P.spec(
    221, "pizarra", "blues", ['EL SEÑOR GIBSON', 'NUNCA ESCUCHÓ', 'UNA ELÉCTRICA'], 'Orville', 'electrica', '¡NUNCA!',
    fondos=[(None, 107), ('Murio', 80), ('imaginas', 86)],
    poses=[(None, 'señala'), ('electrica', 'susto'), ('Orville', 'explica'), ('Murio', 'explica'), ('salio', 'festeja'), ('imaginas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Orville', 'Murio', 'TALLABA MANDOLINAS', 'A MANO'), ('Murio', 'salio', 'ORVILLE GIBSON', 'MURIÓ EN 1918'), ('salio', 'imaginas', 'LA ELÉCTRICA LLEGÓ', 'CASI 20 AÑOS DESPUÉS')],
    preg=('imaginas', '¿Qué cara', 'pondría?'),
    lado='der', transicion='circulo', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
