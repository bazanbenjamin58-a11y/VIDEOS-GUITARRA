"""229 La que salió a tapar un hueco."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=229, nombre='La que salió a tapar un hueco', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 58),
           texto='¡Salió a tapar un hueco… y el mundo la descubrió! En mil novecientos ochenta y ocho, en el festival por Mandela, Stevie Wonder no pudo tocar: le faltaba un disco de su equipo. Entonces mandaron a Tracy Chapman, sola, con su guitarra. Cantó Fast Car… ¡y explotó! ¿La sabés tocar?')


def dibujo(tp, w, h, t, ki):
    tp.rect(24, 78, 456, 352, fill=(18, 24, 52), r=10)
    P.tit(tp, w, "WEMBLEY, 1988", AC)
    a = 0.5 + 0.5 * math.sin(t * 1.5)
    tp.poly([(214, 80), (266, 80), (334, 304), (146, 304)], fill=P.lerp3((74, 76, 86), (118, 112, 96), a))
    for x in range(48, 450, 38):
        tp.circle(x, 92, 8, fill=(255, 230, 150) if (x // 38 + int(t * 3)) % 2 else (120, 130, 180))
    tp.ellipse(150, 284, 330, 320, fill=(255, 240, 190))
    tp.rect(24, 304, 456, 330, fill=(60, 70, 120))
    P.monigote(tp, 240, 302, 1.22, (60, 60, 74), pelo=(24, 18, 16), piel=(120, 78, 52), brazos=(28, 34), boca=0.4 + 0.5 * abs(math.sin(t * 5)), pant=(40, 60, 110))
    guitar(tp, 232, 238, 0.2, 66, "acustica")
    tp.line([(276, 304), (276, 176), (262, 168)], 4, (190, 196, 210))
    tp.circle(260, 168, 7, fill=(190, 196, 210))
    for i in range(23):
        x = 32 + i * 19
        y = 344 + 5 * math.sin(t * 6 + i * 1.7)
        tp.circle(x, y, 10, fill=(10, 14, 32))
        if i % 3 == int(t * 2) % 3:
            tp.line([(x + 5, y - 2), (x + 9, y - 24)], 5, (10, 14, 32))


SPEC = P.spec(
    229, "azul", "folk", ['SALIÓ A TAPAR', 'UN HUECO Y', 'EXPLOTÓ'], 'festival', 'hueco', '¡AL ESCENARIO!',
    fondos=[(None, 103), ('mandaron', 106), ('exploto', 89)],
    poses=[(None, 'señala'), ('hueco', 'susto'), ('festival', 'explica'), ('mandaron', 'explica'), ('exploto', 'festeja'), ('sabes', 'señala')],
    dibujo=dibujo,
    tarjetas=[('festival', 'mandaron', 'STEVIE WONDER', 'NO PUDO TOCAR'), ('mandaron', 'exploto', 'TRACY CHAPMAN,', 'SOLA Y SU GUITARRA'), ('exploto', 'sabes', 'FAST CAR', 'EXPLOTÓ EN EL MUNDO')],
    preg=('sabes', '¿La sabés', 'tocar?'),
    lado='der', transicion='fundido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
