"""439 El que escribió rancheras silbando."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=439, nombre='El que escribió rancheras silbando', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 62),
           texto='¡El autor de El Rey no tocaba ningún instrumento! José Alfredo Jiménez tampoco sabía de música: silbaba la melodía, y el arreglador Rubén Fuentes la pasaba a los mariachis. ¡Así nacieron las rancheras más cantadas de la historia! ¿Se te ocurren melodías? ¡Grabalas silbando! ¿Cuál es tu ranchera favorita?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DEL SILBIDO AL MARIACHI", AC, m=33)
    B = (32, 40, 30)
    tp.rect(28, 80, 452, 362, fill=(255, 236, 190))
    for i in range(14):
        x = 36 + i * 31.6
        col = ((226, 60, 60), (40, 160, 90), (250, 180, 50), (60, 130, 210))[i % 4]
        m = 3 * math.sin(t * 3 + i)
        tp.poly([(x - 13, 86), (x + 13, 86), (x + 13 + m, 110), (x + 6 + m, 104), (x + m, 112), (x - 6 + m, 104), (x - 13 + m, 110)], fill=col)
    tp.line([(28, 86), (452, 86)], 3, B)
    tp.rect(28, 316, 452, 362, fill=(210, 150, 90))
    x, y = 98, 196
    P.monigote(tp, x, 352, 1.32, (40, 44, 56), pelo=(40, 30, 28), brazos=(16, 24))
    y = 352 - 116 * 1.32
    tp.poly([(x - 54, y - 10), (x + 54, y - 10), (x + 40, y - 24), (x - 40, y - 24)], fill=(226, 190, 120), outline=B, w=4)
    tp.poly(P.suave([(x - 24, y - 22), (x - 14, y - 54), (x + 14, y - 54), (x + 24, y - 22)], 4), fill=(226, 190, 120), outline=B, w=4)
    tp.line([(x - 22, y - 28), (x + 22, y - 28)], 6, (206, 50, 50))
    r = 5 + 1.6 * math.sin(t * 9)
    tp.circle(x + 6, y + 13, r + 3, fill=(200, 110, 90), outline=B, w=2)
    tp.circle(x + 6, y + 13, r * 0.6, fill=B)
    pts = [(x + 26 + i * 4.6, y + 8 - 16 * math.sin(i * 0.4 - t * 5) * min(1, i / 6)) for i in range(27)]
    c = (t * 0.55) % 1
    tp.line(pts, 4, (120, 190, 130))
    for j in range(3):
        u = (c + j / 3) % 1
        p = pts[min(26, int(u * 26))]
        P.nota(tp, p[0], p[1] + 6, 0.62, AC)
    tp.rect(262, 162, 330, 238, fill=WHITE, outline=B, w=4, r=5)
    for i in range(5):
        tp.line([(270, 178 + i * 10), (322, 178 + i * 10)], 2, (150, 160, 150))
    for i in range(4):
        if (t * 0.9) % 1.6 > i * 0.3:
            xx, yy = 280 + i * 12, 208 - (i * 7 % 4) * 8
            tp.ellipse(xx - 5, yy - 4, xx + 5, yy + 4, fill=B)
            tp.line([(xx + 5, yy), (xx + 5, yy - 16)], 2.4, B)
    tp.line([(338, 200), (356, 200)], 6, B)
    tp.poly([(356, 189), (372, 200), (356, 211)], fill=B)
    for i, (mx, ins) in enumerate(((232, 0), (312, 1), (396, 2))):
        b = 4 * abs(math.sin(t * 5 + i))
        yb = 356 - b
        P.monigote(tp, mx, yb, 0.92, (150, 34, 50), pelo=(30, 26, 28), brazos=(56, 72), pant=(130, 26, 42), boca=0.6 * abs(math.sin(t * 6 + i)))
        yh = yb - 116 * 0.92
        tp.poly([(mx - 38, yh - 8), (mx + 38, yh - 8), (mx + 28, yh - 18), (mx - 28, yh - 18)], fill=(150, 34, 50), outline=B, w=3)
        tp.poly([(mx - 15, yh - 16), (mx - 9, yh - 34), (mx + 9, yh - 34), (mx + 15, yh - 16)], fill=(150, 34, 50), outline=B, w=3)
        tp.line([(mx - 28, yh - 12), (mx + 28, yh - 12)], 3, (250, 200, 80))
        tp.line([(mx, yh + 26), (mx, yh + 60)], 4, (250, 200, 80))
        if ins == 0:
            guitar(tp, mx + 2, yh + 50, 0.17, 62, "criolla")
        elif ins == 1:
            tp.line([(mx + 4, yh + 12), (mx + 44, yh + 6)], 6, (240, 190, 70))
            tp.poly([(mx + 40, yh - 6), (mx + 56, yh - 14), (mx + 56, yh + 24), (mx + 40, yh + 16)], fill=(250, 200, 80), outline=B, w=2)
        else:
            f = P.giro(mx + 22, yh + 22, 0.62, -30)
            tp.poly(P.suave([f(-22, -10), f(-8, -7), f(8, -9), f(22, -10), f(26, 0), f(22, 10), f(8, 9), f(-8, 7), f(-22, 10), f(-26, 0)]), fill=(186, 96, 44), outline=B, w=2)
            tp.line([f(24, 0), f(50, 0)], 4, B)
            m = 8 * math.sin(t * 9)
            tp.line([(mx + 2 + m, yh + 2), (mx + 38 + m, yh + 38)], 2.6, B)


SPEC = P.spec(
    439, "verde", "vals", ['ESCRIBIÓ EL REY', 'SIN TOCAR NADA:', '¡SILBANDO!'], 'Alfredo', 'ningun', '¡NINGUNO!',
    fondos=[(None, 116), ('arreglador', 87), ('nacieron', 156)],
    poses=[(None, 'señala'), ('ningun', 'susto'), ('Alfredo', 'explica'), ('arreglador', 'explica'), ('nacieron', 'festeja'), ('Cual es', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Alfredo', 'arreglador', 'ÉL SILBABA', 'LA MELODÍA'), ('arreglador', 'nacieron', 'RUBÉN FUENTES LA', 'ESCRIBÍA'), ('nacieron', 'Cual es', '¿SE TE OCURRE ALGO?', '¡GRABALO!')],
    preg=('Cual es', '¿Cuál es tu', 'favorita?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
