"""333 El Himno duraba veinte minutos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=333, nombre='El Himno duraba veinte minutos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 58),
           texto='¡El Himno Nacional Argentino duraba veinte minutos! Se aprobó en mil ochocientos trece, con letra de Vicente López y Planes, y música de Blas Parera. Tenía muchísimas estrofas. En mil novecientos veinticuatro lo acortaron a unos tres minutos y medio: el que cantamos hoy. ¿Te lo aguantarías entero, parado?')


def dibujo(tp, w, h, t, ki):
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "VERSIÓN DE HOY" if u > 0.9 else "VERSIÓN ORIGINAL", AC)
    tp.line([(98, 88), (98, 262)], 9, (150, 120, 80))
    tp.circle(98, 86, 9, fill=(255, 206, 80), outline=TINTA, w=3)
    N = 26
    dx = 280 / N

    def y(i, k):
        return 98 + 48 * k + 10 * math.sin(i * 0.42 - t * 5) * (i / N) ** 0.6
    for k, c in enumerate(((116, 192, 240), WHITE, (116, 192, 240))):
        tp.poly([(102 + i * dx, y(i, k)) for i in range(N + 1)] + [(102 + i * dx, y(i, k + 1)) for i in range(N, -1, -1)], fill=c)
    tp.line([(102 + i * dx, y(i, 0)) for i in range(N + 1)] + [(102 + i * dx, y(i, 3)) for i in range(N, -1, -1)] + [(102, y(0, 0))], 3, TINTA)
    sx, sy = 242, y(13, 1.5)
    P.rayos(tp, sx, sy, 15, 23, 14, (246, 178, 40), 0, 4)
    tp.circle(sx, sy, 14, fill=(255, 206, 80), outline=(214, 140, 20), w=3)
    m = 20 - 16.5 * u
    tp.rect(52, 288, 428, 318, fill=(222, 230, 242), outline=TINTA, w=4, r=12)
    tp.rect(56, 292, 56 + 368 * m / 20, 314, fill=P.lerp3((230, 90, 60), (40, 170, 90), u), r=9)
    tp.text(240, 342, "%d:%02d MINUTOS" % (int(m), int(m * 60) % 60), "arialblack", 30, TINTA)


SPEC = P.spec(
    333, "azul", "epica", ['EL HIMNO', 'DURABA VEINTE', 'MINUTOS'], 'Se aprobo', 'veinte', '¡20 MINUTOS!',
    fondos=[(None, 98), ('Tenia', 107), ('En mil novecientos', 103)],
    poses=[(None, 'señala'), ('veinte', 'susto'), ('Se aprobo', 'explica'), ('Tenia', 'explica'), ('lo acortaron', 'festeja'), ('Te lo aguantarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Se aprobo', 'Tenia', '1813: LÓPEZ Y PLANES', 'Y BLAS PARERA'), ('Tenia', 'lo acortaron', 'MUCHÍSIMAS', 'ESTROFAS'), ('lo acortaron', 'Te lo aguantarias', '1924: QUEDÓ EN', '3 MINUTOS Y MEDIO')],
    preg=('Te lo aguantarias', '¿Te lo aguantarías', 'entero?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'acortaron'})
