"""242 De la calle a París con un cavaquinho."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=242, nombre='De la calle a París con un cavaquinho', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 60),
           texto='¡A los diez años vivía en la calle, y terminó de estrella en París! Oscar Alemán, chaqueño, quedó huérfano en Brasil. Juntó monedas hasta comprarse un cavaquinho, y aprendió solo. Años después era el guitarrista de Josephine Baker. ¿Qué excusa nos queda a nosotros?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "OSCAR ALEMÁN", AC)
    P0, P1, P2 = (74, 318), (196, 262), (404, 214)
    k = (t * 0.34) % 1.25
    cam = []
    for i in range(41):
        u = i / 40
        if u < 0.4:
            q = u / 0.4
            a, b, c = P0, (128, 246), P1
        else:
            q = (u - 0.4) / 0.6
            a, b, c = P1, (300, 118), P2
        cam.append(tuple((1 - q) ** 2 * a[d] + 2 * q * (1 - q) * b[d] + q * q * c[d] for d in (0, 1)))
    for i in range(0, 40, 2):
        tp.line([cam[i], cam[i + 1]], 7, COLOR if i / 40 < k else (190, 204, 228))
    tp.poly([(404, 96), (412, 150), (440, 246), (420, 246), (408, 190), (400, 190), (388, 246), (368, 246), (396, 150)], fill=(90, 110, 150), outline=TINTA, w=4)
    tp.line([(388, 170), (420, 170)], 7, TINTA)
    tp.line([(378, 206), (430, 206)], 7, TINTA)
    for (x, y), s, dy in ((P0, "CHACO", 28), (P1, "SANTOS", 28), ((404, 246), "PARÍS", 28)):
        tp.circle(x, y, 11, fill=ROJO, outline=WHITE, w=3)
        tp.text(x, y + dy, s, "arialblack", 23, TINTA)
    x, y = cam[min(40, int(40 * min(1, k)))]
    guitar(tp, x, y - 6 + 3 * math.sin(t * 9), 0.17, 18 + 8 * math.sin(t * 5), "criolla")
    for j in range(4):
        u = (t * 0.7 + j / 4) % 1
        c = abs(math.cos(t * 7 + j))
        a, b = 92 + j * 30, 92 + 74 * u
        if u < 0.9:
            tp.ellipse(a - 13 * c - 2, b - 13, a + 13 * c + 2, b + 13, fill=(255, 205, 70), outline=(170, 116, 20), w=3)


SPEC = P.spec(
    242, "azul", "bossa", ['DE VIVIR EN LA', 'CALLE, A ESTRELLA', 'EN PARÍS'], 'Oscar', 'calle', '¡EN PARÍS!',
    fondos=[(None, 98), ('Brasil', 100), ('Josephine', 91)],
    poses=[(None, 'señala'), ('Paris', 'susto'), ('Oscar', 'explica'), ('monedas', 'explica'), ('Josephine', 'festeja'), ('excusa', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Oscar', 'monedas', 'OSCAR ALEMÁN,', 'DEL CHACO'), ('monedas', 'Josephine', 'JUNTÓ MONEDAS', 'Y APRENDIÓ SOLO'), ('Josephine', 'excusa', 'GUITARRISTA DE', 'JOSEPHINE BAKER')],
    preg=('excusa', '¿Qué excusa', 'nos queda?'),
    lado='izq', transicion='barrido', ambiente='notas')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
