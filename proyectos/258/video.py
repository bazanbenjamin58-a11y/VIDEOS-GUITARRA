"""258 Las vacas que dan más leche con música."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["verde"]

CFG = dict(num=258, nombre='Las vacas que dan más leche con música', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("verde", 60),
           texto='¡Las vacas dan más leche con música lenta! Lo midieron en la universidad de Leicester, en Inglaterra. Con temas tranquilos, daban hasta un tres por ciento más. Con temas rápidos, nada. La idea es que la música suave las relaja. ¿Qué tema les tocarías vos?')


def dibujo(tp, w, h, t, ki):
    r = P.paso(t, TT, "r", "s") > 0.5
    P.tit(tp, w, "+0 % DE LECHE" if r else "+3 % DE LECHE", ROJO if r else AC)
    tp.poly([(22, 362), (22, 316), (140, 300), (300, 306), (458, 296), (458, 362)], fill=(150, 206, 110))
    b = 3 * math.sin(t * 2.2)
    bl, ne, ro = (250, 248, 242), (40, 36, 40), (244, 170, 170)
    for x in (112, 142, 226, 254):
        tp.rect(x, 250, x + 19, 326, fill=bl, outline=TINTA, w=4, r=5)
        tp.rect(x, 314, x + 19, 328, fill=ne, r=4)
    tp.line([(92, 184), (72, 210), (74 + 9 * math.sin(t * 3), 256)], 7, TINTA)
    tp.circle(74 + 9 * math.sin(t * 3), 260, 9, fill=ne)
    tp.ellipse(178, 246, 226, 288, fill=ro, outline=TINTA, w=4)
    tp.rect(90, 156 + b * 0.4, 288, 270, fill=bl, outline=TINTA, w=5, r=46)
    for a, c, r1, r2 in ((136, 192, 28, 22), (206, 232, 32, 20), (244, 182, 20, 16)):
        tp.ellipse(a - r1, c - r2, a + r1, c + r2, fill=ne)
    hx, hy = 312, 158 + b
    tp.poly([(262, 176), (290, 134 + b), (330, 172 + b), (288, 236)], fill=bl)
    for d in (-1, 1):
        f = P.giro(hx + d * 34, hy - 16, 1, d * (24 + 4 * math.sin(t * 5)))
        tp.ellipse(f(0, 0)[0] - 19 + d * 9, f(0, 0)[1] - 9, f(0, 0)[0] + 19 + d * 9, f(0, 0)[1] + 11, fill=ne, outline=TINTA, w=3)
        tp.line([(hx + d * 15, hy - 36), (hx + d * 22, hy - 56)], 8, (226, 206, 150))
    tp.ellipse(hx - 34, hy - 42, hx + 34, hy + 42, fill=bl, outline=TINTA, w=5)
    tp.ellipse(hx - 30, hy + 10, hx + 30, hy + 50, fill=ro, outline=TINTA, w=4)
    for d in (-1, 1):
        tp.circle(hx + d * 10, hy + 28, 4, fill=(170, 80, 90))
        tp.arc(hx + d * 14, hy - 8, 7, 200, 340, 4, TINTA)
        tp.rect(hx + d * 38 - 9, hy - 20, hx + d * 38 + 9, hy + 14, fill=(226, 60, 70), outline=TINTA, w=3, r=8)
    tp.arc(hx, hy - 12, 42, 196, 344, 8, (226, 60, 70))
    P.notas(tp, t * (3 if r else 1), 384, 444, 200, 92, 2, ROJO if r else AC, 0.8)
    n = 0.25 if r else (t * 0.3) % 1
    tp.poly([(366, 256), (448, 256), (438, 340), (376, 340)], fill=(196, 206, 216), outline=TINTA, w=5)
    y = 334 - 66 * n
    e = (y - 256) / 84 * 10
    tp.poly([(369 + e, y), (445 - e, y), (436, 336), (378, 336)], fill=(255, 255, 252))
    tp.arc(407, 256, 40, 180, 360, 5, TINTA)
    tp.text(407, 306, "+0%" if r else "+3%", "arialblack", 24, ROJO if r else AC)


SPEC = P.spec(
    258, "verde", "bossa", ['LAS VACAS DAN', 'MÁS LECHE CON', 'MÚSICA LENTA'], 'midieron', 'lenta', '¡MÁS LECHE!',
    fondos=[(None, 110), ('universidad', 111), ('relaja', 121)],
    poses=[(None, 'señala'), ('lenta', 'festeja'), ('midieron', 'explica'), ('tranquilos', 'explica'), ('nada', 'susto'), ('relaja', 'festeja'), ('tocarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('midieron', 'rapidos', 'CON TEMAS LENTOS:', 'HASTA +3 %'), ('rapidos', 'idea', 'CON TEMAS RÁPIDOS:', 'NADA'), ('idea', 'tocarias', 'RELAJADA', 'DA MÁS LECHE')],
    preg=('tocarias', '¿Qué tema les', 'tocarías vos?'),
    lado='der', transicion='fundido', ambiente='hojas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'r': 'Con temas rapidos', 's': 'La idea'})
