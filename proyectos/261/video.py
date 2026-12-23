"""261 Inventó el karaoke y nunca lo patentó."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=261, nombre='Inventó el karaoke y nunca lo patentó', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 60),
           texto='¡Inventó el karaoke, y nunca lo patentó! Daisuke Inoue era un músico japonés que acompañaba a los que cantaban en los bares. Un día no pudo ir, y dejó la música grabada. Karaoke quiere decir orquesta vacía. ¡Y después lo copió todo el planeta! ¿Qué tema cantás siempre?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ORQUESTA VACÍA", AC, m=39)
    tp.rect(56, 88, 446, 262, fill=(30, 26, 60), outline=TINTA, w=7, r=12)
    for i in range(7):
        a = 90 + i * 54
        h_ = 26 + 40 * abs(math.sin(t * 3 + i * 1.1))
        tp.rect(a - 15, 166 - h_, a + 15, 166, fill=((255, 100, 120), (255, 190, 80), (120, 210, 255))[i % 3], r=4)
    u = (t * 0.5) % 1
    s = "LA LA LA LA"
    tp.text(251, 212, s, "arialblack", 42, (236, 232, 250))
    x0, x1 = 104, 398
    pos = x0 + (x1 - x0) * u
    for i, ch in enumerate(("LA", "LA", "LA", "LA")):
        cx = 139 + i * 75
        if cx < pos + 10:
            tp.text(cx, 212, ch, "arialblack", 42, (255, 214, 70))
    j = min(3, int(u * 4))
    v_ = (u * 4) % 1
    bx = 139 + 75 * (j + v_)
    tp.circle(min(bx, 430), 180 - 26 * abs(math.sin(math.pi * v_)), 10, fill=(255, 90, 90), outline=WHITE, w=3)
    f = P.giro(250, 316, 1.15, 64 + 5 * math.sin(t * 5))
    tp.poly([f(-11, -8), f(11, -8), f(7, 92), f(-7, 92)], fill=(44, 44, 56), outline=TINTA, w=4)
    tp.circle(*f(0, -26), 28, fill=(196, 200, 212), outline=TINTA, w=4)
    for d in (-12, 0, 12):
        tp.line([f(d, -48 + abs(d) * 0.4), f(d, -8)], 2.4, (120, 126, 140))
        tp.line([f(-22, -26 + d), f(22, -26 + d)], 2.4, (120, 126, 140))
    tp.rect(*f(-14, -8), *f(14, 2), fill=(200, 44, 50)) if False else tp.line([f(-13, -2), f(13, -2)], 9, (210, 60, 60))
    P.notas(tp, t, 320, 440, 346, 280, 3, AC, 0.75)


SPEC = P.spec(
    261, "rojo", "pop", ['INVENTÓ EL', 'KARAOKE Y NO', 'LO PATENTÓ'], 'Daisuke', 'patento', '¡NO LO PATENTÓ!',
    fondos=[(None, 119), ('bares', 102), ('planeta', 128)],
    poses=[(None, 'señala'), ('patento', 'susto'), ('Daisuke', 'explica'), ('grabada', 'explica'), ('vacia', 'festeja'), ('planeta', 'festeja'), ('cantas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Daisuke', 'quiere', 'UN DÍA NO PUDO IR', 'Y DEJÓ LA CINTA'), ('quiere', 'planeta', 'KARAOKE: ORQUESTA', 'VACÍA'), ('planeta', 'cantas', 'LO COPIÓ', 'TODO EL PLANETA')],
    preg=('cantas', '¿Qué tema', 'cantás siempre?'),
    lado='izq', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
