"""157 Le cortó el parlante al ampli."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=157, nombre='Le cortó el parlante al ampli', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 60),
           texto='Para conseguir este sonido… ¡le cortó el parlante al amplificador! Dave Davies, de los Kinks, estaba harto de su ampli, y lo tajeó con una hojita de afeitar. Ese sonido roto está en You Really Got Me, de mil novecientos sesenta y cuatro. ¿Vos le harías eso al tuyo?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "EL AMPLI", "arialblack", 44, AC)
    g = 4 * math.sin(t * 50) * (1 if t % 1.6 < 0.7 else 0)
    tp.rect(90 + g, 85, 390 + g, 340, fill=(60, 120, 84), outline=TINTA, w=6, r=16)
    tp.circle(240 + g, 212, 108, fill=(58, 50, 50), outline=TINTA, w=6)
    tp.circle(240 + g, 212, 78, outline=(96, 86, 86), w=4)
    tp.circle(240 + g, 212, 34, fill=(100, 90, 90))
    for a in (20, 95, 160, 235, 310):
        q = math.radians(a)
        p0 = (240 + g + 40 * math.cos(q), 212 + 40 * math.sin(q))
        p2 = (240 + g + 100 * math.cos(q + 0.12), 212 + 100 * math.sin(q + 0.12))
        pm = ((p0[0] + p2[0]) / 2 + 9 * math.sin(q), (p0[1] + p2[1]) / 2 - 9 * math.cos(q))
        tp.line([p0, pm, p2], 7, (255, 215, 120))
    k = P.ida_vuelta(t, 0.3, 0.4)
    hx, hy = 330 + 50 * k, 120 + 60 * k
    tp.rect(hx - 34, hy - 18, hx + 34, hy + 18, fill=(205, 212, 222), outline=TINTA, w=4, r=4)
    tp.rect(hx - 16, hy - 5, hx + 16, hy + 5, fill=(120, 128, 142))


SPEC = P.spec(
    157, "rojo", "rock", ['TAJEÓ SU AMPLI', 'Y CAMBIÓ', 'EL ROCK'], 'Dave', 'corto', '¡LO CORTÓ!',
    fondos=[(None, 86), ('Dave', 88), ('roto', 91)],
    poses=[(None, 'señala'), ('corto', 'susto'), ('Dave', 'explica'), ('roto', 'festeja'), ('harias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Dave', 'tajeo', 'DAVE DAVIES', 'DE LOS KINKS'), ('tajeo', 'roto', 'CON UNA HOJITA', 'DE AFEITAR'), ('roto', 'harias', 'YOU REALLY GOT ME', '1964')],
    preg=('harias', '¿Le harías eso', 'a tu ampli?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
