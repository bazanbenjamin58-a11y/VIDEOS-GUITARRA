"""188 Dios también canta."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=188, nombre='Dios también canta', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 60),
           texto='¿Sabías que en la Biblia Dios también canta? Está en Sofonías tres, diecisiete. Dice que se alegra por vos con cánticos. Siempre pensamos en cantarle nosotros a Él. Pero en ese versículo es al revés: ¡el que canta es Él! ¿Lo habías leído alguna vez?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SOFONÍAS 3:17", AC)
    P.rayos(tp, 240, 232, 96, 124, 16, (120, 84, 170), t * 0.6, 9)
    a = 6 * math.sin(t * 1.5)
    for s in (-1, 1):
        tp.poly([(240, 172), (240 + s * 128, 156 + a * 0.4), (240 + s * 128, 296 + a * 0.4), (240, 318)], fill=(250, 244, 226), outline=(90, 50, 30), w=5)
        for i in range(5):
            y = 190 + i * 23
            tp.line([(240 + s * 18, y + 6), (240 + s * 108, y - 4)], 4, (190, 176, 150))
    tp.line([(240, 172), (240, 318)], 6, (90, 50, 30))
    P.notas(tp, t, 130, 350, 225, 142, 5, COLOR, 0.85)
    P.corazon(tp, 240, 250 + 4 * math.sin(t * 5), 26 + 3 * math.sin(t * 5), (235, 70, 110))


SPEC = P.spec(
    188, "violeta", "lofi", ['EN LA BIBLIA', 'DIOS TAMBIÉN', 'CANTA'], 'Sofonias', 'canta', '¡CANTA!',
    fondos=[(None, 105), ('Sofonias', 107), ('reves', 85)],
    poses=[(None, 'señala'), ('canta', 'susto'), ('Sofonias', 'explica'), ('alegra', 'festeja'), ('reves', 'explica'), ('leido', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Sofonias', 'pensamos', 'SOFONÍAS 3:17', 'SE ALEGRA POR VOS'), ('pensamos', 'reves', 'SIEMPRE LE', 'CANTAMOS NOSOTROS'), ('reves', 'leido', 'ACÁ ES AL REVÉS:', 'CANTA ÉL')],
    preg=('leido', '¿Lo habías', 'leído?'),
    lado='izq', transicion='circulo', ambiente='luces')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
