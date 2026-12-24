"""353 Los salmos traían título de melodía."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=353, nombre='Los salmos traían título de melodía', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 70),
           texto='¡Algunos salmos te dicen con qué melodía cantarlos! El veintidós va con La cierva de la aurora. El cincuenta y seis, con La paloma silenciosa. Y el sesenta y nueve, con Los lirios. Eran temas que todos conocían. ¡Y hoy nadie sabe cómo sonaban! ¿Qué melodía les pondrías vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LISTA DE TEMAS", AC, m=40)
    n = P.fase(t, TT, ("b", "c"), 1.25)
    f = (t * 0.8) % 1
    for i, (a, b) in enumerate((("LA CIERVA DE LA AURORA", "SALMO 22"), ("LA PALOMA SILENCIOSA", "SALMO 56"), ("LOS LIRIOS", "SALMO 69"))):
        y = 90 + i * 76
        on = i == n
        tp.rect(46, y, 448, y + 66, fill=(255, 236, 226) if on else (250, 248, 244), outline=AC if on else (200, 190, 190), w=5 if on else 3, r=12)
        x0, yc = 82, y + 33
        tp.circle(x0, yc, 25, fill=((255, 190, 120), (190, 214, 240), (240, 200, 230))[i], outline=TINTA, w=3)
        if i == 0:
            tp.ellipse(x0 - 12, yc - 2, x0 + 10, yc + 10, fill=(170, 100, 50))
            tp.line([(x0 + 7, yc + 2), (x0 + 12, yc - 9)], 6, (170, 100, 50))
            for d in (-9, -4, 4, 8):
                tp.line([(x0 + d, yc + 6), (x0 + d + 3 * math.sin(t * 9 + d), yc + 18)], 3, (170, 100, 50))
        elif i == 1:
            a = 8 * math.sin(t * 8)
            tp.ellipse(x0 - 11, yc - 4, x0 + 11, yc + 8, fill=WHITE)
            tp.circle(x0 + 11, yc - 5, 5, fill=WHITE)
            tp.poly([(x0 - 6, yc), (x0 - 14, yc - 13 - a), (x0 + 4, yc - 2)], fill=WHITE)
        else:
            for q in range(6):
                g = q * math.pi / 3 + 0.3 * math.sin(t)
                tp.ellipse(x0 + 10 * math.cos(g) - 6, yc + 10 * math.sin(g) - 6, x0 + 10 * math.cos(g) + 6, yc + 10 * math.sin(g) + 6, fill=WHITE)
            tp.circle(x0, yc, 5, fill=(255, 200, 60))
        tp.text(262, y + 23, a if isinstance(a, str) else ("LOS LIRIOS" if i == 2 else "LA PALOMA SILENCIOSA"), "arialblack", 18, TINTA)
        tp.rect(122, y + 42, 402, y + 49, fill=(220, 206, 206), r=3)
        if on:
            tp.rect(122, y + 42, 122 + 280 * f, y + 49, fill=AC, r=3)
            tp.circle(122 + 280 * f, y + 45.5, 8, fill=AC)
        tp.text(428, y + 45, str((22, 56, 69)[i]), "arialblack", 18, AC)
    tp.text(248, 338, "SONIDO: ?" if int(t * 3) % 2 else "SONIDO: ...", "arialblack", 26, TINTA)


SPEC = P.spec(
    353, "rojo", "folk", ['ESTOS SALMOS', 'TRAEN NOMBRE DE', 'MELODÍA'], 'El veintidos', 'melodia', '¡LO DICE AHÍ!',
    fondos=[(None, 107), ('Eran', 138), ('Y hoy', 113)],
    poses=[(None, 'señala'), ('melodia', 'susto'), ('El veintidos', 'explica'), ('Eran', 'explica'), ('Y hoy', 'susto'), ('Que melodia les', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El veintidos', 'Eran', 'SALMOS 22, 56', 'Y 69'), ('Eran', 'Y hoy', 'HITS QUE TODOS', 'CONOCÍAN'), ('Y hoy', 'Que melodia les', 'NADIE SABE', 'CÓMO SONABAN')],
    preg=('Que melodia les', '¿Qué melodía', 'les pondrías?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'b': 'cincuenta y seis', 'c': 'sesenta y nueve'})
