"""629 La Marsellesa no es de Marsella."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=629, nombre='La Marsellesa no es de Marsella', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 68),
           texto='¡La Marsellesa no es de Marsella! La escribió en una sola noche un capitán, Rouget de Lisle, en Estrasburgo, en la otra punta de Francia. Era una canción para el ejército del Rin. Pero unos voluntarios de Marsella entraron a París cantándola, y le quedó el nombre. ¿Y el autor? ¡Terminó preso por la misma revolución! ¿Qué himno te eriza la piel?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("v", "a"), 2.3)
    B = (26, 36, 80)
    P.tit(tp, w, ("NACIÓ EN ESTRASBURGO", "LLEGÓ CANTANDO A PARÍS", "¡MARCHE PRESO!")[k], AC, m=42)
    s = math.sin(t * 2.4)
    AZ, RO = (60, 90, 190), (214, 50, 60)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(60, 70, 120))
        tp.rect(300, 100, 428, 230, fill=(30, 36, 76), outline=(180, 140, 90), w=7)
        tp.circle(388, 136, 17, fill=(255, 240, 190))
        for i in range(5):
            tp.circle(316 + (i * 41) % 100, 118 + (i * 29) % 90, 2, fill=WHITE)
        tp.line([(364, 102), (364, 228)], 5, (180, 140, 90))
        tp.rect(28, 330, 452, 360, fill=(120, 80, 60))
        P.figura(tp, 152, 356, 1.12, AZ, pelo=(236, 230, 220), brazos=(24, 56), codos=(20, 46 + 8 * s), boca=0.7, falda=None, largo=False, pant=WHITE, borde=B)
        for d in (-1, 1):
            tp.ellipse(152 + d * 30 - 15, 356 - 142 * 1.12 - 8, 152 + d * 30 + 15, 356 - 142 * 1.12 + 8, fill=(255, 206, 70), outline=B, w=3)
        tp.line([(152, 356 - 142 * 1.12), (152, 356 - 70 * 1.12)], 5, RO)
        tp.rect(214, 282, 436, 300, fill=(170, 116, 70), outline=B, w=5, r=4)
        for x in (232, 418):
            tp.rect(x - 7, 300, x + 7, 356, fill=(170, 116, 70), outline=B, w=4)
        tp.poly([(250, 280), (340, 280), (352, 238), (262, 238)], fill=(255, 250, 236), outline=B, w=4)
        for i in range(4):
            tp.line([(264 - i * 2.4, 246 + i * 9), (346 - i * 2.4, 246 + i * 9)], 2, (140, 130, 150))
            P.nota(tp, 274 + i * 19, 264 - (i % 3) * 4, 0.4, B)
        tp.rect(392, 246, 406, 282, fill=(255, 250, 236), outline=B, w=3)
        tp.poly(P.suave([(399, 244), (391, 232), (399, 214 + 3 * s), (407, 232)]), fill=(255, 190, 70), outline=(230, 120, 40), w=2)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(180, 214, 244))
        for i in range(6):
            x = 28 + i * 71
            h = (150, 176, 140, 168, 156, 146)[i]
            tp.rect(x, 300 - h, x + 69, 302, fill=((236, 222, 200), (220, 206, 190))[i % 2], outline=B, w=3)
            tp.poly([(x - 1, 300 - h), (x + 10, 300 - h - 22), (x + 59, 300 - h - 22), (x + 70, 300 - h)], fill=(110, 120, 150), outline=B, w=3)
            for q in (14, 42):
                tp.rect(x + q, 300 - h + 18, x + q + 14, 300 - h + 46, fill=(120, 160, 200), outline=B, w=2)
        tp.rect(28, 300, 452, 360, fill=(200, 184, 170))
        q = 8 * math.sin(t * 5)
        for i, x in enumerate((84, 186, 288, 390)):
            P.figura(tp, x, 354 - 3 * abs(math.sin(t * 5 + i)), 0.94, AZ, pelo=((60, 40, 34), (150, 90, 50))[i % 2], brazos=(22, 150) if i == 0 else (28, 28), codos=(14, 10) if i == 0 else (90, 90), boca=0.9 if s > -0.4 else 0.4, falda=None, largo=False, pant=WHITE, paso_=q * (1 if i % 2 else -1), borde=B)
            y = 354 - 190 * 0.94
            tp.poly(P.suave([(x - 27, y + 8), (x - 26, y - 16), (x - 4, y - 32), (x + 18, y - 30), (x + 24, y - 14), (x + 27, y + 8)]), fill=RO, outline=B, w=4)
            tp.circle(x + 20, y - 4, 7, fill=AZ, outline=B, w=2)
        tp.line([(128, 344), (128, 96)], 6, B)
        o = 5 * s
        for i, c in enumerate((AZ, WHITE, RO)):
            tp.poly([(131 + i * 30, 98 + o * i * 0.4), (161 + i * 30, 98 + o * (i + 1) * 0.4), (161 + i * 30, 152 + o * (i + 1) * 0.4), (131 + i * 30, 152 + o * i * 0.4)], fill=c, outline=B, w=2)
        P.notas(tp, t, 250, 430, 118, 150, 4, B, 0.7)
    else:
        tp.rect(28, 82, 452, 360, fill=(110, 112, 130))
        for f_ in range(6):
            for i in range(6):
                tp.rect(28 + i * 74 - (f_ % 2) * 30 if i else 28, 84 + f_ * 46, min(452, 98 + i * 74 - (f_ % 2) * 30), 126 + f_ * 46, outline=(90, 92, 110), w=3)
        P.figura(tp, 240, 352, 1.12, AZ, pelo=(236, 230, 220), brazos=(44, 44), codos=(100, 100), boca=-0.9, falda=None, largo=False, pant=WHITE, borde=B)
        for d in (-1, 1):
            tp.ellipse(240 + d * 30 - 15, 352 - 142 * 1.12 - 8, 240 + d * 30 + 15, 352 - 142 * 1.12 + 8, fill=(255, 206, 70), outline=B, w=3)
        for i in range(7):
            x = 66 + i * 58
            tp.line([(x, 84), (x, 358)], 13, B)
            tp.line([(x, 84), (x, 358)], 7, (170, 176, 196))
        tp.rect(28, 100, 452, 116, fill=(170, 176, 196), outline=B, w=4)
        tp.rect(28, 326, 452, 342, fill=(170, 176, 196), outline=B, w=4)


SPEC = P.spec(
    629, "azul", "epica", ['LA MARSELLESA', 'NO ES DE', 'MARSELLA'], 'La escribio', 'de Marsella', '¿¡Y DE DÓNDE ES!?',
    fondos=[(None, 142), ('ejercito', 98), ('el autor', 151)],
    poses=[(None, 'señala'), ('de Marsella', 'susto'), ('La escribio', 'explica'), ('Pero unos', 'festeja'), ('el autor', 'susto'), ('Que himno', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La escribio', 'Pero unos', 'ESTRASBURGO, 1792:', 'EN UNA NOCHE'), ('Pero unos', 'el autor', 'LA CANTARON LOS', 'DE MARSELLA'), ('el autor', 'Que himno', 'EL AUTOR:', '¡PRESO!')],
    preg=('Que himno', '¿Qué himno', 'te emociona?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'v': 'Pero unos', 'a': 'el autor'})
