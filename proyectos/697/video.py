"""697 El aplauso más largo del mundo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["rojo"]

CFG = dict(num=697, nombre='El aplauso más largo del mundo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("rojo", 74),
           texto='¡A este cantante lo aplaudieron una hora y siete minutos seguidos! Luciano Pavarotti, Berlín, mil novecientos ochenta y ocho. Terminó la ópera El elixir de amor… y el público no lo dejó irse. Salió a saludar ciento sesenta y cinco veces, ¡un récord Guinness! Hacé la cuenta: una reverencia cada veinticuatro segundos. ¿Cuánto aplaudirías vos sin parar?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("s", "h"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("¡BRAVOOO!", "SALUDO Nº %d" % (1 + int(P.tramo(t, TT, "s", 2.6, 2.8) * 164)), "¡AY, MIS MANOS!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def tenor(x, y, e, rev=0.0, panio=True):
        z = P.giro(x, y - 96 * e, e, 34 * rev)
        for d in (-1, 1):
            tp.line([(x + d * 17 * e, y - 6 * e), z(d * 16, 4)], 27 * e, B)
            tp.line([(x + d * 17 * e, y - 6 * e), z(d * 16, 4)], 18 * e, (40, 36, 46))
            tp.ellipse(x + d * 20 * e - 17 * e, y - 12 * e, x + d * 20 * e + 17 * e, y + 2 * e, fill=(30, 26, 34), outline=B, w=3 * e)
        a = 0 if rev else 10 * math.sin(t * 2)
        for d in (-1, 1):
            p_ = [z(d * 40, -72), z(d * 72, -54 - a), z(d * 92, -96 - a)] if not rev else [z(d * 40, -72), z(d * 62, -40), z(d * 44, -8)]
            tp.line(p_, 27 * e, B)
            tp.line(p_, 18 * e, (40, 36, 46))
            tp.circle(*p_[-1], 12 * e, fill=(244, 206, 170), outline=B, w=4 * e)
            if panio and not rev and d > 0:
                q = p_[-1]
                tp.poly([(q[0] - 8 * e, q[1]), (q[0] + 14 * e, q[1] - 4 * e), (q[0] + 21 * e + 4 * math.sin(t * 5), q[1] + 46 * e), (q[0] - 5 * e + 4 * math.sin(t * 5), q[1] + 52 * e)], fill=WHITE, outline=B, w=4 * e)
        tp.poly(P.suave([z(-36, -84), z(0, -94), z(36, -84), z(58, -36), z(48, 14), z(0, 24), z(-48, 14), z(-58, -36)]), fill=(40, 36, 46), outline=B, w=5 * e)
        tp.poly([z(-19, -86), z(19, -86), z(25, 6), z(0, 14), z(-25, 6)], fill=WHITE, outline=B, w=3 * e)
        tp.poly([z(0, -78), z(-17, -88), z(-17, -68)], fill=WHITE, outline=B, w=3 * e)
        tp.poly([z(0, -78), z(17, -88), z(17, -68)], fill=WHITE, outline=B, w=3 * e)
        h = z(0, -122)
        tp.circle(*h, 34 * e, fill=(244, 206, 170), outline=B, w=5 * e)
        tp.poly(P.suave([z(-34, -120), z(-32, -146), z(0, -160), z(32, -146), z(34, -120), z(20, -138), z(-20, -138)]), fill=(40, 30, 32), outline=B, w=3 * e)
        tp.poly(P.suave([z(-31, -112), z(-18, -108), z(0, -112), z(18, -108), z(31, -112), z(26, -90), z(0, -82), z(-26, -90)]), fill=(40, 30, 32), outline=B, w=3 * e)
        if rev:
            for d in (-1, 1):
                q = z(d * 12, -122)
                tp.arc(q[0], q[1], 5 * e, 200, 340, 3 * e, B)
        else:
            for d in (-1, 1):
                tp.circle(*z(d * 12, -124), 3.6 * e, fill=B)
        q = z(0, -100)
        tp.ellipse(q[0] - 10 * e, q[1] - 6 * e, q[0] + 10 * e, q[1] + 7 * e, fill=WHITE, outline=(150, 40, 50), w=4 * e)

    def flores():
        for i in range(6):
            u = (t * 0.45 + i / 6) % 1
            x, y = 80 + i * 64 + 8 * math.sin(t * 2 + i), 96 + 236 * u
            for a in range(5):
                q = a * 1.257 + t
                tp.circle(x + 6 * math.cos(q), y + 6 * math.sin(q), 5, fill=(240, 90, 120))
            tp.circle(x, y, 4, fill=(255, 220, 90))
    if k < 2:
        tp.rect(44, 82, 446, 360, fill=(250, 210, 130))
        for d in (0, 1):
            for i in range(3):
                x0 = 44 + i * 20 if d == 0 else 446 - i * 20
                x1 = x0 + 20 if d == 0 else x0 - 20
                tp.rect(min(x0, x1), 82, max(x0, x1), 360, fill=((190, 40, 60), (160, 30, 50))[i % 2])
        tp.rect(104, 316, 386, 360, fill=(160, 100, 70))
        rev = 0 if k == 0 else max(0.0, math.sin(t * 4.4))
        tenor(245, 344, 0.96, rev)
        flores()
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 236, 200))
        for i, (x, y) in enumerate(((146, 214), (330, 214))):
            a = abs(math.sin(t * 7 + i))
            for d in (-1, 1):
                z = P.giro(x + d * (16 + 17 * a), y + 10, 1.0, d * 17)
                m_ = lambda u, v_: z(-d * u, v_)
                tp.poly([m_(-26, 118), m_(-24, 40), m_(26, 40), m_(28, 118)], fill=((60, 110, 180), (200, 80, 90))[i], outline=B, w=5)
                tp.poly(P.suave([m_(-22, 46), m_(-26, 0), m_(-19, -48), m_(0, -60), m_(17, -48), m_(24, 0), m_(22, 46)]), fill=(250, 150, 130), outline=B, w=5)
                for j in range(3):
                    tp.line([m_(-9 + j * 9, -52), m_(-9 + j * 9, -14)], 3, (200, 90, 80))
            if a < 0.35:
                for d in (-1, 1):
                    for q in (-0.5, 0, 0.5):
                        tp.line([(x + d * 58 * math.cos(q), y - 14 + 58 * math.sin(q)), (x + d * 76 * math.cos(q), y - 14 + 76 * math.sin(q))], 6, (230, 60, 50))
        tp.text(245, 112, "¡CLAP, CLAP, CLAP!", "arialblack", 25, (200, 40, 50))


SPEC = P.spec(
    697, "rojo", "vals", ['LO APLAUDIERON', 'UNA HORA Y', 'SIETE MINUTOS'], 'Luciano', 'una hora', '¿¡UNA HORA!?',
    fondos=[(None, 91), ('Termino', 104), ('Hace la', 103)],
    poses=[(None, 'señala'), ('una hora', 'susto'), ('Luciano', 'explica'), ('no lo dejo', 'susto'), ('Salio', 'festeja'), ('Hace la', 'explica'), ('Cuanto', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Luciano', 'Salio', 'PAVAROTTI,', 'BERLÍN, 1988'), ('Salio', 'Hace la', '165 SALUDOS,', 'RÉCORD GUINNESS'), ('Hace la', 'Cuanto', '¡UNA REVERENCIA', 'CADA 24 SEGUNDOS!')],
    preg=('Cuanto', '¿Cuánto aplaudirías', 'vos sin parar?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'s': 'Salió', 'h': 'Hacé la'})
