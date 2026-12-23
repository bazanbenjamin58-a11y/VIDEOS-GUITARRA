"""280 Lo escuchaban como a un cantante."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=280, nombre='Lo escuchaban como a un cantante', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 58),
           texto='¡Les encantaba escucharlo, y no le hacían ni caso! Dios le dijo a Ezequiel que, para la gente, él era como un cantante de canciones de amor: linda voz, y toca bien. Oían sus palabras, pero no cambiaban nada. ¿Te pasó con alguna letra, que recién años después la entendiste?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ENTRA Y SALE", AC)
    x, y = 240, 222
    m = 4 * math.sin(t * 2)
    tp.rect(x - 28, y + 74, x + 28, y + 124, fill=(236, 188, 150), outline=TINTA, w=5)
    tp.rect(x - 86, y + 110, x + 86, y + 150, fill=(60, 140, 90), outline=TINTA, w=5, r=20)
    for s in (-1, 1):
        tp.circle(x + s * 92, y + 8, 24, fill=(236, 188, 150), outline=TINTA, w=5)
        tp.arc(x + s * 92, y + 8, 12, 60 if s < 0 else -120, 300 if s < 0 else 120, 4, (180, 120, 90))
    tp.ellipse(x - 90, y - 92, x + 90, y + 98, fill=(236, 188, 150), outline=TINTA, w=6)
    tp.poly([(x - 90, y - 20), (x - 84, y - 68), (x - 40, y - 104), (x + 30, y - 106), (x + 82, y - 70), (x + 90, y - 20), (x + 62, y - 52), (x - 56, y - 54)], fill=(74, 46, 30), outline=TINTA, w=5)
    for d in (-1, 1):
        tp.arc(x + d * 32, y + 4, 13, 190, 350, 6, TINTA)
        tp.circle(x + d * 56, y + 34, 10, fill=(250, 160, 140))
    tp.arc(x, y + 34, 24, 15, 165, 6, TINTA)
    for i in range(5):
        u = (t * 0.32 + i / 5) % 1
        a = 24 + 432 * u
        if abs(a - 240) > 104:
            P.nota(tp, a - 6, y + 14 + 12 * math.sin(u * 14 + i), 0.86, (AC, COLOR, (240, 160, 40))[i % 3])


SPEC = P.spec(
    280, "verde", "bossa", ['LES ENCANTABA', 'Y NO LE HACÍAN', 'NI CASO'], 'Ezequiel', 'ni caso', '¡NI CASO!',
    fondos=[(None, 112), ('cantante', 91), ('Te paso', 99)],
    poses=[(None, 'señala'), ('ni caso', 'susto'), ('Ezequiel', 'explica'), ('cantante', 'festeja'), ('Oian', 'explica'), ('Te paso', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Ezequiel', 'linda', 'EZEQUIEL 33:32:', 'COMO UN CANTANTE'), ('linda', 'Oian', 'LINDA VOZ,', 'Y TOCA BIEN'), ('Oian', 'Te paso', 'OÍAN, PERO NO', 'CAMBIABAN NADA')],
    preg=('Te paso', '¿Qué letra entendiste', 'años después?'),
    lado='der', transicion='persiana', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
