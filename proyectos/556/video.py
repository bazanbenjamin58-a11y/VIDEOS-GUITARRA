"""556 Un guitarrista con nombre de boy scout."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=556, nombre='Un guitarrista con nombre de boy scout', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 66),
           texto='¡A este genio de la guitarra le pusieron el nombre por los boy scouts! Su papá era fanático del grupo, y lo llamó Baden Powell, igual que el fundador. De grande, mezcló el samba con los ritmos africanos, y cambió la guitarra de Brasil. ¿A vos por quién te pusieron tu nombre?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("x", "x"), 2.6) and 1
    B = (24, 44, 50)
    P.tit(tp, w, "¡BADEN, EL GUITARRISTA!" if k else "BADEN, EL FUNDADOR", AC, m=36)
    if not k:
        tp.rect(40, 82, 446, 360, fill=(168, 220, 226))
        tp.poly([(40, 262), (110, 176), (170, 236), (238, 156), (326, 246), (386, 196), (446, 250), (446, 330), (40, 330)], fill=(110, 170, 150))
        tp.rect(40, 306, 446, 360, fill=(120, 176, 96))
        for x, s in ((74, 1.0), (412, 1.1)):
            tp.rect(x - 5, 280, x + 5, 316, fill=(120, 80, 50))
            for i in range(3):
                q = (34 - i * 8) * s
                tp.poly([(x - q, 288 - i * 26), (x + q, 288 - i * 26), (x, 246 - i * 26)], fill=(60, 130, 90), outline=B, w=2)
        tp.poly([(286, 324), (346, 226), (402, 324)], fill=(240, 180, 90), outline=B, w=4)
        tp.poly([(330, 324), (346, 226), (360, 324)], fill=(120, 80, 60), outline=B, w=3)
        s = math.sin(t * 4)
        P.figura(tp, 186, 350, 1.12, (206, 180, 120), pelo=(130, 90, 60), brazos=(18, 128), codos=(0, 40 + 6 * s), falda=None, largo=False, pant=(90, 100, 70), barba=None, borde=B)
        tp.poly([(166, 214), (206, 214), (187, 244)], fill=(214, 70, 60), outline=B, w=3)
        tp.poly(P.suave([(160, 142), (164, 116), (186, 108), (208, 116), (212, 142)]), fill=(170, 126, 80), outline=B, w=4)
        tp.ellipse(134, 134, 238, 152, fill=(170, 126, 80), outline=B, w=4)
        tp.line([(176, 176), (196, 176)], 5, (130, 90, 60))
        tp.rect(262, 98, 436, 176, fill=WHITE, outline=B, w=4, r=12)
        tp.poly([(262, 142), (236, 158), (266, 162)], fill=WHITE)
        tp.text(349, 122, "¡SIEMPRE", "arialblack", 23, B)
        tp.text(349, 152, "LISTOS!", "arialblack", 23, (200, 60, 50))
    else:
        tp.rect(40, 82, 446, 360, fill=(20, 140, 130))
        tp.circle(243, 196, 104, fill=(250, 200, 80))
        for i in range(7):
            x = 40 + i * 58
            tp.poly(P.suave([(x, 318), (x + 14, 300 + 5 * math.sin(t * 2 + i)), (x + 29, 312), (x + 44, 300 + 5 * math.sin(t * 2 + i + 1)), (x + 58, 318)]), fill=(240, 240, 226)) if x + 58 <= 446 else None
        tp.rect(40, 316, 446, 360, fill=(244, 236, 214))
        for i in range(8):
            x = 44 + i * 50
            tp.poly(P.suave([(x, 340), (x + 12, 328), (x + 25, 340), (x + 38, 352), (x + 50, 340), (x + 38, 334), (x + 25, 330)]), fill=(40, 48, 54))
        s = math.sin(t * 5)
        P.figura(tp, 236, 348, 1.16, (250, 246, 236), pelo=(30, 24, 26), piel=(150, 100, 70), brazos=(0, 0), boca=0.2, falda=None, largo=False, pant=(60, 70, 90), guita="criolla", borde=B)
        for x, d in ((98, 1), (384, -1)):
            h = 4 * abs(math.sin(t * 6 + d))
            tp.poly([(x - 30, 264), (x + 30, 264), (x + 20, 344), (x - 20, 344)], fill=(196, 96, 50), outline=B, w=4)
            for i in range(4):
                tp.line([(x - 26 + i * 15, 268), (x - 14 + i * 12, 340)], 3, (250, 220, 150))
            tp.ellipse(x - 31, 252, x + 31, 276, fill=(250, 232, 196), outline=B, w=4)
            P.vibra(tp, x - 26, x + 26, 240 - h, 4, t, 4, (250, 220, 120), 30)
        P.notas(tp, t, 60, 140, 100, 220, 3, WHITE, 0.95)
        P.notas(tp, t + 1.4, 340, 430, 100, 220, 3, WHITE, 0.95)


SPEC = P.spec(
    556, "turquesa", "bossa", ['SU NOMBRE SALIÓ', 'DE LOS', 'BOY SCOUTS'], 'papa', 'scouts', '¿¡SCOUTS!?',
    fondos=[(None, 124), ('mezclo', 92), ('Brasil', 128)],
    poses=[(None, 'señala'), ('scouts', 'susto'), ('papa', 'explica'), ('mezclo', 'explica'), ('Brasil', 'festeja'), ('tu nombre', 'señala')],
    dibujo=dibujo,
    tarjetas=[('papa', 'mezclo', 'BADEN POWELL,', 'COMO EL FUNDADOR'), ('mezclo', 'Brasil', 'SAMBA + RITMOS', 'AFRICANOS'), ('Brasil', 'por quien', 'AFRO-SAMBAS,', 'AÑO 1966')],
    preg=('por quien', '¿Por quién te', 'pusieron tu nombre?'),
    lado='izq', transicion='barrido', ambiente='hojas', sfx='magia')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'De grande'})
