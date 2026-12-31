# Montaje del 723: lo usan herramientas/adulto_edita.py y sonido.py
DUR = 29.2; MARCA = 26.1
VOZ = [(0, .85), (13.06, 1.5), (14.97, 1.9), (20.5, 2.05), (23.4, 2.1)]  # desde este segundo de la voz, se corre tanto
corre = lambda t: t + max((q for q in VOZ if q[0] <= t + 1e-6), key=lambda q: q[0])[1]
TOMAS = [('A', 0), ('B', 4.3), ('L', 6.7), ('H', 9.85), ('K', 12.4), ('I', 14.6), ('J', 17.0), ('V', 20.35), ('G', 22.45), ('M', 25.45)]
TIT = [(0, 4.05, ['Un golpe para', 'arruinar', 'la canción'], None, 116), (6.95, 9.6, ['No le', 'gustaba'], 'Jonny Greenwood', 132), (10.2, 12.2, ['Antes del', 'estribillo'], None, 128), (17.2, 20.1, ['Trató de', 'estropearla'], 'Según Ed O’Brien, su compañero', 124), (20.65, 22.25, ['Quedó', 'grabado'], None, 132), (23.65, 25.3, ['Creep'], 'Radiohead', 190)]
CORTES = 'Este golpe de guitarra|nació para arruinar la canción.|La banda tocaba|un tema lento y triste.|Pero a Jonny Greenwood,|el guitarrista,|no le gustaba.|Entonces, justo antes|del estribillo,|castigó las cuerdas.|Una vez…|y otra vez.|Lo contó su compañero,|Ed O’Brien:|trató de estropearla.|Pero el ruido quedó|en la grabación.|Y la canción era|Creep, de Radiohead.|El golpe que iba|a arruinarla…|es el que todos esperan.'
