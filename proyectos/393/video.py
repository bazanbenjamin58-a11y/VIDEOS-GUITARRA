"""393 El riff que nació medio dormido."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=393, nombre='El riff que nació medio dormido', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 68),
           texto='¡El riff más famoso de los Rolling Stones nació medio dormido! Keith Richards guardaba un grabador al lado de la cama. A la mañana siguiente, la cinta estaba terminada. La rebobinó, y ahí estaba el riff de Satisfaction… ¡y después, sus ronquidos! ¿Vos grabás tus ideas?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "GRABADO EN LA CAMA", AC, m=38)
    B, pared = (34, 22, 30), (66, 58, 112)
    tp.rect(28, 78, 452, 362, fill=pared)
    tp.rect(28, 326, 452, 362, fill=(120, 80, 52))
    tp.rect(50, 92, 130, 162, fill=(24, 30, 66), outline=(236, 226, 206), w=5)
    tp.circle(94, 122, 16, fill=(255, 240, 190))
    tp.circle(102, 116, 14, fill=(24, 30, 66))
    r = 3 * math.sin(t * 2.2)
    tp.rect(34, 206, 52, 348, fill=(104, 62, 38), outline=B, w=4, r=5)
    tp.rect(272, 272, 288, 348, fill=(104, 62, 38), outline=B, w=4, r=5)
    tp.rect(44, 296, 284, 334, fill=(236, 230, 244), outline=B, w=4, r=8)
    tp.rect(54, 262, 136, 302, fill=WHITE, outline=B, w=4, r=15)
    tp.circle(106, 256, 27, fill=(238, 190, 152), outline=B, w=4)
    tp.poly(P.suave([(78, 262), (76, 240), (92, 224), (116, 224), (134, 238), (118, 240), (100, 238), (88, 252)]), fill=(44, 32, 30))
    for x in (100, 120):
        tp.line([(x - 6, 256), (x, 260), (x + 6, 256)], 3, B)
    tp.ellipse(106, 266, 117, 266 + 8 + 2 * math.sin(t * 2.2), fill=(120, 40, 44))
    tp.poly(P.suave([(112, 304), (126, 282 - r), (170, 258 - r), (230, 262 - r), (276, 284), (284, 304), (276, 330), (124, 330)]), fill=(214, 74, 50), outline=B, w=4)
    tp.rect(306, 286, 440, 350, fill=(140, 90, 56), outline=B, w=4, r=4)
    tp.circle(373, 318, 6, fill=(240, 200, 90))
    tp.rect(312, 212, 434, 288, fill=(208, 212, 222), outline=B, w=4, r=9)
    tp.rect(324, 222, 422, 264, fill=(48, 50, 66), r=7)
    for x in (349, 397):
        tp.circle(x, 243, 16, fill=WHITE)
        for j in range(3):
            q = t * 4 + j * 2.094
            tp.line([(x, 243), (x + 13 * math.cos(q), 243 + 13 * math.sin(q))], 4, (48, 50, 66))
    for j in range(4):
        tp.rect(326 + j * 21, 270, 342 + j * 21, 280, fill=(226, 60, 50) if j == 0 else (110, 116, 132), r=2)
    tp.circle(416, 275, 5, fill=(255, 60, 50) if t % 1 < 0.5 else (120, 40, 40))
    riff = t % 4.6 < 2.5
    for j in range(3):
        u = (t * 0.4 + j / 3) % 1
        c = P.lerp3(WHITE, pared, max(0, u * 1.7 - 0.7))
        tp.text(140 + 46 * u + 8 * math.sin(u * 9), 232 - 112 * u, "Z", "arialblack", 16 + 20 * u, c)
        if not riff:
            tp.text(352 + 50 * u + 8 * math.sin(u * 9), 200 - 92 * u, "Z", "arialblack", 16 + 20 * u, P.lerp3((255, 204, 90), pared, max(0, u * 1.7 - 0.7)))
    if riff:
        P.notas(tp, t * 1.4, 326, 426, 196, 116, 3, (255, 204, 90), 0.85)


SPEC = P.spec(
    393, "naranja", "rock", ['ESTE RIFF NACIÓ', 'MIENTRAS ÉL', '¡DORMÍA!'], 'Keith', 'dormido', '¡DORMIDO!',
    fondos=[(None, 120), ('siguiente', 114), ('Satisfaction', 103)],
    poses=[(None, 'señala'), ('dormido', 'susto'), ('Keith', 'explica'), ('siguiente', 'explica'), ('Satisfaction', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Keith', 'siguiente', 'UN GRABADOR AL LADO', 'DE LA CAMA'), ('siguiente', 'Satisfaction', 'LA CINTA ESTABA', 'TERMINADA'), ('Satisfaction', 'Vos', 'PRIMERO, EL RIFF.', 'DESPUÉS, RONQUIDOS')],
    preg=('Vos', '¿Grabás', 'tus ideas?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
