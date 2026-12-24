"""653 El cencerro que nadie sabe quién tocó."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=653, nombre='El cencerro que nadie sabe quién tocó', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 74),
           texto='¡Nadie sabe quién tocó este cencerro! En mil novecientos setenta y seis, Blue Öyster Cult grabó un tema con un golpecito de fondo. En el dos mil, la tele hizo un chiste pidiendo más cencerro, ¡y explotó! La gente llevaba cencerros a los recitales, hasta que los prohibieron. ¿Y quién lo tocó? ¡En la banda no se ponen de acuerdo! ¿Vos lo habías notado?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("c", "g"), 2.3)
    B = (64, 36, 24)
    P.tit(tp, w, ("TOC, TOC, TOC…", "¡MÁS CENCERRO!", "¡PROHIBIDO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def cencerro(x, y, e, a=0):
        z = P.giro(x, y, e, a)
        tp.line([z(-16, -46), z(-16, -66), z(16, -66), z(16, -46)], 9 * e, B)
        tp.line([z(-16, -46), z(-16, -66), z(16, -66), z(16, -46)], 4 * e, (190, 150, 90))
        tp.circle(*z(0, 58), 13 * e, fill=(120, 90, 60), outline=B, w=4 * e)
        tp.poly([z(-34, -46), z(34, -46), z(56, 50), z(-56, 50)], fill=(226, 176, 80), outline=B, w=6 * e)
        tp.poly([z(-24, -38), z(-8, -38), z(-18, 42), z(-42, 42)], fill=(250, 214, 130))
        tp.line([z(-54, 40), z(54, 40)], 5 * e, B)
    if k == 0:
        g = (t * 1.6) % 1
        tp.rect(28, 82, 452, 360, fill=(255, 224, 176))
        cencerro(196, 236, 1.45, 5 * math.sin(t * 12) * max(0, 1 - g * 3))
        a = -30 + 34 * min(1, max(0, g - 0.1) * 3)
        z = P.giro(400, 300, 1, a if g > 0.1 else -30 + 34 * (1 - g * 10))
        tp.line([z(0, 0), z(-134, -70)], 17, B)
        tp.line([z(0, 0), z(-134, -70)], 10, (200, 140, 90))
        if g < 0.45:
            for i in range(5):
                q = math.radians(-70 + i * 26)
                tp.line([(278 + 22 * math.cos(q), 214 + 22 * math.sin(q)), (278 + (44 + 20 * g) * math.cos(q), 214 + (44 + 20 * g) * math.sin(q))], 6, (230, 80, 40))
        for i in range(3):
            tp.text(290 + i * 60, 112 + 18 * (i % 2), "TOC", "arialblack", 20 + 6 * (int(t * 1.6) % 3 == i), (230, 80, 40) if int(t * 1.6) % 3 == i else B)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(240, 200, 150))
        tp.rect(52, 96, 428, 346, fill=(120, 76, 50), outline=B, w=6, r=18)
        tp.rect(70, 112, 352, 330, fill=(90, 170, 190), outline=B, w=6, r=12)
        for i in range(2):
            tp.circle(390, 146 + i * 46, 16, fill=(250, 214, 120), outline=B, w=4)
        for i in range(4):
            tp.line([(374, 246 + i * 16), (408, 246 + i * 16)], 5, B)
        P.figura(tp, 176, 328, 0.92, (170, 130, 80), pelo=(110, 70, 40), barba=(110, 70, 40), brazos=(40, 74), codos=(50, 30), boca=0.95, falda=None, largo=False, pant=(90, 70, 110), lentes=True, borde=B)
        cencerro(262, 236 + 5 * math.sin(t * 9), 0.62, 14 * math.sin(t * 9))
        tp.text(270, 142 + 4 * s, "¡MÁS!", "arialblack", 34, (255, 240, 150))
        for i in range(3):
            q = math.radians(-60 + i * 60)
            tp.line([(304 + 8 * math.cos(q), 236 + 26 * math.sin(q)), (304 + 26 * math.cos(q), 236 + 46 * math.sin(q))], 5, (255, 240, 150))
    else:
        tp.rect(28, 82, 452, 360, fill=(50, 40, 80))
        for i in range(3):
            tp.poly([(90 + i * 150, 82), (110 + i * 150, 82), (170 + i * 120, 330), (60 + i * 120, 330)], fill=(74, 60, 116))
        tp.rect(28, 322, 452, 360, fill=(110, 80, 70))
        P.figura(tp, 340, 352, 1.16, (40, 44, 60), pelo=(50, 36, 30), brazos=(28, 70), codos=(30, 60), boca=-0.6, falda=None, largo=False, pant=(30, 32, 44), sombrero=None, borde=B)
        tp.text(340, 352 - 100 * 1.16, "SEGURIDAD", "arialblack", 12, WHITE)
        tp.circle(150, 214, 88, fill=(250, 246, 236), outline=(214, 40, 40), w=16)
        cencerro(150, 214, 0.86, 4 * s)
        tp.line([(94, 270), (206, 158)], 15, (214, 40, 40))
        for i, x in enumerate((58, 122, 186, 250)):
            tp.circle(x, 350, 15, fill=(70, 50, 60))
            cencerro(x + 20, 322 + 4 * math.sin(t * 6 + i), 0.26, 10 * math.sin(t * 8 + i))


SPEC = P.spec(
    653, "naranja", "rock", ['¿QUIÉN TOCÓ', 'ESTE', 'CENCERRO?'], 'En mil', 'Nadie sabe', '¿¡NADIE!?',
    fondos=[(None, 110), ('En el dos', 120), ('La gente', 103)],
    poses=[(None, 'señala'), ('Nadie sabe', 'susto'), ('En mil', 'explica'), ('En el dos', 'explica'), ('exploto', 'festeja'), ('prohibieron', 'susto'), ('Y quien', 'explica'), ('Vos lo', 'señala')],
    dibujo=dibujo,
    tarjetas=[('En mil', 'En el dos', "DON'T FEAR THE", 'REAPER, 1976'), ('En el dos', 'La gente', '¡MÁS CENCERRO!', 'AÑO 2000'), ('La gente', 'Vos lo', 'LOS TUVIERON', 'QUE PROHIBIR')],
    preg=('Vos lo', '¿Lo habías', 'notado?'),
    lado='izq', transicion='barrido', ambiente='notas', sfx='buzz')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'c': 'En el dos', 'g': 'La gente'})
