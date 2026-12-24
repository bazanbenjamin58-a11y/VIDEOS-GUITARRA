"""358 El rey que volvió a prender la música."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=358, nombre='El rey que volvió a prender la música', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 72),
           texto='¡Un rey de veinticinco años reabrió el templo, y volvió a prender la música! Se llamaba Ezequías. Su papá había cerrado las puertas, y las lámparas estaban apagadas. En el primer mes, él abrió todo, y puso músicos con címbalos, arpas y liras. ¡Y cantaron todos juntos! ¿Qué volverías a prender vos?')


def dibujo(tp, w, h, t, ki):
    u = P.paso(t, TT, "x", dur=0.9)
    P.tit(tp, w, "¡ABIERTO!" if u > 0.6 else "CERRADO", (210, 140, 20) if u > 0.6 else (110, 120, 140))
    piedra = P.lerp3((120, 128, 146), (240, 218, 170), u)
    osc = P.lerp3((80, 86, 104), (206, 176, 120), u)
    tp.poly([(60, 128), (240, 82), (420, 128)], fill=osc, outline=TINTA, w=5)
    tp.rect(60, 126, 420, 148, fill=piedra, outline=TINTA, w=4)
    tp.rect(48, 338, 432, 358, fill=osc, outline=TINTA, w=4)
    tp.rect(154, 148, 326, 338, fill=P.lerp3((40, 44, 58), (255, 226, 140), u))
    for x in (72, 116, 336, 380):
        tp.rect(x, 148, x + 28, 338, fill=piedra, outline=TINTA, w=4)
        tp.line([(x + 9, 156), (x + 9, 332)], 3, osc)
        tp.line([(x + 19, 156), (x + 19, 332)], 3, osc)
    if u > 0.3:
        b = 4 * math.sin(t * 7)
        P.monigote(tp, 206, 334, 0.92, (206, 80, 60), pelo=(40, 28, 22), brazos=(60, 60 + 8 * b), boca=0.6, pant=(206, 80, 60))
        P.monigote(tp, 272, 334, 0.92, (70, 120, 190), pelo=(110, 60, 30), brazos=(60 + 8 * b, 60), boca=0.6, pant=(70, 120, 190))
        P.notas(tp, t, 172, 308, 232, 170, 4, AC, 0.6)
    a = 86 * (1 - u)
    for s in (-1, 1):
        x0 = 154 if s < 0 else 326
        if a > 6:
            tp.poly([(x0, 148), (x0 - s * a, 148 + 10 * u), (x0 - s * a, 338 + 8 * u), (x0, 338)], fill=(150, 92, 50), outline=TINTA, w=4)
            tp.circle(x0 - s * a * 0.82, 246, 6, fill=(255, 206, 80), outline=TINTA, w=2)
    for x in (40, 440):
        tp.rect(x - 5, 240, x + 5, 338, fill=(150, 92, 50), outline=TINTA, w=2)
        tp.rect(x - 13, 230, x + 13, 244, fill=(150, 92, 50), outline=TINTA, w=3)
        if u > 0.2:
            h = 34 * u + 4 * math.sin(t * 11 + x)
            tp.poly(P.suave([(x, 230 - h), (x + 11, 222), (x, 232), (x - 11, 222)]), fill=(255, 150, 40))
            tp.poly(P.suave([(x, 230 - h * 0.6), (x + 6, 226), (x, 232), (x - 6, 226)]), fill=(255, 226, 110))


SPEC = P.spec(
    358, "azul", "epica", ['CERRARON LAS', 'PUERTAS Y ÉL', 'PRENDIÓ TODO'], 'Se llamaba', 'musica', '¡A PRENDER!',
    fondos=[(None, 153), ('Su papa', 112), ('En el primer', 95)],
    poses=[(None, 'señala'), ('musica', 'susto'), ('Se llamaba', 'explica'), ('Su papa', 'susto'), ('Y cantaron', 'festeja'), ('Que volverias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Se llamaba', 'Su papa', 'EZEQUÍAS:', 'REY A LOS 25'), ('Su papa', 'En el primer', 'PUERTAS CERRADAS,', 'LÁMPARAS APAGADAS'), ('En el primer', 'Que volverias', 'CÍMBALOS, ARPAS', 'Y LIRAS')],
    preg=('Que volverias', '¿Qué volverías', 'a prender?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'el abrio'})
