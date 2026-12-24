"""601 El salmo para cuando no podés dormir."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["cian"]

CFG = dict(num=601, nombre='El salmo para cuando no podés dormir', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("cian", 74),
           texto='¡Hay un salmo para cuando no podés dormir! Es el cuarenta y dos. El que lo escribió está lejos de su casa, y cuenta que llora de día y de noche. Hasta se habla a sí mismo: ¿por qué te abatís, alma mía? Y justo en el medio aparece esto: de noche, su cántico estará conmigo. ¿Qué canción te acompaña a vos?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("h", "j"), 2.3)
    B = (12, 18, 30)
    P.tit(tp, w, ("3 DE LA MAÑANA…", "¿QUÉ TE PASA, ALMA?", "Y DE NOCHE, CANTA")[k], AC, m=42)
    s = math.sin(t * 2)
    tp.rect(34, 82, 446, 360, fill=(36, 50, 92))
    if k == 1:
        for d, ex in ((-1, 0), (1, 1)):
            x = 240 + d * 96
            if ex:
                tp.rect(x - 78, 98, x + 78, 350, fill=(130, 190, 220), outline=B, w=6, r=16)
                tp.line([(x - 60, 330), (x + 50, 116)], 7, (170, 214, 236))
            P.figura(tp, x, 352 if not ex else 344, 1.0 if not ex else 0.94, (90, 130, 190), pelo=(60, 40, 34), brazos=(30, 84 + 8 * s) if not ex else (84 + 8 * s, 30), codos=(30, 40) if not ex else (40, 30), boca=(0.5 if s > 0 else 0.1) if not ex else (-0.6), falda=None, largo=False, pant=(70, 80, 110), borde=B)
        for i in range(2):
            u = (t * 0.7 + i * 0.5) % 1
            tp.ellipse(326 + i * 20 - 4, 176 + 34 * u, 326 + i * 20 + 4, 186 + 34 * u, fill=(90, 200, 255), outline=B, w=2)
        return
    tp.rect(268, 98, 428, 214, fill=(20, 26, 60), outline=B, w=6)
    for i in range(9):
        tp.circle(280 + (i * 57) % 140, 108 + (i * 31) % 92, 2 + abs(math.sin(t * 2 + i)), fill=(255, 250, 220))
    tp.circle(392, 132, 19, fill=(255, 244, 200))
    tp.circle(384, 127, 16, fill=(20, 26, 60))
    tp.line([(348, 100), (348, 212)], 6, B)
    if k == 0:
        tp.rect(66, 112, 186, 164, fill=(24, 30, 40), outline=B, w=5, r=8)
        tp.text(126, 138, "03:0%d" % (int(t * 0.8) % 10), "arialblack", 31, (255, 90, 80))
    tp.rect(34, 336, 446, 360, fill=(70, 60, 90))
    tp.rect(60, 226, 82, 344, fill=(150, 96, 62), outline=B, w=5)
    tp.rect(404, 270, 424, 344, fill=(150, 96, 62), outline=B, w=5)
    tp.rect(76, 292, 412, 326, fill=(230, 236, 246), outline=B, w=5, r=8)
    tp.ellipse(84, 254, 168, 302, fill=(250, 250, 255), outline=B, w=4)
    hx, hy = 138, 254 + (0 if k else 2 * s)
    tp.circle(hx, hy, 28, fill=(238, 194, 158), outline=B, w=4)
    tp.arc(hx, hy - 2, 25, 170, 370, 12, (60, 40, 34))
    for d in (-1, 1):
        if k == 0:
            tp.circle(hx + d * 10, hy + 2, 6.5, fill=WHITE, outline=B, w=2.4)
            tp.circle(hx + d * 10 + 2 * s, hy + 3, 2.6, fill=B)
        else:
            tp.arc(hx + d * 10, hy + 2, 5, 10, 170, 3, B)
    tp.arc(hx, hy + (18 if k == 0 else 10), 6, 200 if k == 0 else 10, 340 if k == 0 else 170, 3, B)
    tp.poly([(150, 288), (200, 268 + 2 * s), (300, 274), (404, 284), (410, 330), (146, 330)], fill=(60, 120, 200), outline=B, w=5)
    for i in range(4):
        tp.line([(196 + i * 54, 272), (190 + i * 54, 328)], 6, (90, 150, 224))
    if k == 0:
        for i in range(3):
            x, y = 182 + 26 * i, 236 - 16 * i
            tp.text(x, y, "?", "arialblack", 20 + 6 * i, AC)
    else:
        P.notas(tp, t * 0.45, 70, 410, 120, 262, 7, (255, 226, 130), 1.0)


SPEC = P.spec(
    601, "cian", "lofi", ['PARA CUANDO', 'NO PODÉS', 'DORMIR'], 'cuarenta', 'dormir', '¡LAS 3 AM!',
    fondos=[(None, 99), ('lejos', 124), ('justo', 89)],
    poses=[(None, 'señala'), ('dormir', 'susto'), ('cuarenta', 'explica'), ('habla a si', 'explica'), ('cantico', 'festeja'), ('te acompaña', 'señala')],
    dibujo=dibujo,
    tarjetas=[('cuarenta', 'Hasta', 'SALMO 42, LEJOS', 'DE SU CASA'), ('Hasta', 'justo', 'SE HABLABA', 'A SÍ MISMO'), ('justo', 'te acompaña', '«DE NOCHE SU', 'CÁNTICO»')],
    preg=('te acompaña', '¿Qué canción', 'te acompaña?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'h': 'se habla', 'j': 'justo en el medio'})
