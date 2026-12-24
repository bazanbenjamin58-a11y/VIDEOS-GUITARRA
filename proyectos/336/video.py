"""336 Cien metrónomos y ningún músico."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=336, nombre='Cien metrónomos y ningún músico', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 62),
           texto='¡Esta obra la tocan cien metrónomos, y ni un solo músico! Es de György Ligeti, y se estrenó en Holanda, en mil novecientos sesenta y tres. Les dan cuerda a todos, los sueltan juntos, y se van apagando de a uno, hasta que queda el silencio. ¿Es música, o no?')


def dibujo(tp, w, h, t, ki):
    c = max(0, min(1, (t - TT["a"]) / max(0.6, TT["s"] - TT["a"]))) if TT else (t % 5.5) / 5.5
    N = 15
    orden = [(i * 7 + 3) % N for i in range(N)]
    vivos = max(0 if TT else 1, N - int(max(0, c - 0.02) / 0.96 * N))
    P.tit(tp, w, "SILENCIO…" if vivos == 0 else "SUENAN 100" if vivos == N else "QUEDAN %d" % max(1, round(100 * (vivos / N) ** 1.4)), AC)
    for i in range(N):
        x, y = 74 + (i % 5) * 83, 138 + (i // 5) * 90
        v = orden[i] < vivos
        col = ((206, 104, 62), (90, 150, 210), (226, 178, 70), (150, 110, 190), (100, 180, 120))[(i * 2 + i // 5) % 5] if v else (92, 112, 104)
        tp.poly([(x - 13, y - 48), (x + 13, y - 48), (x + 27, y + 24), (x - 27, y + 24)], fill=col, outline=(20, 34, 28), w=4)
        tp.poly([(x - 7, y - 38), (x + 7, y - 38), (x + 15, y + 6), (x - 15, y + 6)], fill=(240, 232, 208) if v else (124, 142, 134))
        q = math.radians(30 * math.sin(t * (5.4 + 0.37 * ((i * 5) % 11)) + i)) if v else 0
        tp.line([(x, y + 8), (x + 62 * math.sin(q), y + 8 - 62 * math.cos(q))], 4, (20, 34, 28))
        tp.circle(x + 40 * math.sin(q), y + 8 - 40 * math.cos(q), 6, fill=(20, 34, 28))


SPEC = P.spec(
    336, "pizarra", "lofi", ['CIEN METRÓNOMOS', 'Y NI UN SOLO', 'MÚSICO'], 'Es de', 'musico', '¡NI UNO!',
    fondos=[(None, 146), ('Les dan', 91), ('hasta', 89)],
    poses=[(None, 'señala'), ('musico', 'susto'), ('Es de', 'explica'), ('Les dan', 'explica'), ('hasta', 'susto'), ('Es musica', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Es de', 'Les dan', 'GYÖRGY LIGETI,', 'HOLANDA, 1963'), ('Les dan', 'hasta', 'LOS SUELTAN', 'TODOS JUNTOS'), ('hasta', 'Es musica', 'GANA EL ÚLTIMO', 'QUE SE APAGA')],
    preg=('Es musica', '¿Es música,', 'o no?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'apagando', 's': 'silencio'})
