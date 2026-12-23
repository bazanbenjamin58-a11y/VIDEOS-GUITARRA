"""240 Cantaba La Bamba y no hablaba español."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=240, nombre='Cantaba La Bamba y no hablaba español', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 60),
           texto='¡Cantó La Bamba, y no sabía hablar español! Ritchie Valens nació en California. Se aprendió la letra de memoria, sonido por sonido, con la ayuda de su tía. Tenía diecisiete años, y la puso en el lado B de un disco. ¡Hoy la canta todo el mundo! ¿Vos la sabés tocar?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SONIDO POR SONIDO", AC)
    i = int(t * 2.4) % 4
    u = (t * 2.4) % 1
    xs = (94, 194, 312, 410)
    for j, s in enumerate(("LA", "BAM", "BA", "…")):
        on = i == j
        a = (34, 52, 34, 28)[j]
        tp.rect(xs[j] - a - 6, 142, xs[j] + a + 6, 198, fill=AC if on else (250, 226, 200), outline=TINTA, w=4, r=12)
        tp.text(xs[j], 169, s, "arialblack", 34, WHITE if on else TINTA)
    x = xs[i] + (xs[(i + 1) % 4] - xs[i]) * (u if i < 3 else 0)
    tp.circle(x, 124 - 34 * abs(math.sin(math.pi * u)), 13, fill=(226, 50, 50), outline=TINTA, w=3)
    P.disco(tp, 132, 286, 70, (255, 200, 70), t, 0.75)
    tp.text(132, 286, "B", "arialblack", 26, TINTA)
    guitar(tp, 272, 296, 0.36, 82 + 4 * math.sin(t * 5), "electrica")
    P.notas(tp, t, 226, 440, 262, 210, 3, AC, 0.7)


SPEC = P.spec(
    240, "naranja", "rock", ['CANTÓ LA BAMBA', 'Y NO SABÍA', 'ESPAÑOL'], 'Ritchie', 'espanol', '¡NO SABÍA!',
    fondos=[(None, 116), ('California', 92), ('disco', 83)],
    poses=[(None, 'señala'), ('espanol', 'susto'), ('Ritchie', 'explica'), ('memoria', 'explica'), ('Hoy', 'festeja'), ('sabes', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Ritchie', 'diecisiete', 'LA APRENDIÓ', 'SONIDO POR SONIDO'), ('diecisiete', 'Hoy', 'TENÍA 17 AÑOS', 'Y FUE EL LADO B'), ('Hoy', 'sabes', 'LA CANTA', 'TODO EL MUNDO')],
    preg=('sabes', '¿Vos la', 'sabés tocar?'),
    lado='izq', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
