"""400 El globo de plomo que voló."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=400, nombre='El globo de plomo que voló', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 68),
           texto='¡Led Zeppelin se llama así por una burla! Cuando Jimmy Page armaba la banda, le dijeron que iba a caer como un globo de plomo. En inglés, plomo lleva una a; su manager la sacó, para que lo pronunciaran bien. ¡Y ese globo voló altísimo! ¿Tu tema favorito?')


def dibujo(tp, w, h, t, ki):
    u = P.paso(t, TT, "s", dur=0.9)
    al = P.paso(t, TT, "v", dur=1.3)
    P.tit(tp, w, "LED ZEPPELIN" if u > 0.5 else "GLOBO DE PLOMO", AC)
    B, gris = (30, 32, 46), (140, 148, 164)
    tp.rect(28, 78, 452, 362, fill=(152, 208, 246))
    for i, (x, y) in enumerate(((92, 118), (384, 126), (330, 250))):
        x += 10 * math.sin(t * 0.8 + i)
        for dx, r in ((-18, 12), (0, 18), (19, 13)):
            tp.circle(x + dx, y, r, fill=WHITE)
    tp.rect(28, 334, 452, 362, fill=(116, 176, 98))
    for i in range(6):
        x = 44 + i * 70
        H = 20 + 9 * (i * 7 % 3)
        tp.rect(x, 336 - H, x + 40, 344, fill=((240, 196, 130), (232, 150, 120), (206, 214, 226))[i % 3], outline=B, w=3)
        tp.poly([(x - 5, 336 - H), (x + 20, 320 - H), (x + 45, 336 - H)], fill=(186, 70, 54), outline=B, w=3)
    cy = 246 - 74 * al + 4 * math.sin(t * 2.4)
    f = P.giro(240, cy, 1, 12 * (1 - al) - 8 * al)
    for s in (-1, 1):
        tp.poly([f(-100, s * 24), f(-164, s * 62), f(-186, s * 60), f(-150, s * 6)], fill=(98, 104, 120), outline=B, w=4)
    tp.poly([f(-34, 46), f(34, 46), f(26, 70), f(-26, 70)], fill=(214, 92, 40), outline=B, w=4)
    for d in (-14, 0, 14):
        tp.circle(*f(d, 58), 4, fill=(255, 236, 170))
    tp.poly(P.suave([f(-168, 0), f(-120, -38), f(0, -54), f(110, -42), f(166, 0), f(110, 42), f(0, 54), f(-120, 38)]), fill=gris, outline=B, w=5)
    tp.poly(P.suave([f(-120, -26), f(0, -42), f(108, -30), f(0, -30)]), fill=(186, 194, 208))
    for x in (-112, -96, 98, 114):
        for y in (-22, 0, 22):
            tp.circle(*f(x, y), 3.6, fill=(98, 104, 120))
    for c, a, b in (("L", -66, -46), ("E", -22, 0), ("D", 66, 46)):
        x, y = f(a + (b - a) * u, 4)
        tp.text(x, y, c, "arialblack", 50, B)
    x, y = f(22, 4)
    if u < 0.98:
        yy = y + 190 * u * u
        if yy < 330:
            tp.text(x + 30 * u, yy, "A", "arialblack", 50 - 16 * u, (214, 50, 40) if u > 0.02 else B)


SPEC = P.spec(
    400, "naranja", "rock", ['LED ZEPPELIN SE', 'LLAMA ASÍ POR', '¡UNA BURLA!'], 'Cuando', 'burla', '¡SE REÍAN!',
    fondos=[(None, 109), ('ingles', 141), ('ese', 103)],
    poses=[(None, 'señala'), ('burla', 'susto'), ('Cuando', 'explica'), ('ingles', 'explica'), ('ese', 'festeja'), ('Tu tema', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Cuando', 'ingles', 'VA A CAER COMO UN', 'GLOBO DE PLOMO'), ('ingles', 'ese', 'LE SACARON LA A:', 'DE LEAD A LED'), ('ese', 'Tu tema', '¡Y EL GLOBO', 'VOLÓ ALTÍSIMO!')],
    preg=('Tu tema', '¿Cuál es tu', 'tema favorito?'),
    lado='izq', transicion='barrido', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'s': 'saco', 'v': 'volo'})
