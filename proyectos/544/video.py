"""544 El rollo que cuenta las canciones de David."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=544, nombre='El rollo que cuenta las canciones de David', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 70),
           texto='¡Un rollo de dos mil años dice que David compuso cuatro mil cincuenta canciones! Apareció en una cueva de Qumrán, y da el detalle: tres mil seiscientos salmos, una canción para cada día del año, y otras para las fiestas. En la Biblia quedaron setenta y tres con su nombre. ¿Cuál es tu salmo preferido?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("l", "y"), 2.4)
    B = (58, 30, 18)
    P.tit(tp, w, ("¿CUÁNTAS HIZO?", "EL ROLLO DE QUMRÁN", "EN TU BIBLIA")[k], AC, m=36)
    if k < 2:
        tp.rect(40, 82, 440, 356, fill=(96, 66, 50))
        tp.ellipse(48, 92, 236, 312, fill=(134, 92, 64))
        tp.ellipse(66, 112, 218, 296, fill=(255, 214, 138))
        tp.ellipse(96, 132, 194, 230, fill=(255, 236, 184))
        tp.rect(40, 292, 440, 356, fill=(134, 94, 66))
        for x, y, s in ((60, 100, 13), (84, 92, 9), (424, 104, 14), (408, 92, 9)):
            tp.poly([(x - s, 82), (x + s, 82), (x, 82 + s * 2.4)], fill=(76, 50, 38))
        for i in range(9):
            u = (t * 0.12 + i * 0.11) % 1
            tp.circle(70 + (i * 47) % 130, 290 - 170 * u, 2.4, fill=(255, 250, 220))
        for x, y, s in ((84, 348, 1.0), (134, 352, 0.74)):
            f = P.giro(x, y, s, 0)
            tp.poly(P.suave([f(-24, 0), f(-33, -44), (f(-31, -84)), f(-20, -100), f(20, -100), f(31, -84), f(33, -44), f(24, 0)]), fill=(206, 138, 88), outline=B, w=5)
            tp.line([f(-22, -70), f(-24, -34)], 6 * s, (236, 180, 130))
            for q in (-78, -22):
                tp.line([f(-31, q), f(31, q)], 3 * s, (150, 92, 56))
            tp.poly(P.suave([f(-29, -100), f(-24, -116), f(24, -116), f(29, -100)]), fill=(180, 114, 70), outline=B, w=4)
            tp.circle(*f(0, -122), 8 * s, fill=(180, 114, 70), outline=B, w=3)
        if k:
            n = 1 + (t > TT["d"] - 0.1) + (t > TT["f"] - 0.1) + (t > TT["f"] + 0.7) if TT else 4
            ls = ["3.600 SALMOS", "364: UNA POR DÍA", "Y 86 MÁS", "= 4.050"]
            P.rollo(tp, 180, 112, 416, 334, [l if i < n else " " for i, l in enumerate(ls)], B, 26)
        else:
            q = 1 + 0.05 * math.sin(t * 6)
            P.rollo(tp, 180, 112, 416, 334, [" "], B)
            tp.text(298, 146, "DAVID COMPUSO", "arialblack", 23, B)
            tp.text(298, 212, "4.050", "arialblack", 64 * q, (190, 44, 34))
            tp.text(298, 268, "CANCIONES", "arialblack", 31, B)
            for i in range(3):
                tp.line([(206, 296 + i * 10), (390 - i * 22, 296 + i * 10)], 3, (196, 166, 112))
    else:
        tp.rect(40, 82, 440, 356, fill=(255, 226, 170))
        P.rayos(tp, 240, 218, 100, 126, 18, (250, 204, 120), t, 9)
        P.libro(tp, 246, 214, 1.12, (("SALMOS", "DE DAVID", " "), ("", "", "", "")), (150, 44, 36), size=30)
        q = min(1, (t - TT["y"]) / 0.4) if TT else 1
        tp.circle(336, 210, 56 * q, fill=(196, 48, 38), outline=(120, 24, 20), w=5)
        if q >= 1:
            tp.text(336, 208, "73", "arialblack", 60, (255, 236, 190))
        P.lira(tp, 156, 280, 0.62, (206, 140, 60), B, -6, t)


SPEC = P.spec(
    544, "lacre", "epica", ['DAVID COMPUSO', '4.050', 'CANCIONES'], 'Aparecio', 'cincuenta', '¿¡TANTAS!?',
    fondos=[(None, 122), ('detalle', 107), ('Biblia', 153)],
    poses=[(None, 'señala'), ('cincuenta', 'susto'), ('Aparecio', 'explica'), ('detalle', 'explica'), ('Biblia', 'festeja'), ('preferido', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Aparecio', 'tres mil', 'ROLLO DE QUMRÁN,', 'CUEVA 11'), ('tres mil', 'Biblia', '3.600 SALMOS +', '450 CANCIONES'), ('Biblia', 'Cual es', 'EN LA BIBLIA:', '73 CON SU NOMBRE')],
    preg=('Cual es', '¿Cuál es tu', 'salmo preferido?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'l': 'tres mil', 'd': 'cada dia', 'f': 'fiestas', 'y': 'Biblia'})
