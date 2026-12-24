"""608 Seis hijos, y todos en la banda."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=608, nombre='Seis hijos, y todos en la banda', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 74),
           texto='¡Este papá tenía seis hijos, y los seis tocaban con él! Se llamaba Jedutún, y era músico del rey David. Primera de Crónicas veinticinco los nombra uno por uno, y cuenta que el papá dirigía con el arpa. Su nombre quedó arriba de tres salmos: el treinta y nueve, el sesenta y dos y el setenta y siete. ¿Quién más toca en tu familia?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("u", "s"), 2.4)
    B = (20, 50, 56)
    P.tit(tp, w, ("LA FAMILIA JEDUTÚN", "UNO POR UNO", "TRES SALMOS")[k], AC, m=46)
    s = math.sin(t * 3)
    if k == 2:
        tp.rect(44, 82, 446, 360, fill=(190, 226, 226))
        for i, n in enumerate((39, 62, 77)):
            x, y = 112 + i * 133, 222 + 5 * math.sin(t * 2.4 + i)
            tp.rect(x - 56, y - 104, x + 56, y + 104, fill=(252, 244, 220), outline=B, w=5, r=8)
            tp.text(x, y - 74, "SALMO", "arialblack", 21, B)
            tp.text(x, y - 26, str(n), "arialblack", 54, (0, 140, 140))
            tp.line([(x - 40, y + 12), (x + 40, y + 12)], 3, (180, 160, 130))
            tp.text(x, y + 36, "PARA", "arialblack", 14, B)
            tp.text(x, y + 60, "JEDUTÚN", "arialblack", 18, (190, 70, 50))
        return
    tp.rect(44, 82, 446, 360, fill=(250, 222, 170))
    tp.rect(44, 326, 446, 360, fill=(210, 166, 110), outline=B, w=4)
    N = ("GEDALÍAS", "ZERI", "JESAÍAS", "HASABÍAS", "MATATÍAS", "SIMEI")
    a = int(((t - TT["u"]) if TT and k else t % 2.4) * 2.6) if k else -1
    if not TT and k:
        a = int((t % 2.4) * 2.6)
    C = ((200, 90, 70), (90, 140, 180), (110, 150, 90), (170, 110, 170), (220, 160, 70), (100, 110, 160))
    P.figura(tp, 112, 352, 1.06, (150, 70, 60), pelo=(200, 196, 190), brazos=(30, 56), codos=(80, 60), boca=0.8, falda="larga", largo=False, faja=(240, 214, 130), barba=(200, 196, 190), borde=B)
    P.lira(tp, 156, 266, 0.56, (214, 150, 80), B, ang=8 + 2 * s, t=t)
    for i in range(6):
        x, y = 222 + (i % 3) * 84, 238 + (i // 3) * 114
        es = i == a
        dy = 8 * abs(math.sin(t * 7)) if es else 0
        P.monigote(tp, x, y - dy, 0.72, C[i], pelo=((60, 40, 30), (90, 60, 40), (40, 30, 30))[i % 3], brazos=(40, 70 + 8 * s), boca=0.9 if es else 0.4, borde=B)
        P.lira(tp, x + 25, y - 50 - dy, 0.34, (230, 170, 90), B, ang=6, t=t + i)
        if es:
            tp.rect(x - 42, y - 146, x + 42, y - 118, fill=(255, 226, 110), outline=B, w=3, r=5)
            tp.text(x, y - 132, N[i], "arialblack", 14, B)


SPEC = P.spec(
    608, "turquesa", "milonga", ['SEIS HIJOS,', '¡Y TODOS EN', 'LA BANDA!'], 'Jedutun', 'seis', '¡QUÉ RUIDO!',
    fondos=[(None, 153), ('dirigia', 159), ('tres salmos', 107)],
    poses=[(None, 'señala'), ('seis', 'susto'), ('Jedutun', 'explica'), ('dirigia', 'festeja'), ('tres salmos', 'explica'), ('Quien mas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Jedutun', 'Primera', 'JEDUTÚN, MÚSICO', 'DE DAVID'), ('Primera', 'Su nombre', 'SEIS HIJOS CON', 'PAPÁ AL ARPA'), ('Su nombre', 'Quien mas', 'ESTÁ EN LOS', 'SALMOS 39, 62 Y 77')],
    preg=('Quien mas', '¿Quién toca', 'en tu familia?'),
    lado='der', transicion='circulo', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'u': 'uno por uno', 's': 'tres salmos'})
