"""600 El manto que sonaba al caminar."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F, practica as P
from comun import WHITE
from practica import ROJO, VERDE, TIZA
from personajes import guitar
TT = {}
OSCURO, COLOR, CARD, TINTA, AC, _ = P.PALETAS["violeta"]

CFG = dict(num=600, nombre='El manto que sonaba al caminar', voz="Charon", rate="+0%", estilo_voz="energica",
           max_voz=17.0, max_dur=19.0, tail=1.2, sub=P.sub("violeta", 78),
           texto='¡El sumo sacerdote sonaba al caminar! En el borde del manto llevaba campanillas de oro: una campanilla, una granada, otra campanilla, otra granada, todo alrededor. Éxodo veintiocho dice que se tenía que oír cuando entraba al santuario, y cuando salía. ¿Y la soga atada al pie? ¡Eso no está en la Biblia! ¿Te lo habían contado?')


def dibujo(tp, w, h, t, ki):
    k = P.fase(t, TT, ("g", "s"), 2.3)
    B = (28, 16, 44)
    P.tit(tp, w, ("TILÍN, TILÍN…", "ORO Y GRANADA", "ESTO NO ESTÁ")[k], AC, m=46)
    s = math.sin(t * 4)
    AZ, ORO = (60, 90, 190), (255, 210, 70)
    def camp(x, y, e, on=True):
        g = P.giro(x, y, e, 12 * math.sin(t * 7 + x * 0.05) if on else 0)
        tp.circle(*g(0, 22), 5 * e, fill=(190, 140, 40), outline=B, w=2.4 * e)
        tp.poly([g(-5, -14), g(5, -14), g(10, 6), g(16, 18), g(-16, 18), g(-10, 6)], fill=ORO, outline=B, w=3 * e)
    def gran(x, y, e, c):
        tp.circle(x, y + 4 * e, 14 * e, fill=c, outline=B, w=3 * e)
        tp.poly([(x - 7 * e, y - 8 * e), (x - 9 * e, y - 19 * e), (x - 2 * e, y - 13 * e), (x, y - 21 * e), (x + 2 * e, y - 13 * e), (x + 9 * e, y - 19 * e), (x + 7 * e, y - 8 * e)], fill=c, outline=B, w=2.4 * e)
    if k == 1:
        tp.rect(34, 82, 446, 360, fill=(110, 80, 130))
        pl = [34 + i * 41.2 for i in range(11)]
        tp.poly([(34, 82), (446, 82)] + [(x, 232 + 7 * math.sin(i * 1.6 + t * 2)) for i, x in list(enumerate(pl))[::-1]], fill=AZ, outline=B, w=5)
        for i in range(1, 10, 2):
            tp.line([(pl[i], 86), (pl[i] + 4 * s, 222)], 4, (44, 70, 160))
        tp.poly([(34, 206), (446, 206), (446, 226), (34, 226)], fill=ORO, outline=B, w=3)
        for i in range(6):
            x = 68 + i * 70
            if i % 2 == 0:
                tp.line([(x, 230), (x, 262)], 5, ORO)
                camp(x, 284, 1.5)
            else:
                tp.line([(x, 230), (x, 256)], 5, ORO)
                gran(x, 286, 1.6, ((200, 40, 70), (150, 60, 190), (70, 110, 220))[i // 2])
        return
    tp.rect(34, 82, 446, 360, fill=(120, 84, 110) if k == 0 else (96, 80, 120))
    for x in (74, 406):
        tp.rect(x - 24, 82, x + 24, 330, fill=(206, 170, 120), outline=B, w=4)
    tp.rect(34, 328, 446, 360, fill=(190, 150, 100), outline=B, w=4)
    x0 = 240 + (14 * math.sin(t * 1.4) if k == 0 else -40)
    P.figura(tp, x0, 350, 1.2, AZ, pelo=(236, 232, 226), brazos=(34 + 4 * s, 34 - 4 * s), codos=(30, 30), boca=0.3, falda="larga", largo=False, faja=ORO, barba=(236, 232, 226), borde=B)
    y = 350 - 205 * 1.2
    tp.poly([(x0 - 36, y + 26), (x0 - 40, y + 2), (x0 - 20, y - 10), (x0 + 20, y - 10), (x0 + 40, y + 2), (x0 + 36, y + 26)], fill=(250, 246, 236), outline=B, w=4)
    tp.rect(x0 - 24, y + 14, x0 + 24, y + 26, fill=ORO, outline=B, w=3)
    tp.rect(x0 - 24, y + 88, x0 + 24, y + 124, fill=ORO, outline=B, w=3.4, r=3)
    for i in range(12):
        tp.rect(x0 - 20 + (i % 4) * 11, y + 91 + (i // 4) * 11, x0 - 13 + (i % 4) * 11, y + 98 + (i // 4) * 11, fill=((220, 50, 60), (60, 160, 90), (90, 200, 230), (150, 70, 200), (255, 150, 50))[(i * 3) % 5])
    for i in range(5):
        xx = x0 - 44 + i * 22
        if i % 2 == 0:
            camp(xx, 334, 0.62)
        else:
            gran(xx, 335, 0.62, (200, 40, 70))
    if k == 0:
        for i, (a, b_) in enumerate(((-96, 262), (98, 282), (-84, 206), (90, 214))):
            if math.sin(t * 5 + i * 1.6) > -0.2:
                tp.text(x0 + a, b_, "TILÍN", "arialblack", 15 + 3 * (i % 2), ORO)
    else:
        so = [(x0 + 12, 344), (x0 + 60, 350), (x0 + 96, 338), (x0 + 136, 350), (438, 344)]
        tp.line(so, 15, B)
        tp.line(so, 9, (250, 226, 160))
        tp.circle(350, 208, 82, fill=(250, 240, 220), outline=B, w=6)
        tp.poly([(334, 134), (364, 134), (366, 206), (404, 226), (404, 244), (328, 244), (332, 206)], fill=(238, 194, 158), outline=B, w=5)
        for d in (0, 11, 22):
            tp.line([(326, 182 + d), (372, 178 + d)], 11, B)
            tp.line([(327, 182 + d), (371, 178 + d)], 6, (214, 170, 110))
        so = [(372, 200), (398, 192), (420, 206)]
        tp.line(so, 11, B)
        tp.line(so, 6, (214, 170, 110))
        q = 1 + 0.05 * s
        tp.circle(350, 208, 82, outline=B, w=22)
        tp.line([(350 - 55 * q, 208 - 55 * q), (350 + 55 * q, 208 + 55 * q)], 20, B)
        tp.circle(350, 208, 82, outline=(240, 60, 70), w=13)
        tp.line([(350 - 57 * q, 208 - 57 * q), (350 + 57 * q, 208 + 57 * q)], 12, (240, 60, 70))


SPEC = P.spec(
    600, "violeta", "vals", ['ESTE MANTO', 'SONABA AL', 'CAMINAR'], 'borde', 'sonaba', '¡TILÍN TILÍN!',
    fondos=[(None, 153), ('Exodo', 94), ('soga', 107)],
    poses=[(None, 'señala'), ('sonaba', 'susto'), ('borde', 'explica'), ('Exodo', 'explica'), ('no esta', 'festeja'), ('Te lo habian', 'señala')],
    dibujo=dibujo,
    tarjetas=[('borde', 'Exodo', 'CAMPANILLAS', 'DE ORO'), ('Exodo', 'soga', 'ÉXODO 28: SE OÍA', 'AL ENTRAR Y SALIR'), ('soga', 'Te lo habian', '¿LA SOGA EN EL PIE?', 'NO ESTÁ ESCRITA')],
    preg=('Te lo habian', '¿Te lo habían', 'contado?'),
    lado='izq', transicion='persiana', ambiente='luces', sfx='chime')
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT, tt={'g': 'una campanilla', 's': 'soga'})
