"""269 Arrancar a los 70 también sirve."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=269, nombre='Arrancar a los 70 también sirve', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 60),
           texto='¿Arrancar a los setenta? ¡Tu cerebro te lo agradece! En Ginebra, personas de sesenta y dos a setenta y ocho años estudiaron música durante seis meses, sin haber tocado nunca. ¿El resultado? Mejoraron la memoria. Nunca es tarde para agarrar la guitarra. ¿A qué edad arrancaste vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "PRIMERA CLASE", AC)
    m = 5 * math.sin(t * 6)
    P.monigote(tp, 150, 352, 1.62, (200, 90, 70), pelo=(236, 236, 240), brazos=(38, 46 + m), boca=0.2, pant=(60, 80, 120))
    guitar(tp, 138, 258, 0.3, 64, "criolla")
    for d in (-1, 1):
        tp.circle(150 + d * 11, 154, 10, outline=TINTA, w=3)
    P.notas(tp, t, 210, 262, 190, 100, 2, AC, 0.8)
    for i, (s, v_) in enumerate((("MES 1", 0.34), ("MES 3", 0.62), ("MES 6", 0.95))):
        y = 134 + i * 78
        k = smooth(min(1, max(0, (t % 4) * 1.4 - i * 0.7)))
        tp.text(330, y - 18, s, "arialblack", 21, TINTA)
        tp.rect(272, y, 448, y + 24, fill=(222, 236, 234), outline=TINTA, w=3, r=8)
        if k > 0.05:
            tp.rect(272, y, 272 + 176 * v_ * k, y + 24, fill=AC, outline=TINTA, w=3, r=8)
    tp.text(360, 340, "MEMORIA", "arialblack", 26, AC)


SPEC = P.spec(
    269, "turquesa", "milonga", ['ARRANCÓ', 'A LOS 70 Y SU', 'CEREBRO MEJORÓ'], 'Ginebra', 'agradece', '¡NUNCA ES TARDE!',
    fondos=[(None, 90), ('Ginebra', 111), ('tarde', 120)],
    poses=[(None, 'señala'), ('agradece', 'festeja'), ('Ginebra', 'explica'), ('resultado', 'explica'), ('memoria', 'festeja'), ('A que edad', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Ginebra', 'resultado', 'DE 62 A 78 AÑOS', 'SIN HABER TOCADO'), ('resultado', 'tarde', 'EN 6 MESES,', 'MEJOR MEMORIA'), ('tarde', 'A que edad', 'NUNCA ES TARDE', 'PARA EMPEZAR')],
    preg=('A que edad', '¿A qué edad', 'arrancaste vos?'),
    lado='der', transicion='circulo', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
