"""579 La Cucaracha es más vieja que la Revolución."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=579, nombre='La Cucaracha es más vieja que la Revolución', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 62),
           texto='¡La Cucaracha se usaba para burlarse del enemigo! En la Revolución Mexicana, los dos bandos la cantaban, y cada uno le cambiaba la letra para cargar al otro. Pero la canción es mucho más vieja: ya la nombra una novela mexicana de mil ochocientos diecinueve. ¡Y nadie sabe quién la inventó! ¿Vos qué estrofa te sabés?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("n", "n"), 2.6) and 1
    B = (28, 40, 40)
    P.tit(tp, w, "¡YA ESTABA EN 1819!" if k else "GUERRA DE ESTROFAS", AC, m=36)
    def bicho(x, y, s, a):
        for d in (-1, 1):
            for i in range(3):
                q = 6 * math.sin(a * 2 + i * 2 + d)
                tp.line([(x - 16 * s + i * 16 * s, y), (x - 24 * s + i * 22 * s + q * s, y + d * 21 * s)], 5 * s, B)
            tp.line(P.suave([(x + 34 * s, y + d * 5 * s), (x + 56 * s, y + d * 15 * s + 3 * math.sin(a + d)), (x + 72 * s, y + d * 11 * s + 4 * math.sin(a + d))]), 3.4 * s, B)
        tp.ellipse(x - 38 * s, y - 18 * s, x + 26 * s, y + 18 * s, fill=(176, 96, 56), outline=B, w=4)
        tp.line([(x - 36 * s, y), (x + 16 * s, y)], 3, B)
        tp.circle(x + 28 * s, y, 13 * s, fill=(206, 126, 76), outline=B, w=4)
        for d in (-1, 1):
            tp.circle(x + 33 * s, y + d * 5 * s, 3.8 * s, fill=WHITE, outline=B, w=1.6)
    if not k:
        tp.rect(28, 82, 452, 360, fill=(250, 214, 140))
        tp.poly([(28, 230), (110, 180), (190, 222), (290, 174), (380, 216), (452, 190), (452, 300), (28, 300)], fill=(226, 170, 110))
        tp.rect(28, 292, 452, 360, fill=(206, 150, 96))
        for x, s_ in ((240, 1.0),):
            for g, col in ((24, B), (15, (90, 150, 90))):
                tp.line([(x, 316), (x, 196)], g, col)
                tp.line([(x, 268), (x - 30, 268), (x - 30, 232)], g * 0.8, col)
                tp.line([(x, 250), (x + 30, 250), (x + 30, 214)], g * 0.8, col)
        lado = int(t * 0.9) % 2 if not TT else int((t - TT["r"]) / 1.1) % 2
        for i, (x, ro) in enumerate(((90, (190, 80, 60)), (390, (80, 110, 150)))):
            on = i == lado
            d = 1 if i == 0 else -1
            for j in (1, 0):
                xx = x - d * (6 if j == 0 else -42)
                P.monigote(tp, xx, 340 + j * 12, 0.94 - j * 0.08, ro, pelo=(40, 30, 30), piel=(196, 140, 104), brazos=(120 if on else 30, 120 if on else 30), boca=(0.5 + 0.5 * abs(math.sin(t * 9 + j))) if on else -0.7, borde=B)
                yy = 340 + j * 12 - 134
                tp.ellipse(xx - 46, yy - 6, xx + 46, yy + 12, fill=(240, 206, 130), outline=B, w=4)
                tp.poly(P.suave([(xx - 18, yy + 1), (xx - 9, yy - 28), (xx + 9, yy - 28), (xx + 18, yy + 1)]), fill=(240, 206, 130), outline=B, w=4)
            if on:
                bx = 150 if i == 0 else 330
                tp.ellipse(bx - 84, 94, bx + 84, 166, fill=WHITE, outline=B, w=4)
                tp.poly([(x + d * 26, 160), (x + d * 48, 158), (x + d * 12, 186)], fill=WHITE, outline=B, w=3)
                tp.poly([(x + d * 28, 154), (x + d * 48, 152), (x + d * 34, 164)], fill=WHITE)
                tp.text(bx, 121, "♪ LA CUCARACHA" if False else "LA CUCARACHA…", "arialblack", 15, B)
                tp.text(bx, 142, "¡JA, JA!", "arialblack", 17, (206, 60, 50))
    else:
        tp.rect(28, 82, 452, 360, fill=(150, 100, 70))
        for i in range(5):
            tp.line([(28, 130 + i * 52), (452, 134 + i * 52)], 3, (130, 84, 58))
        tp.poly([(62, 128), (240, 146), (418, 128), (418, 326), (240, 344), (62, 326)], fill=(120, 50, 50), outline=B, w=5)
        tp.poly([(72, 124), (106, 117), (150, 116), (200, 123), (238, 138), (238, 334), (200, 319), (150, 312), (106, 312), (72, 318)], fill=(252, 242, 216), outline=B, w=4)
        tp.poly([(408, 124), (374, 117), (330, 116), (280, 123), (242, 138), (242, 334), (280, 319), (330, 312), (374, 312), (408, 318)], fill=(252, 242, 216), outline=B, w=4)
        tp.text(154, 150, "NOVELA", "arialblack", 21, B)
        tp.text(154, 176, "1819", "arialblack", 26, (206, 60, 50))
        for i in range(6):
            tp.line([(92, 202 + i * 17), (218 - (i % 3) * 16, 205 + i * 17)], 3.4, (190, 170, 140))
            if i != 3:
                tp.line([(262, 160 + i * 25), (390 - (i % 2) * 22, 156 + i * 25)], 3.4, (190, 170, 140))
        u = (t * 0.24) % 1
        bicho(250 + 140 * u, 236 + 8 * math.sin(t * 3), 0.84, t * 7)
        P.notas(tp, t, 270, 400, 180, 116, 3, (60, 150, 110), 0.9)


SPEC = P.spec(
    579, "verde", "pop", ['LA CUCARACHA', 'ERA PARA CARGAR', 'AL ENEMIGO'], 'Revolucion', 'enemigo', '¡TOMÁ!',
    fondos=[(None, 116), ('novela', 107), ('nadie sabe', 130)],
    poses=[(None, 'señala'), ('enemigo', 'susto'), ('Revolucion', 'explica'), ('cada uno', 'explica'), ('nadie sabe', 'festeja'), ('Vos que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Revolucion', 'Pero la', 'LOS DOS BANDOS', 'LA CANTABAN'), ('Pero la', 'nadie sabe', 'YA ESTABA EN UN', 'LIBRO DE 1819'), ('nadie sabe', 'Vos que', 'AUTOR:', 'DESCONOCIDO')],
    preg=('Vos que', '¿Qué estrofa', 'te sabés?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'r': 'los dos', 'n': 'novela'})
