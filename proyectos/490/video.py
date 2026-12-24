"""490 La cacatúa que inventó catorce pasos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lima"]

CFG = dict(num=490, nombre='La cacatúa que inventó catorce pasos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lima", 70),
           texto='¡Esta cacatúa inventó catorce pasos de baile! Se llama Snowball, y vive con su dueña en Estados Unidos. Le pusieron música de Queen, y los científicos la filmaron: cabeceos, patadas, giros. Nadie se los enseñó. ¡Baila porque le gusta! ¿Tu mascota también reacciona cuando tocás?')


def dibujo(tp, w, h, t, ki):
    B = (16, 34, 22)
    n = int(t * 1.35) % 14 + 1
    P.tit(tp, w, "PASO %d DE 14" % n, COLOR, m=42)
    tp.rect(34, 82, 446, 360, fill=(30, 58, 44))
    for i in range(7):
        for j in range(2):
            x = 34 + i * 58.9
            y = 300 + j * 30
            on = (i + j + int(t * 2.7)) % 3 == 0
            tp.poly([(x, y), (x + 58.9, y), (x + 58.9, y + 30), (x, y + 30)], fill=((250, 210, 80), (240, 110, 150), (100, 200, 240))[(i + 2 * j) % 3] if on else (52, 86, 68))
    s = math.sin(t * 8.5)
    c = math.cos(t * 4.25)
    x, y = 214 + 26 * c, 326
    # patas: una patada por compás
    pat = max(0, s)
    tp.line([(x - 16, y - 54), (x - 20, y - 4)], 8, (110, 116, 126))
    tp.line([(x + 18, y - 54), (x + 24 + 34 * pat, y - 6 - 26 * pat)], 8, (110, 116, 126))
    for px, py in ((x - 20, y - 4), (x + 24 + 34 * pat, y - 6 - 26 * pat)):
        for d in (-10, 0, 10):
            tp.line([(px, py), (px + d, py + 8)], 5, (110, 116, 126))
    f = P.giro(x, y - 104, 0.94, 9 * c)
    # cola, cuerpo, alas
    tp.poly(P.suave([f(-30, 40), f(-70, 96), f(-46, 104), f(-6, 58)]), fill=(232, 236, 236), outline=B, w=4)
    tp.poly(P.suave([f(-46, 30), f(-44, -20), f(-14, -52), f(24, -50), f(46, -14), f(42, 34), f(10, 62), f(-26, 58)]), fill=(250, 252, 250), outline=B, w=5)
    al = 26 * abs(s)
    tp.poly(P.suave([f(-38, -14), f(-78 - al * 0.5, 6 - al), f(-70 - al * 0.4, 34 - al * 0.6), f(-30, 36)]), fill=(236, 240, 240), outline=B, w=4)
    tp.poly(P.suave([f(38, -14), f(78 + al * 0.5, 6 - al), f(70 + al * 0.4, 34 - al * 0.6), f(30, 36)]), fill=(236, 240, 240), outline=B, w=4)
    g = P.giro(*f(6, -68 + 8 * s), 0.86, 12 * s)
    for i in range(5):
        q = math.radians(-118 + i * 19)
        L = 44 + 5 * abs(s)
        tp.line([g(4 * math.cos(q), -14), g(L * math.cos(q), -10 + L * math.sin(q))], 13, B)
        tp.line([g(4 * math.cos(q), -14), g(L * math.cos(q), -10 + L * math.sin(q))], 8, (250, 214, 70))
    tp.circle(*g(0, 0), 32, fill=(250, 252, 250), outline=B, w=5)
    tp.poly(P.suave([g(20, -14), g(48, -6), g(46, 18), g(32, 14), g(20, 12)]), fill=(70, 74, 84), outline=B, w=3)
    tp.circle(*g(8, -6), 6, fill=B)
    tp.circle(*g(10, -8), 2, fill=WHITE)
    tp.circle(*g(2, 12), 6, fill=(250, 206, 120))
    # parlante
    pu = 1 + 0.08 * abs(s)
    tp.rect(356, 188, 432, 300, fill=(40, 42, 50), outline=B, w=5, r=7)
    tp.circle(394, 214, 13 * pu, fill=(90, 96, 110), outline=COLOR, w=3)
    tp.circle(394, 260, 27 * pu, fill=(90, 96, 110), outline=COLOR, w=4)
    P.notas(tp, t, 330, 420, 180, 100, 3, COLOR, 0.8)
    P.notas(tp, t + 0.6, 50, 110, 260, 110, 3, COLOR, 0.8)


SPEC = P.spec(
    490, "lima", "pop", ['ESTA CACATÚA', 'TIENE 14 PASOS', 'DE BAILE'], 'Snowball', 'catorce', '¡CATORCE!',
    fondos=[(None, 90), ('cientificos', 111), ('Nadie', 104)],
    poses=[(None, 'señala'), ('catorce', 'susto'), ('Snowball', 'explica'), ('cientificos', 'explica'), ('gusta', 'festeja'), ('mascota', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Snowball', 'cientificos', 'SNOWBALL,', 'LA CACATÚA BAILARINA'), ('cientificos', 'Nadie', 'UN ESTUDIO CONTÓ', '14 MOVIMIENTOS'), ('Nadie', 'mascota', 'NADIE SE LOS', 'ENSEÑÓ')],
    preg=('mascota', '¿La tuya baila', 'cuando tocás?'),
    lado='izq', transicion='fundido', ambiente='notas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
