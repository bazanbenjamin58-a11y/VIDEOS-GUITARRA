"""586 El pájaro que cantaba a Mozart."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=586, nombre='El pájaro que cantaba a Mozart', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 74),
           texto='¡Mozart tenía un pájaro que cantaba su concierto! Era un estornino. Lo compró en Viena, y anotó en su cuaderno lo que silbaba: era casi igual a un tema suyo, con una nota cambiada. Al lado puso: ¡qué lindo fue! Vivieron juntos tres años, y cuando el pájaro murió, le hizo un funeral con poema. ¿Tu mascota canta?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("a", "f"), 2.3)
    B = (58, 32, 20)
    P.tit(tp, w, ("PÍO, PÍO… ¿MOZART?", "UNA NOTA CAMBIADA", "CHAU, AMIGO")[k], AC, m=38)
    def ave(x, y, s, canta):
        b = 2 * math.sin(t * 7)
        for d in (-6, 6):
            tp.line([(x + d * s, y - 6 * s), (x + d * s, y + 8 * s)], 3.4 * s, (200, 120, 60))
        tp.poly([(x - 26 * s, y - 24 * s), (x - 62 * s, y - 8 * s), (x - 58 * s, y + 2 * s), (x - 20 * s, y - 8 * s)], fill=(46, 44, 64), outline=B, w=3)
        tp.ellipse(x - 32 * s, y - 52 * s, x + 28 * s, y - 2 * s, fill=(52, 48, 76), outline=B, w=4)
        tp.circle(x + 20 * s, y - 56 * s + b, 19 * s, fill=(52, 48, 76), outline=B, w=4)
        for i in range(9):
            tp.circle(x + (-22 + (i * 17) % 44) * s, y + (-42 + (i * 11) % 30) * s, 2.3 * s, fill=(240, 226, 180))
        tp.poly(P.suave([(x - 24 * s, y - 38 * s), (x + 8 * s, y - 32 * s), (x - 2 * s, y - 14 * s), (x - 30 * s, y - 14 * s)]), fill=(70, 64, 100), outline=B, w=2.6)
        q = 6 * s if canta and math.sin(t * 9) > 0 else 1
        tp.poly([(x + 36 * s, y - 62 * s + b), (x + 62 * s, y - 60 * s - q + b), (x + 37 * s, y - 55 * s + b)], fill=(255, 190, 60), outline=B, w=2.6)
        tp.poly([(x + 36 * s, y - 55 * s + b), (x + 58 * s, y - 52 * s + q + b), (x + 34 * s, y - 49 * s + b)], fill=(255, 190, 60), outline=B, w=2.6)
        tp.circle(x + 25 * s, y - 60 * s + b, 4.6 * s, fill=WHITE, outline=B, w=1.6)
        tp.circle(x + 26 * s, y - 60 * s + b, 2 * s, fill=B)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(170, 210, 200))
        tp.rect(28, 326, 452, 360, fill=(180, 120, 80))
        ave(164, 292, 1.18, True)
        tp.arc(156, 170, 84, 180, 360, 5, B)
        for i in range(8):
            x = 72 + i * 24
            top = 170 - math.sqrt(max(0, 84 ** 2 - (x - 156) ** 2))
            tp.line([(x, top), (x, 308)], 3.4, (150, 100, 50))
        tp.rect(66, 302, 246, 320, fill=(214, 150, 80), outline=B, w=4, r=5)
        tp.circle(156, 90, 6, outline=B, w=4)
        s = math.sin(t * 2)
        P.figura(tp, 350, 350, 1.0, (190, 50, 60), pelo=(240, 236, 228), brazos=(80 + 10 * s, 24), codos=(30, 40), boca=0.9, falda=None, largo=True, pant=(240, 236, 228), borde=B)
        P.notas(tp, t, 236, 310, 100, 190, 4, (206, 80, 40), 1.0)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(180, 120, 80))
        tp.poly([(52, 96), (428, 104), (420, 348), (60, 344)], fill=(252, 242, 216), outline=B, w=5)
        for f_, (y0, nom, col) in enumerate(((140, "MOZART", (60, 70, 120)), (250, "EL PÁJARO", (206, 80, 40)))):
            tp.text(130, y0 - 22, nom, "arialblack", 17, col)
            for i in range(5):
                tp.line([(76, y0 + i * 12), (404, y0 + i * 12)], 2, (190, 170, 140))
            for i, a in enumerate((36, 36, 24, 30, 12, 18, 6, 0)):
                x = 104 + i * 38
                dif = f_ == 1 and i == 4
                yy = y0 + a - (6 if dif else 0) - (3 * abs(math.sin(t * 5)) if int(t * 4) % 8 == i else 0)
                c_ = (230, 40, 40) if dif else col
                tp.ellipse(x - 8, yy - 6, x + 8, yy + 6, fill=c_)
                tp.line([(x + 7, yy), (x + 7, yy - 32)], 3.4, c_)
                if dif:
                    tp.circle(x, yy - 10, 28 + 2 * math.sin(t * 6), outline=(230, 40, 40), w=4)
                    tp.text(x - 19, yy, "#", "arialblack", 19, c_)
        tp.text(290, 324, "«¡QUÉ LINDO FUE!»", "arialblack", 18, (60, 70, 120))
    else:
        tp.rect(28, 82, 452, 360, fill=(150, 170, 200))
        tp.rect(28, 290, 452, 360, fill=(120, 160, 100))
        s = math.sin(t * 1.6)
        for i, x in enumerate((74, 132)):
            P.monigote(tp, x, 344, 0.86, (60, 56, 80), pelo=(200, 190, 180) if i else (120, 80, 50), brazos=(20, 20), boca=-0.7, borde=B)
        ma = P.figura(tp, 226, 350, 1.0, (60, 60, 84), pelo=(240, 236, 228), brazos=(24, 40), codos=(40, 60), boca=0.3, falda=None, largo=True, pant=(240, 236, 228), borde=B)
        P.rollo(tp, 252, 190, 330, 262, ("PARA MI", "PAJARITO"), B, size=12)
        tp.poly(P.suave([(340, 352), (346, 326), (380, 314), (414, 326), (424, 352), (380, 358)]), fill=(140, 100, 70), outline=B, w=4)
        tp.line([(382, 322), (382, 262)], 9, B)
        tp.line([(362, 282), (402, 282)], 9, B)
        tp.line([(382, 320), (382, 264)], 4, (220, 180, 120))
        tp.line([(364, 282), (400, 282)], 4, (220, 180, 120))
        for i in range(3):
            x = 352 + i * 30
            for j in range(5):
                tp.circle(x + 6 * math.cos(j * 1.257), 338 + 6 * math.sin(j * 1.257), 5, fill=((255, 220, 120), (250, 170, 190), WHITE)[i])
            tp.circle(x, 338, 3.6, fill=(230, 120, 60))
        P.nota(tp, 392 + 12 * s, 180 - 14 * abs(s), 1.1, (250, 246, 230))


SPEC = P.spec(
    586, "naranja", "vals", ['EL PÁJARO', 'QUE CANTABA', 'A MOZART'], 'estornino', 'concierto', '¡LO SILBABA!',
    fondos=[(None, 125), ('Viena', 107), ('juntos', 114)],
    poses=[(None, 'señala'), ('concierto', 'susto'), ('estornino', 'explica'), ('cuaderno', 'explica'), ('juntos', 'festeja'), ('mascota', 'señala')],
    dibujo=dibujo,
    tarjetas=[('estornino', 'Al lado', 'UN ESTORNINO,', 'VIENA 1784'), ('Al lado', 'Vivieron', 'SU NOTA: «¡QUÉ', 'LINDO FUE!»'), ('Vivieron', 'mascota', '3 AÑOS JUNTOS', 'Y UN POEMA')],
    preg=('mascota', '¿Tu mascota', 'canta?'),
    lado='der', transicion='circulo', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'cuaderno', 'f': 'funeral'})
