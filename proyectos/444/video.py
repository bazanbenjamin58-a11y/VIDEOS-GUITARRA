"""444 Los tambores que hablan entre sí."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=444, nombre='Los tambores que hablan entre sí', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 66),
           texto='¡En Montevideo hay barrios que se reconocen por el tambor! El candombe usa tres: el chico, que no para nunca; el repique, que improvisa; y el piano, el más grave, que sostiene todo. Lo crearon los africanos esclavizados, y cada barrio guarda su toque. ¿Cuál tocarías vos?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "CHICO, REPIQUE Y PIANO", AC, m=34)
    B = (52, 30, 22)
    tp.rect(28, 80, 452, 362, fill=(255, 190, 140))
    for i, (x, h, col) in enumerate(((28, 150, (110, 170, 200)), (118, 176, (240, 214, 120)), (206, 140, (220, 120, 110)), (292, 170, (130, 190, 140)), (378, 150, (190, 150, 210)))):
        x1 = min(452, x + 90)
        tp.rect(x, 300 - h, x1, 306, fill=col, outline=B, w=3)
        for a in (16, 52):
            if x + a + 22 < 452:
                tp.rect(x + a, 312 - h, x + a + 22, 346 - h, fill=(255, 236, 160) if (i + a) % 3 else (90, 80, 100), outline=B, w=3)
        tp.line([(x + 8, 354 - h), (x1 - 8, 354 - h)], 4, B)
    tp.rect(28, 304, 452, 362, fill=(150, 130, 130))
    for i in range(12):
        tp.line([(34 + i * 37, 332), (52 + i * 37, 332)], 3, (128, 108, 110))
    bpm = t * 3.6
    pat = ((0, 1, 1, 1), (1, 0, 1, 1), (1, 0, 0, 1))
    for k, (x, r, y0, y1, nom, col) in enumerate(((104, 31, 236, 340, "CHICO", (236, 90, 50)), (236, 40, 226, 344, "REPIQUE", (250, 196, 60)), (378, 53, 214, 348, "PIANO", (60, 130, 200)))):
        s = int(bpm) % 4
        f = bpm % 1
        on = pat[k][s]
        e = max(0, 1 - f * 2.2) if on else 0
        piel, ro = ((120, 80, 56), (206, 150, 110), (150, 100, 72))[k], ((250, 246, 236), (90, 170, 110), (230, 90, 110))[k]
        tp.rect(x - 24, y0 - 56, x + 24, y0 + 34, fill=ro, outline=B, w=4, r=12)
        yc = y0 - 76 + 2 * math.sin(t * 7 + k)
        tp.circle(x, yc, 20, fill=piel, outline=B, w=4)
        tp.poly([(x - 21, yc - 3), (x - 16, yc - 20), (x + 16, yc - 20), (x + 21, yc - 3)], fill=(250, 246, 236) if k == 1 else (70, 60, 90), outline=B, w=3)
        for d in (-7, 7):
            tp.circle(x + d, yc + 3, 2.6, fill=B)
        tp.arc(x, yc + 8, 6, 15, 165, 3, B)
        tp.poly([(x - r * 0.72, y0)] + P.suave([(x - r * 0.72, y0), (x - r, (y0 + y1) / 2 - 8), (x - r * 0.56, y1)])[:16] + [(x - r * 0.56, y1), (x + r * 0.56, y1)] + P.suave([(x + r * 0.56, y1), (x + r, (y0 + y1) / 2 - 8), (x + r * 0.72, y0)])[:16] + [(x + r * 0.72, y0)], fill=col, outline=B, w=4)
        for a in (0.28, 0.72):
            yy = y0 + (y1 - y0) * a
            tp.line([(x - r * 0.86, yy), (x + r * 0.86, yy)], 5, (90, 60, 44))
        tp.ellipse(x - r * 0.8, y0 - 11, x + r * 0.8, y0 + 11, fill=P.lerp3((250, 238, 214), WHITE, e), outline=B, w=4)
        hy = y0 - 6 - 36 * (min(1, f * 1.6) if on else 1)
        q = (x - r * 0.3 - 22, hy - 24)
        tp.line([(x - r * 0.3, hy), q], 8, B)
        tp.line([(x - r * 0.3, hy), q], 4, (222, 176, 110))
        for g, cc in ((14, B), (9, piel)):
            tp.line([(x - 18, y0 - 42), ((x - 18 + q[0]) / 2 - 8, (y0 - 42 + q[1]) / 2 + 12), q], g, cc)
        tp.circle(*q, 8, fill=piel, outline=B, w=3)
        m = pat[(k + 1) % 3][(s + 2) % 4]
        my = y0 - 8 - 26 * (min(1, f * 1.6) if m else 1)
        for g, cc in ((14, B), (9, piel)):
            tp.line([(x + 18, y0 - 42), (x + r * 0.36 + 26, (y0 - 42 + my) / 2 + 4), (x + r * 0.36 + 4, my)], g, cc)
        tp.ellipse(x + r * 0.36 - 13, my - 6, x + r * 0.36 + 11, my + 7, fill=piel, outline=B, w=3)
        if e > 0.1:
            for d in (1, 2):
                tp.arc(x, y0, r * 0.8 + 12 * d * (1 + f), 200, 340, 4, P.lerp3((255, 190, 140), (200, 50, 30), e))
        tp.rect(x - 46, 338 - 14, x + 46, 354 - 4, fill=WHITE, outline=B, w=3, r=7)
        tp.text(x, 337, nom, "arialblack", 16, B)


SPEC = P.spec(
    444, "naranja", "milonga", ['TRES TAMBORES', 'QUE HABLAN', 'ENTRE SÍ'], 'candombe', 'barrios', '¡CANDOMBE!',
    fondos=[(None, 98), ('repique', 144), ('africanos', 115)],
    poses=[(None, 'señala'), ('barrios', 'festeja'), ('candombe', 'explica'), ('repique', 'explica'), ('africanos', 'explica'), ('Cual', 'señala')],
    dibujo=dibujo,
    tarjetas=[('candombe', 'repique', 'CHICO: EL PULSO,', 'NO PARA NUNCA'), ('repique', 'africanos', 'REPIQUE: IMPROVISA.', 'PIANO: SOSTIENE'), ('africanos', 'Cual', 'CADA BARRIO GUARDA', 'SU PROPIO TOQUE')],
    preg=('Cual', '¿Cuál tocarías', 'vos?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
