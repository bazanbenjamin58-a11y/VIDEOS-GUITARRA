"""441 El merengue de las avispas de la Biblia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=441, nombre='El merengue de las avispas de la Biblia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 66),
           texto='¡Este merengue cristiano está lleno de avispas, y salieron de la Biblia! En Éxodo, Dios promete mandar avispas delante de su pueblo, para espantar a los enemigos. Juan Luis Guerra la hizo canción en dos mil cuatro… ¡y ganó un Latin Grammy! ¿Ya la bailaste?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ZZZ… ¡A CORRER!", AC, m=40)
    B = (30, 34, 16)
    tp.rect(32, 82, 448, 362, fill=(255, 226, 150))
    tp.circle(384, 130, 30, fill=(255, 246, 206))
    tp.poly([(32, 250), (110, 214), (200, 240), (300, 208), (400, 238), (448, 222), (448, 300), (32, 300)], fill=(226, 176, 110))
    tp.rect(32, 290, 448, 362, fill=(214, 156, 92))
    s = t * 170
    for i in range(6):
        x = 32 + (i * 90 - s) % 540 - 60
        if 40 < x < 420:
            tp.line([(x, 352), (x + 22, 352)], 4, (180, 124, 70))
    for i in range(3):
        x = 330 + i * 40 - (i % 2) * 4
        yb = 346 - 7 * abs(math.sin(t * 11 + i))
        p = math.sin(t * 11 + i)
        for d in (-1, 1):
            tp.line([(x, yb - 34), (x + d * 17 * p, yb - 14), (x + d * 17 * p - 9, yb)], 11, B)
            tp.line([(x, yb - 34), (x + d * 17 * p, yb - 14), (x + d * 17 * p - 9, yb)], 6, (150, 96, 70))
        col = ((150, 60, 60), (80, 90, 130), (120, 100, 60))[i]
        tp.poly([(x - 16, yb - 32), (x - 9, yb - 78), (x + 15, yb - 78), (x + 15, yb - 32)], fill=col, outline=B, w=4)
        for d in (-1, 1):
            tp.line([(x + 3, yb - 72), (x + 3 + d * 20, yb - 92 - 5 * p * d)], 9, B)
            tp.line([(x + 3, yb - 72), (x + 3 + d * 20, yb - 92 - 5 * p * d)], 5, (206, 150, 110))
        tp.circle(x + 5, yb - 96, 16, fill=(206, 150, 110), outline=B, w=4)
        tp.poly([(x - 13, yb - 98), (x - 8, yb - 118), (x + 18, yb - 118), (x + 23, yb - 98)], fill=(176, 180, 190), outline=B, w=3)
        tp.circle(x - 3, yb - 94, 3, fill=B)
        tp.circle(x + 7, yb - 94, 3, fill=B)
        tp.ellipse(x - 2, yb - 89, x + 7, yb - 82, fill=(150, 40, 40))
        tp.circle(x + 26, yb - 112 - 6 * abs(p), 4, fill=(120, 200, 240))
    for j, (cx, cy, e) in enumerate(((118, 160, 1.15), (204, 128, 0.9), (212, 206, 1.0), (108, 250, 0.85), (270, 166, 0.7), (160, 292, 0.62))):
        x, y = cx + 12 * math.sin(t * 5 + j * 1.7), cy + 9 * math.sin(t * 7 + j * 2.3)
        f = P.giro(x, y, e, 6 * math.sin(t * 6 + j))
        a = 1 if int(t * 24 + j) % 2 else 0.55
        for d in (-1, 1):
            tp.poly(P.suave([f(-4, -10), f(-22 + d * 12, -46 * a), f(-2 + d * 14, -52 * a), f(8, -12)]), fill=(236, 246, 255), outline=(120, 140, 160), w=2)
        tp.poly([f(-44, 2), f(-60, 6), f(-44, 9)], fill=B)
        tp.poly(P.suave([f(-46, 4), f(-30, -13), f(0, -15), f(16, 0), f(0, 15), f(-30, 17)]), fill=(255, 200, 30), outline=B, w=3)
        for d in (-34, -21, -8):
            tp.line([f(d, -13), f(d - 1, 15)], 6 * e, B)
        tp.circle(*f(20, -1), 13 * e, fill=(255, 200, 30), outline=B, w=3)
        tp.circle(*f(24, -4), 3.4 * e, fill=B)
        tp.line([f(17, -9), f(27, -10)], 3 * e, B)
        for d in (0, 8):
            tp.line([f(20 + d, -12), f(26 + d, -24)], 2.4 * e, B)
        tp.arc(*f(23, 3), 5 * e, 10, 150, 2.4 * e, B)


SPEC = P.spec(
    441, "lima", "reggae", ['UN MERENGUE', 'CON AVISPAS', 'DE LA BIBLIA'], 'Exodo', 'Biblia', '¡AVISPAS!',
    fondos=[(None, 92), ('enemigos', 94), ('Guerra', 128)],
    poses=[(None, 'señala'), ('Biblia', 'susto'), ('Exodo', 'explica'), ('enemigos', 'explica'), ('Guerra', 'festeja'), ('bailaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Exodo', 'enemigos', 'ÉXODO 23:28:', 'ENVIARÉ AVISPAS'), ('enemigos', 'Guerra', 'ESPANTABAN A', 'LOS ENEMIGOS'), ('Guerra', 'bailaste', 'JUAN LUIS GUERRA,', 'AÑO 2004')],
    preg=('bailaste', '¿Ya la', 'bailaste?'),
    lado='der', transicion='persiana', ambiente='hojas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
