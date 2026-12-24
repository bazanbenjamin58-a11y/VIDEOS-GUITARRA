"""429 El gaitero condenado por su gaita."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=429, nombre='El gaitero condenado por su gaita', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 66),
           texto='¡A un hombre lo juzgaron por tocar la gaita! Era mil setecientos cuarenta y seis. James Reid, gaitero escocés, dijo que él no había usado armas. Pero el tribunal contestó que la gaita era un instrumento de guerra, ¡y lo condenó a muerte! ¿La música puede ser un arma?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "ACUSADA: LA GAITA", AC, m=36)
    B = (50, 22, 26)
    tp.rect(44, 82, 450, 362, fill=(236, 214, 178))
    for i in range(6):
        tp.rect(44 + i * 68, 82, 108 + i * 68 if i < 5 else 450, 250, fill=(172, 112, 66), outline=(136, 84, 46), w=3)
    f = (t * 1.1) % 1
    a = -48 + 48 * (smooth(min(1, f / 0.16)) if f < 0.16 else 1 - smooth(min(1, (f - 0.16) / 0.5)))
    P.monigote(tp, 122, 296, 1.05, (40, 36, 44), pelo=(236, 236, 240), piel=(240, 200, 170), brazos=(20, 96 + a * 0.6))
    y = 296 - 116 * 1.05
    for d in (-1, 1):
        for j in range(4):
            tp.circle(122 + d * (23 + (j % 2) * 3), y - 4 + j * 12, 8, fill=(244, 244, 248), outline=(190, 190, 200), w=2)
    tp.rect(56, 232, 226, 356, fill=(140, 84, 44), outline=B, w=5, r=4)
    tp.rect(48, 220, 234, 240, fill=(176, 112, 62), outline=B, w=4, r=4)
    g = P.giro(224, 202, 1, a)
    tp.line([g(0, 0), g(-52, -6)], 9, B)
    tp.line([g(0, 0), g(-52, -6)], 5, (206, 156, 96))
    q = [g(-12, -20), g(12, -20), g(12, 14), g(-12, 14)]
    tp.poly(q, fill=(120, 66, 36), outline=B, w=4)
    if f < 0.3:
        P.rayos(tp, 218, 222, 18, 34, 8, AC, 0, 5)
    tp.text(141, 300, "YORK", "arialblack", 26, (240, 206, 150))
    b = 1 + 0.05 * math.sin(t * 4)
    x, y = 356, 246
    for i, (dx, dy, an) in enumerate(((-26, -58, -16), (2, -68, 2), (30, -58, 18))):
        z = P.giro(x + dx * 0.6, y - 20, 1, an)
        tp.line([z(0, 0), z(0, -92)], 15, B)
        tp.line([z(0, 0), z(0, -92)], 9, (60, 44, 40))
        for k in (-34, -62, -90):
            tp.line([z(-6, k), z(6, k)], 7, (240, 226, 190))
        u = (t * 0.8 + i / 3) % 1
        if u < 0.85:
            m = z(0, -104)
            tp.arc(m[0], m[1] + 6, 6 + 14 * u, 210, 330, 4, P.lerp3(AC, (172, 112, 66), u))
    tp.poly(P.suave([(x - 62 * b, y + 4), (x - 44 * b, y - 32 * b), (x + 6, y - 38 * b), (x + 54 * b, y - 24 * b), (x + 62 * b, y + 14), (x + 30, y + 44 * b), (x - 34, y + 38 * b)]), fill=(190, 40, 50), outline=B, w=5)
    for i in range(4):
        tp.line([(x - 40 + i * 26, y - 26), (x - 44 + i * 26, y + 28)], 4, (30, 90, 60))
        tp.line([(x - 48, y - 16 + i * 14), (x + 46, y - 18 + i * 14)], 3, (250, 210, 90)) if i < 3 else None
    tp.line([(x - 52, y - 10), (x - 88, y - 50)], 9, B)
    tp.line([(x + 6, y + 38), (x - 2, y + 104)], 13, B)
    tp.line([(x + 6, y + 38), (x - 2, y + 104)], 7, (90, 60, 44))
    for i in range(4):
        tp.circle(x + 4 - i * 2, y + 54 + i * 13, 3, fill=(250, 240, 214))
    tp.rect(262, 334, 446, 358, fill=(140, 84, 44), outline=B, w=4, r=4)
    if t % 2.4 > 1.1:
        z = P.giro(356, 312, 1, -8)
        tp.poly([z(-84, -20), z(84, -20), z(84, 20), z(-84, 20)], fill=(255, 250, 240), outline=(206, 30, 40), w=6)
        tp.text(356, 312, "CULPABLE", "arialblack", 27, (206, 30, 40))


SPEC = P.spec(
    429, "rojo", "epica", ['LO CONDENARON', 'POR TOCAR', '¡LA GAITA!'], 'Era', 'gaita', '¡LA GAITA!',
    fondos=[(None, 132), ('tribunal', 107), ('condeno', 112)],
    poses=[(None, 'señala'), ('gaita', 'susto'), ('Era', 'explica'), ('tribunal', 'explica'), ('condeno', 'susto'), ('La musica', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Era', 'tribunal', 'JAMES REID NO HABÍA', 'USADO ARMAS'), ('tribunal', 'condeno', 'LA GAITA ES UN', 'ARMA DE GUERRA'), ('condeno', 'La musica', 'PASÓ EN YORK,', 'AÑO 1746')],
    preg=('La musica', '¿La música puede', 'ser un arma?'),
    lado='der', transicion='fundido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
