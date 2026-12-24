"""657 El grillo que dice la temperatura."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=657, nombre='El grillo que dice la temperatura', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 72),
           texto='¡Los grillos te dicen la temperatura! Y no es cuento: lo publicó el físico Amos Dolbear en mil ochocientos noventa y siete. Cuando hace calor, el grillo canta más rápido; cuando refresca, afloja. ¿Cómo se hace? Contá los cri cri de ocho segundos, sumale cinco, ¡y tenés los grados! Es aproximado, pero funciona. ¿Lo probás esta noche?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "h"), 2.3)
    B = (24, 60, 44)
    P.tit(tp, w, ("¡CRI, CRI, CRI!", "CON CALOR, MÁS", "¡21 GRADOS!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def grillo(x, y, e, v):
        a = 5 * math.sin(t * v)
        z = P.giro(x, y, e, 0)
        for d, x0 in ((0, 26), (1, 6)):
            tp.line([z(x0, 8), z(x0 + 44, -46 + d * 6), z(x0 + 66, 40)], 15 * e, B)
            tp.line([z(x0, 8), z(x0 + 44, -46 + d * 6), z(x0 + 66, 40)], 9 * e, (120, 170, 70))
        for x0 in (-36, -14, 8):
            tp.line([z(x0, 14), z(x0 - 10, 40)], 6 * e, B)
        tp.ellipse(*z(-58, -20), *z(54, 24), fill=(150, 200, 80), outline=B, w=5 * e)
        tp.poly([z(-34, -16), z(20, -34 - a), z(72, -8 - a), z(30, 2)], fill=(110, 160, 60), outline=B, w=4 * e)
        tp.poly([z(-34, -16), z(20, -26 + a), z(66, 2 + a), z(26, 8)], fill=(190, 226, 120), outline=B, w=4 * e)
        tp.circle(*z(-62, -12), 25 * e, fill=(150, 200, 80), outline=B, w=5 * e)
        tp.circle(*z(-70, -18), 8 * e, fill=WHITE, outline=B, w=3 * e)
        tp.circle(*z(-72, -18), 3.4 * e, fill=B)
        tp.arc(*z(-70, -4), 8 * e, 20, 150, 3.5 * e, B)
        tp.line([z(-66, -34), z(-90, -70), z(-124, -84)], 4 * e, B)
        tp.line([z(-56, -36), z(-62, -78), z(-88, -106)], 4 * e, B)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(30, 50, 80))
        tp.circle(394, 126, 27, fill=(255, 244, 200))
        for i in range(12):
            tp.circle(46 + (i * 71) % 320, 94 + (i * 37) % 90, 2, fill=WHITE)
        for i in range(16):
            x = 34 + i * 27
            tp.poly([(x - 9, 360), (x + 9, 360), (x + 10 * math.sin(i * 1.3 + t), 300 - (i * 17) % 34)], fill=((60, 130, 80), (46, 106, 70))[i % 2])
        grillo(250, 262, 1.25, 34)
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            tp.arc(330, 224, 26 + 66 * u, -60, 40, 6, (255, 226, 120))
        tp.text(286, 128, "¡CRI!", "arialblack", 24 + 4 * s, (255, 226, 120))
    elif k == 1:
        for i, (c, n, v, g, x0) in enumerate((((255, 206, 130), "30 °C", 40, 0.86, 28), ((170, 206, 236), "10 °C", 9, 0.3, 240))):
            tp.rect(x0, 82, x0 + 212, 360, fill=c)
            grillo(x0 + 112, 298, 0.72, v)
            x = x0 + 40
            tp.rect(x - 11, 104, x + 11, 226, fill=WHITE, outline=B, w=4, r=11)
            tp.circle(x, 232, 18, fill=(220, 50, 50), outline=B, w=4)
            tp.rect(x - 5, 226 - 112 * g, x + 5, 226, fill=(220, 50, 50))
            tp.text(x0 + 134, 128, n, "arialblack", 30, ((200, 60, 30), (40, 80, 160))[i])
            m = 5 if i == 0 else 2
            for j in range(m):
                tp.text(x0 + 92 + (j % 3) * 42, 176 + (j // 3) * 28 + 3 * math.sin(t * v * 0.4 + j), "CRI", "arialblack", 18, B)
        tp.line([(240, 82), (240, 360)], 5, WHITE)
    else:
        tp.rect(28, 82, 452, 360, fill=(226, 240, 206))
        r_ = P.tramo(t, TT, "h", 2.6, 3.2)
        n = min(16, int(18 * r_))
        tp.circle(108, 172, 66, fill=WHITE, outline=B, w=7)
        tp.rect(98, 92, 118, 108, fill=B)
        a = 2 * math.pi * min(1, r_ * 1.12)
        tp.poly([(108, 172)] + [(108 + 56 * math.sin(a * j / 24), 172 - 56 * math.cos(a * j / 24)) for j in range(25)], fill=(255, 206, 90))
        tp.text(108, 172, "8 s", "arialblack", 35, B)
        tp.text(108, 262, "%d CRI" % n, "arialblack", 31, (30, 130, 60))
        tp.text(108, 296, "+ 5", "arialblack", 31, (220, 70, 40))
        tp.line([(48, 318), (168, 318)], 5, B)
        tp.text(108, 340, "= %d °C" % (n + 5), "arialblack", 31, B)
        P.figura(tp, 330, 354, 1.12, (90, 160, 210), pelo=(90, 60, 40), brazos=(152, 26), codos=(66, 20), boca=0.8, falda=None, largo=False, pant=(60, 70, 110), borde=B)
        for i in range(2):
            u = (t * 0.9 + i / 2) % 1
            tp.arc(276, 162, 20 + 40 * u, 130, 230, 5, (60, 150, 80))
        tp.text(406, 118 + 4 * s, "¡21!", "arialblack", 30, (220, 70, 40))


SPEC = P.spec(
    657, "verde", "lofi", ['LOS GRILLOS', 'TE DICEN LA', 'TEMPERATURA'], 'Y no es', 'temperatura', '¿¡LOS GRILLOS!?',
    fondos=[(None, 124), ('Cuando hace', 110), ('Como se hace', 93)],
    poses=[(None, 'señala'), ('temperatura', 'susto'), ('Y no es', 'explica'), ('Cuando hace', 'explica'), ('Conta', 'explica'), ('los grados', 'festeja'), ('Lo probas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Y no es', 'Cuando hace', 'AMOS DOLBEAR,', 'AÑO 1897'), ('Cuando hace', 'Como se hace', 'MÁS CALOR,', 'MÁS CRI CRI'), ('Como se hace', 'Lo probas', 'CRI EN 8 SEGUNDOS', '+ 5 = GRADOS')],
    preg=('Lo probas', '¿Lo probás', 'esta noche?'),
    lado='izq', transicion='circulo', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'Cuando hace', 'h': 'Cómo se hac'})
