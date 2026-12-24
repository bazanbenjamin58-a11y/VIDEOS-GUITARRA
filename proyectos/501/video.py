"""501 El músico que tocó una bicicleta."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=501, nombre='El músico que tocó una bicicleta', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 72),
           texto='¡Este músico tocó una bicicleta en la tele! Tenía veintidós años y no lo conocía nadie: era Frank Zappa. Les pegaba a los rayos con palillos, los frotaba con un arco, ¡y soplaba el manubrio! El público se reía. Después fue una leyenda de la guitarra. ¿Qué cosa rara tocarías vos?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("pega", "frota", "sopla"), 1.5)
    B = (24, 46, 52)
    P.tit(tp, w, ("SOLO DE BICICLETA", "CON PALILLOS", "CON ARCO", "¡SOPLANDO!")[k], AC, m=36)
    A, C = (136, 278), (350, 278)
    R = 66
    for j, (x, y) in enumerate((A, C)):
        tp.circle(x, y, R, fill=(236, 246, 246), outline=B, w=9)
        giro_ = t * (1.6 if k == 0 else 0.4)
        for q in range(12):
            a = giro_ + q * math.pi / 6
            v_ = 0
            if j == 0 and k in (1, 2) and q in (2, 3, 4):
                v_ = 3.4 * math.sin(t * 50 + q)
            mx, my = x + R * 0.5 * math.cos(a) - v_ * math.sin(a), y + R * 0.5 * math.sin(a) + v_ * math.cos(a)
            tp.line([(x, y), (mx, my), (x + (R - 5) * math.cos(a), y + (R - 5) * math.sin(a))], 2, (110, 140, 150))
        tp.circle(x, y, 9, fill=AC, outline=B, w=3)
    # cuadro
    S, H, Pd = (206, 178), (316, 172), (226, 284)
    for a, b in ((A, S), (S, Pd), (Pd, A), (S, H), (H, Pd), (H, C)):
        tp.line([a, b], 13, B)
        tp.line([a, b], 7, (236, 90, 70))
    tp.circle(*Pd, 17, fill=(200, 206, 212), outline=B, w=4)
    tp.line([S, (200, 158)], 8, B)
    tp.poly(P.suave([(172, 154), (204, 146), (232, 152), (222, 164), (188, 164)]), fill=(60, 50, 50), outline=B, w=3)
    tp.line([H, (310, 142), (346, 134)], 10, B)
    tp.line([(310, 142), (346, 134)], 6, (200, 206, 212))
    tp.rect(342, 125, 366, 141, fill=(60, 50, 50), outline=B, w=3, r=4)
    if k == 1:
        for s, d in ((0, 0), (1, 1.57)):
            g = abs(math.sin(t * 9 + d))
            px, py = A[0] - 30 + s * 40, A[1] - 26 - 26 * g
            tp.line([(px, py), (px - 34 + s * 30, py - 78)], 9, B)
            tp.line([(px, py), (px - 34 + s * 30, py - 78)], 6, (226, 180, 110))
            tp.circle(px, py, 6, fill=(226, 180, 110), outline=B, w=2)
            if g < 0.3:
                P.rayos(tp, px, py + 6, 12, 26, 8, (250, 180, 60), t, 4)
    elif k == 2:
        o = 34 * math.sin(t * 4)
        a, b = (A[0] - 96 + o * 0.6, A[1] - 76 + o * 0.5), (A[0] + 74 + o * 0.6, A[1] + 12 + o * 0.5)
        a = (max(44, a[0]), a[1])
        tp.line([a, b], 9, B)
        tp.line([a, b], 5, (170, 100, 50))
        tp.line([(a[0] + 2, a[1] + 10), (b[0] - 4, b[1] + 8)], 3, WHITE)
        P.onda(tp, 60, 210, 346, 9, t, AC, 4)
    elif k == 3:
        x, y = 408, 128
        tp.circle(x, y, 26, fill=(240, 202, 170), outline=B, w=4)
        tp.poly(P.suave([(x + 26, y + 6), (x + 28, y - 18), (x + 6, y - 32), (x - 20, y - 24), (x - 6, y - 16), (x + 14, y - 10)]), fill=(40, 30, 28), outline=B, w=3)
        tp.circle(x - 10, y - 4, 3.4, fill=B)
        tp.circle(x - 24, y + 8, 6 + 1.5 * math.sin(t * 12), fill=(210, 120, 110), outline=B, w=3)
        tp.poly([(x - 20, y + 0), (x - 8, y + 1), (x - 20, y + 3)], fill=(40, 30, 28))
        for q in range(4):
            u = (t * 1.1 + q / 4) % 1
            P.nota(tp, 300 - 150 * u, 134 - 26 * math.sin(u * 5 + q), 0.75, P.lerp3(AC, (190, 230, 230), u))
    if k in (0, 1):
        P.notas(tp, t, 250, 420, 200, 106, 4, AC, 0.8)
    if k == 2:
        P.notas(tp, t, 90, 180, 200, 106, 3, AC, 0.8)


SPEC = P.spec(
    501, "turquesa", "rock", ['TOCÓ UNA', 'BICICLETA', 'EN LA TELE'], 'Zappa', 'bicicleta', '¡RING RING!',
    fondos=[(None, 91), ('rayos', 96), ('leyenda', 87)],
    poses=[(None, 'señala'), ('bicicleta', 'susto'), ('Zappa', 'explica'), ('rayos', 'explica'), ('leyenda', 'festeja'), ('tocarias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Zappa', 'pegaba', 'FRANK ZAPPA,', '1963, A LOS 22 AÑOS'), ('pegaba', 'Despues', 'RAYOS, ARCO Y', 'MANUBRIO'), ('Despues', 'tocarias', 'DESPUÉS, LEYENDA', 'DE LA GUITARRA')],
    preg=('tocarias', '¿Qué cosa rara', 'tocarías vos?'),
    lado='der', transicion='persiana', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'pega': 'pegaba', 'frota': 'frotaba', 'sopla': 'soplaba'})
