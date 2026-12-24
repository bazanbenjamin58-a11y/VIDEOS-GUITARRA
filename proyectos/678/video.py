"""678 La guitarra de diez cuerdas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=678, nombre='La guitarra de diez cuerdas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 76),
           texto='¡A este guitarrista seis cuerdas no le alcanzaban: pidió diez! Narciso Yepes notaba algo raro: en la guitarra común, unas notas quedan resonando y otras se apagan enseguida. En mil novecientos sesenta y cuatro, con el luthier José Ramírez, sumó cuatro cuerdas graves, para que las doce notas resonaran igual. Decía que no había inventado nada. ¿Te animás a afinarla?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("d", "i"), 2.3)
    B = (24, 60, 44)
    P.tit(tp, w, ("NO TODAS RESUENAN", "SEIS + CUATRO", "¡AHORA SÍ, PAREJITAS!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    N = ("DO", "", "RE", "", "MI", "FA", "", "SOL", "", "LA", "", "SI")

    def barras(H, c0, c1):
        tp.rect(28, 82, 452, 360, fill=(230, 244, 226))
        tp.line([(46, 318), (434, 318)], 5, B)
        for i in range(12):
            x = 64 + i * 32
            h = 0.9 * H[i] * (1 + 0.04 * math.sin(t * 9 + i))
            tp.rect(x - 12, 318 - h, x + 12, 318, fill=c1 if H[i] > 90 else c0, outline=B, w=4, r=4)
            if N[i]:
                tp.text(x, 338, N[i], "arialblack", 17, B)
            else:
                tp.text(x, 337, "#", "arialblack", 13, (110, 140, 120))
    if k == 0:
        barras((56, 22, 150, 26, 190, 40, 20, 140, 24, 178, 24, 160), (190, 200, 190), (60, 170, 90))
        tp.text(150, 112, "RESUENA", "arialblack", 21, (30, 130, 60))
        tp.text(338, 112, "SE APAGA", "arialblack", 21, (150, 90, 80))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 226, 180))
        for q, (x, n) in enumerate(((128, 6), (338, 10))):
            wd = 27 if n == 6 else 47
            tp.poly([(x + 97 * math.cos(math.pi + a * math.pi / 24), 360 + 104 * math.sin(math.pi + a * math.pi / 24)) for a in range(25)], fill=(226, 160, 90), outline=B, w=6)
            tp.circle(x, 324, 30 + n, fill=(80, 46, 30), outline=(160, 96, 56), w=6)
            tp.rect(x - wd, 132, x + wd, 296, fill=(70, 42, 32), outline=B, w=5)
            for i in range(6):
                tp.line([(x - wd + 3, 152 + i * 25), (x + wd - 3, 152 + i * 25)], 4, (214, 206, 190))
            for i in range(n):
                xx = x - wd + 7 + i * (2 * wd - 14) / (n - 1)
                new = n == 10 and i < 4
                v_ = 1.4 * math.sin(t * 28 + i) if new else 0
                tp.line([(xx, 132), (xx + v_, 246), (xx, 360)], 4.4 if new else 2.4, (255, 210, 70) if new else (246, 240, 226))
            tp.rect(x - 34, 92, x + 34, 128, fill=(30, 130, 60) if n == 10 else WHITE, outline=B, w=5, r=9)
            tp.text(x, 110, str(n), "arialblack", 28, WHITE if n == 10 else B)
        tp.line([(208, 206), (246, 206)], 11, (220, 80, 40))
        tp.poly([(242, 188), (268, 206), (242, 224)], fill=(220, 80, 40))
    else:
        barras((172, 166, 176, 170, 180, 168, 172, 178, 166, 176, 170, 174), (60, 170, 90), (255, 190, 60))
        tp.text(240, 112 + 2 * s, "¡TODAS RESUENAN!", "arialblack", 24, (30, 130, 60))


SPEC = P.spec(
    678, "verde", "vals", ['SEIS CUERDAS', 'NO ALCANZAN:', '¡PIDIÓ DIEZ!'], 'Narciso', 'pidio diez', '¿¡DIEZ CUERDAS!?',
    fondos=[(None, 156), ('En mil nov', 80), ('para que las', 91)],
    poses=[(None, 'señala'), ('pidio diez', 'susto'), ('Narciso', 'explica'), ('unas notas', 'explica'), ('En mil nov', 'explica'), ('para que las', 'festeja'), ('Decia que', 'explica'), ('Te animas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Narciso', 'En mil nov', 'UNAS SUENAN MÁS', 'QUE OTRAS'), ('En mil nov', 'para que las', 'JOSÉ RAMÍREZ,', 'AÑO 1964'), ('para que las', 'Te animas', 'LAS 12 NOTAS', 'POR IGUAL')],
    preg=('Te animas', '¿Te animás', 'a afinarla?'),
    lado='der', transicion='persiana', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'d': 'En mil novecientos s', 'i': 'para que las'})
