"""319 La canción más antigua estaba en una piedra."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["pizarra"]

CFG = dict(num=319, nombre='La canción más antigua estaba en una piedra', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("pizarra", 60),
           texto='¡La canción completa más antigua del mundo estaba en una piedra, y la usaban para apoyar macetas! Tiene casi dos mil años. Un griego, Seikilos, la mandó grabar en una columna. Dice: mientras vivas, brillá, y no estés triste por nada. ¿Qué frase dejarías grabada vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CASI 2000 AÑOS", AC)
    x = 240
    s = 5 * math.sin(t * 1.9)
    tp.line([(x, 132), (x - 4 + s, 104)], 6, (120, 200, 110))
    for i in range(6):
        q = i * math.pi / 3 + 0.2 * math.sin(t)
        tp.circle(x - 4 + s + 13 * math.cos(q), 98 + 13 * math.sin(q), 8, fill=(255, 130, 120))
    tp.circle(x - 4 + s, 98, 8, fill=(255, 214, 90))
    for d in (-1, 1):
        tp.ellipse(x + d * 16 - 14, 116, x + d * 16 + 14, 130, fill=(120, 200, 110))
    tp.poly([(x - 34, 130), (x + 34, 130), (x + 25, 168), (x - 25, 168)], fill=(206, 104, 62), outline=(120, 56, 30), w=4)
    tp.rect(x - 38, 124, x + 38, 138, fill=(222, 122, 78), outline=(120, 56, 30), w=4, r=4)
    tp.rect(x - 92, 168, x + 92, 186, fill=(214, 208, 192), outline=(120, 116, 104), w=4, r=4)
    tp.rect(x - 78, 186, x + 78, 362, fill=(196, 190, 174), outline=(120, 116, 104), w=4)
    tp.rect(x - 78, 188, x - 60, 360, fill=(222, 218, 204))
    ls = ("ΟΣΟΝ ΖΗΣ", "ΦΑΙΝΟΥ", "ΜΗΔΕΝ ΟΛΩΣ", "ΣΥ ΛΥΠΟΥ")
    n = int(t * 1.3) % 5
    for i, l in enumerate(ls):
        tp.text(x + 6, 212 + i * 38, l, "arialblack", min(27, 134 / (0.72 * len(l))), (200, 84, 20) if i == n else (104, 98, 86))
    P.notas(tp, t, 58, 118, 330, 120, 3, AC, 0.9)
    P.notas(tp, t + 1.1, 362, 420, 330, 120, 3, AC, 0.9)


SPEC = P.spec(
    319, "pizarra", "epica", ['LA CANCIÓN MÁS', 'ANTIGUA ESTABA', 'BAJO UNA MACETA'], 'Tiene', 'macetas', '¡UNA MACETA!',
    fondos=[(None, 129), ('Un griego', 107), ('Dice', 105)],
    poses=[(None, 'señala'), ('macetas', 'susto'), ('Tiene', 'explica'), ('Un griego', 'explica'), ('Dice', 'festeja'), ('Que frase', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Tiene', 'Dice', 'LA COLUMNA', 'DE SEIKILOS'), ('Dice', 'y no', 'MIENTRAS VIVAS,', 'BRILLÁ'), ('y no', 'Que frase', 'NO ESTÉS TRISTE', 'POR NADA')],
    preg=('Que frase', '¿Qué frase', 'dejarías vos?'),
    lado='der', transicion='fundido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
