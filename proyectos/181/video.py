"""181 El cajón flamenco es peruano."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=181, nombre='El cajón flamenco es peruano', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 58),
           texto='Este instrumento parece flamenco de toda la vida… ¡pero es peruano! El cajón nació en la costa del Perú. En los setenta, el guitarrista Paco de Lucía lo escuchó en Lima, quedó fascinado, y se llevó uno a España. Hoy suena en todo el flamenco. ¿Lo tocaste alguna vez?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "EL CAJÓN", AC)
    u = (t * 2.4) % 1
    g = math.exp(-u * 5)
    lado = int(t * 2.4) % 2
    tp.poly([(150, 112), (330, 112), (372, 92), (196, 92)], fill=(214, 150, 90), outline=TINTA, w=4)
    tp.poly([(330, 112), (372, 92), (372, 318), (330, 345)], fill=(140, 84, 44), outline=TINTA, w=4)
    tp.rect(150, 112, 330, 345, fill=(188, 122, 66), outline=TINTA, w=5)
    for i in range(5):
        tp.line([(162, 140 + i * 46), (240, 136 + i * 46), (318, 142 + i * 46)], 3, (160, 98, 50))
    for x, y in ((162, 124), (318, 124), (162, 333), (318, 333)):
        tp.circle(x, y, 5, fill=(90, 54, 30))
    for s in (0, 1):
        on = s == lado
        x, y = 195 + 90 * s, 158 + (0 if on else -52)
        if on:
            for r in (32, 54, 76):
                tp.circle(x, y, r + 22 * u, outline=(255, 215, 130), w=max(1, int(6 * g)))
        tp.circle(x, y, 23, fill=(236, 188, 150), outline=TINTA, w=4)
        for j in range(4):
            tp.line([(x - 16 + j * 11, y + 12), (x - 18 + j * 12, y + 38)], 9, (236, 188, 150))


SPEC = P.spec(
    181, "rojo", "folk", ['PARECE FLAMENCO', 'Y ES', 'PERUANO'], 'nacio', 'peruano', '¡DE PERÚ!',
    fondos=[(None, 98), ('nacio', 92), ('Hoy', 93)],
    poses=[(None, 'señala'), ('peruano', 'susto'), ('nacio', 'explica'), ('Paco', 'explica'), ('llevo', 'festeja'), ('tocaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('nacio', 'Paco', 'NACIÓ EN LA COSTA', 'DEL PERÚ'), ('Paco', 'Hoy', 'PACO DE LUCÍA', 'LO LLEVÓ A ESPAÑA'), ('Hoy', 'tocaste', 'HOY SUENA EN', 'TODO EL FLAMENCO')],
    preg=('tocaste', '¿Lo tocaste', 'alguna vez?'),
    lado='der', transicion='barrido', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
