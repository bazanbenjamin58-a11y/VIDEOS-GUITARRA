"""504 El cantante que multaba a su banda en vivo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["oro"]

CFG = dict(num=504, nombre='El cantante que multaba a su banda en vivo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("oro", 70),
           texto='¡Este cantante multaba a su banda en pleno show! James Brown bailaba de espaldas al público, y con la mano abierta les marcaba la multa: cinco dólares. ¿Una nota mal? Cinco. ¿Los zapatos sin lustrar? Otros cinco. ¡Y la gente creía que era un paso de baile! ¿Cuánto deberías vos?')


def dibujo(tp, w, h, t, ki):
    B = (40, 26, 10)
    if TT:
        n = 1 + (t > TT["mal"]) + (t > TT["zap"])
        ult = max(x_ for x_ in (TT["mano"], TT["mal"], TT["zap"], -9) if x_ <= t) if t >= TT["mano"] else -9
        n = 0 if t < TT["mano"] else n
    else:
        n = int(t / 1.4) % 4
        ult = t - (t % 1.4)
    P.tit(tp, w, "MULTA: $ %d" % (5 * n), AC, m=46)
    tp.rect(34, 82, 446, 360, fill=(60, 26, 50))
    for x, a in ((110, 0.10), (240, 0.0), (370, -0.10)):
        q = 0.06 * math.sin(t * 2 + x)
        tp.poly([(x - 12, 82), (x + 12, 82), (x + 70 + 300 * (a + q), 322), (x - 70 + 300 * (a + q), 322)], fill=(96, 44, 74))
    tp.rect(34, 318, 446, 360, fill=(150, 92, 52), outline=B, w=4)
    # la banda, mirando con miedo
    for i, x in enumerate((78, 146)):
        tp.poly([(x - 22, 318), (x - 19, 254), (x + 19, 254), (x + 22, 318)], fill=(50, 90, 170), outline=B, w=4)
        tp.circle(x, 234, 20, fill=(150, 98, 66), outline=B, w=4)
        tp.poly(P.suave([(x - 21, 230), (x - 18, 212), (x, 206), (x + 18, 212), (x + 21, 230), (x + 10, 220), (x - 10, 220)]), fill=(28, 22, 26))
        for d in (-1, 1):
            tp.circle(x + d * 7, 233, 5, fill=WHITE, outline=B, w=2)
            tp.circle(x + d * 7 + 2, 233, 2.2, fill=B)
        u = (t * 1.3 + i * 0.5) % 1
        tp.ellipse(x + 20, 214 + 22 * u, x + 27, 226 + 22 * u, fill=(150, 220, 250), outline=B, w=2)
        g = P.giro(x + (6 if i else 0), 262, 0.62, 12 + 3 * math.sin(t * 6 + i))
        tp.line([g(0, 4), g(64, -8)], 14, B)
        tp.line([g(0, 4), g(64, -8)], 8, (250, 200, 80))
        tp.poly([g(60, -8), g(88, -32), g(92, 14)], fill=(250, 200, 80), outline=B, w=4)
    # James Brown de espaldas, con la capa y la mano que marca
    x, y = 296, 322
    s = math.sin(t * 7)
    tp.line([(x - 12, y - 60), (x - 24 - 8 * s, y - 30), (x - 16 - 18 * s, y - 2)], 17, B)
    tp.line([(x + 12, y - 60), (x + 22 - 8 * s, y - 30), (x + 18 - 18 * s, y - 2)], 17, B)
    tp.line([(x - 12, y - 60), (x - 24 - 8 * s, y - 30), (x - 16 - 18 * s, y - 4)], 11, (210, 40, 50))
    tp.line([(x + 12, y - 60), (x + 22 - 8 * s, y - 30), (x + 18 - 18 * s, y - 4)], 11, (210, 40, 50))
    tp.poly(P.suave([(x - 32, y - 132), (x + 32, y - 132), (x + 40, y - 84), (x + 26, y - 50), (x - 26, y - 50), (x - 40, y - 84)]), fill=(210, 40, 50), outline=B, w=5)
    tp.line([(x, y - 128), (x, y - 54)], 3, (150, 20, 34))
    tp.circle(x, y - 160, 28, fill=(28, 22, 26), outline=B, w=4)
    tp.poly(P.suave([(x - 30, y - 152), (x - 32, y - 182), (x, y - 196), (x + 32, y - 182), (x + 30, y - 152)]), fill=(28, 22, 26))
    e = max(0, 1 - (t - ult) / 0.5)
    mx, my = x + 78, y - 176 - 8 * e
    tp.line([(x + 30, y - 122), (x + 66, y - 128), (mx, my + 34)], 19, B)
    tp.line([(x + 30, y - 122), (x + 66, y - 128), (mx, my + 32)], 12, (210, 40, 50))
    z = 1 + 0.28 * e
    ab = 1 if n else 0
    if ab:
        for k in range(5):
            a = math.radians(-162 + k * 33)
            L = (30 if k in (0, 4) else 40) * z
            tp.line([(mx, my + 8), (mx + L * math.cos(a), my + 8 + L * math.sin(a))], 15 * z, B)
            tp.line([(mx, my + 8), (mx + L * math.cos(a), my + 8 + L * math.sin(a))], 9 * z, (176, 118, 80))
    tp.circle(mx, my + 12, 18 * z, fill=(176, 118, 80), outline=B, w=4)
    if ab:
        tp.circle(mx, my + 12, 14 * z, fill=(176, 118, 80))
    if e > 0:
        P.rayos(tp, mx, my, 52, 66, 12, AC, t, 6)


SPEC = P.spec(
    504, "oro", "blues", ['MULTABA A SU', 'BANDA EN', 'PLENO SHOW'], 'James', 'multaba', '¡CINCO!',
    fondos=[(None, 161), ('nota mal', 91), ('gente', 104)],
    poses=[(None, 'señala'), ('multaba', 'susto'), ('James', 'explica'), ('nota mal', 'explica'), ('gente', 'festeja'), ('deberias', 'señala')],
    dibujo=dibujo,
    tarjetas=[('James', 'nota mal', 'JAMES BROWN,', 'DE ESPALDAS'), ('nota mal', 'gente', 'CADA ERROR,', '5 DÓLARES'), ('gente', 'deberias', 'PARECÍA UN', 'PASO DE BAILE')],
    preg=('deberias', '¿Cuánto', 'deberías vos?'),
    lado='der', transicion='barrido', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'mano': 'mano abierta', 'mal': 'nota mal', 'zap': 'zapatos'})
