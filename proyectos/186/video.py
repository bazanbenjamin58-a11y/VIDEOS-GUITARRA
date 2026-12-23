"""186 Dios le pidió una canción."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=186, nombre='Dios le pidió una canción', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 60),
           texto='En la Biblia, Dios le pidió a Moisés… ¡que escribiera una canción! Está en Deuteronomio treinta y uno. El pueblo iba a entrar a la tierra prometida, y era para que no se olvidaran. Porque lo que cantás, no se te borra. ¿Qué canción te enseñaron de chico?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ESCRIBAN ESTA CANCIÓN", AC)
    P.rollo(tp, 80, 105, 330, 330, [])
    k = (t * 0.36) % 1 * 6
    for i in range(6):
        f = max(0, min(1, k - i))
        y = 138 + i * 32
        if f > 0:
            tp.line([(100 + j * 6, y + 5 * math.sin(j * 1.9 + i * 2)) for j in range(int(2 + 33 * f))], 5, (80, 50, 24))
            if f < 1:
                x = 100 + 200 * f
                tp.line([(x, y), (x + 34, y - 58)], 5, (90, 60, 30))
                tp.poly([(x + 16, y - 34), (x + 24, y - 88), (x + 56, y - 98), (x + 40, y - 48)], fill=(250, 246, 235))
    P.notas(tp, t, 370, 440, 330, 100, 3, (255, 170, 60), 0.9)


SPEC = P.spec(
    186, "pizarra", "folk", ['DIOS LE PIDIÓ', 'A MOISÉS', 'UNA CANCIÓN'], 'Deuteronomio', 'cancion', '¡UNA CANCIÓN!',
    fondos=[(None, 94), ('Deuteronomio', 123), ('cantas', 93)],
    poses=[(None, 'señala'), ('cancion', 'festeja'), ('Deuteronomio', 'explica'), ('olvidaran', 'explica'), ('cantas', 'festeja'), ('ensenaron', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Deuteronomio', 'olvidaran', 'DEUTERONOMIO 31', 'VERSÍCULO 19'), ('olvidaran', 'cantas', 'PARA QUE NADIE', 'SE OLVIDARA'), ('cantas', 'ensenaron', 'LO QUE CANTÁS', 'NO SE BORRA')],
    preg=('ensenaron', '¿Qué canción te', 'enseñaron?'),
    lado='izq', transicion='fundido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
