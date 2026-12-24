"""505 El bajista que tocaba con un solo dedo."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["turquesa"]

CFG = dict(num=505, nombre='El bajista que tocaba con un solo dedo', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("turquesa", 70),
           texto='¡Este bajista tocaba con un solo dedo! Era James Jamerson, el bajo de Motown. A su índice le decían El Gancho. Está en decenas de éxitos, pero en los discos no ponían su nombre. Y se cuenta que una vez grabó acostado en el piso, ¡y quedó en la historia! ¿Con cuántos dedos tocás vos?')


def dibujo(tp, w, h, t, ki):
    ac_ = P.paso(t, TT, "piso", dur=0.5)
    B = (24, 46, 52)
    P.tit(tp, w, "EL GANCHO" if ac_ < 0.5 else "ACOSTADO Y TODO", AC, m=42 if ac_ < 0.5 else 35)
    # cuerdas del bajo de costado a costado
    y0 = 118
    tp.rect(44, 92, 440, 236, fill=(226, 150, 80), outline=B, w=5, r=10)
    tp.rect(44, 92, 176, 236, fill=(96, 62, 44), outline=B, w=4)
    for x in (88, 132):
        tp.rect(x, 94, x + 6, 234, fill=(214, 220, 226))
    tp.rect(300, 100, 338, 230, fill=(50, 50, 58), outline=B, w=4, r=8)
    paso_ = (t * 3.2) % 1
    cu = (2, 2, 1, 2, 3, 2, 1, 0)[int(t * 3.2) % 8]
    for i in range(4):
        y = y0 + i * 31
        g = 9 - i * 1.6 if i != 9 else 5
        if i == cu:
            am = 7 * (1 - paso_)
            pts = [(46 + k * 9.8, y + am * math.sin(math.pi * k / 40) * math.sin(t * 60)) for k in range(41)]
            tp.line(pts, g + 2, B)
            tp.line(pts, g - 1, (250, 236, 190))
        else:
            tp.line([(46, y), (438, y)], g + 2, B)
            tp.line([(46, y), (438, y)], g - 1, (206, 206, 210))
    # el índice, en gancho
    yy = y0 + cu * 31
    d = 16 * smooth(min(1, paso_ * 2.2)) if paso_ < 0.45 else 16 * (1 - smooth((paso_ - 0.45) / 0.55))
    piel = (150, 98, 66)
    ded = [(330, 262), (282, 216 + (yy - 180) * 0.4), (242, yy + 26 - d * 0.2), (232 - d * 0.6, yy - 4 - d)]
    tp.line(ded, 36, B)
    tp.line(ded, 27, piel)
    tp.circle(ded[-1][0], ded[-1][1], 13.5, fill=piel)
    tp.ellipse(ded[-1][0] - 9, ded[-1][1] - 11, ded[-1][0] + 7, ded[-1][1] + 3, fill=(236, 196, 170), outline=B, w=2)
    tp.poly(P.suave([(304, 246), (372, 234), (436, 262), (440, 316), (360, 330), (312, 306)]), fill=piel, outline=B, w=5)
    for i in range(3):
        tp.line([(326 + i * 4, 270 + i * 17), (366 + i * 6, 266 + i * 17)], 5, B)
    # abajo: de pie o acostado
    tp.rect(40, 334, 300, 344, fill=(200, 170, 130), outline=B, w=3)
    if ac_ < 0.5:
        P.monigote(tp, 104, 336, 0.62, (240, 170, 60), pelo=(28, 22, 26), piel=piel, brazos=(40, 40), pant=(60, 60, 84))
        for i in range(3):
            P.disco(tp, 166 + i * 46, 306, 20, (230, 90, 80), t + i, 0.6)
            tp.text(166 + i * 46, 280, "?", "arialblack", 20, AC)
    else:
        x, y = 74, 322
        tp.circle(x, y - 8, 15, fill=piel, outline=B, w=3)
        tp.poly(P.suave([(x - 16, y - 4), (x - 17, y - 18), (x - 4, y - 25), (x + 8, y - 22), (x - 4, y - 16)]), fill=(28, 22, 26))
        tp.rect(x + 14, y - 20, x + 84, y + 10, fill=(240, 170, 60), outline=B, w=4, r=8)
        tp.rect(x + 82, y - 14, x + 156, y + 9, fill=(60, 60, 84), outline=B, w=4, r=6)
        tp.rect(x + 152, y - 24, x + 170, y + 9, fill=(40, 34, 34), outline=B, w=3, r=4)
        h = P.giro(x + 50, y - 30, 0.72, -8)
        tp.line([h(20, 0), h(120, 0)], 12, B)
        tp.line([h(20, 0), h(118, 0)], 6, (150, 100, 60))
        tp.poly(P.suave([h(-40, -20), h(-6, -24), h(26, -14), h(26, 14), h(-6, 24), h(-40, 20)]), fill=(210, 70, 60), outline=B, w=4)
        for i in range(2):
            u = (t * 0.7 + i * 0.5) % 1
            P.nota(tp, 70 + 40 * i + 8 * math.sin(u * 7), 292 - 40 * u, 0.5, AC)


SPEC = P.spec(
    505, "turquesa", "pop", ['TOCABA EL BAJO', 'CON UN SOLO', 'DEDO'], 'Jamerson', 'solo', '¡UNO SOLO!',
    fondos=[(None, 87), ('exitos', 83), ('acostado', 96)],
    poses=[(None, 'señala'), ('solo', 'susto'), ('Jamerson', 'explica'), ('exitos', 'explica'), ('quedo', 'festeja'), ('cuantos', 'señala')],
    dibujo=dibujo,
    tarjetas=[('Jamerson', 'decenas', 'JAMES JAMERSON,', 'EL BAJO DE MOTOWN'), ('decenas', 'acostado', 'SIN SU NOMBRE', 'EN LOS DISCOS'), ('acostado', 'cuantos', 'GRABÓ ACOSTADO', 'EN EL PISO')],
    preg=('cuantos', '¿Con cuántos', 'dedos tocás?'),
    lado='izq', transicion='circulo', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'piso': 'acostado'})
