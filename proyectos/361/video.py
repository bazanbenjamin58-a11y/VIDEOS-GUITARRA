"""361 La canción que puso celoso a un rey."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=361, nombre='La canción que puso celoso a un rey', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 62),
           texto='¡Una canción pegadiza casi le cuesta la vida a David! Volvían de la batalla, y las mujeres salieron a cantar con panderos: Saúl mató a sus miles, y David a sus diez miles. Al rey no le gustó nada el ranking. Desde ese día, lo miró con celos. ¿Con quién te comparan a vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "EL RANKING", AC)
    u1, u2 = (P.paso(t, TT, "s", dur=0.7), P.paso(t, TT, "d", dur=1.3)) if TT else (min(1, (t % 4.5) / 1.2), min(1, max(0, (t % 4.5) - 1.2) / 1.3))
    for x, alto, n, col, nom, u in ((118, 70, 1000, (120, 130, 190), "SAÚL", u1), (246, 176, 10000, (255, 190, 70), "DAVID", u2)):
        h = max(alto * smooth(u), 40 + 4 * math.sin(t * 4 + x))
        tp.rect(x - 42, 338 - h, x + 42, 338, fill=col, outline=WHITE, w=4, r=5)
        tp.text(x, 318, nom, "arialblack", 22, (30, 20, 50))
        nn = int(n * smooth(u))
        tp.text(x, 338 - h - 20, "?" if u <= 0 else "%d.%03d" % divmod(nn, 1000) if nn > 999 else "%d" % nn, "arialblack", 26, WHITE)
    tp.line([(60, 341), (304, 341)], 6, WHITE)
    enojo = P.paso(t, TT, "e", dur=0.6) if TT else smooth(u2)
    cx, cy = 378, 222 + 2 * math.sin(t * 22) * enojo
    tp.circle(cx, cy, 58, fill=P.lerp3((238, 194, 158), (236, 110, 90), enojo), outline=(20, 14, 34), w=5)
    tp.poly([(cx - 50, cy - 38), (cx - 56, cy - 92), (cx - 28, cy - 64), (cx, cy - 100), (cx + 28, cy - 64), (cx + 56, cy - 92), (cx + 50, cy - 38)], fill=(255, 210, 80), outline=(20, 14, 34), w=4)
    for d in (-28, 0, 28):
        tp.circle(cx + d, cy - 52, 5, fill=(226, 60, 80))
    for s in (-1, 1):
        tp.circle(cx + s * 20 - 6 * enojo, cy - 4, 6, fill=(20, 14, 34))
        tp.line([(cx + s * 36, cy - 26 - 8 * enojo), (cx + s * 8, cy - 26 + 10 * enojo)], 6, (20, 14, 34))
    tp.line([(cx + 22 * math.cos(q), cy + 36 - 13 * enojo * math.sin(q)) for q in [i * math.pi / 8 for i in range(9)]], 5, (20, 14, 34))
    tp.poly([(cx - 32, cy + 44), (cx + 32, cy + 44), (cx + 14, cy + 76), (cx, cy + 82), (cx - 14, cy + 76)], fill=(60, 40, 34), outline=(20, 14, 34), w=3)
    if enojo > 0.6:
        for s in (-1, 1):
            for j in range(2):
                v = (t * 1.3 + j / 2) % 1
                tp.circle(cx + s * (62 + 16 * v), cy - 18 - 26 * v, 4 + 6 * v, fill=P.lerp3(WHITE, CARD, v))


SPEC = P.spec(
    361, "violeta", "rock", ['EL ESTRIBILLO', 'QUE PUSO CELOSO', 'AL REY'], 'Volvian', 'David', '¡UPA!',
    fondos=[(None, 164), ('Al rey', 95), ('Desde', 132)],
    poses=[(None, 'señala'), ('David', 'susto'), ('Volvian', 'explica'), ('Al rey', 'susto'), ('Desde', 'explica'), ('Con quien', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Volvian', 'Al rey', 'SAÚL SUS MILES,', 'DAVID DIEZ MILES'), ('Al rey', 'Desde', 'AL REY NO LE', 'GUSTÓ EL RANKING'), ('Desde', 'Con quien', '1 SAMUEL 18:', 'CELOS DESDE ESE DÍA')],
    preg=('Con quien', '¿Con quién', 'te comparan?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'s': 'sus miles', 'd': 'diez miles', 'e': 'Al rey'})
