"""197 Acordes de rock con un dedo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=197, nombre='Acordes de rock con un dedo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 60),
           texto='Aflojá una sola cuerda… ¡y hacés acordes con un dedo! Bajá la sexta de Mi a Re: se llama Drop D. Ahora acostá un dedo sobre las tres cuerdas graves, en cualquier traste. ¡Ahí tenés un acorde de rock! Movelo, y ya es un riff. ¿Lo probaste?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DROP D", AC)
    P.mastil(tp, w, [], TINTA, primero=1, trastes=5)
    sec = (1, 1, 3, 4, 3, 1)
    u = t * 2.2
    f0, f1 = sec[int(u) % 6], sec[(int(u) + 1) % 6]
    f = lerp(f0, f1, smooth(ramp(u % 1, 0.7, 0.3)))
    dx = (w - 70) / 5
    x = 45 + (f - 0.5) * dx
    y0, y1 = 105 + 3 * 36, 105 + 5 * 36
    g = math.exp(-(u % 1) * 3)
    for s in (3, 4, 5):
        P.vibra(tp, x, w - 25, 105 + s * 36, 7 * g, t, 5, COLOR)
    tp.rect(x - 19, y0 - 19, x + 19, y1 + 19, fill=ROJO, outline=WHITE, w=4, r=19)
    tp.text(x, (y0 + y1) / 2, "1", "arialblack", 26, WHITE)


SPEC = P.spec(
    197, "cian", "rock", ['AFLOJÁ UNA', 'CUERDA Y HACÉ', 'ESTO'], 'Baja', 'dedo', '¡UN DEDO!',
    fondos=[(None, 99), ('Baja', 88), ('riff', 130)],
    poses=[(None, 'señala'), ('dedo', 'festeja'), ('Baja', 'explica'), ('acosta', 'explica'), ('riff', 'festeja'), ('probaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Baja', 'acosta', 'LA 6ª BAJA', 'DE MI A RE'), ('acosta', 'Movelo', 'UN DEDO SOBRE', 'LAS TRES GRAVES'), ('Movelo', 'probaste', 'MOVELO', 'Y ES UN RIFF')],
    preg=('probaste', '¿Lo', 'probaste?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
