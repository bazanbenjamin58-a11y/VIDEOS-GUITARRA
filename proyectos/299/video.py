"""299 Vendió sus guitarras por el clima."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=299, nombre='Vendió sus guitarras por el clima', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 68),
           texto='¡Vendió sus guitarras por veintiún millones de dólares, y no se quedó con nada! David Gilmour, de Pink Floyd, subastó más de ciento veinte. La Strato negra sola se fue en casi cuatro millones. ¡Y donó todo para cuidar el clima! ¿Vos podrías soltar la tuya?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "21 MILLONES", AC)
    guitar(tp, 104, 262, 0.36, 8 + 3 * math.sin(t * 2.2), "crema")
    cx, cy = 340, 236
    r = 96 + 3 * math.sin(t * 5)
    P.rayos(tp, cx, cy, 104, 118, 20, COLOR, t, 6)
    tp.circle(cx, cy, r, fill=(66, 150, 226), outline=TINTA, w=5)
    q = (t * 26) % 192
    for bx, by, m in ((-110, -34, 1.0), (-14, 26, 0.9), (82, -34, 1.0), (178, 26, 0.9)):
        x = bx + q - 60
        pts = []
        for a, b in ((-30, -26), (-6, -36), (24, -24), (30, 2), (10, 30), (-14, 22), (-34, 4)):
            px, py = (x + a * m), (by + b * m)
            d = math.hypot(px, py)
            f = min(1, (r - 7) / d) if d else 1
            pts.append((cx + px * f, cy + py * f))
        if abs(x) < 118:
            tp.poly(pts, fill=(92, 186, 84))
    P.corazon(tp, cx, cy, 40 + 5 * math.sin(t * 5), (232, 60, 70))
    for j in range(6):
        u = (t * 0.55 + j / 6) % 1
        x, y = 128 + 176 * u, 214 - 100 * math.sin(math.pi * u)
        tp.circle(x, y, 13, fill=(255, 206, 70), outline=(170, 120, 20), w=4)
        tp.text(x, y, "$", "arialblack", 16, (130, 86, 10))


SPEC = P.spec(
    299, "verde", "blues", ['VENDIÓ SUS', 'GUITARRAS Y', 'DONÓ TODO'], 'David', 'nada', '¡NADA!',
    fondos=[(None, 91), ('La Strato', 88), ('dono', 121)],
    poses=[(None, 'señala'), ('nada', 'susto'), ('David', 'explica'), ('La Strato', 'explica'), ('dono', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('David', 'La Strato', 'GILMOUR SUBASTÓ', 'MÁS DE 120'), ('La Strato', 'dono', 'LA STRATO NEGRA:', 'CASI 4 MILLONES'), ('dono', 'Vos', 'TODO PARA CUIDAR', 'EL CLIMA')],
    preg=('Vos', '¿Podrías', 'soltar la tuya?'),
    lado='der', transicion='circulo', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
