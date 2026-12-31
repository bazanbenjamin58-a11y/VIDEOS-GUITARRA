# Montaje del 724: lo usan herramientas/adulto_edita.py y sonido.py. Una sola toma (P), sin cortes; poco texto: el truco se escucha.
DUR = 31.6; MARCA = 28.75
VOZ = [(0, .25), (2.5, .35), (3.3, 3.45), (7.8, 3.5), (15.72, 5.55), (19.5, 5.65), (21.0, 5.85)]  # desde este segundo de la voz, se corre tanto
corre = lambda t: t + max((q for q in VOZ if q[0] <= t + 1e-6), key=lambda q: q[0])[1]
TOMAS = [('P', 0)]
TIT = [(0, 2.95, ['Escondida', 'en la radio'], None, 124), (21.6, 24.95, ['Wish You', 'Were Here'], 'Pink Floyd', 150), (25.35, 27.0, ['Ojalá', 'estuvieras', 'acá'], None, 124)]
SOMBRA = [(21.5, 27.0, .5), (28.7, 31.6, .25)]
CORTES = 'Hay una guitarra|escondida en esta radio.|Escuchá.|Suena chiquita, lejos…|y está hecha así|a propósito.|David Gilmour|se lo imaginó así:|alguien, en su pieza,|la escucha por la radio…|agarra su guitarra,|y se suma.|Así empieza|Wish You Were Here,|de Pink Floyd.|Ojalá estuvieras acá.|Una guitarra suena|en la pieza.|Y la otra…|sigue escondida|en la radio.'
