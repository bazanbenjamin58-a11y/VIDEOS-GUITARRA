"""565 El tema de James Bond nació con una cítara."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=565, nombre='El tema de James Bond nació con una cítara', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 64),
           texto='¡El tema de James Bond nació con una cítara de la India! Monty Norman lo había escrito para un musical sobre una familia india, que quedó en un cajón. Cuando le pidieron música para el agente cero cero siete, pasó esas notas a una guitarra eléctrica. ¡Al guitarrista, Vic Flick, le pagaron unos quince dólares! ¿Te lo sabés tocar?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("a", "a"), 2.4) and 1
    B = (12, 18, 30)
    P.tit(tp, w, "NOTAS CON LICENCIA" if k else "GUARDADO EN UN CAJÓN", AC, m=36)
    if not k:
        tp.rect(34, 82, 446, 360, fill=(206, 96, 60))
        for i in range(9):
            for j in range(3):
                x, y = 58 + i * 46, 104 + j * 44
                tp.circle(x, y, 13, outline=(226, 130, 80), w=3)
                tp.circle(x, y, 4, fill=(240, 170, 90))
        op = 0.5 + 0.5 * math.sin(t * 1.6)
        tp.rect(58, 262, 424, 356, fill=(120, 72, 46), outline=B, w=5)
        tp.rect(70, 274 + 8 * op, 412, 344 + 6 * op if 344 + 6 * op < 354 else 354, fill=(156, 98, 62), outline=B, w=4)
        tp.circle(241, 316 + 6 * op, 9, fill=(250, 210, 100), outline=B, w=3)
        z = P.giro(232, 230 - 8 * op, 1.0, 66)
        tp.line([z(0, -10), z(0, -170)], 27, B)
        tp.line([z(0, -10), z(0, -168)], 19, (150, 80, 46))
        for i in range(10):
            tp.arc(*z(0, -26 - i * 14), 9, 66 - 180, 66, 3, (250, 214, 110))
        for i in range(5):
            tp.circle(*z(-15, -84 - i * 18), 5, fill=(250, 214, 110), outline=B, w=2)
        tp.circle(*z(0, 30), 47, fill=(214, 140, 66), outline=B, w=5)
        tp.circle(*z(0, 30), 33, outline=(250, 214, 110), w=4)
        tp.circle(*z(6, -150), 24, fill=(214, 140, 66), outline=B, w=4)
        for i in range(4):
            v_ = 2.4 * math.sin(t * 28 + i * 1.4)
            tp.line([z(-5 + i * 3.4, 46), z(-4 + i * 2.8 + v_, -60), z(-4 + i * 2.6, -166)], 1.6, (255, 244, 214))
        P.notas(tp, t, 300, 430, 100, 200, 4, (255, 236, 170), 0.95)
        tp.rect(48, 96, 190, 146, fill=(250, 240, 214), outline=B, w=4, r=8)
        tp.text(119, 111, "UN MUSICAL", "arialblack", 15, B)
        tp.text(119, 131, "DE LA INDIA", "arialblack", 15, (190, 60, 40))
    else:
        tp.rect(34, 82, 446, 360, fill=(10, 12, 20))
        cx = 240 + 14 * math.sin(t * 0.9)
        for i in range(9):
            a = i * math.pi * 2 / 9 + t * 0.5
            pts = []
            for j in range(9):
                r = 128 + j * 13
                q = a + j * 0.11
                pts.append((min(444, max(36, cx + r * math.cos(q))), min(358, max(84, 221 + r * math.sin(q)))))
            tp.line(pts, 13, (34, 40, 56))
        tp.circle(cx, 221, 126, fill=(240, 244, 248))
        tp.circle(cx, 221, 126, outline=(70, 80, 100), w=6)
        s = math.sin(t * 3)
        P.figura(tp, cx, 336, 1.08, (22, 24, 34), pelo=(40, 28, 26), brazos=(0, 0), falda=None, largo=False, pant=(22, 24, 34), guita="electrica", borde=B)
        tp.poly([(cx - 7, 204), (cx + 7, 204), (cx, 222)], fill=WHITE)
        for d in (-1, 1):
            tp.poly([(cx, 205), (cx + d * 15, 198), (cx + d * 15, 212)], fill=(206, 40, 50), outline=B, w=2)
        tp.rect(44, 92, 136, 128, fill=(206, 40, 50), outline=WHITE, w=3, r=8)
        tp.text(90, 110, "1962", "arialblack", 22, WHITE)
        for i in range(4):
            u = (t * 0.45 + i / 4) % 1
            P.nota(tp, 330 + 84 * u, 290 - 150 * u, 0.7 + 0.5 * u, (90, 220, 255) if i % 2 else (255, 214, 90))


SPEC = P.spec(
    565, "cian", "rock", ['EL TEMA DE BOND', 'NACIÓ CON UNA', 'CÍTARA INDIA'], 'Monty', 'citara', '¿¡DE LA INDIA!?',
    fondos=[(None, 97), ('agente', 83), ('Vic Flick', 99)],
    poses=[(None, 'señala'), ('citara', 'susto'), ('Monty', 'explica'), ('agente', 'explica'), ('quince', 'festeja'), ('Te lo sabes', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Monty', 'agente', 'MONTY NORMAN: PARA', 'UN MUSICAL INDIO'), ('agente', 'Vic Flick', 'DE LA CÍTARA A LA', 'GUITARRA ELÉCTRICA'), ('Vic Flick', 'Te lo sabes', 'VIC FLICK COBRÓ', 'UNOS 15 DÓLARES')],
    preg=('Te lo sabes', '¿Te lo sabés', 'tocar?'),
    lado='izq', transicion='circulo', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'a': 'agente'})
