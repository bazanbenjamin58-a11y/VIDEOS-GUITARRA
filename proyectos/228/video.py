"""228 El solo que se salvó por teléfono."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=228, nombre='El solo que se salvó por teléfono', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 60),
           texto='¡El solo de Hotel California se salvó por teléfono! En el estudio, Don Felder no se acordaba de lo que había grabado en su casa. Entonces llamó a la señora que limpiaba, y ella le puso el casete por el tubo. ¡Así lo sacó! ¿Vos grabás tus ideas?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "RING… RING…", AC)
    tp.rect(56, 176, 262, 322, fill=(44, 50, 62), outline=TINTA, w=5, r=12)
    tp.rect(72, 190, 246, 236, fill=(255, 196, 84), r=6)
    tp.text(159, 213, "DEMO", "arialblack", 28, (60, 40, 16))
    tp.rect(86, 246, 232, 296, fill=(24, 28, 36), r=22)
    for x, s in ((116, 1), (202, 1)):
        tp.circle(x, 271, 20, fill=(240, 240, 235))
        for j in range(3):
            q = t * 5 * s + j * 2.094
            tp.line([(x, 271), (x + 17 * math.cos(q), 271 + 17 * math.sin(q))], 5, (44, 50, 62))
        tp.circle(x, 271, 6, fill=(44, 50, 62))
    tp.poly([(96, 322), (110, 302), (208, 302), (222, 322)], fill=(66, 74, 90), outline=TINTA, w=3)
    for j in range(3):
        u = (t * 1.2 + j / 3) % 1
        tp.arc(258, 200, 20 + 62 * u, -52, 28, 7 * (1 - u) + 1, (0, 136, 142))
    a = 3 * math.sin(t * 34) if (t % 1.4) < 0.7 else 0
    f = P.giro(378, 214, 1.0, 24 + a)
    tp.poly([f(-24, -92), f(16, -92), f(24, 0), f(16, 92), f(-24, 92), f(-6, 0)], fill=(226, 60, 60), outline=TINTA, w=5)
    for y in (-92, 92):
        tp.poly([f(-52, y - 28), f(4, y - 30), f(18, y), f(4, y + 30), f(-52, y + 28)], fill=(226, 60, 60), outline=TINTA, w=5)
        for d in (-12, 0, 12):
            tp.circle(*f(-40, y + d), 4, fill=TINTA)
    pts = [f(6, 118)]
    for i in range(26):
        pts.append((372 - i * 5.4 + 9 * math.sin(i * 1.5), 326 + 9 * math.cos(i * 1.5)))
    tp.line(pts, 5, TINTA)


SPEC = P.spec(
    228, "turquesa", "reggae", ['HOTEL CALIFORNIA', 'SE SALVÓ POR', 'TELÉFONO'], 'estudio', 'telefono', '¡AL TELÉFONO!',
    fondos=[(None, 92), ('estudio', 87), ('llamo', 120)],
    poses=[(None, 'señala'), ('telefono', 'susto'), ('estudio', 'explica'), ('llamo', 'explica'), ('saco', 'festeja'), ('grabas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('estudio', 'llamo', 'SE OLVIDÓ', 'SU PROPIO SOLO'), ('llamo', 'Asi lo', 'LE PUSIERON EL', 'CASETE POR EL TUBO'), ('Asi lo', 'grabas', 'GRABÁ SIEMPRE', 'TUS IDEAS')],
    preg=('grabas', '¿Vos grabás', 'tus ideas?'),
    lado='izq', transicion='circulo', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
