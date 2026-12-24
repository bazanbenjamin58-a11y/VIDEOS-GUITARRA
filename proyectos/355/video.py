"""355 El salmo que no es de David."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=355, nombre='El salmo que no es de David', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 66),
           texto='¡Este salmo es de Moisés, no de David! Es el noventa, y muchos lo consideran el más antiguo de todos. Moisés vio pasar una generación entera por el desierto. Por eso escribió: enseñanos a contar nuestros días, para ganar sabiduría. ¡Contar los días, no las horas! ¿Vos qué hiciste hoy que valga?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SALMO 90", AC)
    c = (t * 0.3) % 1
    x, y = 122, 214
    for s in (-1, 1):
        tp.rect(x - 66, y + s * 118 - 10, x + 66, y + s * 118 + 10, fill=(180, 116, 60), outline=(24, 34, 28), w=4, r=5)
    tp.poly([(x - 52, y - 108), (x + 52, y - 108), (x + 50, y - 60), (x + 8, y), (x + 50, y + 60), (x + 52, y + 108), (x - 52, y + 108), (x - 50, y + 60), (x - 8, y), (x - 50, y - 60)], fill=(92, 128, 118), outline=(230, 240, 236), w=5)
    h = 74 * (1 - c)
    k = (y - 16 - h)
    a0 = 8 + 40 * min(1, (h + 6) / 62)
    if h > 4:
        tp.poly([(x - a0, k), (x + a0, k), (x + 7, y - 6), (x - 7, y - 6)], fill=(240, 196, 100))
    hh = 66 * c + 6
    tp.poly([(x - 45, y + 102), (x + 45, y + 102), (x + 12, y + 102 - hh), (x - 12, y + 102 - hh)], fill=(240, 196, 100))
    tp.line([(x + 1.5 * math.sin(t * 30), y - 6), (x, y + 100 - hh)], 4, (240, 196, 100))
    d = int(t * 3)
    for i in range(28):
        gx, gy = 218 + (i % 7) * 33, 96 + (i // 7) * 40
        lleno = i <= d % 28
        tp.rect(gx, gy, gx + 27, gy + 32, fill=(240, 236, 220) if not lleno else P.lerp3((255, 170, 90), (240, 236, 220), 0.15), outline=(24, 34, 28), w=3, r=4)
        if lleno:
            P.corazon(tp, gx + 13.5, gy + 15, 7, (206, 56, 60))
    tp.text(330, 292, "DÍA %d" % (1 + d % 28), "arialblack", 36, TIZA)
    tp.text(330, 330, "QUE CUENTE", "arialblack", 26, AC)


SPEC = P.spec(
    355, "pizarra", "folk", ['ESTE SALMO NO', 'ES DE DAVID:', 'ES DE MOISÉS'], 'Es el', 'Moises', '¡DE MOISÉS!',
    fondos=[(None, 94), ('Moises vio', 163), ('Por eso', 113)],
    poses=[(None, 'señala'), ('Moises', 'susto'), ('Es el', 'explica'), ('Moises vio', 'explica'), ('Contar los', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es el', 'Moises vio', 'SALMO 90: EL', 'MÁS ANTIGUO'), ('Moises vio', 'Por eso', 'CUARENTA AÑOS', 'EN EL DESIERTO'), ('Por eso', 'Vos', 'ENSEÑANOS A CONTAR', 'NUESTROS DÍAS')],
    preg=('Vos', '¿Qué hiciste hoy', 'que valga?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
