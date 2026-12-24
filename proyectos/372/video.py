"""372 El funk se toca con silencios."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=372, nombre='El funk se toca con silencios', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 66),
           texto='¡El secreto del funk no son las notas: son los silencios! Apoyá la mano izquierda sobre las cuerdas, sin apretar, y rasgueá: suena chic, chic, chic. Ahora apretá solo un golpe de cada cuatro. La derecha no para nunca, ¡y la izquierda decide qué suena! ¿Te sale el chiqui chiqui?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CHIC CHIC CHIC ¡TA!", AC)
    v = t * 6
    n = int(v) % 8
    f = v % 1
    for i in range(8):
        x = 38 + i * 51.5
        ta = i % 4 == 3
        on = i == n
        c = (255, 200, 80) if ta else (80, 64, 120)
        e = 6 * (1 - f) if on else 0
        tp.rect(x - e, 92 - e, x + 45 + e, 152 + e, fill=c, outline=WHITE if on else (140, 120, 190), w=5 if on else 2, r=8)
        tp.text(x + 22, 122, "TA" if ta else "X", "arialblack", 24, (50, 30, 20) if ta else (190, 176, 230))
    ap = n % 4 == 3
    for s in range(6):
        y = 196 + s * 24
        a = 5 * (1 - f) if ap else 1.6 * (1 - f)
        tp.line([(40 + k * 20, y + a * math.sin(math.pi * k / 20) * math.sin(t * 70 + k * (1 if ap else 3))) for k in range(21)], 2 + s * 0.7, (255, 214, 130) if ap else (130, 116, 170))
    d = 0 if ap else -10
    hx = 128
    for i in range(4):
        x = hx + i * 27
        tp.rect(x - 12, 176 + d + 6 * abs(i - 1.5), x + 12, 330 + d, fill=(236, 188, 150), outline=(40, 26, 60), w=3, r=11)
    tp.text(306, 344, "APRETÁ" if ap else "SOLO APOYÁ", "arialblack", 26, (255, 214, 130) if ap else (190, 176, 230))
    px = 366 + 4 * math.sin(v * math.pi)
    py = 256 + 62 * math.sin(v * math.pi)
    P.pua(tp, px, py, 1.0, AC, WHITE, 0)


SPEC = P.spec(
    372, "violeta", "pop", ['EL FUNK SE TOCA', 'CON LO QUE', 'NO SUENA'], 'Apoya', 'silencios', '¡SHHH!',
    fondos=[(None, 99), ('Ahora', 96), ('La derecha', 128)],
    poses=[(None, 'señala'), ('silencios', 'susto'), ('Apoya', 'explica'), ('Ahora', 'explica'), ('y la izquierda', 'festeja'), ('Te sale', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Apoya', 'Ahora', 'APOYÁ SIN', 'APRETAR: CHIC'), ('Ahora', 'La derecha', 'APRETÁ UNO', 'DE CADA CUATRO'), ('La derecha', 'Te sale', 'LA DERECHA', 'NUNCA PARA')],
    preg=('Te sale', '¿Te sale el', 'chiqui chiqui?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
