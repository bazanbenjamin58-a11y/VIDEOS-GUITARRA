"""602 La canción nueva, nueve veces."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=602, nombre='La canción nueva, nueve veces', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 74),
           texto='¡La Biblia nombra una canción nueva nueve veces! Seis en los salmos, una en Isaías y dos en el Apocalipsis: cantad cántico nuevo. ¿Por qué nueva? El salmo noventa y ocho lo explica: porque hizo maravillas. O sea, si pasó algo nuevo, ¡que haya canción nueva! ¿Y vos, seguís con los mismos tres temas? ¿Cuándo sacaste el último?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("p", "m"), 2.6)
    B = (18, 30, 16)
    s = math.sin(t * 2.4)
    if k == 0:
        n = min(9, int((t - (TT["a"] - 0.2 if TT else 0)) * (2.4 if TT else 4.4)) + 1) if (not TT or t > TT["a"] - 0.2) else 0
        P.tit(tp, w, "CÁNTICO NUEVO × %d" % n if n else "¿CUÁNTAS VECES?", AC, m=40)
        L = ("SALMO 33", "SALMO 40", "SALMO 96", "SALMO 98", "SALMO 144", "SALMO 149", "ISAÍAS 42", "APOC. 5", "APOC. 14")
        for i, l in enumerate(L):
            x, y = 104 + (i % 3) * 136, 128 + (i // 3) * 88
            ya = i < n
            e = 1.1 if i == n - 1 else 1
            tp.rect(x - 60 * e, y - 36 * e, x + 60 * e, y + 36 * e, fill=((255, 246, 200), (200, 240, 255), (255, 214, 226))[0 if i < 6 else 1 if i == 6 else 2] if ya else (54, 74, 50), outline=B, w=4, r=9)
            if ya:
                tp.text(x, y - 17, l, "arialblack", 17 * e, B)
                tp.text(x, y + 12, "NUEVO", "arialblack", 18 * e, (60, 140, 40))
            else:
                tp.text(x, y, "?", "arialblack", 36, (110, 140, 100))
        return
    P.tit(tp, w, "¡PASÓ ALGO NUEVO!" if k == 1 else "¡OTRA VEZ NO!", AC, m=42)
    tp.rect(34, 82, 446, 360, fill=(255, 224, 130) if k == 1 else (150, 170, 190))
    if k == 1:
        P.rayos(tp, 240, 214, 100, 128, 22, (255, 246, 200), t, 11)
        tp.rect(34, 330, 446, 360, fill=(140, 190, 100), outline=B, w=4)
        P.figura(tp, 226, 352, 1.12, (80, 170, 90), pelo=(70, 46, 36), guita="criolla", boca=0.9, falda=None, largo=False, pant=(70, 80, 120), borde=B)
        P.notas(tp, t * 0.6, 60, 160, 130, 300, 4, (206, 70, 60), 1.1)
        P.notas(tp, t * 0.6 + 1, 330, 420, 200, 320, 3, (60, 110, 190), 1.1)
    else:
        tp.rect(34, 330, 446, 360, fill=(120, 130, 150), outline=B, w=4)
        P.figura(tp, 128, 352, 1.0, (120, 130, 150), pelo=(70, 46, 36), guita="criolla", boca=-0.3, falda=None, largo=False, pant=(70, 80, 120), borde=B)
        for i in range(3):
            y = 124 + i * 56
            tp.rect(254, y - 22, 436, y + 22, fill=(250, 250, 240), outline=B, w=4, r=6)
            tp.text(345, y, ("TEMA DE SIEMPRE", "EL OTRO", "EL MISMO")[i], "arialblack", (15, 19, 19)[i], B)
        y = 124 + 3 * 56 + 4
        tp.rect(254, y - 24, 436, y + 24, fill=(255, 226, 90) if s > 0 else (255, 240, 170), outline=B, w=5, r=6)
        tp.text(345, y, "¿Y EL CUARTO?", "arialblack", 18, (190, 50, 40))


SPEC = P.spec(
    602, "lima", "pop", ['NUEVE VECES', 'PIDE UNA', 'CANCIÓN NUEVA'], 'salmos', 'nueve', '¡NUEVE!',
    fondos=[(None, 164), ('Por que nueva', 87), ('mismos', 96)],
    poses=[(None, 'señala'), ('nueve', 'susto'), ('salmos', 'explica'), ('maravillas', 'festeja'), ('mismos', 'explica'), ('Cuando', 'señala')],
    dibujo=dibujo,
    tarjetas=[('salmos', 'Por que nueva', '6 SALMOS, ISAÍAS', 'Y APOCALIPSIS'), ('Por que nueva', 'Y vos', '«PORQUE HA HECHO', 'MARAVILLAS»'), ('Y vos', 'Cuando', '¿OTRA VEZ LOS', 'MISMOS 3?')],
    preg=('Cuando', '¿Cuándo sacaste', 'el último?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'seis en los', 'p': 'por que nueva', 'm': 'los mismos'})
