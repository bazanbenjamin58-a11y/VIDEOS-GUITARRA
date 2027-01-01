# Montaje del 725: lo usan herramientas/adulto_edita.py, sonido.py y escenas.py. Luz de día, números y cartel adentro de la escena; los subtítulos van en la franja del medio cuando se ven las maderas.
DUR = 31.0; MARCA = 99
VOZ = [(0, .3), (4.35, .9), (9.3, 2.0), (21.1, 2.5), (22.2, 2.6)]  # desde este segundo de la voz, se corre tanto
corre = lambda t: t + max((q for q in VOZ if q[0] <= t + 1e-6), key=lambda q: q[0])[1]
TOMAS = [('A', 0), ('B', 11.25), ('C', 16.45), ('D', 21.95), ('E', 24.7)]
DB, DC, DD, DE = 5.2, 5.5, 2.75, 6.3
T_CARTEL, T_GIRO, T_NOCHE, T_EMPATE, T_VUELVE = 4.2, 9.2, 2.9, 1.65, DE - .62  # segundos dentro de cada toma
TIT = [(11.9, 16.0, ['Palo santo', 'de Río'], 'La cinco', 132), (17.4, 21.7, ['52 guitarristas'], 'Sin poder ver la madera', 112), (23.65, 24.44, ['Casi empate'], None, 150)]
SUBY = lambda t: 1276 if t < 11.25 else 905 if t >= 24.7 else 1440 if t >= 21.95 else 1372
SOMK = lambda t: (.25 * min(1, (9.2 - t) / .6), 0) if t < 9.2 else (0, 0) if t < 11.25 or t >= 21.95 else (.6, .75) if t < 16.45 else (.32, .32)  # cuánto oscurece abajo y arriba para leer
SOMBRA = []; TOPE = [24.7]
CORTES = 'Una de estas|seis guitarras|tiene una madera|carísima.|Elegí cuál.|De frente|son iguales:|mismo luthier,|misma tapa.|Lo que cambia|está atrás.|La cinco es|palo santo de Río,|una madera tan buscada|que hoy está protegida.|Para un estudio,|cincuenta y dos|guitarristas|las tocaron|casi a oscuras,|con antiparras|de soldador.|Y les pusieron nota.|Casi empate.|La madera de atrás|casi no cambió|el sonido.|Así que elegila|con los ojos.|¿Vos cuál|habías elegido?'
