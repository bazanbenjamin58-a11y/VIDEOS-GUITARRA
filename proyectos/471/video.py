"""471 La fiesta de despedida que no fue."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=471, nombre='La fiesta de despedida que no fue', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 60),
           texto='¡En la Biblia, un suegro se enojó porque se perdió una fiesta! Jacob se fue con las hijas de Labán, sin avisarle. Él lo alcanzó, y le reclamó: te hubiera despedido con alegría, con cantos, con tamborín y arpa. ¿A vos con qué canción te despedirían?')


def dibujo(tp, w, h, t, ki):
    P.tit(tp, w, "¡ESPEREN, LA FIESTA!", AC, m=33)
    B = (56, 26, 22)
    tp.rect(44, 82, 450, 362, fill=(255, 206, 150))
    tp.circle(376, 150, 32, fill=(255, 240, 196))
    tp.poly([(44, 250), (130, 206), (220, 244), (320, 200), (450, 246), (450, 300), (44, 300)], fill=(236, 160, 100))
    tp.poly([(44, 286), (160, 268), (290, 290), (450, 266), (450, 362), (44, 362)], fill=(222, 170, 104))
    for k, (x, e) in enumerate(((406, 0.74), (322, 0.82), (232, 0.9))):
        p = math.sin(t * 4 + k)
        y = 318 + k * 6
        z = lambda a, b: (x + a * e, y + b * e - 1.6 * abs(p))
        for a, s in ((-28, 1), (-18, -1), (20, 1), (30, -1)):
            L = [z(a, -36), z(a + 5 * p * s, -16), z(a + 9 * p * s, 6)]
            tp.line(L, 9 * e, B)
            tp.line(L, 5 * e, (206, 146, 84))
        tp.line([z(30, -52), z(48, -48), z(56, -78), z(62, -86)], 16 * e, B)
        tp.line([z(30, -52), z(48, -48), z(56, -78), z(62, -86)], 10 * e, (206, 146, 84))
        tp.poly(P.suave([z(52, -92), z(64, -98), z(84, -88), z(82, -78), z(62, -78)]), fill=(206, 146, 84), outline=B, w=3)
        tp.circle(*z(67, -90), 2.4, fill=B)
        tp.poly(P.suave([z(-38, -44), z(-30, -64), z(-10, -66), z(4, -86), z(20, -64), z(36, -56), z(34, -34), z(-32, -32)]), fill=(206, 146, 84), outline=B, w=4)
        tp.poly([z(-20, -62), z(24, -60), z(26, -38), z(-22, -40)], fill=((190, 50, 60), (60, 110, 160), (110, 80, 150))[k], outline=B, w=3)
        tp.line([z(-38, -46), z(-46, -28 + 4 * p)], 3, B)
        tp.circle(*z(2, -106), 10 * e, fill=(226, 176, 134), outline=B, w=3)
        tp.poly([z(-12, -76), z(-10, -96), z(14, -96), z(18, -76)], fill=((240, 220, 180), (230, 120, 130), (120, 170, 130))[k], outline=B, w=3)
        tp.poly(P.suave([z(-10, -104), z(-6, -120), z(12, -120), z(15, -102), z(2, -112)]), fill=((120, 80, 50), (230, 120, 130), (120, 170, 130))[k], outline=B, w=2)
    x = 128 + 4 * math.sin(t * 3)
    p = math.sin(t * 9)
    y = 352 - 4 * abs(p)
    for d in (-1, 1):
        L = [(x, y - 34), (x + d * 12 * p, y - 16), (x + d * 17 * p, y)]
        tp.line(L, 12, B)
        tp.line(L, 7, (150, 96, 70))
    tp.poly(P.suave([(x - 18, y - 94), (x + 18, y - 94), (x + 25, y - 22), (x - 25, y - 22)], 4), fill=(190, 60, 60), outline=B, w=4)
    tp.poly([(x - 21, y - 62), (x + 22, y - 62), (x + 22, y - 54), (x - 22, y - 54)], fill=(250, 200, 90))
    tp.circle(x, y - 114, 22, fill=(226, 176, 134), outline=B, w=4)
    tp.poly(P.suave([(x - 21, y - 112), (x - 13, y - 90), (x + 3, y - 76), (x + 18, y - 92), (x + 22, y - 112), (x + 4, y - 102)]), fill=(226, 222, 214), outline=B, w=3)
    tp.poly(P.suave([(x - 24, y - 114), (x - 20, y - 136), (x + 14, y - 138), (x + 24, y - 116), (x, y - 126)]), fill=(250, 200, 90), outline=B, w=3)
    for d in (-6, 9):
        tp.circle(x + d, y - 116, 2.8, fill=B)
    tp.ellipse(x - 2, y - 104, x + 11, y - 94 + 4 * abs(p), fill=(140, 40, 40), outline=B, w=2)
    q = 10 * math.sin(t * 12)
    tp.line([(x + 14, y - 86), (x + 46, y - 100), (x + 58, y - 124 + q * 0.5)], 12, B)
    tp.line([(x + 14, y - 86), (x + 46, y - 100), (x + 58, y - 124 + q * 0.5)], 7, (190, 60, 60))
    z = P.giro(x + 62, y - 146 + q * 0.5, 1, q)
    tp.circle(*z(0, 0), 22, fill=(250, 238, 210), outline=B, w=5)
    for a in range(0, 360, 60):
        r = math.radians(a)
        tp.circle(*z(22 * math.cos(r), 22 * math.sin(r)), 5, fill=(255, 206, 80), outline=B, w=2)
    tp.line([(x - 14, y - 86), (x - 36, y - 74), (x - 38, y - 60)], 12, B)
    tp.line([(x - 14, y - 86), (x - 36, y - 74), (x - 38, y - 60)], 7, (190, 60, 60))
    ax, ay = max(62, x - 40), y - 40
    tp.line([(ax - 12, ay + 24), (ax - 14, ay - 24), (ax + 16, ay - 32)], 6, B)
    tp.line([(ax - 12, ay + 24), (ax + 16, ay - 32)], 6, (230, 170, 70))
    for i in range(3):
        tp.line([(ax - 12 + i * 7, ay + 20 - i * 14), (ax - 12 + i * 9, ay - 24 - i * 2)], 1.8, B)
    P.notas(tp, t, 150, 210, 190, 100, 3, AC, 0.7)


SPEC = P.spec(
    471, "rojo", "folk", ['SE FUE SIN AVISAR', 'Y EL SUEGRO SE', 'PERDIÓ LA FIESTA'], 'Jacob', 'fiesta', '¡SIN AVISAR!',
    fondos=[(None, 94), ('alcanzo', 123), ('alegria', 124)],
    poses=[(None, 'señala'), ('fiesta', 'susto'), ('Jacob', 'explica'), ('alcanzo', 'explica'), ('alegria', 'festeja'), ('A vos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Jacob', 'alcanzo', 'GÉNESIS 31: JACOB', 'SE VA EN SECRETO'), ('alcanzo', 'cantos', 'LABÁN LO ALCANZA', 'Y LE RECLAMA'), ('cantos', 'A vos', '«CON CANTOS, CON', 'TAMBORÍN Y ARPA»')],
    preg=('A vos', '¿Con qué canción', 'te despiden?'),
    lado='der', transicion='persiana', ambiente='luces', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={})
