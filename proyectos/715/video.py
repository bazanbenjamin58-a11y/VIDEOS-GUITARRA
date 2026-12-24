"""715 La broma más famosa de internet."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=715, nombre='La broma más famosa de internet', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 80),
           texto='¡La broma más famosa de internet es una canción de los ochenta! La canta Rick Astley: Never Gonna Give You Up, de mil novecientos ochenta y siete. Veinte años después, alguien prometió un video buenísimo… y el enlace llevaba a esta canción. Cayeron millones. El primero de abril de dos mil ocho, YouTube lo hizo en su propia portada. ¿Caíste alguna vez?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("v", "p"), 2.3)
    B = (34, 20, 54)
    P.tit(tp, w, ("¡A BAILAR!", "TOCÁ EL ENLACE…", "¡TODOS IGUALES!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def canta(x, y, e, f=0.0):
        q = math.sin(t * 5 + f)
        P.figura(tp, x + 5 * e * q, y, e, (214, 184, 140), pelo=(214, 120, 60), brazos=(40 + 26 * q, 40 - 26 * q), codos=(76, 76), boca=0.8 + 0.2 * q, falda=None, largo=False, pant=(60, 64, 96), paso_=6 * e * q, borde=B)
        tp.poly(P.suave([(x + 5 * e * q - 24 * e, y - 190 * e), (x + 5 * e * q - 16 * e, y - 218 * e), (x + 5 * e * q + 22 * e, y - 222 * e), (x + 5 * e * q + 32 * e, y - 200 * e), (x + 5 * e * q + 10 * e, y - 198 * e)]), fill=(214, 120, 60), outline=B, w=max(2, 4 * e))
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(90, 60, 150))
        for i in range(7):
            h = 40 + 70 * abs(math.sin(t * 4 + i * 1.3))
            tp.rect(48 + i * 58, 330 - h, 90 + i * 58, 330, fill=((255, 110, 180), (110, 210, 255), (255, 214, 100))[i % 3])
        tp.rect(34, 330, 446, 360, fill=(60, 36, 110))
        for d in (-1, 1):
            tp.poly([(240 + d * 190, 82), (240 + d * 130, 82), (240 + d * 20, 330), (240 + d * 110, 330)], fill=(120, 86, 190))
        canta(240, 352, 1.14)
        P.notas(tp, t, 70, 140, 236, 130, 2, (255, 220, 110), 0.95)
        P.notas(tp, t + 1.1, 340, 420, 236, 130, 2, (255, 150, 210), 0.95)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(50, 40, 90))
        u = (t * 0.42) % 1
        tp.rect(54, 100, 426, 344, fill=(238, 236, 250), outline=B, w=6, r=12)
        tp.rect(54, 100, 426, 132, fill=(150, 130, 210), outline=B, w=5, r=12)
        for i in range(3):
            tp.circle(78 + i * 22, 116, 7, fill=((255, 110, 110), (255, 214, 100), (120, 220, 130))[i])
        if u < 0.5:
            tp.text(240, 168, "¡EL VIDEO MÁS", "arialblack", 26, B)
            tp.text(240, 200, "INCREÍBLE!", "arialblack", 26, B)
            on = u > 0.4
            tp.rect(120, 232, 360, 296, fill=(230, 60, 90) if not on else (180, 30, 60), outline=B, w=6, r=14)
            tp.text(240, 264, "VER AHORA", "arialblack", 29, WHITE)
            v_ = smooth(min(1, u / 0.36))
            x, y = 400 - 90 * v_, 340 - 62 * v_
            tp.poly([(x, y), (x, y + 44), (x + 11, y + 34), (x + 20, y + 52), (x + 29, y + 47), (x + 20, y + 30), (x + 34, y + 29)], fill=WHITE, outline=B, w=4)
        else:
            P.rayos(tp, 240, 240, 96, 100, 0, WHITE, t)
            tp.rect(60, 136, 420, 338, fill=(255, 150, 200))
            canta(240, 336, 0.88)
            tp.text(112, 172, "¡JA!", "arialblack", 30, (120, 20, 80))
            tp.text(370, 172, "¡JA!", "arialblack", 30, (120, 20, 80))
    else:
        tp.rect(34, 82, 446, 360, fill=(238, 236, 250))
        n = int(t * 2.4) % 6
        for i in range(6):
            x, y = 104 + (i % 3) * 136, 158 + (i // 3) * 136
            tp.rect(x - 60, y - 62, x + 60, y + 46, fill=((255, 150, 200), (130, 200, 250), (255, 214, 110), (160, 226, 150), (250, 170, 120), (190, 160, 240))[i], outline=(230, 40, 80) if i == n else B, w=9 if i == n else 5, r=8)
            canta(x, y + 42, 0.42, i)
            tp.line([(x - 54, y + 58), (x + 40 - (i % 3) * 14, y + 58)], 7, (150, 140, 180))


SPEC = P.spec(
    715, "violeta", "pop", ['LA BROMA MÁS', 'FAMOSA DE', 'INTERNET'], 'La canta', 'internet', '¡CAÍSTE!',
    fondos=[(None, 99), ('Veinte', 86), ('El primero', 111)],
    poses=[(None, 'señala'), ('internet', 'susto'), ('La canta', 'festeja'), ('Veinte', 'explica'), ('el enlace', 'susto'), ('Cayeron', 'festeja'), ('El primero', 'explica'), ('Caiste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La canta', 'Veinte', 'RICK ASTLEY,', 'AÑO 1987'), ('Veinte', 'El primero', 'EL ENLACE ERA', 'UNA TRAMPA'), ('El primero', 'Caiste', '¡HASTA YOUTUBE', 'HIZO LA BROMA!')],
    preg=('Caiste', '¿Caíste', 'alguna vez?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'v': 'Veinte', 'p': 'El primero'})
