"""535 La kalimba tiene más de mil años de historia."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=535, nombre='La kalimba tiene más de mil años de historia', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 70),
           texto='¡El instrumento de los videos relajantes tiene más de mil años de historia! La kalimba es la versión moderna de la mbira, de Zimbabue, que suena en ceremonias de toda la noche. Un inglés, Hugh Tracey, la adaptó y la vendió desde los años cincuenta. ¿Y cómo se toca? ¡Con los pulgares! ¿Tuviste una en la mano?')


def dibujo(tp, w, h, t, ki):
    c = P.paso(t, TT, "x", dur=0.6)
    B = (16, 26, 16)
    P.tit(tp, w, "KALIMBA, AÑOS 50" if c > 0.5 else "MBIRA, ZIMBABUE", COLOR, m=36)
    tp.rect(34, 82, 446, 360, fill=(34, 56, 44))
    for i in range(18):
        a = i * 2 * math.pi / 18 + t * 0.12
        tp.poly([(240, 232), (240 + 132 * math.cos(a), 232 + 116 * math.sin(a)), (240 + 132 * math.cos(a + 0.17), 232 + 116 * math.sin(a + 0.17))], fill=(42, 68, 52))
    n = 11
    paso_ = t * 4.2
    act = (5, 7, 3, 8, 4, 6, 2, 9)[int(paso_) % 8]
    f_ = 1 - paso_ % 1
    if c <= 0.5:
        # la calabaza que amplifica
        tp.circle(240, 236, 122, fill=(196, 120, 60), outline=B, w=6)
        tp.circle(240, 236, 104, fill=(120, 70, 38), outline=B, w=4)
        for i in range(16):
            a = i * math.pi / 8
            j = 2 * math.sin(t * 30 + i) * f_
            tp.circle(240 + 113 * math.cos(a) + j, 236 + 113 * math.sin(a), 7.5, fill=(236, 226, 200), outline=B, w=2)
        x0, x1, y0, y1 = 166, 314, 150, 326
        tp.poly([(x0, y0), (x1, y0), (x1 + 2, y1), (x0 - 2, y1)], fill=(176, 110, 62), outline=B, w=5)
        for i in range(3):
            tp.line([(x0 + 8, y1 - 18 + i * 6), (x1 - 8, y1 - 18 + i * 6)], 2, (140, 84, 46))
        met = (126, 130, 140)
    else:
        x0, x1, y0, y1 = 150, 330, 122, 340
        tp.rect(x0, y0, x1, y1, fill=(226, 156, 84), outline=B, w=6, r=18)
        tp.rect(x0 + 10, y0 + 10, x1 - 10, y1 - 10, outline=(196, 126, 62), w=3, r=12)
        tp.circle(240, 292, 23, fill=(60, 36, 24), outline=B, w=4)
        met = (214, 220, 230)
    pu = y0 + 34
    tp.rect(x0 + 8, pu - 6, x1 - 8, pu + 6, fill=(90, 94, 104), outline=B, w=3, r=4)
    for i in range(n):
        x = x0 + 16 + i * (x1 - x0 - 32) / (n - 1)
        L = 96 - 9 * abs(i - (n - 1) / 2) - (6 if c <= 0.5 else 0)
        am = 6 * f_ * math.sin(t * 60) if i == act else 0
        co = COLOR if i == act and f_ > 0.25 else met
        tp.line([(x, y0 + 12), (x, pu + 40), (x + am, pu + L)], 10, B)
        tp.line([(x, y0 + 13), (x, pu + 40), (x + am, pu + L - 1)], 6, co)
    # los pulgares
    piel = (124, 80, 54) if c <= 0.5 else (236, 190, 150)
    for d in (-1, 1):
        lado = (act < 5.5) == (d < 0)
        tx = x0 + 16 + (act if lado else (3 if d < 0 else 7)) * (x1 - x0 - 32) / (n - 1)
        b = 10 * f_ if lado else 0
        ty = pu + 78 - b
        ox = 240 + d * 168
        tp.poly(P.suave([(ox + d * 32, 356), (ox + d * 34, 262), (ox + d * 6, 228), (240 + d * (x1 - 240 + 12), 236), (240 + d * (x1 - 240 + 4), 300), (240 + d * (x1 - 240 + 14), 352)]), fill=piel, outline=B, w=5)
        for q in range(3):
            yy = 262 + q * 24
            tp.line([(240 + d * (x1 - 240 + 26), yy), (240 + d * (x1 - 240 - 6), yy + 3)], 20, B)
            tp.line([(240 + d * (x1 - 240 + 28), yy), (240 + d * (x1 - 240 - 5), yy + 3)], 13, piel)
        tp.line([(ox - d * 6, 246), (240 + d * (x1 - 240 - 6), 236), (tx, ty)], 27, B)
        tp.line([(ox - d * 6, 246), (240 + d * (x1 - 240 - 6), 236), (tx, ty)], 19, piel)
        tp.ellipse(tx - 6, ty - 8, tx + 6, ty + 5, fill=(250, 226, 208) if c > 0.5 else (206, 160, 130), outline=B, w=2)
    P.notas(tp, t, 48, 96, 210, 96, 3, COLOR, 0.8)
    P.notas(tp, t + 0.5, 384, 430, 210, 96, 3, COLOR, 0.8)


SPEC = P.spec(
    535, "lima", "lofi", ['LA KALIMBA', 'TIENE MÁS DE', 'MIL AÑOS'], 'mbira', 'mil', '¡MIL AÑOS!',
    fondos=[(None, 126), ('Zimbabue', 93), ('Tracey', 80)],
    poses=[(None, 'señala'), ('mil', 'susto'), ('mbira', 'explica'), ('Zimbabue', 'explica'), ('pulgares', 'festeja'), ('Tuviste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('mbira', 'Un ingles', 'LA MBIRA, EN', 'ZIMBABUE'), ('Un ingles', 'como', 'HUGH TRACEY LA', 'LLEVÓ AL MUNDO'), ('como', 'Tuviste', 'SE TOCA CON', 'LOS PULGARES')],
    preg=('Tuviste', '¿Tuviste una', 'en la mano?'),
    lado='der', transicion='fundido', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'Tracey'})
