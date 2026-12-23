"""246 El no que salvó a Piazzolla."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=246, nombre='El no que salvó a Piazzolla', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 60),
           texto='¡Un no de su papá le salvó la vida a Piazzolla! Tenía catorce años y vivía en Nueva York. Gardel lo escuchó tocar el bandoneón, y lo invitó a su gira. El papá dijo que era muy chico. Poco después, el avión de Gardel se estrelló en Medellín. ¿Conocías esta historia?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "NUEVA YORK, 1935", COLOR, m=38)
    u = (t * 0.22) % 1
    x, y = 40 + 400 * u, 128 - 26 * math.sin(math.pi * u)
    for i in range(int(u * 26)):
        q = i / 26
        tp.circle(40 + 400 * q, 128 - 26 * math.sin(math.pi * q), 3, fill=TIZA)
    f = P.giro(x, y, 1, -8 + 16 * u)
    tp.poly([f(-34, -6), f(26, -8), f(38, 0), f(26, 8), f(-34, 5)], fill=(200, 206, 216), outline=TIZA, w=3)
    tp.poly([f(-6, 0), f(-22, 26), f(-8, 26), f(14, 0)], fill=(150, 158, 172), outline=TIZA, w=3)
    tp.poly([f(-34, -4), f(-46, -24), f(-34, -24), f(-22, -6)], fill=(150, 158, 172), outline=TIZA, w=3)
    a = 0.5 + 0.5 * math.sin(t * 2.6)
    an = 50 + 60 * a
    for i in range(13):
        q = -1 + i / 6
        h_ = 62 - 7 * (i % 2) + 8 * math.cos(q * 1.4) * a
        tp.line([(170 + q * an, 254 - h_ + 10 * q * q * a), (170 + q * an, 254 + h_ + 12 * q * q * a)], 9, (176, 40, 44) if i % 2 else (236, 220, 200), cap=False)
    for s in (-1, 1):
        x0 = 170 + s * (an + 4)
        f = P.giro(x0, 254 + 5 * a, 1, s * 9 * a)
        tp.poly([f(0, -72), f(s * 44, -72), f(s * 44, 72), f(0, 72)], fill=(40, 26, 24), outline=TIZA, w=4)
        for i in range(9):
            tp.circle(*f(s * (13 + 17 * (i % 2)), -50 + i * 12.5), 5, fill=(250, 244, 230))
    z = 1 + 0.06 * math.sin(t * 8)
    P.cartel(tp, 396, 252, 116 * z, 84 * z, "¡NO!", (236, 226, 200), (196, 40, 40), -8, 46 * z, (196, 40, 40))


SPEC = P.spec(
    246, "pizarra", "milonga", ['UN NO DE SU PAPÁ', 'LE SALVÓ LA VIDA', 'A PIAZZOLLA'], 'Tenia', 'salvo', '¡NO!',
    fondos=[(None, 115), ('York', 89), ('avion', 97)],
    poses=[(None, 'señala'), ('salvo', 'susto'), ('Tenia', 'explica'), ('Gardel', 'festeja'), ('papa dijo', 'explica'), ('avion', 'susto'), ('Conocias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Tenia', 'papa dijo', '14 AÑOS', 'Y YA TOCABA CON GARDEL'), ('papa dijo', 'Poco', 'EL PAPÁ DIJO:', 'TODAVÍA NO'), ('Poco', 'Conocias', '24 DE JUNIO', 'DE 1935')],
    preg=('Conocias', '¿Conocías', 'esta historia?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
