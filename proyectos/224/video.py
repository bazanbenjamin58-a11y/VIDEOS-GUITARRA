"""224 Cincuenta años en un altillo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=224, nombre='Cincuenta años en un altillo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 60),
           texto='¡Estuvo cincuenta años olvidada en un altillo! Era una guitarra de doce cuerdas de John Lennon, de la época de los Beatles. Todos la daban por perdida, hasta que alguien se puso a ordenar para mudarse. En dos mil veinticuatro la remataron… ¡en casi tres millones de dólares! ¿Qué hay en tu altillo?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x", dur=2.0)
    m = int(2857500 * k)
    P.tit(tp, w, "US$ " + f"{m:,}".replace(",", ".") if k > 0 else "¿QUÉ HAY ADENTRO?", AC, m=44 if k > 0 else 38)
    if k == 0:
        for j in range(3):
            tp.text(150 + 90 * j, 150 - 14 * math.sin(t * 3 + j * 1.3), "?", "arialblack", 54 + 8 * math.sin(t * 4 + j), P.lerp3(AC, WHITE, 0.25 * j))
    if k > 0.05:
        for j in range(9):
            a = math.radians(-170 + j * 20 + 4 * math.sin(t * 2))
            tp.poly([(240 + 40 * math.cos(a), 262), (240 + 230 * k * math.cos(a - 0.06), 262 + 178 * k * math.sin(a - 0.06)), (240 + 230 * k * math.cos(a + 0.06), 262 + 178 * k * math.sin(a + 0.06))], fill=(255, 224, 130))
    if k >= 0.5:
        a = 92 * (2 * k - 1)
        tp.poly([(92, 262), (104, 262 - a), (376, 262 - a), (388, 262)], fill=(112, 60, 30), outline=TINTA, w=5)
    guitar(tp, 240, 330 - 92 * k, 0.1 + 0.24 * k, 0, "acustica")
    if k < 0.5:
        c = 1 - 2 * k
        tp.poly([(92, 262), (92, 262 - 34 * c), (122, 262 - 54 * c), (358, 262 - 54 * c), (388, 262 - 34 * c), (388, 262)], fill=(168, 96, 48), outline=TINTA, w=5)
        for x in (144, 328):
            tp.rect(x, 262 - 54 * c, x + 18, 262, fill=(226, 176, 80), outline=TINTA, w=3)
    tp.rect(92, 262, 388, 356, fill=(150, 82, 40), outline=TINTA, w=5, r=6)
    for x in (144, 328):
        tp.rect(x, 262, x + 18, 356, fill=(226, 176, 80), outline=TINTA, w=3)
    tp.rect(222, 254, 258, 292, fill=(226, 176, 80), outline=TINTA, w=4, r=5)
    tp.circle(240, 276, 5, fill=TINTA)
    for i in range(10):
        u = (t * 0.25 + i * 0.1) % 1
        tp.circle(40 + (i * 97) % 400, 340 - 240 * u, 3, fill=(200, 170, 130))


SPEC = P.spec(
    224, "naranja", "folk", ['50 AÑOS TIRADA', 'EN UN ALTILLO', 'Y VALÍA MILLONES'], 'Era', 'altillo', '¡EN UN ALTILLO!',
    fondos=[(None, 114), ('Lennon', 87), ('remataron', 91)],
    poses=[(None, 'señala'), ('altillo', 'susto'), ('Era', 'explica'), ('perdida', 'explica'), ('remataron', 'festeja'), ('Que hay', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Era', 'perdida', 'LA DE 12 CUERDAS', 'DE JOHN LENNON'), ('perdida', 'remataron', 'LA ENCONTRARON', 'POR UNA MUDANZA'), ('remataron', 'Que hay', 'CASI 3 MILLONES', 'DE DÓLARES')],
    preg=('Que hay', '¿Qué hay en', 'tu altillo?'),
    lado='izq', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'la remataron'})
