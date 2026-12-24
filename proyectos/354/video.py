"""354 El salmo que es una canción de casamiento."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=354, nombre='El salmo que es una canción de casamiento', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 66),
           texto='¡Hay un salmo que es una canción de casamiento! Es el cuarenta y cinco, y el título dice: Canción de amores. Se escribió para la boda de un rey. Arranca así: mi lengua es pluma de escritor veloz. ¡Al autor le salían las palabras a borbotones! ¿Qué tema sonó en tu casamiento?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CANCIÓN DE AMORES", AC)
    tp.rect(66, 108, 254, 326, fill=(252, 246, 230), outline=(196, 160, 110), w=3)
    P.rollo(tp, 52, 100, 268, 334, [], TINTA, 20)
    n = (t * 7) % 34
    px, py = 84, 148
    for i in range(6):
        k = max(0, min(1, (n - i * 5) / 5))
        y = 148 + i * 28
        if k > 0:
            L = 150 - (i * 41) % 44
            tp.line([(84 + j * 4, y + 3 * math.sin(j * 1.3 + i)) for j in range(max(2, int(L * k / 4)))], 4, (130, 70, 50))
            px, py = 84 + L * k, y
    tp.poly([(px, py), (px + 10, py - 26), (px + 18, py - 20)], fill=TINTA)
    tp.poly(P.suave([(px + 12, py - 22), (px + 22, py - 62), (px + 54, py - 96), (px + 60, py - 74), (px + 46, py - 40), (px + 20, py - 18)]), fill=(250, 246, 240), outline=TINTA, w=3)
    tp.line([(px + 14, py - 22), (px + 52, py - 86)], 3, (170, 150, 140))
    g = 0.5 + 0.5 * math.sin(t * 1.7)
    for s in (-1, 1):
        x = 366 + s * (20 + 7 * g)
        tp.circle(x, 178, 41, outline=TINTA, w=17)
        tp.circle(x, 178, 38, outline=(236, 180, 60), w=11)
    x = 366 + 27
    tp.poly([(x - 10, 140), (x + 10, 140), (x + 21, 122), (x + 12, 110), (x - 12, 110), (x - 21, 122)], fill=(150, 220, 246), outline=TINTA, w=3)
    P.monigote(tp, 336, 350, 0.92, (60, 60, 90), pelo=(40, 28, 22), brazos=(30, 60), pant=(60, 60, 90))
    tp.poly([(366, 352), (390, 288), (414, 288), (438, 352)], fill=WHITE, outline=TINTA, w=3)
    P.monigote(tp, 402, 350, 0.92, WHITE, pelo=(110, 56, 30), brazos=(60, 30), pant=WHITE)
    tp.poly([(324, 232), (326, 218), (333, 226), (340, 214), (346, 226), (353, 218), (354, 234)], fill=(255, 206, 70), outline=TINTA, w=2)
    P.corazon(tp, 368, 246 + 3 * math.sin(t * 5), 10, (206, 56, 60))


SPEC = P.spec(
    354, "lacre", "vals", ['UN SALMO QUE ES', 'CANCIÓN DE', 'CASAMIENTO'], 'Es el', 'casamiento', '¡DE BODA!',
    fondos=[(None, 95), ('Se escribio', 164), ('Al autor', 107)],
    poses=[(None, 'señala'), ('casamiento', 'susto'), ('Es el', 'explica'), ('Se escribio', 'explica'), ('Al autor', 'festeja'), ('Que tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es el', 'Se escribio', 'SALMO 45:', 'CANCIÓN DE AMORES'), ('Se escribio', 'Al autor', 'PARA LA BODA', 'DE UN REY'), ('Al autor', 'Que tema', 'PLUMA DE', 'ESCRITOR VELOZ')],
    preg=('Que tema', '¿Qué tema sonó', 'en tu casamiento?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
