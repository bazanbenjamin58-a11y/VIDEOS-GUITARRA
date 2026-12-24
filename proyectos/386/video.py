"""386 La letra de Guantanamera es un poema."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=386, nombre='La letra de Guantanamera es un poema', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 70),
           texto='¡Las estrofas de Guantanamera las escribió un poeta, y nunca las escuchó cantadas! Son de los Versos sencillos de José Martí, de mil ochocientos noventa y uno. Más de sesenta años después, el músico Julián Orbón las juntó con la melodía cubana. ¡Y Pete Seeger la llevó al mundo! ¿Te sabés la primera estrofa?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "POEMA DE 1891", AC, m=40)
    b = 3 * math.sin(t * 2)
    tp.line([(80, 352), (74, 280), (84, 206), (104, 146)], 21, (150, 104, 62))
    for i in range(6):
        tp.line([(66 + i * 5, 330 - i * 32), (92 + i * 4, 326 - i * 32)], 3, (112, 74, 40))
    for i in range(7):
        q = math.radians(-170 + i * 27)
        c = (60, 160, 90) if i % 2 else (40, 130, 74)
        x1, y1 = 106 + 88 * math.cos(q), 146 + 66 * math.sin(q) + 26 + b
        x1, y1 = max(50, x1), max(82, y1)
        xm, ym = 106 + 48 * math.cos(q), 146 + 48 * math.sin(q)
        tp.poly(P.suave([(104, 146), (xm, ym - 9), (x1, y1), (xm, ym + 9)]), fill=c)
    P.libro(tp, 300, 214, 0.92, (["YO SOY", "UN HOMBRE", "SINCERO"], ["DE DONDE", "CRECE", "LA PALMA"]), (150, 50, 50), size=21)
    x, y = 392, 322
    tp.line([(x, y + 32), (x - 3, y + 6)], 5, (70, 150, 80))
    for i in range(6):
        q = i * math.pi / 3 + 0.12 * math.sin(t * 2)
        tp.circle(x + 13 * math.cos(q), y + 11 * math.sin(q), 12, fill=(252, 252, 250), outline=(200, 190, 200), w=2)
    tp.circle(x, y, 9, fill=(250, 244, 236), outline=(200, 190, 200), w=2)
    P.notas(tp, t, 176, 250, 340, 300, 2, AC, 0.6)


SPEC = P.spec(
    386, "rojo", "bossa", ['EL POETA NUNCA', 'ESCUCHÓ SU', 'CANCIÓN'], 'Son de', 'cantadas', '¡NUNCA!',
    fondos=[(None, 98), ('Mas de', 107), ('Y Pete', 103)],
    poses=[(None, 'señala'), ('cantadas', 'susto'), ('Son de', 'explica'), ('Mas de', 'explica'), ('Y Pete', 'festeja'), ('Te sabes', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Son de', 'Mas de', 'VERSOS SENCILLOS,', 'JOSÉ MARTÍ, 1891'), ('Mas de', 'Y Pete', 'JULIÁN ORBÓN', 'LAS HIZO CANCIÓN'), ('Y Pete', 'Te sabes', 'PETE SEEGER LA', 'LLEVÓ AL MUNDO')],
    preg=('Te sabes', '¿Te sabés la', 'primera estrofa?'),
    lado='der', transicion='circulo', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
