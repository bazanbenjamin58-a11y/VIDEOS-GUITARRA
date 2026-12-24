"""427 El instrumento que hacen las termitas."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=427, nombre='El instrumento que hacen las termitas', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 66),
           texto='¡Este instrumento lo fabrican las termitas! El didgeridoo es de los pueblos originarios del norte de Australia. Las termitas se comen el corazón del eucalipto, y dejan un tubo hueco. Después lo limpian, lo decoran, ¡y a soplar! Se toca sin parar, respirando por la nariz. ¿Escuchaste uno?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "LUTHIERS MUY CHIQUITOS", AC, m=34)
    B = (58, 32, 16)
    c = t % 5
    k = min(1, c / 2.3)
    tp.poly(P.suave([(34, 118), (150, 124), (290, 118), (444, 104), (450, 156), (444, 210), (290, 196), (150, 190), (34, 194)], 5), fill=(176, 110, 58), outline=B, w=5)
    tp.poly([(44, 134), (430, 128), (430, 186), (44, 180)], fill=(232, 190, 130))
    for j in range(5):
        tp.line([(52, 140 + j * 9), (424, 136 + j * 11)], 2, (206, 158, 100))
    xe = 436 - 390 * k
    tp.poly([(436, 124), (xe, 134 + 6 * math.sin(t * 9)), (xe - 12, 158), (xe, 180 + 5 * math.sin(t * 8)), (436, 190)], fill=(70, 40, 24))
    if c < 2.5:
        for j in range(5):
            x = xe + 4 + j * 30 + 4 * math.sin(t * 9 + j * 2)
            y = 158 + 13 * math.sin(j * 2.6 + t * 2)
            if 46 < x < 424:
                for a in (-1, 0, 1):
                    tp.line([(x + a * 6, y), (x + a * 7 - 2, y + 9 * (1 if (int(t * 14) + a) % 2 else -1))], 2, (250, 226, 170))
                tp.ellipse(x - 4, y - 6, x + 17, y + 6, fill=(250, 226, 170), outline=B, w=2)
                tp.circle(x - 7, y, 6, fill=(230, 150, 70), outline=B, w=2)
        for j in range(4):
            u = (t * 1.3 + j / 4) % 1
            tp.circle(xe + 8 + 14 * math.sin(j * 5), 176 + 34 * u, 3, fill=(206, 158, 100))
    else:
        for j in range(3):
            u = (t * 1.1 + j / 3) % 1
            tp.arc(404, 157, 18 + 30 * u, -34, 34, 5, P.lerp3((255, 206, 110), (176, 110, 58), u))
    g = smooth(min(1, max(0, (c - 2.5) / 0.4)))
    cols = ((250, 244, 226), (214, 80, 40), (250, 190, 70), (60, 40, 30))
    tp.poly(P.suave([(44, 246), (150, 252), (300, 246), (430, 232), (438, 268), (430, 304), (300, 292), (150, 288), (44, 292)], 5), fill=(140, 78, 40), outline=B, w=5)
    n = int(9 * g)
    for i in range(n):
        x = 72 + i * 41
        col = cols[i % 4]
        d = 17 + i * 1.6
        tp.rect(x - 9, 269 - d, x + 9, 269 + d, fill=cols[(i + 1) % 4])
        for a in range(4):
            tp.circle(x, 269 - d + 6 + a * (2 * d - 12) / 3, 4, fill=col if col != cols[(i + 1) % 4] else B)
        for a in range(3):
            tp.circle(x + 20, 257 + a * 12, 3.4, fill=(250, 244, 226))
    tp.rect(36, 250, 50, 288, fill=(230, 180, 90), outline=B, w=3, r=4)
    tp.text(240, 336, "TERMITAS TRABAJANDO…" if c < 2.5 else "¡LISTO PARA SOPLAR!", "arialblack", 23, B if c < 2.5 else AC)


SPEC = P.spec(
    427, "lacre", "folk", ['A ESTE', 'INSTRUMENTO LO', 'HACEN TERMITAS'], 'didgeridoo', 'termitas', '¡TERMITAS!',
    fondos=[(None, 110), ('comen', 85), ('limpian', 93)],
    poses=[(None, 'señala'), ('termitas', 'susto'), ('didgeridoo', 'explica'), ('comen', 'explica'), ('limpian', 'festeja'), ('Escuchaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('didgeridoo', 'comen', 'ES DE LOS PUEBLOS', 'DE AUSTRALIA'), ('comen', 'limpian', 'COMEN EL CENTRO Y', 'QUEDA UN TUBO'), ('limpian', 'Escuchaste', 'SE TOCA RESPIRANDO', 'POR LA NARIZ')],
    preg=('Escuchaste', '¿Escuchaste', 'uno alguna vez?'),
    lado='der', transicion='persiana', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
