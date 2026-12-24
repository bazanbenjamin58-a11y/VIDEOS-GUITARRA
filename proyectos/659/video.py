"""659 La trompeta de una sola nota."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=659, nombre='La trompeta de una sola nota', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 70),
           texto='¡Este instrumento toca una sola nota, y aturdió a un Mundial! La vuvuzela: Sudáfrica, dos mil diez. Mide sesenta centímetros y da un si bemol. A dos metros, llega a ciento trece decibeles, ¡y en la cancha había miles! ¿Quién la inventó? Un hincha, Freddie Maake, dice que la hizo con la bocina de su bicicleta. ¿Te gustaba, o te volvía loco?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("d", "b"), 2.3)
    B = (64, 36, 24)
    P.tit(tp, w, ("SI, SI, SI, SI…", "¡MIS OÍDOS!", "¿NACIÓ EN UNA BICI?")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def vuvu(x, y, e, a, c):
        z = P.giro(x, y, e, a)
        tp.poly([z(0, -7), z(120, -11), z(178, -34), z(178, 34), z(120, 11), z(0, 7)], fill=c, outline=B, w=5 * e)
        tp.ellipse(*z(170, -34), *z(186, 34), fill=(120, 40, 20), outline=B, w=4 * e) if abs(a) < 2 else None
        tp.line([z(120, -11), z(120, 11)], 4 * e, B)
        tp.poly([z(-10, -13), z(4, -8), z(4, 8), z(-10, 13)], fill=c, outline=B, w=4 * e)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(120, 200, 110))
        for i in range(5):
            tp.rect(28 + i * 85, 82, 70 + i * 85, 360, fill=(136, 212, 122))
        P.figura(tp, 116, 354, 1.12, (255, 206, 60), pelo=(30, 24, 28), piel=(120, 78, 56), brazos=(26, 100), codos=(20, -14), boca=0.3, falda=None, largo=False, pant=(40, 120, 80), borde=B)
        vuvu(140, 172 + 2 * math.sin(t * 20), 1.05, 0, (240, 90, 40))
        for i in range(3):
            u = (t * 1.1 + i / 3) % 1
            tp.arc(330, 172, 22 + 74 * u, -38, 38, 7, (255, 250, 220))
        for i in range(4):
            tp.text(222 + i * 62, 282 + 4 * math.sin(t * 5 + i), "SIb", "arialblack", 25, (60, 90, 40))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 226, 190))
        n = min(1, P.tramo(t, TT, "d", 1.6, 2.4) * 1.3)
        x, y = 150, 250
        tp.poly([(x + 112 * math.cos(math.pi + i * math.pi / 20), y + 112 * math.sin(math.pi + i * math.pi / 20)) for i in range(21)], fill=WHITE, outline=B, w=6)
        for i in range(12):
            a = math.pi + i * math.pi / 12
            tp.poly([(x + r * math.cos(q), y + r * math.sin(q)) for r, q in ((100, a), (100, a + math.pi / 12), (76, a + math.pi / 12), (76, a))], fill=((110, 190, 90), (240, 200, 70), (220, 60, 50))[0 if i < 5 else 1 if i < 8 else 2])
        a = math.pi + math.pi * (0.1 + 0.82 * n) + 0.04 * math.sin(t * 20)
        tp.line([(x, y), (x + 82 * math.cos(a), y + 82 * math.sin(a))], 7, B)
        tp.circle(x, y, 13, fill=B)
        tp.text(x, 290, "%d dB" % int(40 + 73 * n), "arialblack", 40, (214, 50, 40))
        tp.text(x, 334, "A 2 METROS", "arialblack", 20, B)
        P.figura(tp, 360, 354, 1.08, (90, 140, 200), pelo=(110, 70, 40), brazos=(152, 152), codos=(56, 56), boca=-0.9, falda=None, largo=False, pant=(60, 60, 90), borde=B)
        vuvu(444, 146, 0.4, 202, (240, 90, 40))
        for i in range(3):
            tp.line([(300 - 4 * i, 128 + i * 20), (282 - 6 * i, 120 + i * 20)], 5, (214, 50, 40))
    else:
        tp.rect(28, 82, 452, 360, fill=(190, 226, 240))
        tp.rect(28, 330, 452, 360, fill=(200, 160, 110))
        a = t * 2
        for x in (120, 306):
            tp.circle(x, 278, 56, outline=B, w=9)
            for i in range(8):
                q = a + i * math.pi / 4
                tp.line([(x, 278), (x + 50 * math.cos(q), 278 + 50 * math.sin(q))], 2, (120, 120, 130))
            tp.circle(x, 278, 8, fill=B)
        for p_ in (((120, 278), (170, 196), (270, 196), (206, 278), (120, 278)), ((170, 196), (206, 278)), ((160, 180), (170, 196)), ((306, 278), (270, 190), (264, 164))):
            tp.line(list(p_), 12, B)
            tp.line(list(p_), 6, (60, 140, 200))
        tp.ellipse(134, 168, 186, 184, fill=(90, 60, 46), outline=B, w=4)
        tp.line([(264, 164), (292, 158), (300, 170)], 8, B)
        tp.circle(262, 150, 15, fill=(214, 60, 50), outline=B, w=4)
        vuvu(276, 150, 0.62, -12, (255, 206, 70))
        for i in range(2):
            u = (t + i / 2) % 1
            tp.arc(392, 126, 16 + 40 * u, -50, 30, 6, (214, 60, 50))
        tp.text(110, 118, "AÑO 1965", "arialblack", 23, B)


SPEC = P.spec(
    659, "naranja", "reggae", ['UNA SOLA NOTA', 'ATURDIÓ A UN', 'MUNDIAL'], 'La vuvuzela', 'aturdio', '¿¡UNA SOLA!?',
    fondos=[(None, 103), ('A dos metros', 111), ('Quien la', 96)],
    poses=[(None, 'señala'), ('aturdio', 'susto'), ('La vuvuzela', 'explica'), ('A dos metros', 'explica'), ('habia miles', 'susto'), ('Un hincha', 'explica'), ('bicicleta', 'festeja'), ('Te gustaba', 'señala')],
    dibujo=dibujo,
    tarjetas=[('La vuvuzela', 'A dos metros', 'VUVUZELA:', 'UN SI BEMOL'), ('A dos metros', 'Quien la', '113 DECIBELES', 'A DOS METROS'), ('Quien la', 'Te gustaba', '¿DE LA BOCINA', 'DE UNA BICI?')],
    preg=('Te gustaba', '¿Te gustaba, o te', 'volvía loco?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'d': 'A dos metr', 'b': 'Quién la'})
