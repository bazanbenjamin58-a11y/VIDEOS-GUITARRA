"""175 El pedal que nació por accidente."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=175, nombre='El pedal que nació por accidente', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 60),
           texto='Este pedal que parece hablar… ¡nació por accidente! Un ingeniero de Vox probaba una pieza para un amplificador, y cuando giró la perilla, sonó como una voz. Le pusieron un pedal, y nació el wah-wah. Y al principio, ¡se lo vendían a los trompetistas! ¿Lo usaste alguna vez?')


def dibujo(tp, w, h, t, ki):
    k = 0.5 + 0.5 * math.sin(t * 5)
    P.tit(tp, w, "UAAA" if k > 0.5 else "UUUU", AC)
    a = -0.28 + 0.42 * k
    tp.rect(60, 306, 420, 342, fill=(70, 66, 92), outline=(16, 12, 26), w=5, r=8)
    tp.poly([(225, 308), (255, 308), (248, 270), (232, 270)], fill=(120, 116, 146))

    def R(px, py):
        return (240 + px * math.cos(a) - py * math.sin(a), 258 + px * math.sin(a) + py * math.cos(a))
    tp.poly([R(-165, -14), R(165, -14), R(165, 16), R(-165, 16)], fill=(36, 34, 50), outline=(230, 225, 245), w=4)
    for i in range(13):
        tp.line([R(-150 + i * 25, -14), R(-150 + i * 25, 2)], 5, COLOR)
    r = 14 + 26 * k
    tp.ellipse(240 - 60, 150 - r, 240 + 60, 150 + r, fill=(210, 50, 80), outline=(255, 190, 210), w=6)
    for s in (-1, 1):
        for j in range(3):
            tp.arc(240 + s * 70, 150, 24 + j * 22 + 6 * k, -40 if s > 0 else 140, 40 if s > 0 else 220, 5, COLOR)


SPEC = P.spec(
    175, "violeta", "blues", ['ESTE PEDAL', 'NACIÓ POR', 'ACCIDENTE'], 'ingeniero', 'accidente', '¡DE CASUALIDAD!',
    fondos=[(None, 87), ('ingeniero', 96), ('trompetistas', 86)],
    poses=[(None, 'señala'), ('accidente', 'susto'), ('ingeniero', 'explica'), ('voz', 'festeja'), ('trompetistas', 'susto'), ('usaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('ingeniero', 'pusieron', 'PROBABA UNA PIEZA', 'DE UN AMPLI, 1966'), ('pusieron', 'principio', 'LE PUSO VOZ', 'A LA GUITARRA'), ('principio', 'usaste', 'ERA PARA', 'TROMPETISTAS')],
    preg=('usaste', '¿Lo usaste', 'alguna vez?'),
    lado='der', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
