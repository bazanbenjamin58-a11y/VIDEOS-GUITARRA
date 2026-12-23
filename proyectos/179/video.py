"""179 Un solo de guitarra en el espacio."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=179, nombre='Un solo de guitarra en el espacio', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 58),
           texto='Hay un solo de guitarra viajando por el espacio… ¡ahora mismo! Las sondas Voyager llevan un disco de oro con música de la Tierra. Y hay un solo tema de rock: Johnny B. Goode, de Chuck Berry. Si alguien lo encuentra, va a escuchar ese riff. ¿Vos qué tema mandarías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "EL DISCO DE ORO", AC)
    for j in range(34):
        x, y = (j * 97) % 430 + 25, (j * 53 + 30) % 262 + 82
        tp.circle(x, y, 1.6 + (1.8 if (int(t * 3) + j) % 6 == 0 else 0), fill=(200, 220, 255))
    x, y = 240, 215 + 6 * math.sin(t * 1.3)
    tp.circle(x, y, 118, fill=(214, 164, 52), outline=(255, 222, 130), w=6)
    for r in (100, 84, 68, 52):
        tp.circle(x, y, r, outline=(176, 128, 32), w=3)
    tp.circle(x, y, 36, fill=(250, 220, 130))
    q = t * 2
    for j in range(2):
        a = q + j * math.pi
        tp.arc(x, y, 92, math.degrees(a), math.degrees(a) + 34, 9, (255, 240, 190))
    tp.circle(x, y, 6, fill=(60, 44, 12))
    P.nota(tp, x - 5, y + 14 - 4, 0.45, (120, 80, 10))
    for j in range(3):
        u = (t * 0.4 + j / 3) % 1
        P.nota(tp, x + 125 + 60 * u, y - 60 - 40 * u + 20 * j, 0.8 * (1 - u * 0.5), COLOR)


SPEC = P.spec(
    179, "cian", "lofi", ['UN SOLO DE GUITARRA', 'VIAJA POR', 'EL ESPACIO'], 'sondas', 'espacio', '¡AHORA MISMO!',
    fondos=[(None, 78), ('sondas', 125), ('Johnny', 83)],
    poses=[(None, 'señala'), ('espacio', 'susto'), ('sondas', 'explica'), ('Johnny', 'festeja'), ('encuentra', 'explica'), ('mandarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('sondas', 'Johnny', 'UN DISCO DE ORO', 'DE LA TIERRA'), ('Johnny', 'encuentra', 'EL ÚNICO TEMA', 'DE ROCK'), ('encuentra', 'mandarias', 'VIAJA DESDE', '1977')],
    preg=('mandarias', '¿Vos qué tema', 'mandarías?'),
    lado='der', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
