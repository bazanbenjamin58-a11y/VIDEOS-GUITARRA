"""421 La ruta que toca música… desafinada."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=421, nombre='La ruta que toca música… desafinada', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡En California hay una ruta que toca música con las ruedas! Según la distancia entre ranuras, cambia la nota: al pasar, suena la obertura de Guillermo Tell. Pero los que la hicieron midieron mal las ranuras… ¡y suena desafinada! Todos van a escucharla. ¿La recorrerías con la ventanilla baja?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "RUTA DESAFINADA", AC, m=40)
    B = (26, 32, 50)
    tp.rect(28, 80, 452, 362, fill=(255, 222, 170))
    tp.circle(120, 150, 32, fill=(255, 246, 210))
    s = t * 190
    M = lambda y, a, f, v, c: tp.poly([(28, 300)] + [(28 + i * 10.6, y - a * abs(math.sin((i * 10.6 + s * v) * f))) for i in range(41)] + [(452, 300)], fill=c)
    M(230, 62, 0.012, 0.10, (232, 158, 112))
    M(256, 40, 0.017, 0.22, (206, 118, 84))
    tp.rect(28, 256, 452, 362, fill=(226, 176, 112))
    for i in range(3):
        x = 28 + (i * 190 - s * 0.6) % 570 - 60
        if 46 < x < 430:
            tp.line([(x, 268), (x, 222)], 14, (70, 140, 80))
            tp.line([(x - 15, 236), (x - 15, 250), (x, 250)], 9, (70, 140, 80))
            tp.line([(x + 15, 230), (x + 15, 244), (x, 244)], 9, (70, 140, 80))
    tp.rect(28, 276, 452, 356, fill=(78, 82, 98))
    tp.line([(28, 280), (452, 280)], 4, (240, 240, 232))
    tp.line([(28, 352), (452, 352)], 4, (240, 240, 232))
    x = -(s % 424)
    k = 0
    while x < 452:
        g = (11, 17, 23, 14, 20, 9)[k % 6]
        for j in range(int(70 / g) + 1):
            xx = x + j * g
            if 32 < xx < 448:
                tp.line([(xx, 318), (xx - 0, 348)], 3.4, (168, 174, 192))
        x += 70.67
        k += 1
    b = 1.8 * math.sin(t * 34)
    y = 300 + b
    tp.poly(P.suave([(132, y + 20), (126, y - 10), (156, y - 24), (182, y - 28), (206, y - 62), (290, y - 62), (318, y - 28), (362, y - 20), (372, y + 4), (368, y + 20)]), fill=(222, 56, 60), outline=B, w=5)
    tp.poly([(198, y - 30), (214, y - 54), (246, y - 54), (246, y - 30)], fill=(176, 220, 246), outline=B, w=4)
    tp.poly([(256, y - 30), (256, y - 54), (284, y - 54), (304, y - 30)], fill=(176, 220, 246), outline=B, w=4)
    tp.circle(278, y - 38, 10, fill=(240, 194, 156))
    tp.circle(360, y - 6, 8, fill=(255, 238, 160), outline=B, w=3)
    for x in (178, 322):
        tp.circle(x, 324, 23, fill=(40, 42, 54), outline=B, w=3)
        tp.circle(x, 324, 11, fill=(214, 220, 230))
        for j in range(3):
            q = t * 15 + j * 2.094
            tp.line([(x, 324), (x + 10 * math.cos(q), 324 + 10 * math.sin(q))], 3, (90, 96, 112))
    for j in range(4):
        u = (t * 0.62 + j / 4) % 1
        x, y = 156 - 104 * u + 6 * math.sin(u * 12 + j), 300 - 186 * u
        e = min(1, u * 5, (1 - u) * 5) * 0.85
        mal = j % 2
        if e > 0.1 and x > 44:
            P.nota(tp, x, y, e, (222, 56, 60) if mal else (30, 90, 200))
            if mal:
                tp.text(x + 28 * e, y - 40 * e, "#?!"[int(t * 5 + j) % 3], "arialblack", 21 * e, (222, 56, 60))
    tp.rect(306, 92, 442, 132, fill=(40, 130, 90), outline=WHITE, w=4, r=7)
    tp.text(374, 112, "PISÁ LA NOTA", "arialblack", 14.5, WHITE)


SPEC = P.spec(
    421, "azul", "folk", ['ESTA RUTA TOCA', 'MÚSICA CON LAS', 'RUEDAS DEL AUTO'], 'distancia', 'ruedas', '¡CANTA SOLA!',
    fondos=[(None, 106), ('Guillermo', 94), ('midieron', 130)],
    poses=[(None, 'señala'), ('ruedas', 'susto'), ('distancia', 'explica'), ('Guillermo', 'festeja'), ('midieron', 'explica'), ('recorrerias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('distancia', 'Guillermo', 'LAS RANURAS DEL', 'ASFALTO DAN LA NOTA'), ('Guillermo', 'midieron', 'SUENA LA OBERTURA DE', 'GUILLERMO TELL'), ('midieron', 'recorrerias', 'MIDIERON MAL:', '¡DESAFINADA!')],
    preg=('recorrerias', '¿La', 'recorrerías?'),
    lado='der', transicion='circulo', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
