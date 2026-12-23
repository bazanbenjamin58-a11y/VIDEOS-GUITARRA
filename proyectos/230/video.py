"""230 El himno que salió mirando la tele."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=230, nombre='El himno que salió mirando la tele', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 60),
           texto='¡Este himno salió mirando la tele! Peter Buck, de R.E.M., se había comprado una mandolina, y practicaba en el sillón mientras grababa todo. Al otro día escuchó la cinta, y entre un montón de pruebas estaba el riff de Losing My Religion. ¿Vos tocás mirando la tele?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "GRABANDO…", COLOR)
    if int(t * 2) % 2 == 0:
        tp.circle(64, 46, 12, fill=(255, 60, 70))
    for s in (-1, 1):
        tp.line([(316, 126), (316 + s * 42, 84)], 5, (180, 176, 200))
        tp.circle(316 + s * 42, 84, 6, fill=(180, 176, 200))
    tp.rect(204, 126, 440, 304, fill=(150, 92, 56), outline=(60, 34, 22), w=5, r=16)
    tp.rect(220, 140, 380, 290, fill=(30, 40, 60), outline=(60, 34, 22), w=4, r=20)
    i = int(t * 1.2) % 3
    c = ((90, 190, 230), (250, 150, 90), (140, 220, 130))[i]
    tp.rect(228, 148, 372, 282, fill=c, r=16)
    if i == 0:
        tp.circle(300 + 40 * math.sin(t * 3), 226 - 40 * abs(math.sin(t * 5)), 17, fill=WHITE, outline=(40, 40, 60), w=4)
        tp.line([(240, 256), (360, 256)], 6, (50, 130, 70))
    elif i == 1:
        P.carita(tp, 300, 216, 40, (255, 224, 120), 0.8)
    else:
        P.corazon(tp, 300, 214, 34 + 5 * math.sin(t * 8), (230, 60, 90))
    for y in (166, 206):
        tp.circle(410, y, 13, fill=(236, 214, 170), outline=(60, 34, 22), w=3)
        tp.line([(410, y), (410 + 9 * math.cos(t + y), y + 9 * math.sin(t + y))], 4, (60, 34, 22))
    for j in range(4):
        tp.line([(396, 240 + j * 12), (424, 240 + j * 12)], 4, (60, 34, 22))
    for x in (236, 408):
        tp.line([(x, 304), (x - 8, 334)], 9, (60, 34, 22))
    f = P.giro(108, 254, 1.18, 22 + 3 * math.sin(t * 9))
    pts = [f(46 * math.sin(a) * (1 - 0.42 * (math.cos(a) > 0) * math.cos(a)), 12 - 56 * math.cos(a)) for a in [i_ * math.pi / 16 for i_ in range(33)]]
    tp.poly([f(-7, -40), f(-7, -104), f(7, -104), f(7, -40)], fill=(96, 58, 34), outline=WHITE, w=3)
    tp.poly([f(-14, -102), f(-10, -132), f(10, -132), f(14, -102)], fill=(96, 58, 34), outline=WHITE, w=3)
    tp.poly(pts, fill=(222, 146, 72), outline=WHITE, w=4)
    tp.circle(*f(0, 4), 13, fill=(50, 30, 20))
    for d in (-6, -2, 2, 6):
        tp.line([f(d, -100), f(d, 48)], 1.6, (240, 240, 240))


SPEC = P.spec(
    230, "violeta", "folk", ['ESTE HIMNO SALIÓ', 'MIRANDO', 'LA TELE'], 'Peter', 'tele', '¡MIRANDO TELE!',
    fondos=[(None, 120), ('otro dia', 87), ('Losing', 104)],
    poses=[(None, 'señala'), ('tele', 'susto'), ('Peter', 'explica'), ('otro dia', 'explica'), ('Losing', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Peter', 'otro dia', 'PETER BUCK', 'Y SU MANDOLINA NUEVA'), ('otro dia', 'Losing', 'ESCUCHÓ LA CINTA', 'Y AHÍ ESTABA'), ('Losing', 'Vos', 'LOSING MY', 'RELIGION')],
    preg=('Vos', '¿Vos tocás', 'mirando la tele?'),
    lado='izq', transicion='persiana', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
