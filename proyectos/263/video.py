"""263 Trompetas mudas durante 3000 años."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=263, nombre='Trompetas mudas durante 3000 años', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 66),
           texto='¡Tres mil años en silencio, y sonaron por la radio! En la tumba de Tutankamón había dos trompetas. En mil novecientos treinta y nueve, la BBC las hizo sonar en vivo para millones de personas. La de plata se había rajado, y la tuvieron que arreglar antes. ¿Vos las hubieras tocado?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "AL AIRE, 1939", COLOR)
    if int(t * 2) % 2:
        tp.circle(40, 46, 9, fill=(255, 70, 60))
    s = 1 + 0.02 * math.sin(t * 20)
    for y0, c1, c2, d in ((148, (246, 196, 70), (180, 124, 30), 0), (212, (214, 220, 230), (130, 140, 156), 1)):
        x0 = 40 + 3 * math.sin(t * 16 + d)
        tp.poly([(x0, y0 - 6), (x0 + 190, y0 - 10), (x0 + 262, y0 - 34 * s), (x0 + 262, y0 + 34 * s), (x0 + 190, y0 + 10), (x0, y0 + 6)], fill=c1, outline=c2, w=4)
        tp.ellipse(x0 + 252, y0 - 34 * s, x0 + 274, y0 + 34 * s, fill=c2, outline=c1, w=3)
        for q in (60, 126, 186):
            tp.line([(x0 + q, y0 - 9), (x0 + q, y0 + 9)], 6, c2)
        tp.rect(x0 - 8, y0 - 11, x0 + 4, y0 + 11, fill=c1, outline=c2, w=3, r=3)
        for j in range(3):
            u = (t * 1.3 + j / 3 + d * 0.2) % 1
            tp.arc(x0 + 262, y0, 22 + 64 * u, -40, 40, 7 * (1 - u) + 1, P.lerp3(COLOR, (30, 26, 20), u))
    tp.rect(108, 268, 372, 358, fill=(120, 70, 36), outline=(255, 226, 160), w=4, r=18)
    tp.circle(166, 313, 32, fill=(206, 166, 100), outline=(60, 34, 18), w=4)
    for i in range(5):
        tp.line([(140, 297 + i * 8), (192, 297 + i * 8)], 3, (120, 80, 40))
    tp.rect(214, 288, 350, 316, fill=(255, 232, 170), outline=(60, 34, 18), w=3, r=4)
    x = 282 + 56 * math.sin(t * 1.1)
    tp.line([(x, 290), (x, 314)], 4, (220, 50, 40))
    for x in (238, 282, 326):
        tp.circle(x, 337, 10, fill=(206, 166, 100), outline=(60, 34, 18), w=3)


SPEC = P.spec(
    263, "oro", "epica", ['3000 AÑOS', 'EN SILENCIO Y', 'SONARON'], 'tumba', 'sonaron', '¡SONARON!',
    fondos=[(None, 118), ('BBC', 117), ('plata', 95)],
    poses=[(None, 'señala'), ('sonaron', 'susto'), ('tumba', 'explica'), ('BBC', 'festeja'), ('plata', 'explica'), ('hubieras', 'señala')],
    dibujo=dibujo,
    tarjetas=[('tumba', 'BBC', 'LA TUMBA DE', 'TUTANKAMÓN'), ('BBC', 'plata', '1939: EN VIVO', 'POR LA BBC'), ('plata', 'hubieras', 'LA DE PLATA', 'SE HABÍA RAJADO')],
    preg=('hubieras', '¿Las hubieras', 'tocado?'),
    lado='der', transicion='persiana', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
