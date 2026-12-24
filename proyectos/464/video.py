"""464 El romano que descubrió que cantaban."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=464, nombre='El romano que descubrió que cantaban', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 62),
           texto='¡Un gobernador romano investigó a los cristianos, y descubrió que cantaban! Plinio le escribió al emperador Trajano, cerca del año ciento doce. Contaba que se juntaban antes del amanecer, y le cantaban himnos a Cristo. ¡Es una de las noticias más antiguas sobre ellos! ¿Cantarías a esa hora?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "INFORME SECRETO", AC, m=38)
    B = (58, 32, 18)
    al = 0.5 + 0.5 * math.sin(t * 0.8)
    tp.rect(40, 84, 440, 356, fill=(48, 50, 96))
    for i in range(6):
        tp.rect(40, 188 + i * 12, 440, 201 + i * 12, fill=P.lerp3((48, 50, 96), (250, 160, 100), (i + 1) / 7 * (0.6 + 0.4 * al)))
    for i in range(12):
        tp.circle(56 + (i * 131) % 376, 94 + (i * 43) % 70, 1.8, fill=(230, 230, 250))
    tp.poly([(40, 262), (150, 236), (260, 254), (360, 230), (440, 250), (440, 300), (40, 300)], fill=(70, 60, 90))
    tp.rect(40, 292, 440, 356, fill=(110, 86, 80))
    cx, cy = 312, 318
    for r in (76, 58, 40):
        tp.circle(cx, 292, r, fill=P.lerp3((90, 74, 88), (255, 200, 110), (90 - r) / 74 * (0.75 + 0.15 * math.sin(t * 7))))
    tp.rect(40, 292, 440, 356, fill=(110, 86, 80))
    for k, (x, y, e, ro, pe) in enumerate(((258, 322, 0.92, (150, 70, 60), (60, 40, 30)), (372, 322, 0.92, (70, 110, 110), (40, 30, 28)), (296, 312, 0.88, (190, 150, 90), (120, 80, 50)), (336, 312, 0.88, (100, 80, 130), (190, 180, 170)), (228, 344, 1.0, (90, 100, 60), (30, 24, 22)), (404, 344, 1.0, (170, 110, 60), (80, 50, 36)))):
        yy = y - 2 * abs(math.sin(t * 3 + k))
        tp.poly(P.suave([(x - 17 * e, yy - 46 * e), (x + 17 * e, yy - 46 * e), (x + 22 * e, y + 8), (x - 22 * e, y + 8)], 4), fill=ro, outline=B, w=3)
        tp.circle(x, yy - 62 * e, 16 * e, fill=(226, 180, 140), outline=B, w=3)
        tp.poly(P.suave([(x - 17 * e, yy - 62 * e), (x - 13 * e, yy - 78 * e), (x + 13 * e, yy - 78 * e), (x + 17 * e, yy - 62 * e), (x, yy - 71 * e)]), fill=pe)
        tp.ellipse(x - 5, yy - 58 * e, x + 5, yy - 55 * e + 6 * abs(math.sin(t * 5 + k * 0.7)), fill=(140, 40, 40))
        for d in (-6, 6):
            tp.circle(x + d * e, yy - 64 * e, 2, fill=B)
    tp.ellipse(292, 334, 332, 350, fill=(190, 110, 60), outline=B, w=3)
    tp.poly(P.suave([(306, 336), (303, 322), (312 + 3 * math.sin(t * 9), 306), (321, 322), (318, 336)]), fill=(255, 210, 90), outline=(230, 120, 40), w=3)
    P.notas(tp, t, 236, 400, 236, 120, 5, (255, 226, 150), 0.75)
    tp.rect(118, 100, 160, 336, fill=(226, 214, 196), outline=B, w=4)
    for d in (128, 139, 150):
        tp.line([(d, 118), (d, 324)], 3, (190, 176, 156))
    tp.rect(108, 88, 170, 112, fill=(240, 230, 212), outline=B, w=4, r=3)
    tp.rect(108, 324, 170, 348, fill=(240, 230, 212), outline=B, w=4, r=3)
    a = 5 * math.sin(t * 1.7)
    x, y = 92 + a, 196
    tp.poly(P.suave([(x - 22, y + 24), (x + 18, y + 24), (x + 22, 348), (x - 32, 348)], 4), fill=(250, 246, 238), outline=B, w=4)
    tp.poly([(x + 14, y + 26), (x - 24, y + 90), (x - 30, y + 70), (x - 4, y + 24)], fill=(180, 40, 50), outline=B, w=3)
    tp.circle(x, y, 23, fill=(236, 196, 160), outline=B, w=4)
    tp.poly(P.suave([(x - 24, y - 2), (x - 18, y - 22), (x + 8, y - 24), (x + 20, y - 12), (x + 2, y - 12), (x - 14, y - 2)]), fill=(120, 100, 84), outline=B, w=2)
    for j in range(4):
        tp.ellipse(x - 21 + j * 9, y - 22 - (j % 2) * 4, x - 11 + j * 9, y - 12 - (j % 2) * 4, fill=(110, 160, 80), outline=(50, 90, 40), w=2)
    tp.circle(x + 12, y - 1, 3.4, fill=B)
    tp.line([(x + 5, y - 10), (x + 17, y - 8)], 3, B)
    tp.poly([(46, 268), (110, 262), (112, 318), (50, 324)], fill=(255, 246, 220), outline=B, w=3)
    n = int(t * 3) % 6
    for i in range(min(n, 4)):
        tp.line([(56, 278 + i * 11), (100, 274 + i * 11)], 3, (120, 90, 60))
    m = 3 * math.sin(t * 14)
    tp.line([(84 + m, 296), (104 + m, 256)], 4, (90, 110, 160))


SPEC = P.spec(
    464, "lacre", "epica", ['UN ROMANO LOS', 'ESPIÓ… ¡Y ELLOS', 'CANTABAN!'], 'Plinio', 'cantaban', '¡CANTABAN!',
    fondos=[(None, 95), ('Trajano', 129), ('amanecer', 122)],
    poses=[(None, 'señala'), ('cantaban', 'susto'), ('Plinio', 'explica'), ('Trajano', 'explica'), ('himnos', 'festeja'), ('Cantarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Plinio', 'juntaban', 'CARTA A TRAJANO,', 'CERCA DEL AÑO 112'), ('juntaban', 'noticias', 'HIMNOS A CRISTO', 'ANTES DEL AMANECER'), ('noticias', 'Cantarias', 'DE LAS NOTICIAS', 'MÁS ANTIGUAS')],
    preg=('Cantarias', '¿Cantarías', 'a esa hora?'),
    lado='izq', transicion='fundido', ambiente='luces', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
