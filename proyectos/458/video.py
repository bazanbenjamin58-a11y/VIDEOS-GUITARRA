"""458 La canción que mantuvo una olla popular."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=458, nombre='La canción que mantuvo una olla popular', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 66),
           texto='¡Bob Marley puso a un amigo como autor de su tema más famoso! Vincent Ford tenía una olla popular en Trenchtown, el barrio de Bob. Con los derechos de No Woman No Cry, la olla siguió prendida, ¡y mucha gente comió gracias a eso! ¿A quién le regalarías una?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "NOTAS A LA OLLA", AC, m=40)
    B = (24, 32, 18)
    tp.rect(32, 82, 448, 362, fill=(255, 220, 140))
    for i, (x, h, col) in enumerate(((32, 96, (220, 90, 70)), (122, 118, (90, 160, 90)), (300, 110, (240, 190, 70)), (376, 90, (90, 150, 190)))):
        x1 = min(448, x + 88)
        tp.rect(x, 290 - h, x1, 296, fill=col, outline=B, w=3)
        tp.poly([(x - 4 if x > 40 else x, 290 - h), (x1 + 4 if x1 < 444 else x1, 290 - h), (x1 - 8, 274 - h), (x + 8, 274 - h)], fill=(170, 176, 180), outline=B, w=3)
        tp.rect(x + 30, 246, x + 56, 296, fill=P.lerp3(col, B, 0.5), outline=B, w=3)
    tp.rect(32, 292, 448, 362, fill=(206, 160, 100))
    for i in range(3):
        q = t * 9 + i * 2
        tp.poly(P.suave([(204 + i * 34, 346), (194 + i * 34, 326), (206 + i * 34 + 5 * math.sin(q), 306), (218 + i * 34, 326)]), fill=(255, 140, 40), outline=(220, 70, 30), w=3)
    for d in (-60, 60):
        tp.line([(240 + d * 1.1, 350), (240 + d * 0.8, 318)], 9, B)
    tp.poly(P.suave([(166, 230), (314, 230), (320, 280), (296, 322), (240, 330), (184, 322), (160, 280)], 5), fill=(70, 74, 90), outline=B, w=6)
    tp.line([(178, 254), (184, 296)], 7, (140, 146, 166))
    for d in (-1, 1):
        tp.arc(240 + d * 82, 254, 13, 0, 360, 6, B)
    tp.ellipse(160, 216, 320, 246, fill=(236, 130, 50), outline=B, w=5)
    for i in range(5):
        u = (t * 0.8 + i * 0.21) % 1
        tp.circle(184 + i * 27, 231, 3 + 5 * u, fill=(255, 176, 90), outline=(210, 100, 30), w=2)
    m = 24 * math.sin(t * 2.6)
    tp.line([(240 + m, 230), (268 + m * 0.4, 156)], 9, B)
    tp.line([(240 + m, 230), (268 + m * 0.4, 156)], 5, (206, 156, 96))
    for i in range(5):
        u = (t * 0.42 + i / 5) % 1
        x = 76 + 164 * u
        y = 190 - 96 * math.sin(math.pi * u) + 34 * u
        e = 0.95 if u < 0.85 else 0.95 * (1 - u) / 0.15
        if e > 0.15:
            P.nota(tp, x, y + 10, e, ((200, 40, 40), (30, 130, 60), (240, 170, 30))[i % 3])
    guitar(tp, 74, 272, 0.24, 14, "criolla")
    for k, (x, ro, pi) in enumerate(((352, (230, 90, 60), (110, 72, 50)), (388, (250, 200, 60), (130, 86, 60)), (424, (80, 150, 100), (96, 62, 44)))):
        y = 356 - 3 * abs(math.sin(t * 5 + k))
        P.monigote(tp, x, y, 0.84, ro, pelo=(34, 26, 24), piel=pi, brazos=(70, 20), boca=0.5 * abs(math.sin(t * 4 + k)))
        if k == 0:
            tp.ellipse(x - 52, y - 62, x - 20, y - 48, fill=WHITE, outline=B, w=3)
            for j in range(2):
                p = [(x - 40 + j * 10 + 3 * math.sin(n * 0.8 + t * 4 + j), y - 66 - n * 4) for n in range(6)]
                tp.line(p, 3, (255, 250, 236))


SPEC = P.spec(
    458, "lima", "reggae", ['ESTA CANCIÓN', 'MANTUVO UNA', 'OLLA POPULAR'], 'Vincent', 'amigo', '¡PARA UN AMIGO!',
    fondos=[(None, 92), ('Trenchtown', 115), ('gente', 137)],
    poses=[(None, 'señala'), ('amigo', 'susto'), ('Vincent', 'explica'), ('Trenchtown', 'explica'), ('gente', 'festeja'), ('A quien', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Vincent', 'derechos', 'VINCENT FORD Y SU', 'OLLA POPULAR'), ('derechos', 'gente', 'NO WOMAN NO CRY,', 'AÑO 1974'), ('gente', 'A quien', 'LOS DERECHOS', 'PAGABAN LA COMIDA')],
    preg=('A quien', '¿A quién le', 'regalarías una?'),
    lado='izq', transicion='circulo', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
