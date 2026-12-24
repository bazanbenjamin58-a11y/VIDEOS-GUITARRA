"""397 Se vengó de la aerolínea con una canción."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=397, nombre='Se vengó de la aerolínea con una canción', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 66),
           texto='¡Una aerolínea le rompió la guitarra, y él se vengó con una canción! Dave Carroll reclamó meses, y le dijeron que no. Entonces escribió United rompe guitarras, y la subió a internet. ¡Un millón de vistas en cuatro días! Ahí sí lo llamaron para disculparse. ¿Te pasó algo así?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "SE HIZO VIRAL", AC)
    B = (22, 28, 48)
    tp.rect(44, 80, 436, 300, fill=B, r=18)
    tp.rect(56, 92, 424, 288, fill=(150, 206, 246))
    for i, (x, y) in enumerate(((110, 128), (330, 146), (214, 112))):
        x += 12 * math.sin(t * 0.7 + i)
        for dx, r in ((-16, 11), (0, 16), (17, 12)):
            tp.circle(x + dx, y, r, fill=WHITE)
    u = (t * 0.24) % 1
    x, y = 120 + 230 * u, 150 - 24 * math.sin(math.pi * u)
    tp.poly([(x - 48, y), (x - 62, y - 26), (x - 48, y - 26), (x - 30, y - 6)], fill=(40, 90, 190))
    tp.poly(P.suave([(x - 52, y), (x - 40, y - 10), (x + 30, y - 11), (x + 52, y), (x + 30, y + 10), (x - 40, y + 8)]), fill=WHITE, outline=B, w=3)
    tp.poly([(x - 6, y + 2), (x + 14, y + 2), (x - 14, y + 26), (x - 26, y + 26)], fill=(190, 200, 216), outline=B, w=3)
    for j in range(5):
        tp.circle(x - 22 + j * 12, y - 3, 2.6, fill=(40, 90, 190))
    tp.rect(56, 250, 424, 288, fill=(128, 134, 146))
    for j in range(4):
        tp.rect(74 + j * 92, 267, 122 + j * 92, 272, fill=(240, 240, 232))
    P.monigote(tp, 240, 284, 0.94, (206, 74, 60), brazos=(52, 58), boca=abs(math.sin(t * 8)))
    f = P.giro(240, 218, 1, -8)
    for a, r in ((-14, 25), (17, 19)):
        tp.circle(*f(a, 0), r + 3, fill=B)
    for a, r in ((-14, 25), (17, 19)):
        tp.circle(*f(a, 0), r, fill=(226, 158, 82))
    tp.circle(*f(8, 0), 8, fill=(70, 40, 24))
    tp.line([f(-24, -10), f(-24, 10)], 5, (70, 40, 24))
    g = P.giro(*f(34, -2), 1, 34 + 10 * math.sin(t * 5))
    tp.poly([g(0, -7), g(8, -2), g(4, 3), g(10, 8), g(62, 7), g(64, 10), g(84, 10), g(84, -10), g(64, -10), g(62, -6), g(6, -7)], fill=(110, 68, 40), outline=B, w=3)
    for j in range(3):
        tp.line([f(34 + 4 * j, -8 + 6 * j), g(6 + 5 * j, 12 + 9 * j)], 2, (226, 230, 238))
    n = min(1.0, ((t * 0.3) % 1.4))
    if TT:
        n = 1 if t < TT["d"] - 0.1 else max(0, min(1, (t - TT["s"]) / max(0.4, TT["m"] - TT["s"])))
    tp.rect(44, 310, 436, 322, fill=(214, 222, 236), r=6)
    tp.rect(44, 310, 52 + 384 * n, 322, fill=ROJO, r=6)
    tp.text(240, 345, "{:,} VISTAS".format(int(1000000 * n)).replace(",", "."), "arialblack", 29, TINTA)


SPEC = P.spec(
    397, "azul", "folk", ['LE ROMPIERON LA', 'GUITARRA Y SE', 'VENGÓ CANTANDO'], 'Dave', 'cancion', '¡VENGANZA!',
    fondos=[(None, 109), ('Entonces', 82), ('millon', 89)],
    poses=[(None, 'señala'), ('cancion', 'susto'), ('Dave', 'explica'), ('Entonces', 'explica'), ('millon', 'festeja'), ('Te paso', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Dave', 'Entonces', 'RECLAMÓ MESES:', 'LE DIJERON QUE NO'), ('Entonces', 'millon', 'ESCRIBIÓ UNA CANCIÓN', 'Y LA SUBIÓ'), ('millon', 'Te paso', '1 MILLÓN DE VISTAS', 'EN 4 DÍAS')],
    preg=('Te paso', '¿Te pasó', 'algo así?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'d': 'Dave', 's': 'la subio', 'm': 'millon'})
