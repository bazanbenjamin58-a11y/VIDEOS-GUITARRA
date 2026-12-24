"""423 El sonido de cine que salió al azar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=423, nombre='El sonido de cine que salió al azar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 66),
           texto='¡El sonido más famoso del cine nació de números al azar! James Moorer programó treinta voces de computadora que arrancan desordenadas, y terminan en un acorde gigante. Una vez perdieron la grabación, quiso hacerla de nuevo… ¡y no le salió igual! ¿Lo escuchaste en el cine?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "DEL CAOS AL ACORDE", AC, m=38)
    B = (14, 12, 16)
    c = (t % 4.4) / 4.4
    p = min(1, c / 0.8)
    if TT:
        c, p = 0.5, 0.12 + 0.3 * t / TT["x"] if t < TT["x"] - 0.1 else min(1, 0.42 + (t - TT["x"] + 0.1) * 0.5) if t < TT["y"] else min(1, (t - TT["y"]) / 2.2)
    tp.rect(34, 80, 446, 300, fill=(20, 18, 34), outline=(120, 100, 60), w=5)
    N, X0, X1 = 26, 44, 436
    for i in range(N):
        a0 = 190 + 74 * math.sin(i * 2.4) * (0.5 + 0.5 * math.sin(i * 1.3))
        y1 = 98 + (i * 7 % 9) * 23
        pts = []
        for k in range(50):
            u = k / 49
            if u > p:
                break
            e = smooth(min(1, max(0, (u - 0.42) / 0.34)))
            y = a0 + (15 * math.sin(u * 17 + i * 1.7) + 11 * math.sin(u * 31 + i * 2.9)) * (1 - e)
            pts.append((X0 + (X1 - X0) * u, max(88, min(292, y * (1 - e) + y1 * e))))
        if len(pts) > 1:
            col = ((255, 208, 96), (255, 150, 80), (120, 190, 255), (240, 120, 160))[i % 4]
            if p >= 0.8:
                g = 4.6 + 2 * abs(math.sin(t * 10 + i))
            else:
                g = 3
            tp.line(pts, g, col)
    for f, (y, s, n) in enumerate(((336, 0.9, 8), (364, 1.0, 7))):
        for i in range(n):
            x = 240 + (i - (n - 1) / 2) * 54
            if 52 < x < 428:
                b = 2.2 * math.sin(t * 40 + i) if p >= 0.8 and c < 0.97 else 0
                tp.circle(x + b, y - 34 * s, 12 * s, fill=(88, 70, 60) if f == 0 else (60, 48, 44))
                tp.rect(x - 22 * s, y - 24 * s, x + 22 * s, min(364, y + 6), fill=(130, 34, 44) if f == 0 else (170, 44, 54), outline=B, w=3, r=8)


SPEC = P.spec(
    423, "oro", "epica", ['EL SONIDO MÁS', 'FUERTE DEL CINE', 'SALIÓ AL AZAR'], 'James', 'azar', '¡AL AZAR!',
    fondos=[(None, 104), ('terminan', 113), ('perdieron', 111)],
    poses=[(None, 'señala'), ('azar', 'susto'), ('James', 'explica'), ('terminan', 'festeja'), ('perdieron', 'explica'), ('escuchaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('James', 'terminan', 'SE LLAMA DEEP NOTE:', 'EL SONIDO DE THX'), ('terminan', 'perdieron', '30 VOCES TERMINAN EN', 'UN ACORDE GIGANTE'), ('perdieron', 'escuchaste', 'SE PERDIÓ, Y NO LE', 'SALIÓ IGUAL')],
    preg=('escuchaste', '¿Lo escuchaste', 'en el cine?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'terminan', 'y': 'perdieron'})
