"""248 La melodía que nadie sabe quién escribió."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=248, nombre='La melodía que nadie sabe quién escribió', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 62),
           texto='¡Todos la tocamos, y nadie sabe quién la escribió! Por eso se llama Romance Anónimo. Varios dijeron que era suya, y nunca se pudo probar. Es ideal para empezar: la melodía va en la primera cuerda, y la segunda y la tercera suenan al aire. ¿Vos ya la sacaste?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "AUTOR: ¿?", COLOR)
    n_ = t * 4.2
    i = int(n_) % 3
    u = n_ % 1
    for j in range(3):
        y = 124 + j * 74
        on = i == j
        c = COLOR if on else (150, 136, 176)
        P.vibra(tp, 96, 446, y, 12 * math.exp(-u * 2) if on else 0, t, 4 + j * 1.2, c)
        tp.circle(56, y, 26, fill=c if on else (70, 52, 100), outline=WHITE, w=3)
        tp.text(56, y, str(j + 1), "arialblack", 29, (32, 20, 52) if on else WHITE)
        for q in range(8):
            if (q - int(n_)) % 3 == j:
                x = 160 + q * 40 - (u * 40)
                if x > 120:
                    tp.circle(x, y, 9, fill=(255, 225, 120) if j == 0 else (190, 176, 220))
    tp.text(240, 330, "CANTA LA PRIMERA", "arialblack", 29, (255, 225, 120))


SPEC = P.spec(
    248, "violeta", "vals", ['TODOS LA TOCAN', 'Y NADIE SABE', 'DE QUIÉN ES'], 'Por eso', 'nadie', '¡ANÓNIMO!',
    fondos=[(None, 102), ('Varios', 157), ('primera', 101)],
    poses=[(None, 'señala'), ('nadie', 'susto'), ('Por eso', 'explica'), ('Varios', 'explica'), ('ideal', 'festeja'), ('sacaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Por eso', 'ideal', 'ROMANCE', 'ANÓNIMO'), ('ideal', 'segunda', 'LA MELODÍA VA', 'EN LA PRIMERA'), ('segunda', 'sacaste', 'SEGUNDA Y TERCERA', 'AL AIRE')],
    preg=('sacaste', '¿Vos ya', 'la sacaste?'),
    lado='izq', transicion='persiana', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
