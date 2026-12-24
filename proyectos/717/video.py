"""717 El gallo jefe canta primero."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=717, nombre='El gallo jefe canta primero', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 80),
           texto='¡Los gallos cantan por orden de jerarquía! El jefe va primero, y los demás esperan su turno, según el rango. Lo descubrieron en Japón: si sacan al jefe, arranca el segundo. ¿Y cómo saben la hora? No es por el sol: tienen un reloj adentro, y sin ver el amanecer cantan igual. ¿A vos te despierta alguno?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "r"), 2.3)
    B = (84, 40, 22)
    P.tit(tp, w, ("¡PRIMERO EL JEFE!", "¿ES POR EL SOL?", "¡RELOJ INTERNO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def gallo(x, y, e, canta, c, cola):
        z = P.giro(x, y, e, -7 if canta else 0)
        for d in (-1, 1):
            tp.line([z(d * 9 + 2, -34), z(d * 10, -5), z(d * 10 + 11, -3)], 7 * e, (236, 160, 40))
        for i, (a, b) in enumerate(((-66, -112), (-80, -88), (-78, -60))):
            pts = P.suave([z(-22, -58), z((a - 22) / 2 - 12, (b - 58) / 2 - 18), z(a, b)])[:-6]
            tp.line(pts, 19 * e, B)
            tp.line(pts, 11 * e, cola[i])
        for i in range(3):
            tp.circle(*z(22 + i * 11, -132 - (7 if i == 1 else 0)), 9 * e, fill=(226, 50, 50), outline=B, w=3 * e)
        tp.poly(P.suave([z(-42, -54), z(-20, -74), z(8, -82), z(16, -112), z(32, -128), z(48, -116), z(48, -94), z(42, -60), z(20, -32), z(-20, -30)]), fill=c, outline=B, w=5 * e)
        tp.poly(P.suave([z(-26, -58), z(-2, -66), z(12, -54), z(-4, -40), z(-20, -42)]), fill=cola[1], outline=B, w=3 * e)
        if canta:
            tp.poly([z(47, -114), z(74, -122), z(49, -104)], fill=(250, 190, 60), outline=B, w=3 * e)
            tp.poly([z(48, -103), z(68, -92), z(46, -95)], fill=(250, 190, 60), outline=B, w=3 * e)
        else:
            tp.poly([z(47, -112), z(70, -103), z(47, -96)], fill=(250, 190, 60), outline=B, w=3 * e)
        tp.circle(*z(47, -86), 7 * e, fill=(226, 50, 50), outline=B, w=3 * e)
        tp.circle(*z(36, -111), 4.4 * e, fill=B)
    C1 = ((60, 130, 100), (40, 90, 120), (90, 60, 120))
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(255, 206, 150))
        n = int(t * 1.5) % 4
        for i, (x, y, e, c) in enumerate(((128, 266, 1.0, (236, 120, 50)), (268, 296, 0.84, (240, 230, 214)), (388, 322, 0.66, (190, 110, 70)))):
            tp.rect(x - 58 * e, y, x + 56 * e, 360, fill=(180, 120, 70), outline=B, w=5)
            tp.text(x, (y + 360) / 2, "%dº" % (i + 1), "arialblack", 34 * e, WHITE)
            gallo(x, y, e, n == i, c, C1)
        if n < 3:
            tp.text((322, 346, 366)[n], (112, 150, 200)[n], "¡KIKIRIKÍ!", "arialblack", (28, 24, 21)[n], (206, 60, 40))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(180, 220, 240))
        tp.rect(28, 326, 452, 360, fill=(150, 190, 90))
        P.rayos(tp, 338, 176, 60, 78, 12, (250, 180, 60), t, 7)
        tp.circle(338, 176, 50, fill=(255, 220, 90), outline=B, w=5)
        q = 0.85 + 0.15 * abs(math.sin(t * 4))
        for d in (-1, 1):
            tp.line([(338 - 60 * q, 176 - d * 60 * q), (338 + 60 * q, 176 + d * 60 * q)], 14, (214, 50, 40))
        gallo(156, 338, 1.2, False, (236, 120, 50), C1)
        tp.text(96, 126, "¿?", "arialblack", 46 + 3 * s, (206, 60, 40))
    else:
        tp.rect(28, 82, 452, 360, fill=(44, 44, 92))
        for i, (x, y) in enumerate(((64, 110), (120, 150), (380, 112), (426, 170), (340, 96), (60, 214), (410, 236))):
            tp.circle(x, y, 2.6 + 1.3 * math.sin(t * 4 + i), fill=(255, 246, 210))
        tp.rect(28, 334, 452, 360, fill=(60, 80, 70))
        can = int(t * 1.4) % 2 == 0
        gallo(226, 346, 1.62, can, (236, 120, 50), C1)
        x, y = 226, 258
        tp.circle(x, y, 37, fill=WHITE, outline=B, w=6)
        for i in range(12):
            q = i * math.pi / 6
            tp.line([(x + 27 * math.cos(q), y + 27 * math.sin(q)), (x + 32 * math.cos(q), y + 32 * math.sin(q))], 3, B)
        for r, q in ((24, t * 2.4), (16, t * 0.2 + 2)):
            tp.line([(x, y), (x + r * math.sin(q), y - r * math.cos(q))], 6, (206, 60, 40) if r == 24 else B)
        tp.circle(x, y, 5, fill=B)
        if can:
            tp.text(376, 206, "¡KIKI", "arialblack", 27, (255, 214, 110))
            tp.text(376, 238, "RIKÍ!", "arialblack", 27, (255, 214, 110))


SPEC = P.spec(
    717, "naranja", "folk", ['LOS GALLOS', 'CANTAN POR', 'JERARQUÍA'], 'El jefe va', 'jerarquia', '¡QUIQUIRIQUÍ!',
    fondos=[(None, 110), ('Y como', 121), ('tienen un', 160)],
    poses=[(None, 'señala'), ('jerarquia', 'susto'), ('El jefe va', 'explica'), ('Lo descubrieron', 'explica'), ('Y como', 'susto'), ('tienen un', 'festeja'), ('A vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('El jefe va', 'Y como', 'PRIMERO EL JEFE,', 'DESPUÉS EL RESTO'), ('Y como', 'tienen un', '¿ES POR EL SOL?', '¡NO!'), ('tienen un', 'A vos', 'TIENEN UN RELOJ', 'ADENTRO')],
    preg=('A vos', '¿A vos te', 'despierta alguno?'),
    lado='der', transicion='barrido', ambiente='hojas', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'Y cómo', 'r': 'tienen un'})
