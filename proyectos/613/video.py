"""613 Por qué le decían Camarón."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=613, nombre='Por qué le decían Camarón', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 78),
           texto='¡El cantaor más famoso del flamenco se llama como un bicho del mar! José Monge era un chico gitano de San Fernando, en Cádiz: flaquito, rubio y de piel muy blanca. Su tío lo miró y dijo: ¡parecés un camarón! Y como a San Fernando le dicen La Isla, quedó Camarón de la Isla. ¿A vos qué apodo te pusieron?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "i"), 2.3)
    B = (24, 60, 70)
    P.tit(tp, w, ("JOSÉ, DE CÁDIZ", "¡PARECÉS UN CAMARÓN!", "CAMARÓN DE LA ISLA")[k], AC, m=54 if k == 2 else 44)
    s = math.sin(t * 2.4)

    def chico(x, y, e, boca, br=(26, 26), co=(66, 66)):
        P.figura(tp, x, y, e, (250, 246, 240), pelo=(240, 196, 90), piel=(252, 224, 200), brazos=br, codos=co, boca=boca, falda=None, largo=False, pant=(50, 60, 80), borde=B)
        for i in range(7):
            q = math.radians(200 + i * 24)
            tp.circle(x + 27 * e * math.cos(q), y - 186 * e + 20 * e * math.sin(q), 9 * e, fill=(240, 196, 90), outline=B, w=3)

    def camaron(x, y, e, a=0):
        z = P.giro(x, y, e, a)
        for j in range(3):
            tp.line(P.suave([z(46, -28), z(78, -58 - j * 9 + 5 * s), z(112, -46 - j * 18), z(132, -8 - j * 30 + 6 * s)])[:-6], 4, B)
        for j in range(5):
            tp.line([z(26 - j * 15, 18), z(20 - j * 18 + 3 * math.sin(t * 5 + j), 44)], 5, B)
        tp.poly(P.suave([z(58, -26), z(44, -48), z(6, -52), z(-38, -34), z(-62, 6), z(-58, 44), z(-34, 40), z(-26, 16), z(0, 14), z(38, 12)]), fill=(255, 132, 100), outline=B, w=5)
        for j in range(4):
            q = 1.9 + j * 0.42
            tp.line([z(-6 + 50 * math.cos(q) - 6, 4 - 52 * math.sin(q)), z(-6 + 20 * math.cos(q), 6 - 12 * math.sin(q))], 4, B)
        for d in (-1, 1):
            tp.poly([z(-48, 40), z(-48 + d * 24, 66), z(-48 + d * 4, 72)], fill=(255, 160, 120), outline=B, w=4)
        tp.circle(*z(40, -30), 6 * e, fill=B)
        tp.circle(*z(42, -32), 2 * e, fill=WHITE)
    tp.rect(44, 82, 446, 360, fill=(170, 226, 240) if k < 2 else (255, 206, 130))
    if k < 2:
        for i, x in enumerate((60, 146, 300, 380)):
            h = (96, 70, 84, 62)[i]
            tp.rect(x, 262 - h, x + 76, 264, fill=WHITE, outline=B, w=3)
            tp.rect(x + 14, 262 - h + 20, x + 32, 262 - h + 42, fill=(70, 150, 190), outline=B, w=3)
            tp.rect(x + 46, 262 - h + 20, x + 64, 262 - h + 42, fill=(70, 150, 190), outline=B, w=3)
        tp.rect(44, 262, 446, 360, fill=(240, 214, 160))
    if k == 0:
        chico(168, 348, 1.0, 0.7)
        for i, tx in enumerate(("FLAQUITO", "RUBIO", "BLANCO")):
            on = P.fase(t, TT, ("f", "r", "l"), 0.8)
            q = 214 + i * 46
            v_ = on > i if TT else on >= i
            tp.rect(262, q - 19, 432, q + 19, fill=(255, 214, 90) if v_ else WHITE, outline=B, w=4, r=10)
            tp.text(347, q, tx, "arialblack", 24, B)
        P.notas(tp, t, 266, 430, 130, 184, 3, (30, 110, 130), 0.75)
    elif k == 1:
        P.figura(tp, 122, 350, 1.06, (90, 110, 80), pelo=(50, 40, 44), piel=(216, 160, 116), brazos=(22, 88 + 6 * s), codos=(14, 4), boca=0.9, falda=None, largo=False, pant=(70, 60, 60), sombrero=(60, 50, 50), borde=B)
        chico(238, 352, 0.76, 0.5, (20, 20), (20, 20))
        tp.ellipse(262, 92, 442, 246, fill=WHITE, outline=B, w=5)
        for r, x, y in ((11, 282, 246), (6, 264, 262)):
            tp.circle(x, y, r, fill=WHITE, outline=B, w=4)
        camaron(338, 178, 0.74, 4 * s)
    else:
        tp.rect(44, 258, 446, 360, fill=(70, 170, 200))
        for i in range(9):
            x = 50 + (i * 53 + t * 14) % 380
            tp.line([(x, 276 + (i % 4) * 22), (x + 20, 276 + (i % 4) * 22)], 4, (170, 226, 240))
        tp.ellipse(104, 306, 386, 372, fill=(246, 220, 160), outline=B, w=4) if False else tp.poly(P.suave([(96, 352), (150, 320), (245, 308), (340, 320), (394, 352)]), fill=(246, 220, 160), outline=B, w=4)
        tp.circle(385, 134, 32, fill=(255, 170, 80))
        chico(216, 344, 1.12, 0.9 if s > -0.4 else 0.4, (60 + 6 * s, 26), (70, 66))
        camaron(116, 214, 0.62, -8 + 5 * s)
        guitar(tp, 344, 300, 0.4, -14 + 2 * s, "criolla")
        P.notas(tp, t, 270, 420, 170, 260, 3, (190, 60, 50), 0.9)


SPEC = P.spec(
    613, "turquesa", "milonga", ['¿POR QUÉ', 'LE DECÍAN', 'CAMARÓN?'], 'José', 'bicho del mar', '¿¡UN CAMARÓN!?',
    fondos=[(None, 156), ('Su tio', 100), ('quedo', 92)],
    poses=[(None, 'señala'), ('bicho del mar', 'susto'), ('José', 'explica'), ('Su tio', 'festeja'), ('quedo', 'festeja'), ('que apodo', 'señala')],
    dibujo=dibujo,
    tarjetas=[('José', 'Su tio', 'FLAQUITO, RUBIO', 'Y MUY BLANCO'), ('Su tio', 'Y como', 'SU TÍO:', '¡CAMARÓN!'), ('Y como', 'que apodo', 'LA ISLA ES', 'SAN FERNANDO')],
    preg=('que apodo', '¿Qué apodo', 'te pusieron?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'f': 'flaquito', 'r': 'rubio', 'l': 'muy blanca', 'c': 'parecés un', 'i': 'San Fernando le'})
