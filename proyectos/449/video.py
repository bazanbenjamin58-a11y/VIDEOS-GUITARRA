"""449 El que compone con la mirada."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=449, nombre='El que compone con la mirada', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 66),
           texto='¡Compone música moviendo solamente los ojos! Jason Becker era uno de los guitarristas más rápidos del mundo. A los veinte años, una enfermedad, la ELA, lo dejó sin poder moverse ni hablar. Su papá inventó un tablero para leerle la mirada… ¡y sigue haciendo discos! ¿Conocías su historia?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "NOTA POR NOTA", AC, m=41)
    B = (10, 14, 24)
    celdas = ("DO", "RE", "MI", "FA", "SOL", "LA")
    orden = (4, 1, 5, 2, 0, 3)
    s = int(t / 0.75)
    f = (t / 0.75) % 1
    sel, ant = orden[s % 6], orden[(s - 1) % 6]
    pos = lambda k: (112 + (k % 3) * 128, 218 + (k // 3) * 58)
    e = smooth(min(1, f / 0.35))
    p0, p1 = pos(ant), pos(sel)
    mx, my = p0[0] + (p1[0] - p0[0]) * e, p0[1] + (p1[1] - p0[1]) * e
    tp.rect(34, 82, 446, 180, fill=(26, 40, 66), outline=(60, 110, 160), w=3, r=14)
    par = max(0, 1 - abs((t % 2.7) - 2.5) / 0.1)
    for x in (156, 324):
        ap = 34 * (1 - 0.92 * par)
        pts = [(x - 56 + i * 11.2, 131 - ap * math.sin(math.pi * i / 10)) for i in range(11)] + [(x + 56 - i * 11.2, 131 + ap * math.sin(math.pi * i / 10)) for i in range(1, 10)]
        tp.poly(pts, fill=WHITE, outline=B, w=5)
        if par < 0.5:
            dx, dy = (mx - 240) * 0.17, 3 + (my - 218) * 0.13
            tp.circle(x + dx, 131 + dy, 19, fill=(60, 140, 200), outline=B, w=3)
            tp.circle(x + dx, 131 + dy, 9, fill=B)
            tp.circle(x + dx + 6, 125 + dy, 4, fill=WHITE)
        tp.line([(x - 54, 92 + 4 * par), (x + 46 if x < 240 else x + 54, 88 + 4 * par)] if x > 240 else [(x - 54, 88 + 4 * par), (x + 54, 92 + 4 * par)], 9, (150, 104, 60))
    for k in range(6):
        x, y = pos(k)
        on = k == sel and f > 0.35
        tp.rect(x - 58, y - 25, x + 58, y + 25, fill=AC if on else (222, 236, 246), outline=B, w=4, r=9)
        tp.text(x, y, celdas[k], "arialblack", 25, B if on else (40, 66, 100))
    tp.circle(mx, my + 18, 5, fill=(255, 90, 90))
    tp.circle(mx, my + 18, 11 + 2 * math.sin(t * 8), outline=(255, 90, 90), w=3)
    tp.rect(34, 312, 446, 360, fill=(250, 248, 240), outline=B, w=4, r=8)
    for i in range(5):
        tp.line([(44, 322 + i * 7), (436, 322 + i * 7)], 1.6, (150, 160, 176))
    n = min(9, s % 11)
    for i in range(n):
        k = orden[(s - n + i + 1) % 6] if i < n - 1 or f > 0.4 else None
        if k is None:
            continue
        x, y = 66 + i * 42, 352 - k * 4.6
        tp.ellipse(x - 7, y - 5, x + 7, y + 5, fill=B)
        tp.line([(x + 6, y), (x + 6, y - 22)], 3, B)


SPEC = P.spec(
    449, "cian", "blues", ['COMPONE MÚSICA', 'MOVIENDO SOLO', 'LOS OJOS'], 'Jason', 'ojos', '¡CON LOS OJOS!',
    fondos=[(None, 113), ('enfermedad', 101), ('tablero', 87)],
    poses=[(None, 'señala'), ('ojos', 'susto'), ('Jason', 'explica'), ('enfermedad', 'explica'), ('discos', 'festeja'), ('Conocias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Jason', 'enfermedad', 'JASON BECKER,', 'GUITARRISTA VIRTUOSO'), ('enfermedad', 'tablero', 'ELA: NO PUEDE', 'MOVERSE NI HABLAR'), ('tablero', 'Conocias', 'SU PAPÁ INVENTÓ', 'UN TABLERO')],
    preg=('Conocias', '¿Conocías', 'su historia?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
