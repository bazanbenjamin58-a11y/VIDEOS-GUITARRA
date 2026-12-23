"""223 Le robaron la guitarra y apareció en una zanja."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=223, nombre='Le robaron la guitarra y apareció en una zanja', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 58),
           texto='¡Le robaron la guitarra, y apareció en una zanja! A Rory Gallagher, el irlandés del blues, le sacaron su Strat del sesenta y uno. Días después la encontraron tirada, bajo la lluvia. La pintura se le fue saliendo con los años, y él la dejó así. ¡Quedó única! ¿Vos la hubieras pintado?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "BAJO LA LLUVIA", COLOR)
    for j, (x, y, r) in enumerate(((150, 122, 26), (194, 114, 33), (240, 122, 28), (322, 120, 22), (356, 113, 28), (390, 122, 21))):
        tp.circle(x + 6 * math.sin(t), y, r, fill=(92, 104, 128))
    for i in range(34):
        x = 30 + (i * 67) % 424
        u = (t * 1.7 + i * 0.37) % 1
        y = 136 + 204 * u
        tp.line([(x, y), (x - 6, y + 20)], 3, (120, 200, 250))
    tp.poly([(20, 362), (20, 300), (90, 322), (240, 336), (390, 320), (460, 296), (460, 362)], fill=(54, 84, 52))
    T = guitar(tp, 176, 270, 0.62, 72, "electrica")
    for a, b, r in ((-40, 60, 26), (46, 70, 22), (-60, -70, 18), (30, 100, 18), (-70, 20, 14)):
        tp.poly(T([(a + r * (1 + 0.25 * math.sin(i * 2.1 + a)) * math.cos(i * math.pi / 6), b + r * (1 + 0.25 * math.cos(i * 1.7 + b)) * math.sin(i * math.pi / 6)) for i in range(12)]), fill=(206, 158, 100))
    for i in range(6):
        u = (t * 0.6 + i / 6) % 1
        f = P.giro(120 + i * 22 + 16 * math.sin(u * 7 + i), 236 + 100 * u, 1 - u * 0.5, 300 * u + i * 50)
        tp.poly([f(-8, -5), f(7, -7), f(9, 5), f(-5, 8)], fill=(214, 40, 57))
    for i in range(16):
        x = 26 + i * 29
        a = 5 * math.sin(t * 3 + i)
        for d in (-7, 0, 7):
            tp.line([(x + d, 364), (x + d * 1.7 + a, 336 - (i * 13) % 14)], 4, (96, 150, 76) if d else (70, 118, 58))
    for i in range(4):
        u = (t * 1.3 + i * 0.25) % 1
        tp.ellipse(300 + i * 34 - 16 * u, 346 - 5 * u, 300 + i * 34 + 16 * u, 346 + 5 * u, outline=(150, 210, 250), w=2)


SPEC = P.spec(
    223, "cian", "blues", ['SE LA ROBARON', 'Y APARECIÓ EN', 'UNA ZANJA'], 'Rory', 'zanja', '¡EN UNA ZANJA!',
    fondos=[(None, 106), ('pintura', 96), ('unica', 103)],
    poses=[(None, 'señala'), ('zanja', 'susto'), ('Rory', 'explica'), ('Dias', 'susto'), ('pintura', 'explica'), ('unica', 'festeja'), ('hubieras', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Rory', 'Dias', 'RORY GALLAGHER', 'SU STRAT DEL 61'), ('Dias', 'pintura', 'TIRADA', 'BAJO LA LLUVIA'), ('pintura', 'hubieras', 'PERDIÓ LA PINTURA', 'Y QUEDÓ ÚNICA')],
    preg=('hubieras', '¿Vos la', 'hubieras pintado?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
