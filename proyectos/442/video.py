"""442 El recital mudo de la Antártida."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=442, nombre='El recital mudo de la Antártida', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡Metallica tocó en una base argentina, y afuera no se escuchaba nada! Fue en la Antártida, en la Base Carlini, en dos mil trece. Tocaron dentro de una cúpula, sin amplificadores, y las ciento veinte personas usaban auriculares… ¡para no molestar a la fauna! ¿Vos dónde tocarías?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SHOW SIN RUIDO", AC, m=41)
    B = (24, 34, 60)
    tp.rect(28, 80, 452, 362, fill=(160, 206, 240))
    tp.poly([(28, 236), (86, 150), (130, 200), (190, 128), (250, 206), (330, 140), (392, 204), (452, 158), (452, 280), (28, 280)], fill=(120, 160, 206))
    for x, y in ((86, 150), (190, 128), (330, 140)):
        tp.poly([(x, y), (x - 22, y + 32), (x - 6, y + 24), (x + 6, y + 36), (x + 22, y + 28)], fill=WHITE)
    tp.rect(28, 268, 452, 362, fill=(240, 248, 255))
    cx, cy, R = 262, 326, 142
    D = [(cx + R * math.cos(math.radians(a)), cy + R * 1.06 * math.sin(math.radians(a))) for a in range(180, 361, 6)]
    tp.poly(D, fill=(44, 40, 84), outline=B, w=6)
    P.rayos(tp, cx, cy - 40, 30, 74, 12, (90, 70, 160), t * 0.7, 10)
    tp.line([(cx - R, cy), (cx + R, cy)], 7, B)
    for a in range(200, 341, 20):
        x, y = cx + R * math.cos(math.radians(a)), cy + R * 1.06 * math.sin(math.radians(a))
        tp.circle(x, y, 5, fill=(255, 226, 130))
    for i, (x, col, an) in enumerate(((cx - 74, (30, 30, 38), -62), (cx - 10, (30, 30, 38), 62), (cx + 52, (30, 30, 38), -60))):
        b = 4 * abs(math.sin(t * 9 + i))
        P.monigote(tp, x, 306 - b, 0.86, col, pelo=((120, 70, 40), (40, 30, 28), (30, 26, 30))[i], brazos=(62, 80), pant=(50, 54, 74), boca=0.7 * abs(math.sin(t * 7 + i)))
        guitar(tp, x + 4, 306 - b - 52, 0.17, an if an > 0 else 62, ("electrica", "crema", "electrica")[i])
    tp.rect(cx + 82, 262, cx + 124, 300, fill=(220, 60, 60), outline=B, w=4, r=8)
    tp.ellipse(cx + 82, 254, cx + 124, 270, fill=(250, 246, 240), outline=B, w=3)
    for i in range(7):
        x = cx - 111 + i * 37
        y = 344 - 3 * abs(math.sin(t * 6 + i))
        tp.rect(x - 14, y + 8, x + 14, 362, fill=((236, 90, 60), (250, 160, 40))[i % 2], outline=B, w=3, r=8)
        tp.circle(x, y, 13, fill=((240, 194, 156), (200, 150, 112), (120, 80, 56))[i % 3], outline=B, w=3)
        tp.arc(x, y - 1, 16, 190, 350, 5, B)
        for d in (-1, 1):
            tp.circle(x + d * 14, y + 1, 5.5, fill=(60, 200, 230), outline=B, w=2)
    for i, (x, e) in enumerate(((62, 1.0), (98, 0.76), (430, 0.86))):
        y = 356
        m = 3 * math.sin(t * 2.4 + i)
        tp.ellipse(x - 17 * e, y - 56 * e, x + 17 * e, y, fill=(34, 38, 56), outline=B, w=2)
        tp.ellipse(x - 11 * e, y - 40 * e, x + 11 * e, y - 3, fill=WHITE)
        tp.circle(x + m * 0.4, y - 56 * e, 13 * e, fill=(34, 38, 56))
        for d in (-1, 1):
            tp.ellipse(x + m * 0.4 + d * 5 * e - 4 * e, y - 61 * e, x + m * 0.4 + d * 5 * e + 4 * e, y - 53 * e, fill=WHITE)
            tp.circle(x + m * 0.6 + d * 5 * e, y - 57 * e, 1.8 * e, fill=B)
            tp.ellipse(x + d * 8 * e - 7 * e, y - 5, x + d * 8 * e + 7 * e, y + 2, fill=(255, 160, 40))
        tp.poly([(x + m * 0.4 - 4 * e, y - 52 * e), (x + m * 0.4 + 4 * e, y - 52 * e), (x + m * 0.4, y - 45 * e)], fill=(255, 160, 40))
    tp.rect(40, 92, 128, 128, fill=WHITE, outline=B, w=3, r=12)
    tp.poly([(66, 126), (84, 126), (66, 142)], fill=WHITE)
    tp.text(84, 111, "¿TOCAN?", "arialblack", 14, B)
    for i in range(14):
        u = (t * 0.22 + i * 0.173) % 1
        tp.circle(36 + (i * 61) % 408 + 8 * math.sin(u * 8 + i), 88 + 170 * u, 2.6, fill=WHITE)


SPEC = P.spec(
    442, "azul", "rock", ['METALLICA TOCÓ', 'EN SILENCIO EN', 'LA ANTÁRTIDA'], 'Antartida', 'nada', '¡SILENCIO!',
    fondos=[(None, 101), ('cupula', 135), ('auriculares', 163)],
    poses=[(None, 'señala'), ('nada', 'susto'), ('Antartida', 'explica'), ('cupula', 'explica'), ('auriculares', 'festeja'), ('Vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Antartida', 'cupula', 'BASE CARLINI,', 'DICIEMBRE DE 2013'), ('cupula', 'personas', 'SIN AMPLIFICADORES,', 'EN UNA CÚPULA'), ('personas', 'Vos', 'TODOS CON', 'AURICULARES')],
    preg=('Vos', '¿Vos dónde', 'tocarías?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
