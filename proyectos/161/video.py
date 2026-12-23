"""161 El instrumento hecho con un animal."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=161, nombre='El instrumento hecho con un animal', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 62),
           texto='Este instrumento se hacía… ¡con un animal! El charango llevaba de caja el caparazón de un quirquincho, un armadillo de los Andes. Hoy casi siempre es de madera, tallada con esa misma forma redonda. Y no tiene seis cuerdas: ¡tiene diez, de a pares! ¿Escuchaste uno en vivo?')


def dibujo(tp, w, h, t, ki):
    tp.text(w / 2, 46, "EL CHARANGO", "arialblack", 42, AC)
    c1, c2 = (150, 108, 72), (110, 76, 50)
    m = 4 * math.sin(t * 5)
    cx, cy = 165, 235
    tp.poly([(cx - 118, cy + 60)] + [(cx + 118 * math.cos(math.radians(a)), cy + 60 - 125 * math.sin(math.radians(a))) for a in range(180, -1, -10)], fill=c1)
    for k in range(-3, 4):
        x = cx + k * 30
        hh = 125 * math.sqrt(max(0, 1 - (k * 30 / 118) ** 2))
        tp.line([(x, cy + 60), (x, cy + 60 - hh)], 6, c2)
    tp.poly([(cx + 108, cy + 58), (cx + 112, cy + 5), (cx + 172 + m, cy + 40), (cx + 178 + m, cy + 54)], fill=c1)
    tp.circle(cx + 138 + m * .6, cy + 26, 6, fill=TINTA)
    tp.line([(cx - 116, cy + 56), (cx - 150, cy + 66 + m)], 10, c1)
    for x in (cx - 70, cx - 30, cx + 40, cx + 80):
        tp.line([(x, cy + 58), (x + m, cy + 84)], 14, c2)
    guitar(tp, 400, 268, 0.4, 0, "criolla")
    tp.text(cx, 348, "QUIRQUINCHO", "arialblack", 26, TINTA)


SPEC = P.spec(
    161, "verde", "folk", ['SE HACÍA CON', 'UN ANIMAL', 'Y SUENA ASÍ'], 'charango', 'animal', '¡UN ARMADILLO!',
    fondos=[(None, 79), ('madera', 80), ('cuerdas', 84)],
    poses=[(None, 'señala'), ('animal', 'susto'), ('charango', 'explica'), ('madera', 'explica'), ('diez', 'festeja'), ('Escuchaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('charango', 'madera', 'LA CAJA ERA EL', 'CAPARAZÓN'), ('madera', 'cuerdas', 'HOY SE HACE', 'DE MADERA'), ('cuerdas', 'Escuchaste', 'TIENE 10 CUERDAS', 'DE A PARES')],
    preg=('Escuchaste', '¿Escuchaste uno', 'en vivo?'),
    lado='der', transicion='circulo', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
