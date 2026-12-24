"""414 La guitarra escondida en Netflix."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=414, nombre='La guitarra escondida en Netflix', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 66),
           texto='¡El sonido de Netflix esconde una guitarra! Ese tudum que escuchás antes de cada serie lo hizo Lon Bender: golpeó su anillo de casado contra un mueble, y le sumó un acorde de guitarra eléctrica… ¡al revés! Casi le ponen una cabra. ¿Lo reconocés con los ojos cerrados?')


def dibujo(tp, w, h, t, ki):
    c = t % 2.6
    P.tit(tp, w, "TU…" if c < 0.42 else ("¡TUDUM!" if c < 2.3 else "…"), AC, m=44)
    B = (44, 22, 26)
    g1 = max(0, 1 - abs(c - 0.12) / 0.12) if c < 0.3 else max(0, 1 - abs(c - 0.46) / 0.12)
    tp.rect(48, 224, 236, 246, fill=(176, 112, 62), outline=B, w=4, r=4)
    tp.rect(62, 246, 222, 300, fill=(150, 92, 50), outline=B, w=4, r=4)
    tp.circle(142, 272, 6, fill=(240, 200, 90), outline=B, w=2)
    f = P.giro(146, 176 + 26 * g1, 1, 10 - 16 * g1)
    tp.line([f(20, -34), f(74, -76)], 38, B)
    tp.line([f(20, -34), f(74, -76)], 30, (90, 130, 200))
    tp.poly(P.suave([f(-34, -14), f(-24, -40), f(8, -50), f(36, -38), f(36, -8), f(20, 12), f(-26, 14)]), fill=(240, 196, 160), outline=B, w=4)
    for i in range(4):
        x, y = f(-24 + i * 15, 8)
        tp.circle(x, y, 10, fill=(240, 196, 160), outline=B, w=3)
    x, y = f(6, 4)
    tp.rect(x - 9, y - 5, x + 9, y + 4, fill=(255, 208, 70), outline=B, w=3, r=3)
    if g1 > 0.35:
        P.rayos(tp, 138, 220, 22, 42, 9, (222, 40, 48), 0, 5)
    k = smooth(min(1, max(0, (c - 0.45) / 0.3))) if c < 2.3 else 1 - (c - 2.3) / 0.3
    guitar(tp, 344, 232 - 6 * k * abs(math.sin(t * 9)), 0.37, 16, "electrica")
    for i in range(3):
        x = 306 - i * 24 - 5 * math.sin(t * 6)
        tp.poly([(x, 118), (x + 22, 104), (x + 22, 132)], fill=(222, 40, 48) if k > 0.5 else (236, 190, 180))
    n = 40
    for i in range(n):
        x = 50 + i * 9.8
        u = i / (n - 1)
        a = 26 * math.exp(-((u - 0.06) / 0.022) ** 2) + 28 * math.exp(-((u - 0.2) / 0.026) ** 2) + (26 * ((u - 0.24) / 0.6) ** 1.4 if 0.24 < u < 0.84 else (26 * (1 - (u - 0.84) / 0.16) if u >= 0.84 else 0))
        a = 3 + a * (0.62 + 0.38 * abs(math.sin(i * 2.3)))
        pas = u < c / 2.3
        tp.line([(x, 334 - a), (x, 334 + a)], 6, (222, 40, 48) if pas else (226, 196, 186))


SPEC = P.spec(
    414, "rojo", "epica", ['EL SONIDO DE', 'NETFLIX ESCONDE', 'UNA GUITARRA'], 'tudum', 'guitarra', '¡TUDUM!',
    fondos=[(None, 104), ('golpeo', 120), ('sumo', 87)],
    poses=[(None, 'señala'), ('guitarra', 'susto'), ('tudum', 'explica'), ('golpeo', 'explica'), ('sumo', 'festeja'), ('reconoces', 'señala')],
    dibujo=dibujo,
    tarjetas=[('tudum', 'golpeo', 'ESE SONIDO ANTES', 'DE CADA SERIE'), ('golpeo', 'sumo', 'UN ANILLO CONTRA', 'UN MUEBLE'), ('sumo', 'reconoces', 'UN ACORDE DE', 'GUITARRA AL REVÉS')],
    preg=('reconoces', '¿Lo reconocés', 'sin mirar?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
