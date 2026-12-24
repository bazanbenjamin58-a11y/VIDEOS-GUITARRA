"""52 Top 3 para que las cuerdas duren más — sección "Top 3", música lo-fi, tarjetas de pizarrón."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from palitos import *
import comun, formato36 as F
from comun import YEL, WHITE
from formato36 import cta_card
TT = {}
AZUL = (25, 40, 90)
CELESTE = (110, 220, 255)
TIZA = (240, 240, 230)
MADERA = (140, 95, 55)
PIZARRA = (38, 58, 60)

CFG = dict(num=52, nombre="Top 3 para que las cuerdas duren más", voz="Charon", rate="+4%", max_voz=24.5,
           max_dur=26.5, tail=1.2,
           texto="Top 3 trucos para que tus cuerdas duren más. Número tres: guardá la guitarra en su funda, lejos de "
                 "la humedad. Número dos: lavate y secate las manos antes de tocar; la transpiración las oxida. Y "
                 "número uno: al terminar, pasales un paño seco de punta a punta. Mandáselo a ese amigo que cambia "
                 "las cuerdas una vez por década.",
           sub=dict(comun.SUB, hi=CELESTE, stroke_col=(20, 30, 70), shadow=(20, 30, 70)))


def gota(tp, x, y, r, col):
    tp.poly([(x, y - r * 1.6), (x - r * 0.85, y - r * 0.2), (x + r * 0.85, y - r * 0.2)], fill=col)
    tp.circle(x, y, r, fill=col)


def tira_funda(tp, x0, y0, w, h, t):
    cx, cy = x0 + w * 0.42, y0 + h / 2
    for dx, r in ((-90, 40), (-20, 32)):
        tp.circle(cx + dx, cy, r + 4, fill=TIZA)
    tp.rect(cx - 20, cy - 12, cx + 150, cy + 12, fill=TIZA, r=10)
    for dx, r in ((-90, 40), (-20, 32)):
        tp.circle(cx + dx, cy, r, fill=(60, 60, 70))
    tp.rect(cx - 20, cy - 8, cx + 146, cy + 8, fill=(60, 60, 70), r=8)
    gx = x0 + w * 0.85
    gota(tp, gx, cy + 4 * math.sin(t * 4), 20, CELESTE)
    tp.line([(gx - 34, cy - 40), (gx + 34, cy + 28)], 8, (240, 80, 80))


def tira_manos(tp, x0, y0, w, h, t):
    for i in range(6):
        f = (t * 0.9 + i / 6) % 1
        x = x0 + 60 + i * (w - 120) / 5
        tp.circle(x, y0 + 20 + f * (h - 40), 12 * (1 - f) + 4, outline=TIZA + (int(255 * (1 - f)),), w=3)
    tp.text(x0 + w / 2, y0 + h / 2, "agua + jabón", "arialblack", 30, CELESTE)


def tira_pano(tp, x0, y0, w, h, t):
    for j in range(4):
        y = y0 + 22 + j * (h - 44) / 3
        tp.line([(x0 + 20, y), (x0 + w - 20, y)], 4 - j * 0.6, (200, 200, 210))
    x = x0 + 60 + (w - 180) * (0.5 + 0.5 * math.sin(t * 2.6))
    tp.rect(x, y0 + 6, x + 90, y0 + h - 6, fill=(255, 196, 70, 230), outline=TIZA, w=3, r=10)


def puesto(n, l1, l2, tira):
    def fn(tp, w, h, t, ki):
        r = 58 * ki
        if r > 1:
            tp.circle(92, 100, r, fill=CELESTE)
            tp.text(92, 104, str(n), "arialblack", 84 * ki, AZUL)
        tp.text(180, 76, l1, "arialblack", 44, TIZA, anchor="lm")
        tp.text(180, 128, l2, "arialblack", 30, YEL, anchor="lm")
        tp.line([(40, 182), (w - 40, 182)], 3, TIZA + (120,))
        tira(tp, 30, 192, w - 60, h - 210, t)
    return fn


SPEC = dict(
    acabado=True,
    num=52,
    musica="lofi",
    tema=dict(barra=AZUL, num=CELESTE, num_txt=AZUL, gancho_borde=AZUL, card=PIZARRA, borde=MADERA, tinta=TIZA,
              estilo="pizarra", acento=CELESTE),
    gancho=[("TOP 3", CELESTE), ("CUERDAS QUE", WHITE), ("DURAN MÁS", YEL)],
    gancho_hasta="tres",
    error=None,
    fondos=[(None, 120), ("dos", 90), ("uno", 88)],
    vivo=True, transicion="persiana", ambiente="notas",
    poses=[("tres", "explica"), ("dos", "señala_arriba"), ("uno", "festeja"), ("pasales", "explica"),
           ("Mandaselo", "señala")],
    toca=[(None, "tres", "criolla")],
    caras=[("tres", None, "feliz")],
    cards=[
        dict(a="tres", b="dos", x=570, y=610, w=620, h=330, ang=-1.5, shadow=MADERA, i="tres",
             draw=puesto(3, "EN SU FUNDA", "lejos de la humedad", tira_funda)),
        dict(a="dos", b="uno", x=570, y=610, w=620, h=330, ang=1.5, shadow=MADERA, i="dos",
             draw=puesto(2, "MANOS LIMPIAS", "y secas, antes de tocar", tira_manos)),
        dict(a="uno", b="Mandaselo", x=570, y=610, w=620, h=330, ang=-1.5, shadow=MADERA, i="uno",
             draw=puesto(1, "PAÑO SECO", "al terminar de tocar", tira_pano)),
        cta_card("Mandaselo", "a ese amigo que cambia las", "cuerdas una vez por década"),
    ],
)
setup, frame, final, draw_subs, audio = F.modulo(SPEC, TT)
