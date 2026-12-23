"""156 Tu solo suena a robot."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=156, nombre='Tu solo suena a robot', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 62),
           texto='¿Tu solo suena a robot? ¡Es porque la nota se queda quieta! Dale vibrato: apretá, y mové la cuerda apenas para arriba y para abajo, siempre igual. No muevas solo el dedo: girá la muñeca, como una llave. Empezá lento. ¿El tuyo es rápido o lento?')


def dibujo(tp, w, h, t, ki):
    u = t % 3.2
    viva = u > 1.1
    tp.text(w / 2, 46, "CON VIBRATO" if viva else "NOTA QUIETA", "arialblack", 42, AC)
    x0, x1, y = 36, w - 36, 185
    tp.rect(x0, y - 80, x1, y + 80, fill=(105, 65, 40), r=8)
    for i in range(4):
        x = x0 + i * (x1 - x0) / 3
        tp.line([(x, y - 80), (x, y + 80)], 6, (215, 215, 222))
    xm = (x0 + x1) / 2
    b = 24 * math.sin(t * 15) if viva else 0
    tp.line([(x0, y), (xm, y + b), (x1, y)], 6, (255, 230, 120))
    tp.circle(xm, y + b, 27, fill=(236, 188, 150), outline=WHITE, w=4)
    pts = [(x0 + i * 4, 318 + (20 * math.sin(i * 0.32 - t * 9) if viva else 0)) for i in range(int((x1 - x0) / 4) + 1)]
    tp.line(pts, 7, COLOR if viva else (130, 126, 150))


SPEC = P.spec(
    156, "violeta", "blues", ['¿TU SOLO SUENA', 'A ROBOT?', 'ES POR ESTO'], 'Dale', 'quieta', '¡QUIETA!',
    fondos=[(None, 86), ('Dale', 87), ('Empeza', 89)],
    poses=[(None, 'señala'), ('quieta', 'susto'), ('Dale', 'explica'), ('gira', 'explica'), ('Empeza', 'festeja'), ('rapido', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Dale', 'muevas', 'DALE VIBRATO', 'ARRIBA Y ABAJO'), ('muevas', 'Empeza', 'GIRÁ LA MUÑECA', 'COMO UNA LLAVE'), ('Empeza', 'tuyo', 'PRIMERO LENTO', 'Y SIEMPRE IGUAL')],
    preg=('tuyo', '¿El tuyo es', 'rápido o lento?'),
    lado='der', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
