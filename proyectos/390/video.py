"""390 Un cuarteto arriba de cuatro helicópteros."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=390, nombre='Un cuarteto arriba de cuatro helicópteros', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 62),
           texto='¡Hay un cuarteto de cuerdas que se toca volando! Karlheinz Stockhausen lo soñó, y lo escribió. Cada músico sube a su propio helicóptero, y tocan juntos en el aire, con el ruido de las hélices como un instrumento más. Se estrenó en Ámsterdam, en mil novecientos noventa y cinco. ¿Vos te subirías a tocar?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CUARTETO AÉREO", AC, m=42)
    tp.rect(24, 84, 456, 356, fill=(176, 220, 248))
    for j in range(5):
        x = 500 - (j * 113 + t * 46) % 560
        y = 122 + (j * 61) % 200
        for dx, r in ((-16, 10), (0, 15), (17, 11)):
            if 40 < x + dx < 440:
                tp.circle(x + dx, y, r, fill=(236, 246, 255))
    cols = ((226, 80, 70), (250, 180, 50), (80, 170, 100), (120, 100, 210))
    for i, (bx, by) in enumerate(((132, 158), (344, 142), (138, 288), (350, 276))):
        x, y = bx + 7 * math.sin(t * 1.4 + i * 1.9), by + 8 * math.sin(t * 2 + i * 1.3)
        tp.poly([(x + 28, y - 12), (x + 88, y - 7), (x + 88, y + 3), (x + 28, y + 12)], fill=cols[i], outline=TINTA, w=3)
        tp.poly([(x + 78, y - 8), (x + 92, y - 26), (x + 98, y - 26), (x + 92, y + 4)], fill=cols[i], outline=TINTA, w=3)
        q = t * 24 + i
        tp.line([(x + 92 - 11 * math.cos(q), y - 8 - 11 * math.sin(q)), (x + 92 + 11 * math.cos(q), y - 8 + 11 * math.sin(q))], 4, TINTA)
        tp.ellipse(x - 46, y - 32, x + 42, y + 30, fill=cols[i], outline=TINTA, w=4)
        tp.poly(P.suave([(x - 41, y - 4), (x - 28, y - 24), (x + 4, y - 26), (x + 12, y + 2), (x - 22, y + 10)]), fill=(230, 244, 255), outline=TINTA, w=3)
        tp.circle(x - 14, y - 9, 9, fill=(236, 190, 154), outline=TINTA, w=2)
        g = P.giro(x - 25, y + 2, 0.36, -70)
        for yy, r in ((-8, 17), (18, 22)):
            tp.circle(*g(0, yy), r * 0.36 + 1, fill=(150, 80, 30))
        tp.line([g(0, -10), g(0, -60)], 3, (90, 50, 24))
        tp.line([(x - 4, y - 32), (x - 4, y - 42)], 6, TINTA)
        a = 64 * math.cos(t * 21 + i * 2)
        tp.line([(x - 4 - a, y - 43), (x - 4 + a, y - 43)], 6, (60, 66, 84))
        for s in (-22, 18):
            tp.line([(x + s, y + 28), (x + s, y + 40)], 4, TINTA)
        tp.line([(x - 42, y + 41), (x + 36, y + 41)], 5, TINTA)
        P.nota(tp, x - 58, y + 8 + 4 * math.sin(t * 6 + i), 0.5, TINTA)


SPEC = P.spec(
    390, "azul", "epica", ['UN CUARTETO QUE', 'SE TOCA EN', 'HELICÓPTERO'], 'Karlheinz', 'volando', '¡VOLANDO!',
    fondos=[(None, 109), ('Cada musico', 89), ('Se estreno', 91)],
    poses=[(None, 'señala'), ('volando', 'susto'), ('Karlheinz', 'explica'), ('Cada musico', 'explica'), ('Se estreno', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Karlheinz', 'Cada musico', 'STOCKHAUSEN', 'LO SOÑÓ'), ('Cada musico', 'Se estreno', 'UN MÚSICO POR', 'HELICÓPTERO'), ('Se estreno', 'Vos', 'ÁMSTERDAM,', '1995')],
    preg=('Vos', '¿Vos te subirías', 'a tocar?'),
    lado='der', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
