"""317 El inventor que sobrevivía a todo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=317, nombre='El inventor que sobrevivía a todo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 62),
           texto='¡El inventor del saxo casi no llega a grande! De chico, Adolphe Sax se cayó de un tercer piso, se tragó un alfiler, y hasta tomó ácido creyendo que era leche. Los vecinos le decían el fantasma. ¡Sobrevivió a todo, e inventó el saxofón! ¿Vos de qué te salvaste?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ADOLPHE SAX", AC)
    b = 5 * math.sin(t * 2.6)
    ruta = ((96, 124, 8), (118, 104, 9), (142, 108, 10), (156, 130, 12), (166, 190, 15), (178, 262, 19), (196, 314, 23), (232, 330, 27), (264, 306, 31), (280, 256, 36), (290, 216, 43))
    pts = []
    for (x0, y0, r0), (x1, y1, r1) in zip(ruta, ruta[1:]):
        for k in range(8):
            u = k / 8
            pts.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + b, r0 + (r1 - r0) * u))
    pts.append((ruta[-1][0], ruta[-1][1] + b, ruta[-1][2]))
    for x, y, r in pts:
        tp.circle(x, y, r + 4, fill=(110, 70, 16))
    for x, y, r in pts:
        tp.circle(x, y, r, fill=(236, 178, 62))
    for x, y, r in pts[24:]:
        tp.circle(x - r * 0.35, y, r * 0.22, fill=(255, 226, 140))
    tp.ellipse(292 - 52, 206 + b - 20, 292 + 52, 206 + b + 18, fill=(96, 60, 14), outline=(255, 226, 140), w=6)
    for i in range(5):
        tp.circle(178 + i * 4.4, 176 + i * 31 + b, 10, fill=(255, 240, 200), outline=(110, 70, 16), w=4)
    tp.line([(80, 134 + b), (102, 120 + b)], 13, (30, 30, 36))
    P.notas(tp, t, 262, 330, 176, 92, 3, AC, 0.7)
    x, y = 396 + 14 * math.sin(t * 1.3), 226 + 14 * math.sin(t * 2.1)
    fan = [(x + 38 * math.cos(q), y - 16 + 42 * math.sin(q)) for q in [math.pi + i * math.pi / 12 for i in range(13)]]
    fan += [(x + 38 - i * 9.5, y + 52 + 8 * math.sin(i * 1.57 + t * 6)) for i in range(9)]
    tp.poly(fan, fill=(244, 246, 255), outline=(170, 176, 200), w=4)
    for s in (-1, 1):
        tp.ellipse(x + s * 14 - 6, y - 24, x + s * 14 + 6, y - 6, fill=(30, 30, 40))
    tp.ellipse(x - 7, y + 2, x + 7, y + 14, fill=(30, 30, 40))


SPEC = P.spec(
    317, "oro", "blues", ['EL INVENTOR DEL', 'SAXO CASI NO', 'LLEGA A GRANDE'], 'De chico', 'grande', '¡CASI NO LLEGA!',
    fondos=[(None, 98), ('Los vecinos', 145), ('Sobrevivio', 102)],
    poses=[(None, 'señala'), ('grande', 'susto'), ('De chico', 'explica'), ('Los vecinos', 'susto'), ('Sobrevivio', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('De chico', 'Los vecinos', 'SE CAYÓ DE UN', 'TERCER PISO'), ('Los vecinos', 'Sobrevivio', 'LE DECÍAN', 'EL FANTASMA'), ('Sobrevivio', 'Vos', 'E INVENTÓ', 'EL SAXOFÓN')],
    preg=('Vos', '¿Vos de qué', 'te salvaste?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
