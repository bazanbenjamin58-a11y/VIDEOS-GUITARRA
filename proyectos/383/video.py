"""383 El truco para que tu solo suene gordo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=383, nombre='El truco para que tu solo suene gordo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 70),
           texto='¡Con dos dedos, tu melodía suena el doble de gorda! Elegí una nota en la quinta cuerda. La misma nota, más aguda, está dos cuerdas abajo, y dos trastes adelante. Tapá la del medio con el índice, y mové esa forma por todo el mástil. ¡Suena a jazz al instante! ¿Qué melodía probás?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "MISMA NOTA x 2", AC)
    v = (t * 0.9) % 6
    pasos = (3, 5, 7, 5, 8, 3)
    a, b = pasos[int(v)], pasos[(int(v) + 1) % 6]
    k = smooth(min(1, max(0, (v % 1 - 0.55) / 0.45)))
    tr = a + (b - a) * k
    x0, x1, y0, dy, N = 42, 440, 116, 34, 11
    dx = (x1 - x0) / N
    tp.rect(x0, y0 - 16, x1, y0 + 5 * dy + 16, fill=(105, 65, 40), outline=TINTA, w=4, r=6)
    for i in range(N + 1):
        tp.line([(x0 + i * dx, y0 - 14), (x0 + i * dx, y0 + 5 * dy + 14)], 8 if i == 0 else 4, (225, 225, 230))
    for fr in (3, 5, 7, 9):
        tp.circle(x0 + (fr - 0.5) * dx, y0 + 2.5 * dy, 6, fill=(230, 214, 180))
    for s in range(6):
        on = s in (2, 4) and k == 0
        tp.line([(x0 + q * (x1 - x0) / 20, y0 + s * dy + (3 * math.sin(math.pi * q / 20) * math.sin(t * 50 + q) if on else 0)) for q in range(21)], 2 + s * 0.6, (255, 214, 130) if on else (220, 200, 160))
    p5 = (x0 + (tr - 0.5) * dx, y0 + 4 * dy)
    p3 = (x0 + (tr + 1.5) * dx, y0 + 2 * dy)
    tp.line([p5, p3], 7, (255, 206, 120))
    xm, ym = (p5[0] + p3[0]) / 2, (p5[1] + p3[1]) / 2
    for s in (-1, 1):
        tp.line([(xm - 9, ym - 9 * s), (xm + 9, ym + 9 * s)], 6, (250, 244, 230))
    for (x, y), l in ((p5, "1"), (p3, "4")):
        tp.circle(x, y, 18, fill=(206, 60, 50), outline=WHITE, w=4)
        tp.text(x, y, l, "arialblack", 20, WHITE)
    tp.text(240, 336, "TRASTE %d  +  TRASTE %d" % (a, a + 2), "arialblack", 27, TINTA)


SPEC = P.spec(
    383, "lacre", "bossa", ['DOS DEDOS Y TU', 'MELODÍA SUENA', 'EL DOBLE'], 'Elegi', 'gorda', '¡EL DOBLE!',
    fondos=[(None, 88), ('Tapa', 102), ('Suena a jazz', 91)],
    poses=[(None, 'señala'), ('gorda', 'susto'), ('Elegi', 'explica'), ('Tapa', 'explica'), ('Suena a jazz', 'festeja'), ('Que melodia', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Elegi', 'Tapa', '2 CUERDAS ABAJO,', '2 TRASTES ADELANTE'), ('Tapa', 'Suena a jazz', 'TAPÁ LA', 'DEL MEDIO'), ('Suena a jazz', 'Que melodia', 'SE LLAMAN', 'OCTAVAS')],
    preg=('Que melodia', '¿Qué melodía', 'probás?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
