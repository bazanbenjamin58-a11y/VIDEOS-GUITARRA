"""512 El coro de 800 voces que lo despidió."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["lacre"]

CFG = dict(num=512, nombre='El coro de 800 voces que lo despidió', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("lacre", 68),
           texto='¡Ochocientas voces lo despidieron cantando! Verdi compuso el coro de los esclavos de Babilonia, inspirado en el Salmo ciento treinta y siete: Va, pensiero. Casi sesenta años después, cuando murió, Milán salió a la calle, y ese mismo coro sonó para él, dirigido por Toscanini. ¿Lo escuchaste alguna vez?')


def dibujo(tp, w, h, t, ki):
    k = P.paso(t, TT, "x", dur=0.5)
    B = (52, 26, 22)
    P.tit(tp, w, "800 VOCES" if k > 0.5 else "SALMO 137", (150, 40, 30), m=46)
    if k <= 0.5:
        tp.rect(40, 82, 440, 360, fill=(252, 216, 160))
        tp.circle(352, 128, 27, fill=(250, 176, 88))
        for i in range(5):
            tp.rect(258 + i * 17, 268 - i * 25, 422 - i * 17, 296 - i * 25, fill=(206, 142, 92) if i % 2 else (220, 158, 106), outline=(150, 92, 60), w=3)
        tp.rect(40, 292, 440, 360, fill=(96, 158, 196))
        for i in range(8):
            x = 52 + (i * 67 + t * 16) % 350
            tp.line([(x, 312 + (i % 3) * 16), (x + 16, 307 + (i % 3) * 16), (x + 32, 312 + (i % 3) * 16)], 3, (190, 226, 240))
        tp.poly(P.suave([(44, 296), (120, 280), (212, 288), (250, 304), (180, 322), (44, 318)]), fill=(150, 172, 90), outline=B, w=4)
        # el sauce con las arpas colgadas
        tp.line([(76, 300), (84, 220), (104, 158)], 26, B)
        tp.line([(76, 300), (84, 220), (104, 160)], 17, (134, 88, 56))
        tp.poly(P.suave([(48, 152), (70, 108), (126, 92), (186, 106), (204, 148), (160, 160), (110, 152), (76, 166)]), fill=(112, 150, 78), outline=B, w=4)
        for i in range(8):
            x = 56 + i * 20
            s = 6 * math.sin(t * 1.4 + i * 0.6)
            tp.line([(x, 150), (x + s * 0.4, 186), (x + s, 214 - 12 * (i % 3))], 5, (96, 132, 66))
        for j, (x, y) in enumerate(((146, 196), (190, 184))):
            f = P.giro(x, y - 30, 0.8, 7 * math.sin(t * 1.4 + j))
            tp.line([f(0, 0), f(0, 18)], 3, B)
            tp.poly(P.suave([f(-20, 20), f(-4, 14), f(20, 26), f(16, 40), f(-6, 78), f(-16, 74)]), fill=(240, 190, 80), outline=B, w=4)
            tp.poly(P.suave([f(-11, 28), f(10, 34), f(-6, 64)]), fill=(252, 216, 160), outline=B, w=2)
        for j, (x, c) in enumerate(((150, (178, 84, 62)), (206, (92, 104, 140)))):
            q = 2 * math.sin(t * 1.6 + j)
            tp.poly(P.suave([(x - 24, 312), (x - 20, 284), (x, 268), (x + 20, 284), (x + 28, 312)]), fill=c, outline=B, w=4)
            tp.circle(x + 5, 257 + q, 13, fill=(214, 160, 118), outline=B, w=3)
            tp.poly(P.suave([(x - 10, 262 + q), (x - 11, 244 + q), (x + 6, 238 + q), (x + 19, 250 + q), (x + 4, 252 + q)]), fill=c, outline=B, w=3)
    else:
        tp.rect(40, 82, 440, 360, fill=(116, 34, 42))
        for i in range(6):
            tp.rect(44 + i * 68, 82, 78 + i * 68, 360, fill=(134, 44, 52))
        n = 0
        ap = min(1, (t - TT["x"]) / 2.4) if TT else 1
        for f in range(4):
            y = 126 + f * 50
            m_ = 7 + (f % 2)
            for i in range(m_):
                x = 172 + (i - 0) * 36 - (18 if f % 2 else 0)
                n += 1
                if n / 30.0 > ap + 0.03 or x > 420:
                    continue
                c = ((40, 44, 70), (90, 30, 60), (50, 70, 60))[(i + f) % 3]
                tp.poly([(x - 17, y + 46), (x - 14, y + 20), (x + 14, y + 20), (x + 17, y + 46)], fill=c, outline=B, w=3)
                tp.circle(x, y, 15, fill=((236, 190, 150), (214, 160, 118), (246, 208, 172))[(i * 2 + f) % 3], outline=B, w=3)
                tp.poly(P.suave([(x - 15, y - 1), (x - 13, y - 13), (x, y - 17), (x + 13, y - 13), (x + 15, y - 1), (x + 6, y - 8), (x - 6, y - 8)]), fill=((50, 34, 28), (120, 80, 40), (190, 190, 196))[(i + 2 * f) % 3])
                a = 3 + 3.2 * abs(math.sin(t * 5 + f * 0.4))
                tp.ellipse(x - 4, y + 6 - a * 0.6, x + 4, y + 6 + a * 0.6, fill=(120, 24, 34))
        d = 36 * math.sin(t * 3)
        P.monigote(tp, 88, 356, 1.18, (30, 30, 42), pelo=(60, 50, 50), brazos=(74 + d * 0.5, 116 + d), pant=(24, 24, 34))
        tp.poly([(82, 234), (94, 234), (99, 239), (88, 237), (77, 239)], fill=(60, 50, 50))
        q = math.radians(116 + d)
        hx, hy = 88 + 1.18 * (18 + 36 * math.sin(q)), 356 - 1.18 * 84 + 1.18 * 36 * math.cos(q)
        tp.line([(hx, hy), (hx + 26, hy - 26)], 4, WHITE)
        P.notas(tp, t, 60, 150, 200, 100, 3, (255, 214, 120), 0.8)


SPEC = P.spec(
    512, "lacre", "epica", ['800 VOCES LO', 'DESPIDIERON', 'CANTANDO'], 'Verdi', 'voces', '¡OCHOCIENTAS!',
    fondos=[(None, 108), ('esclavos', 150), ('Milan', 98)],
    poses=[(None, 'señala'), ('voces', 'susto'), ('Verdi', 'explica'), ('Salmo', 'explica'), ('Milan', 'festeja'), ('escuchaste', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Verdi', 'Casi', 'VERDI, NABUCCO:', 'EL SALMO 137'), ('Casi', 'ese mismo', 'MILÁN, 1901:', 'LA DESPEDIDA'), ('ese mismo', 'escuchaste', 'VA, PENSIERO,', 'CON TOSCANINI')],
    preg=('escuchaste', '¿Lo escuchaste', 'alguna vez?'),
    lado='izq', transicion='fundido', ambiente='hojas', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'ese mismo coro'})
