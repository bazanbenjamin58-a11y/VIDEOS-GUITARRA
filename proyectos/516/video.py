"""516 La chica de Ipanema fue a juicio."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["azul"]

CFG = dict(num=516, nombre='La chica de Ipanema fue a juicio', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("azul", 68),
           texto='¡La chica de Ipanema existe, y fue a juicio por usar ese nombre! Se llama Helô Pinheiro. De adolescente pasaba por el bar donde se juntaban Jobim y Vinicius. Décadas después le puso Garota de Ipanema a su negocio, los herederos la demandaron, ¡y ganó ella! ¿Te escribieron una canción alguna vez?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("neg", "gan"), 1.8)
    B = (26, 40, 64)
    P.tit(tp, w, ("PASABA POR EL BAR", "SU NEGOCIO", "¡GANÓ ELLA!")[k], AC, m=(37, 44, 44)[k])
    tp.rect(28, 82, 452, 362, fill=(255, 226, 180) if k == 0 else (214, 232, 250))

    def ella(x, y, z, anda):
        s = math.sin(t * 5.2) if anda else 0
        for d in (-1, 1):
            f = d * 15 * s
            tp.line([(x + d * 5 * z, y - 50 * z), (x + f * 0.6 * z, y - 26 * z), (x + f * z, y - 2)], 13 * z, B)
            tp.line([(x + d * 5 * z, y - 50 * z), (x + f * 0.6 * z, y - 26 * z), (x + f * z, y - 3)], 8 * z, (222, 160, 116))
        q = 3 * s
        tp.poly(P.suave([(x - 26 * z, y - 126 * z), (x - 20 * z, y - 146 * z), (x, y - 152 * z), (x + 20 * z, y - 146 * z), (x + 26 * z, y - 126 * z), (x + 24 * z + q, y - 84 * z), (x - 24 * z + q, y - 84 * z)]), fill=(104, 62, 36), outline=B, w=4)
        tp.poly(P.suave([(x - 15 * z, y - 100 * z), (x + 15 * z, y - 100 * z), (x + 13 * z + q, y - 74 * z), (x + 26 * z + q, y - 40 * z), (x - 26 * z + q, y - 40 * z), (x - 13 * z + q, y - 74 * z)]), fill=(250, 200, 60), outline=B, w=4)
        for i in range(5):
            tp.circle(x - 14 * z + q + i * 7 * z, y - (52 if i % 2 else 64) * z, 3 * z, fill=(240, 100, 80))
        for d in (-1, 1):
            a = d * 13 * s
            tp.line([(x + d * 16 * z, y - 93 * z), (x + d * 25 * z + a * 0.5, y - 74 * z), (x + d * 24 * z + a, y - 56 * z)], 11 * z, B)
            tp.line([(x + d * 16 * z, y - 93 * z), (x + d * 25 * z + a * 0.5, y - 74 * z), (x + d * 24 * z + a, y - 57 * z)], 6 * z, (222, 160, 116))
        tp.circle(x, y - 122 * z, 20 * z, fill=(222, 160, 116), outline=B, w=4)
        tp.poly(P.suave([(x - 21 * z, y - 120 * z), (x - 16 * z, y - 142 * z), (x + 10 * z, y - 143 * z), (x + 21 * z, y - 122 * z), (x + 6 * z, y - 134 * z)]), fill=(104, 62, 36))
        for d in (-1, 1):
            tp.circle(x + d * 7 * z, y - 121 * z, 2.6 * z, fill=B)
        tp.arc(x, y - 118 * z, 8 * z, 30, 150, 3, (180, 50, 60))
    if k == 0:
        tp.circle(236, 150, 30, fill=(255, 176, 90))
        tp.poly(P.suave([(150, 214), (190, 168), (214, 162), (236, 200), (262, 214)]), fill=(104, 140, 130))
        tp.poly([(262, 214)] + [(262 + i * 9.5, 212 - 26 * math.sin(math.pi * min(1, i / 9)) ** 0.8 + (0 if i < 9 else 0) - (24 * math.sin((i - 9) * 0.26) if i > 9 else 0)) for i in range(21)] + [(452, 214)], fill=(126, 160, 144))
        tp.rect(28, 212, 452, 262, fill=(84, 170, 210))
        for i in range(6):
            x = 40 + (i * 80 + t * 14) % 390
            tp.line([(x, 228 + (i % 2) * 16), (x + 14, 224 + (i % 2) * 16), (x + 26, 228 + (i % 2) * 16)], 3, WHITE)
        tp.rect(28, 260, 452, 304, fill=(250, 226, 170))
        tp.rect(28, 302, 452, 362, fill=(236, 232, 224))
        for i in range(9):
            x = 28 + (i * 60 - t * 48) % 480
            pts = [(x + a, 332 + 13 * math.sin(a * 0.105)) for a in range(0, 61, 6)]
            pts = [(max(32, min(448, a)), b) for a, b in pts]
            tp.line(pts, 11, (64, 70, 84))
        # la mesa del bar
        for x in (64, 158):
            tp.rect(x - 5, 250, x + 5, 330, fill=(120, 74, 44))
        for i, (x, pe, ro) in enumerate(((70, (70, 46, 32), (90, 140, 200)), (152, (200, 200, 206), (244, 244, 248)))):
            tp.poly(P.suave([(x - 24, 306), (x - 22, 252), (x, 240), (x + 22, 252), (x + 24, 306)]), fill=ro, outline=B, w=4)
            tp.circle(x + 3, 224, 19, fill=(236, 190, 150), outline=B, w=4)
            tp.poly(P.suave([(x - 17, 224), (x - 17, 206), (x, 200), (x + 20, 206), (x + 21, 218), (x + 4, 212), (x - 8, 214)]), fill=pe)
            for d in (3, 14):
                tp.circle(x + d, 224, 2.6, fill=B)
            if i:
                tp.line([(x - 3, 217), (x + 20, 217)], 3, B)
        tp.poly([(44, 274), (180, 274), (190, 288), (34, 288)], fill=(170, 104, 60), outline=B, w=4)
        tp.rect(106, 288, 118, 340, fill=(120, 74, 44), outline=B, w=3)
        for x in (94, 126):
            tp.poly([(x - 7, 248), (x + 7, 248), (x + 5, 274), (x - 5, 274)], fill=(255, 210, 90), outline=B, w=3)
        P.notas(tp, t, 90, 180, 196, 96, 3, AC, 0.8)
        ella(338, 344, 1.18, True)
    else:
        tp.rect(28, 322, 452, 362, fill=(206, 200, 200))
        tp.rect(44, 138, 330, 332, fill=(255, 244, 224), outline=B, w=5)
        tp.rect(36, 100, 338, 150, fill=(40, 130, 200), outline=B, w=5, r=6)
        tp.text(187, 125, "GAROTA DE IPANEMA", "arialblack", 22, WHITE)
        for i in range(8):
            x = 40 + i * 37
            tp.poly([(x, 150), (x + 37, 150), (x + 37, 170), (x + 18, 180), (x, 170)], fill=(250, 120, 90) if i % 2 else WHITE, outline=B, w=3)
        tp.rect(60, 194, 224, 306, fill=(190, 226, 246), outline=B, w=4)
        for i, c in enumerate(((250, 200, 60), (240, 100, 120), (80, 180, 160))):
            x = 90 + i * 51
            tp.line([(x - 13, 208), (x + 13, 208)], 3, B)
            tp.poly(P.suave([(x - 10, 212), (x + 10, 212), (x + 8, 234), (x + 18, 272), (x - 18, 272), (x - 8, 234)]), fill=c, outline=B, w=3)
        tp.rect(244, 196, 314, 332, fill=(150, 92, 56), outline=B, w=4)
        tp.circle(302, 268, 5, fill=(250, 210, 90))
        ella(384, 350, 1.2, False)
        if k == 2:
            g = P.giro(210, 250, 1, -10 - 26 * abs(math.sin(t * 4)))
            tp.rect(150, 300, 270, 318, fill=(110, 66, 40), outline=B, w=5, r=5)
            tp.line([g(20, 0), g(110, -8)], 16, B)
            tp.line([g(20, 0), g(108, -8)], 9, (190, 120, 70))
            tp.poly([g(-26, -40), g(26, -40), g(26, 40), g(-26, 40)], fill=(160, 96, 56), outline=B, w=5)
            for q in (-28, 28):
                tp.line([g(-27, q), g(27, q)], 6, (240, 200, 90))
            P.rayos(tp, 384, 200, 56, 72, 14, (250, 190, 40), t, 6)
        elif k == 1:
            for i in range(3):
                u = (t * 0.7 + i / 3) % 1
                P.corazon(tp, 366 + 20 * i, 170 - 60 * u, 8, (240, 90, 110))


SPEC = P.spec(
    516, "azul", "bossa", ['LA CHICA DE', 'IPANEMA FUE', 'A JUICIO'], 'Helo', 'juicio', '¡A JUICIO!',
    fondos=[(None, 92), ('bar', 102), ('Decadas', 147)],
    poses=[(None, 'señala'), ('juicio', 'susto'), ('Helo', 'explica'), ('bar', 'explica'), ('gano', 'festeja'), ('escribieron', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Helo', 'Decadas', 'HELÔ PINHEIRO,', 'RÍO DE JANEIRO'), ('Decadas', 'demandaron', 'LE PUSO ESE NOMBRE', 'A SU NEGOCIO'), ('demandaron', 'escribieron', 'LA DEMANDARON…', '¡Y GANÓ ELLA!')],
    preg=('escribieron', '¿Te escribieron', 'una canción?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'neg': 'negocio', 'gan': 'gano ella'})
