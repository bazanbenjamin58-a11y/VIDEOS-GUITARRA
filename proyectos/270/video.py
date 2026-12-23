"""270 Le dijo que no a Elvis."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=270, nombre='Le dijo que no a Elvis', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 62),
           texto='¡Le dijo que no a Elvis! Dolly Parton había escrito I Will Always Love You, y él la quería grabar. Pero su manager pedía la mitad de los derechos. Dolly lloró toda la noche, y no aceptó. Años después la cantó Whitney Houston, ¡y dio la vuelta al mundo! ¿Vos qué hubieras hecho?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "EL CONTRATO", TINTA)
    f = P.giro(170, 222, 1, -4)
    tp.poly([f(-112, -138), f(112, -138), f(112, 138), f(-112, 138)], fill=(255, 253, 244), outline=TINTA, w=5)
    tp.text(*f(0, -112), "DERECHOS", "arialblack", 25, TINTA)
    g = f(0, -30)
    pts = [g] + [(g[0] + 56 * math.sin(math.pi * q / 16), g[1] - 56 * math.cos(math.pi * q / 16)) for q in range(17)]
    tp.circle(g[0], g[1], 58, fill=(255, 210, 120), outline=TINTA, w=4)
    tp.poly(pts, fill=ROJO)
    tp.text(g[0] + 27, g[1], "50%", "arialblack", 22, WHITE)
    for i in range(3):
        tp.line([f(-86, 54 + i * 20), f(86 - i * 30, 54 + i * 20)], 5, (206, 196, 180))
    tp.line([f(-80, 122), f(20, 122)], 3, TINTA)
    u = (t * 0.5) % 1.6
    if u > 0.25:
        z = 1 + 1.4 * max(0, 1 - (u - 0.25) * 8)
        P.cartel(tp, 176, 262, 150 * z, 74 * z, "NO", (255, 253, 244), ROJO, -14, 58 * z, ROJO)
    P.disco(tp, 372, 170, 66, (255, 206, 90), t, 0.55)
    y = 262 + 44 * ((t * 0.8) % 1)
    P.carita(tp, 372, 304, 42, (255, 214, 120), -0.5)
    for d in (-1, 1):
        a = 372 + d * 18
        b = 304 + 44 * ((t * 0.9 + (d > 0) * 0.5) % 1)
        tp.poly([(a, b - 12), (a + 7, b + 2), (a, b + 9), (a - 7, b + 2)], fill=(90, 170, 240))


SPEC = P.spec(
    270, "rojo", "folk", ['ELVIS LE PIDIÓ', 'SU CANCIÓN Y', 'DIJO QUE NO'], 'Parton', 'Elvis', '¡NO!',
    fondos=[(None, 130), ('manager', 82), ('Whitney', 91)],
    poses=[(None, 'señala'), ('Elvis', 'susto'), ('Parton', 'explica'), ('manager', 'explica'), ('lloro', 'susto'), ('Whitney', 'festeja'), ('hubieras', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Parton', 'manager', 'DOLLY PARTON', 'LA HABÍA ESCRITO'), ('manager', 'Whitney', 'PEDÍAN LA MITAD', 'DE LOS DERECHOS'), ('Whitney', 'hubieras', 'WHITNEY HOUSTON', 'LA HIZO ETERNA')],
    preg=('hubieras', '¿Vos qué hubieras', 'hecho?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
