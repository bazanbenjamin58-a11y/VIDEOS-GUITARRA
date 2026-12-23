"""220 El baterista que creó el Marshall."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=220, nombre='El baterista que creó el Marshall', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 60),
           texto='El creador del Marshall… ¡era baterista! Jim Marshall daba clases de batería, y en mil novecientos sesenta abrió un local de música en Londres. Los guitarristas le pedían un equipo que sonara más fuerte. Entonces estudió un Fender, y armó el suyo. ¡Nació el sonido del rock! ¿Vos tocaste con uno?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "JIM MARSHALL", COLOR)
    u = (t * 2.2) % 1
    g = max(0, 1 - u * 3)
    tp.line([(52, 350), (52, 150)], 5, (150, 150, 160))
    tp.ellipse(18, 138 + 5 * g, 104, 156 - 5 * g, fill=(240, 200, 90), outline=(120, 90, 30), w=3)
    tp.circle(138, 278, 74, fill=(200, 44, 50), outline=WHITE, w=5)
    tp.circle(138, 278, 60 + 3 * g, fill=(245, 240, 228))
    tp.text(138, 280, "J.M.", "arialblack", 36, (40, 34, 30))
    tp.rect(96, 176 + 3 * g, 186, 212, fill=(200, 44, 50), outline=WHITE, w=4, r=6)
    tp.rect(92, 170 + 3 * g, 190, 182 + 3 * g, fill=(235, 235, 240), r=5)
    for s, x in ((0, 112), (0.5, 170)):
        v = (t * 2.2 + s) % 1
        h = 66 * abs(math.cos(math.pi * v))
        tp.line([(x, 168 - 4), (x + (40 if s else -34), 168 - 26 - h)], 8, (226, 180, 116))
    for i in range(2):
        y = 212 + i * 74
        tp.rect(300, y, 446, y + 70, fill=(22, 22, 26), outline=(214, 176, 90), w=5, r=6)
        for a in (337, 409):
            tp.circle(a, y + 35, 25 + 3 * g, fill=(52, 50, 56), outline=(100, 96, 104), w=3)
            tp.circle(a, y + 35, 9 + 2 * g, fill=(24, 24, 28))
    tp.rect(300, 152, 446, 208, fill=(22, 22, 26), outline=(214, 176, 90), w=5, r=6)
    tp.rect(312, 180, 434, 200, fill=(214, 176, 90), r=3)
    for i in range(6):
        tp.circle(324 + i * 20, 190, 6.5, fill=(30, 26, 22))
    for j in range(3):
        v = (t * 1.4 + j / 3) % 1
        tp.arc(300, 250, 18 + 62 * v, 145, 215, 6 * (1 - v) + 1, COLOR)


SPEC = P.spec(
    220, "oro", "rock", ['EL CREADOR DEL', 'MARSHALL ERA', 'BATERISTA'], 'Jim', 'baterista', '¡BATERISTA!',
    fondos=[(None, 86), ('abrio', 96), ('sonido', 103)],
    poses=[(None, 'señala'), ('baterista', 'susto'), ('Jim', 'explica'), ('guitarristas', 'explica'), ('sonido', 'festeja'), ('tocaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Jim', 'guitarristas', 'DABA CLASES DE', 'BATERÍA'), ('guitarristas', 'sonido', 'LE PEDÍAN', 'MÁS VOLUMEN'), ('sonido', 'tocaste', 'ASÍ NACIÓ', 'EL MARSHALL')],
    preg=('tocaste', '¿Vos tocaste', 'con uno?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
