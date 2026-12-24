"""198 De alegre a triste con un dedo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=198, nombre='De alegre a triste con un dedo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 60),
           texto='Una sola nota cambia todo: ¡de alegre a triste! Tocá La mayor. Ahora bajá un traste el dedo de la segunda cuerda. ¡Ya es La menor! Esa nota se llama tercera, y decide el ánimo del acorde. Con Mi pasa lo mismo: levantá el índice. ¿Team mayor o team menor?')


def dibujo(tp, w, h, t, ki):
    f = P.fase(t, TT, ("men", "mi", "mim"))
    k = P.paso(t, TT, "men" if f < 2 else "mim")
    P.tit(tp, w, ("LA MAYOR", "LA MENOR", "MI MAYOR", "MI MENOR")[f], AC)
    gris, ver = (120, 110, 160), (120, 220, 140)
    pts, arr = ([(4, 2, "", gris), (3, 2, "", gris)], [(6, "X", (255, 90, 100)), (5, "O", ver), (1, "O", ver)]) if f < 2 else ([(5, 2, "", gris), (4, 2, "", gris)], [(6, "O", ver), (2, "O", ver), (1, "O", ver)])
    if f == 3 and k > 0.8:
        arr.append((3, "O", ver))
    P.diagrama(tp, pts, TINTA, x0=48, dx=38, dy=60, trastes=4, arriba=arr)
    if f < 2:
        tp.circle(48 + 4 * 38, 115 + (1.5 - k) * 60, 24, fill=(255, 60, 90), outline=WHITE, w=4)
    elif k < 0.8:
        tp.circle(48 + 3 * 38, 115 + 30 - 55 * k, 24 - 12 * k, fill=(255, 60, 90), outline=WHITE, w=4)
    P.carita(tp, 372, 205, 74, P.lerp3((255, 210, 70), (110, 150, 230), k), 1 - 2 * k)
    tp.text(372, 316, "ALEGRE" if k < 0.5 else "TRISTE", "arialblack", 32, COLOR)


SPEC = P.spec(
    198, "violeta", "blues", ['DE ALEGRE', 'A TRISTE CON', 'UN DEDO'], 'Toca', 'triste', '¡UNA NOTA!',
    fondos=[(None, 85), ('Toca', 90), ('tercera', 126)],
    poses=[(None, 'señala'), ('triste', 'susto'), ('Toca', 'explica'), ('menor', 'festeja'), ('tercera', 'explica'), ('Team', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Toca', 'tercera', 'LA MAYOR: BAJÁ', 'EL DE LA 2ª CUERDA'), ('tercera', 'pasa', 'SE LLAMA TERCERA:', 'DECIDE EL ÁNIMO'), ('pasa', 'Team', 'MI MAYOR: LEVANTÁ', 'EL ÍNDICE')],
    preg=('Team', '¿Team mayor', 'o menor?'),
    lado='izq', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'men': 'baja un traste', 'mi': 'Con Mi', 'mim': 'levanta el indice'})
