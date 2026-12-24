"""362 El jueguito que citó Jesús."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=362, nombre='El jueguito que citó Jesús', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 66),
           texto='¡Jesús citó una cancioncita que cantaban los chicos en la plaza! Decía así: les tocamos la flauta, y no bailaron; les cantamos algo triste, y no lloraron. La usó para hablar de la gente a la que nada le viene bien. ¡Ni la fiesta, ni el lamento! ¿A quién le mandarías este video?')


def dibujo(tp, w, h, t, ki):
    k = int(P.paso(t, TT, "x") > 0.5)
    P.tit(tp, w, "¿Y SI ES TRISTE?" if k else "¿BAILAMOS?", AC, m=40)
    tp.rect(46, 326, 452, 352, fill=(230, 214, 180), outline=TINTA, w=3)
    for i in range(6):
        tp.line([(70 + i * 68, 328), (58 + i * 68, 350)], 2, (190, 170, 130))
    b = 9 * abs(math.sin(t * 6)) if not k else 0
    P.monigote(tp, 116, 338 - b, 1.12, (240, 130, 60), pelo=(60, 36, 24), brazos=(74, 30 if not k else 40), boca=0, pant=(60, 110, 160))
    if not k:
        tp.line([(108, 222 - b), (168, 236 - b)], 9, TINTA)
        tp.line([(108, 222 - b), (168, 236 - b)], 5, (240, 220, 160))
    P.monigote(tp, 206, 338 - (10 * abs(math.cos(t * 6)) if not k else 0), 1.0, (120, 180, 90), pelo=(130, 70, 30), brazos=(150 + 14 * math.sin(t * 9), 150 - 14 * math.sin(t * 9)) if not k else (24, 24), boca=0.6 if not k else 0, pant=(120, 180, 90))
    P.notas(tp, t, 96, 236, 192, 96, 4, AC if not k else (110, 130, 170), 0.75)
    if k:
        for x, d in ((116, 0), (206, 0.5)):
            v = (t * 1.2 + d) % 1
            for s in (-1, 1):
                tp.ellipse(x + s * 9 - 3, 226 + 40 * v, x + s * 9 + 3, 235 + 40 * v, fill=(90, 160, 240))
    for i, x in enumerate((330, 408)):
        P.monigote(tp, x, 338, 1.12, ((150, 156, 176), (176, 160, 150))[i], pelo=((90, 60, 40), (30, 24, 22))[i], brazos=(26, 26), boca=0, pant=(110, 116, 136))
        y = 338 - 136 * 1.12
        tp.rect(x - 34, 262, x + 34, 278, fill=((130, 136, 156), (156, 140, 130))[i], outline=TINTA, w=3, r=7)
    tp.rect(296, 96, 446, 158, fill=WHITE, outline=TINTA, w=4, r=16)
    tp.poly([(356, 156), (380, 156), (366, 176)], fill=WHITE)
    tp.line([(356, 159), (366, 176), (380, 159)], 4, TINTA)
    tp.text(371, 127, "BLEH..." if k else "NAH...", "arialblack", 28, TINTA)


SPEC = P.spec(
    362, "turquesa", "folk", ['JESÚS CITÓ UNA', 'CANCIONCITA DE', 'CHICOS'], 'Decia', 'plaza', '¡EN LA PLAZA!',
    fondos=[(None, 137), ('La uso', 164), ('Ni la', 159)],
    poses=[(None, 'señala'), ('plaza', 'susto'), ('Decia', 'explica'), ('La uso', 'explica'), ('Ni la', 'festeja'), ('A quien', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Decia', 'les cantamos', 'TOCAMOS FLAUTA', 'Y NO BAILARON'), ('les cantamos', 'La uso', 'ALGO TRISTE,', 'Y NO LLORARON'), ('La uso', 'A quien', 'NADA LES', 'VIENE BIEN')],
    preg=('A quien', '¿A quién se lo', 'mandarías?'),
    lado='izq', transicion='circulo', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'les cantamos'})
