"""279 Un consejo de guitarra en la Biblia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=279, nombre='Un consejo de guitarra en la Biblia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 56),
           texto='¡La Biblia tiene un consejo para guitarristas! Pablo escribió que, si la trompeta da un sonido que no se entiende, nadie se prepara para la batalla. Y dice lo mismo de la flauta y del arpa: si no se distinguen las notas, nadie sabe qué tocás. ¡Tocá claro! ¿Se entiende tu rasgueo?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x")
    bien = k >= 0.5
    P.tit(tp, w, "¡A TOCAR CLARO!" if bien else "¿QUÉ DIJO?", AC if bien else (130, 110, 110), m=40)
    P.trompeta(tp, 134, 158, 0.80, (240, 186, 70), TINTA, -6 + 3 * math.sin(t * 9))
    x0 = 218
    if bien:
        P.onda(tp, x0, 446, 150, 26, t, AC, 8, 0.05)
    else:
        rnd = random.Random(int(t * 7))
        tp.line([(x0 + i * 7, 150 + rnd.uniform(-34, 34)) for i in range(33)], 6, (150, 130, 130))
    for i, x in enumerate((96, 240, 384)):
        b = 9 * abs(math.sin(t * 6)) if bien else 0
        g = 0 if bien else 5 * math.sin(t * 2 + i * 2)
        P.monigote(tp, x + g, 350 - b, 0.92, ((90, 120, 190), (200, 90, 70), (90, 150, 100))[i], pelo=((40, 26, 20), (90, 58, 34), (24, 18, 16))[i], brazos=(150, 150) if bien else (28, 104), boca=0.6 if bien else 0.1)
        if not bien:
            tp.text(x + 44, 232 + 5 * math.sin(t * 4 + i), "?", "arialblack", 40, AC)


SPEC = P.spec(
    279, "rojo", "rock", ['LA BIBLIA TIENE UN', 'CONSEJO PARA', 'GUITARRISTAS'], 'Pablo', 'guitarristas', '¡TOCÁ CLARO!',
    fondos=[(None, 129), ('batalla', 124), ('claro', 87)],
    poses=[(None, 'señala'), ('guitarristas', 'susto'), ('Pablo', 'explica'), ('batalla', 'susto'), ('distinguen', 'explica'), ('Toca claro', 'festeja'), ('Se entiende tu', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Pablo', 'dice lo', 'SI LA TROMPETA', 'NO SE ENTIENDE…'), ('dice lo', 'nadie sabe', 'LO MISMO CON LA', 'FLAUTA Y EL ARPA'), ('nadie sabe', 'Se entiende tu', '1 CORINTIOS', '14:7-8')],
    preg=('Se entiende tu', '¿Se entiende', 'tu rasgueo?'),
    lado='izq', transicion='fundido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Toca claro'})
