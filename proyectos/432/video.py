"""432 Lamento boliviano no es de los Enanitos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=432, nombre='Lamento boliviano no es de los Enanitos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 64),
           texto='¡Lamento boliviano no es de los Enanitos Verdes! La escribieron Natalio Faingold y Dimi Bass para otra banda de Mendoza: Alcohol Etílico, en los años ochenta. Casi diez años después, los Enanitos hicieron su versión… ¡y la cantó todo el continente! ¿Vos conocías la original?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LA MISMA CANCIÓN", AC, m=38)
    B = (58, 32, 20)
    tp.rect(28, 80, 452, 362, fill=(255, 214, 170))
    tp.circle(240, 176, 58, fill=(255, 240, 196))
    tp.poly([(28, 262), (90, 176), (128, 214), (196, 130), (240, 186), (290, 146), (352, 214), (396, 176), (452, 250), (452, 300), (28, 300)], fill=(176, 120, 140))
    for x, y in ((196, 130), (290, 146), (90, 176)):
        tp.poly([(x, y), (x - 20, y + 26), (x - 6, y + 20), (x + 4, y + 30), (x + 18, y + 23)], fill=WHITE)
    tp.rect(28, 262, 452, 362, fill=(150, 170, 90))
    for r, y in enumerate((276, 296)):
        for i in range(11):
            x = 46 + i * 39 + (18 if r else 0)
            if x < 440:
                tp.line([(x, y + 14), (x, y)], 4, (110, 72, 40))
                tp.circle(x, y - 4, 10, fill=(90, 140, 60))
                tp.circle(x + 4, y + 4, 4, fill=(120, 50, 130))
    u = P.paso(t, TT, "x", dur=0.5)
    for k, (cx, col, a, b, an) in enumerate(((132, (226, 70, 60), "ALCOHOL", "ETÍLICO", "AÑOS 80"), (348, (40, 150, 90), "ENANITOS", "VERDES", "1994"))):
        on = (u < 0.5) == (k == 0)
        s = 1.0 + (0.06 * abs(math.sin(t * 7)) if on else -0.06)
        y = 196 - (8 * abs(math.sin(t * 7)) if on else 0)
        tp.rect(cx - 82 * s, y - 62 * s, cx + 82 * s, y + 62 * s, fill=col, outline=B, w=5, r=12)
        tp.rect(cx - 70 * s, y - 52 * s, cx + 70 * s, y + 4 * s, fill=(255, 250, 238), outline=B, w=3, r=6)
        tp.text(cx, y - 37 * s, a, "arialblack", 19 * s, B)
        tp.text(cx, y - 13 * s, b, "arialblack", 19 * s, B)
        for d in (-1, 1):
            tp.circle(cx + d * 34 * s, y + 28 * s, 16 * s, fill=(250, 246, 236), outline=B, w=4)
            for j in range(3):
                q = (t * 6 if on else 0.4) + j * 2.094
                tp.line([(cx + d * 34 * s, y + 28 * s), (cx + d * 34 * s + 11 * s * math.cos(q), y + 28 * s + 11 * s * math.sin(q))], 4, B)
        tp.rect(cx - 52, 318, cx + 52, 350, fill=WHITE if not on else (255, 226, 90), outline=B, w=4, r=9)
        tp.text(cx, 334, an, "arialblack", 18, B)
        if on:
            P.notas(tp, t, cx - 60, cx + 60, y - 62, 92, 3, (200, 40, 50) if k == 0 else (20, 120, 70), 0.6)
    m = smooth(u)
    tp.line([(202, 334), (276, 334)], 6, B)
    tp.poly([(276, 322), (291, 334), (276, 346)], fill=B)
    tp.circle(206 + 62 * m, 334, 9, fill=(226, 70, 60), outline=B, w=3)


SPEC = P.spec(
    432, "naranja", "rock", ['ESTE HIMNO DEL', 'ROCK NO ES DE', 'LOS ENANITOS'], 'escribieron', 'Enanitos', '¡NO ES DE ELLOS!',
    fondos=[(None, 139), ('Mendoza', 96), ('diez', 103)],
    poses=[(None, 'señala'), ('Enanitos', 'susto'), ('escribieron', 'explica'), ('Mendoza', 'explica'), ('canto', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('escribieron', 'Mendoza', 'FAINGOLD Y BASS,', 'LOS AUTORES'), ('Mendoza', 'diez', 'ALCOHOL ETÍLICO,', 'DE MENDOZA'), ('diez', 'Vos', 'LOS ENANITOS,', 'AÑO 1994')],
    preg=('Vos', '¿Conocías', 'la original?'),
    lado='izq', transicion='persiana', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Casi diez'})
