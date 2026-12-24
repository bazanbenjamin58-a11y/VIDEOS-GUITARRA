"""545 Los capataces eran músicos."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["naranja"]

CFG = dict(num=545, nombre='Los capataces eran músicos', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("naranja", 72),
           texto='¡En esta obra de la Biblia, los capataces eran músicos! El templo se venía abajo, y había que arreglarlo. Fueron carpinteros, albañiles y cargadores. ¿Y quiénes dirigían a todos? Los levitas, expertos en tocar instrumentos. Lo cuenta el Segundo libro de Crónicas. ¿Vos trabajás con música de fondo?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B = (62, 34, 20)
    P.tit(tp, w, "¡LOS MÚSICOS!" if k else "¿QUIÉN DIRIGE?", AC, m=44)
    tp.rect(28, 82, 452, 360, fill=(164, 214, 240))
    tp.circle(410, 118, 22, fill=(255, 236, 150))
    for x, y in ((92, 112), (300, 104)):
        x += 10 * math.sin(t * 0.5 + x)
        for dx, r_ in ((-18, 9), (0, 14), (18, 10)):
            tp.circle(x + dx, y, r_, fill=WHITE)
    tp.rect(28, 334, 452, 360, fill=(224, 188, 134))
    n = 27 + int(t * 1.1) % 9
    for i in range(min(n, 36)):
        f_, c_ = i // 9, i % 9
        x0 = 42 + c_ * 44 - (22 if f_ % 2 else 0)
        y1 = 336 - f_ * 29
        if x0 + 44 > 42:
            tp.rect(max(42, x0), y1 - 29, min(438, x0 + 44), y1, fill=((240, 216, 172), (230, 202, 154), (248, 228, 190))[(i * 5 + f_) % 3], outline=(156, 116, 76), w=3)
    # andamio
    for x in (120, 360):
        tp.line([(x, 336), (x, 212)], 8, (130, 82, 46))
    tp.line([(120, 330), (240, 222)], 5, (150, 98, 58))
    tp.line([(360, 330), (240, 222)], 5, (150, 98, 58))
    tp.rect(96, 206, 384, 220, fill=(176, 116, 66), outline=B, w=4)
    s = math.sin(t * 6)
    if k:
        m = P.figura(tp, 172, 208, 0.56, (90, 70, 160), pelo=(60, 40, 30), piel=(222, 170, 130), brazos=(40, 34), codos=(-86, -96), falda="larga", largo=False, faja=(240, 190, 80), panio=(246, 236, 214), barba=(70, 46, 34), boca=0.5, borde=B)
        P.lira(tp, 172, 146, 0.5, (226, 158, 66), B, -6, t)
        P.figura(tp, 308, 208, 0.56, (196, 70, 56), pelo=(60, 40, 30), piel=(206, 150, 112), brazos=(70 + 12 * s, 70 + 12 * s), codos=(60, 60), falda="larga", largo=False, faja=(90, 150, 150), panio=(250, 214, 140), barba=(50, 34, 28), boca=0.3, borde=B)
        for d in (-1, 1):
            tp.circle(308 + d * (22 + 12 * s), 118, 13, fill=(250, 206, 84), outline=B, w=3)
        P.notas(tp, t, 214, 268, 190, 96, 3, (190, 60, 40), 0.7)
    else:
        for x in (172, 308):
            P.figura(tp, x, 208, 0.56, (92, 78, 74), pelo=(92, 78, 74), piel=(92, 78, 74), brazos=(24, 24), falda="larga", largo=False, panio=(92, 78, 74), borde=(70, 58, 56), ojos=False)
            tp.text(x, 176, "?", "arialblack", 40 + 4 * math.sin(t * 6 + x), (255, 226, 130))
    # obreros
    v_ = abs(s) if k else abs(math.sin(t * 3))
    P.figura(tp, 82, 356, 0.6, (226, 196, 150), pelo=(50, 34, 28), piel=(206, 150, 112), brazos=(20, 150), codos=(0, 20), falda="corta", largo=False, faja=(150, 80, 50), borde=B, paso_=5 * s)
    tp.rect(62, 218 + 4 * v_, 118, 248 + 4 * v_, fill=(240, 216, 172), outline=B, w=4)
    a = 130 - 74 * v_
    m = P.figura(tp, 218, 356, 0.6, (120, 160, 120), pelo=(70, 40, 28), piel=(236, 190, 150), brazos=(20, a), codos=(0, 0), falda="corta", largo=False, faja=(90, 60, 40), borde=B)
    q = math.radians(a)
    hx, hy = m[1]
    ex, ey = hx + 26 * math.sin(q + 0.5), hy + 26 * math.cos(q + 0.5)
    tp.line([(hx, hy), (ex, ey)], 6, (120, 76, 44))
    tp.circle(ex, ey, 9, fill=(120, 126, 140), outline=B, w=3)
    P.figura(tp, 372, 356, 0.6, (200, 120, 80), pelo=(40, 30, 28), piel=(222, 170, 130), brazos=(60, 60), codos=(30, 30), falda="corta", largo=False, faja=(70, 90, 120), borde=B, paso_=4 * s)
    tp.rect(300, 272 + 3 * s, 440, 284 + 3 * s, fill=(190, 130, 76), outline=B, w=3)


SPEC = P.spec(
    545, "naranja", "folk", ['LOS CAPATACES', 'DE LA OBRA', 'ERAN MÚSICOS'], 'templo', 'musicos', '¿¡MÚSICOS!?',
    fondos=[(None, 164), ('carpinteros', 153), ('levitas', 95)],
    poses=[(None, 'señala'), ('musicos', 'susto'), ('templo', 'explica'), ('carpinteros', 'explica'), ('levitas', 'festeja'), ('trabajas', 'señala')],
    dibujo=dibujo,
    tarjetas=[('templo', 'levitas', 'HABÍA QUE ARREGLAR', 'EL TEMPLO'), ('levitas', 'Segundo', 'LOS DIRIGÍAN', 'LEVITAS MÚSICOS'), ('Segundo', 'trabajas', '2 CRÓNICAS', '34:12-13')],
    preg=('trabajas', '¿Trabajás con', 'música de fondo?'),
    lado='der', transicion='barrido', ambiente='notas', sfx='boom')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'x': 'levitas'})
