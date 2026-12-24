"""425 El órgano que toca una cueva."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=425, nombre='El órgano que toca una cueva', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 66),
           texto='¡Hay un órgano que no tiene tubos: toca una cueva entera! Está en Luray, Estados Unidos. Leland Sprinkle, un matemático, visitó las cavernas con su hijo, y escuchó una estalactita sonar. Eligió y pulió las mejores, y les puso martillitos de goma. ¡La cueva canta! ¿Te animás a entrar?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡TOCA LA CUEVA!", AC, m=40)
    B, roca = (26, 30, 44), (104, 92, 118)
    tp.rect(44, 82, 450, 362, fill=(44, 42, 70))
    tp.poly(P.suave([(44, 300), (110, 262), (190, 288), (250, 266), (330, 292), (400, 262), (450, 296), (450, 362), (44, 362)], 1), fill=(66, 58, 90))
    L = (64, 104, 84, 128, 72, 112, 92)
    act = int(t * 3.2) % 7
    f = (t * 3.2) % 1
    orden = (0, 3, 1, 5, 2, 6, 4)
    act = orden[act]
    for i in range(7):
        x = 74 + i * 57
        on = i == act
        c = P.lerp3((214, 190, 168), (255, 226, 120), max(0, 1 - f * 1.2) if on else 0)
        m = 2.4 * math.sin(t * 60) * max(0, 1 - f * 2) if on else 0
        y1 = 82 + L[i]
        tp.poly([(x - 22, 82), (x + 22, 82), (x + 11 + m, 82 + L[i] * 0.55), (x + m, y1), (x - 11 + m, 82 + L[i] * 0.55)], fill=c, outline=B, w=4)
        tp.line([(x - 9, 88), (x - 4 + m, 82 + L[i] * 0.6)], 4, P.lerp3(c, WHITE, 0.5))
        k = max(0, 1 - f * 4) if on else 0
        hx = x + 31 - 12 * k
        yy = 82 + L[i] * 0.52
        tp.line([(x + 36, yy - 22), (hx, yy)], 4, (206, 212, 222))
        tp.rect(hx - 7, yy - 6, hx + 7, yy + 7, fill=(226, 70, 60), outline=B, w=3, r=3)
        if on:
            for r in (0, 1):
                tp.arc(x + m, y1, 10 + 26 * f + r * 9, 30, 150, 4, P.lerp3((255, 226, 120), (44, 42, 70), f))
            if f < 0.8:
                P.nota(tp, x + 10, y1 + 38 + 20 * f, 0.7 * (1 - f * 0.6), (255, 226, 120))
    tp.poly([(44, 82), (450, 82), (450, 92), (420, 98), (360, 90), (300, 100), (240, 90), (170, 100), (110, 90), (60, 100), (44, 92)], fill=roca, outline=None)
    tp.rect(160, 270, 336, 354, fill=(150, 96, 54), outline=B, w=5, r=6)
    P.teclado(tp, 172, 296, 324, 316, 14, ((act * 2 + 1) % 14,), (255, 214, 90), B)
    P.teclado(tp, 172, 320, 324, 340, 14, ((act * 3 + 2) % 14,), (255, 214, 90), B)
    for j in range(6):
        tp.circle(184 + j * 26, 283, 5, fill=(250, 246, 236), outline=B, w=2)
    P.monigote(tp, 248, 360, 0.92, (60, 120, 200), brazos=(128 + 12 * math.sin(t * 11), 128 - 12 * math.sin(t * 11)), espalda=True)
    for x, s in ((86, 1.0), (404, 0.86)):
        tp.poly([(x - 22 * s, 362), (x, 362 - 66 * s), (x + 22 * s, 362)], fill=(170, 150, 150), outline=B, w=4)


SPEC = P.spec(
    425, "turquesa", "epica", ['ESTE ÓRGANO NO', 'TIENE TUBOS:', '¡TOCA UNA CUEVA!'], 'Luray', 'cueva', '¡UNA CUEVA!',
    fondos=[(None, 122), ('escucho', 133), ('martillitos', 108)],
    poses=[(None, 'señala'), ('cueva', 'susto'), ('Luray', 'explica'), ('escucho', 'explica'), ('martillitos', 'festeja'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Luray', 'escucho', 'LO INVENTÓ UN', 'MATEMÁTICO'), ('escucho', 'martillitos', 'ELIGIÓ Y PULIÓ LAS', 'MEJORES PIEDRAS'), ('martillitos', 'Te animas', 'MARTILLITOS DE GOMA', 'LAS HACEN SONAR')],
    preg=('Te animas', '¿Te animás', 'a entrar?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
