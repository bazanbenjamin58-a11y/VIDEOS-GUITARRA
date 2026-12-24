"""213 El fracaso que vale una fortuna."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=213, nombre='El fracaso que vale una fortuna', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 60),
           texto='Fue un fracaso total… ¡y hoy vale una fortuna! La Gibson Flying V salió en mil novecientos cincuenta y ocho, con forma de flecha futurista. Hicieron menos de cien en dos años, y dejaron de fabricarla. Después el rock la convirtió en leyenda. ¿Vos la tocarías sentado?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x")
    P.tit(tp, w, "1958: NADIE" if k < 0.5 else "HOY: TODOS", ROJO if k < 0.5 else AC)
    a = math.radians(-24 + 5 * math.sin(t * 1.6))

    def R(px, py):
        return (160 + 0.8 * (px * math.cos(a) - py * math.sin(a)), 226 + 0.8 * (px * math.sin(a) + py * math.cos(a)))
    tp.poly([R(-2, 20), R(-66, 118), R(-104, 118), R(-32, -26), R(-14, -36), R(14, -36), R(32, -26), R(104, 118), R(66, 118), R(2, 20)], fill=(222, 170, 92), outline=TINTA, w=5)
    tp.poly([R(-8, 6), R(-8, -128), R(8, -128), R(8, 6)], fill=(70, 42, 26))
    tp.poly([R(-14, -126), R(0, -158), R(14, -126)], fill=(222, 170, 92), outline=TINTA, w=4)
    for y in (-14, 6):
        tp.line([R(-15, y), R(15, y)], 9, (40, 40, 46))
    x0, y0 = 300, 335
    h = 24 + 175 * k
    tp.line([(x0, 110), (x0, y0), (452, y0)], 5, TINTA)
    pts = [(x0 + 6, y0 - 12), (x0 + 50, y0 - 16), (x0 + 96, y0 - 20 - 0.35 * h), (x0 + 142, y0 - h)]
    tp.line(pts, 9, ROJO if k < 0.5 else (45, 175, 85))
    tp.circle(*pts[-1], 13, fill=ROJO if k < 0.5 else (45, 175, 85))
    tp.text(x0 + 100, 356, "PRECIO", "arialblack", 22, TINTA)


SPEC = P.spec(
    213, "azul", "rock", ['FUE UN FRACASO', 'Y HOY VALE', 'UNA FORTUNA'], 'Gibson', 'fortuna', '¡UNA FORTUNA!',
    fondos=[(None, 88), ('Gibson', 104), ('leyenda', 103)],
    poses=[(None, 'señala'), ('fortuna', 'festeja'), ('Gibson', 'explica'), ('Hicieron', 'susto'), ('leyenda', 'festeja'), ('sentado', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Gibson', 'Hicieron', 'FLYING V', 'AÑO 1958'), ('Hicieron', 'leyenda', '98 GUITARRAS', 'EN DOS AÑOS'), ('leyenda', 'sentado', 'EL ROCK LA HIZO', 'LEYENDA')],
    preg=('sentado', '¿La tocarías', 'sentado?'),
    lado='der', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Despues'})
