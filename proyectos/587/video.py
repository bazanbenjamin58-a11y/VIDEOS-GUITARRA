"""587 Beethoven nunca dijo Claro de luna."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=587, nombre='Beethoven nunca dijo Claro de luna', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 70),
           texto='¡Beethoven nunca la llamó Claro de luna! En la tapa puso otra cosa: sonata, casi una fantasía. Se la dedicó a una alumna, y listo. ¿Y la luna? Un crítico, Ludwig Rellstab, escribió que esa música le hacía acordar a la luz de la luna, y el apodo le quedó para siempre. ¿Vos qué nombre le pondrías?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "a"), 2.3)
    B = (20, 12, 36)
    P.tit(tp, w, ("EL TÍTULO ORIGINAL", "«ME RECUERDA A LA LUNA»", "Y QUEDÓ ASÍ")[k], AC, m=36 if k != 1 else 31)
    s = math.sin(t * 2)
    if k == 1:
        tp.rect(34, 82, 446, 360, fill=(36, 40, 96))
        for i in range(22):
            x, y = 44 + (i * 83) % 392, 92 + (i * 47) % 120
            tp.circle(x, y, 1.8 + 1.2 * abs(math.sin(t * 2 + i)), fill=(220, 224, 255))
        tp.circle(330, 156, 56 + 2 * s, fill=(66, 70, 130))
        tp.circle(330, 156, 44, fill=(255, 246, 214))
        for x, y, r in ((316, 144, 8), (344, 162, 10), (326, 176, 6)):
            tp.circle(x, y, r, fill=(236, 222, 186))
        tp.rect(34, 262, 446, 360, fill=(40, 60, 130))
        for i in range(7):
            a = 46 - i * 5 + 8 * math.sin(t * 2.4 + i)
            tp.line([(330 - a, 272 + i * 13), (330 + a, 272 + i * 13)], 5, (255, 240, 190))
        P.figura(tp, 124, 352, 1.0, (90, 60, 80), pelo=(90, 60, 40), brazos=(30, 116 + 6 * s), codos=(40, 10), boca=0.5, falda=None, largo=False, pant=(60, 50, 70), borde=B)
        P.notas(tp, t * 0.6, 196, 280, 120, 230, 3, (200, 180, 255), 0.9)
    else:
        tp.rect(34, 82, 446, 360, fill=(86, 60, 110))
        P.figura(tp, 116, 352, 1.04, (50, 50, 74), pelo=(190, 186, 184), brazos=(30, 86 + 6 * s), codos=(40, 20), boca=(-0.8 if k == 2 else 0.2), falda=None, largo=False, pant=(60, 56, 80), borde=B)
        z = P.giro(312, 222, 1, 3 + s)
        tp.poly([z(-112, -122), z(112, -122), z(112, 122), z(-112, 122)], fill=(250, 240, 214), outline=B, w=5)
        tp.poly([z(-100, -110), z(100, -110), z(100, 110), z(-100, 110)], outline=(170, 130, 80), w=3)
        tp.text(*z(0, -80), "SONATA", "arialblack", 34, (90, 50, 120))
        tp.text(*z(0, -42), "CASI UNA", "arialblack", 23, (90, 50, 120))
        tp.text(*z(0, -10), "FANTASÍA", "arialblack", 31, (90, 50, 120))
        tp.line([z(-60, 22), z(60, 22)], 3, (170, 130, 80))
        tp.text(*z(0, 44), "L. VAN BEETHOVEN", "arialblack", 15, B)
        tp.text(*z(0, 72), "OP. 27, N.º 2", "arialblack", 14, (150, 110, 70))
        if k == 2:
            q = P.paso(t, TT, "a") if TT else min(1, (t % 2.3) / 0.35)
            if q > 0.05:
                e = 1 + 0.7 * (1 - q)
                g = P.giro(312, 236, e, -11)
                tp.poly([g(-112, -34), g(112, -34), g(112, 34), g(-112, 34)], fill=(255, 236, 150), outline=B, w=5)
                tp.text(*g(14, 0), "CLARO DE LUNA", "arialblack", 21 * e, B)
                tp.circle(*g(-92, 0), 13 * e, fill=(250, 250, 236), outline=B, w=3)


SPEC = P.spec(
    587, "violeta", "lofi", ['CLARO DE LUNA', 'NO SE LLAMA', 'ASÍ'], 'tapa', 'luna', '¡¿EN SERIO?!',
    fondos=[(None, 90), ('y la luna', 125), ('apodo', 102)],
    poses=[(None, 'señala'), ('luna', 'susto'), ('tapa', 'explica'), ('critico', 'explica'), ('apodo', 'festeja'), ('Vos que', 'señala')],
    dibujo=dibujo,
    tarjetas=[('tapa', 'critico', 'SONATA, CASI UNA', 'FANTASÍA'), ('critico', 'apodo', 'RELLSTAB PENSÓ', 'EN LA LUNA'), ('apodo', 'Vos que', 'EL APODO GANÓ:', 'CLARO DE LUNA')],
    preg=('Vos que', '¿Qué nombre', 'le pondrías?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'critico', 'a': 'apodo'})
