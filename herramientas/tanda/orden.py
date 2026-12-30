"""Reordena los pendientes de cola_publicacion.json según lo que rinde (análisis del 24/12/2026, revisado el 26/12).

Uso: python3 herramientas/tanda/orden.py           muestra el calendario
     python3 herramientas/tanda/orden.py aplicar   lo guarda
Plantilla del día (hora de Argentina): 9:47 práctica, 12:47 historia de guitarra, 15:47 Biblia o música general,
18:47 práctica, 20:47 equipo, 22:47 historia de guitarra. Los domingos la de Biblia va a la mañana.
Dentro de cada lista, primero lo más fuerte: en HISTORIA, cómo nació una canción o un riff; las guitarras perdidas, robadas o subastadas, al final. Desde el 30/12, adelante lo que explota en otros canales (herramientas/mira_nicho.py): el secreto de una canción famosa y la guitarra rara. Lo que no esté en ninguna lista avisa y va al final."""
import json, os, re, sys, datetime as D

PRACTICA = '''155 119 116 113 115 137 122 202 112 121 114 197 141 198 269 208 199 282 61 153 118 111 140 154 200 142 156 203 152
201 138 207 206 204 143 369 370 373 385 372 376 383 371 379 377 234 378 268 381 384 52 35 169 104'''.split()
EQUIPO = '''162 176 217 212 257 244 405 256 215 159 166 102 209 175 168 210 213 214 160 211 220 407 409 219 158 221 95 103 107 51
394 161 245 335 389 139 100 101 106 94'''.split()
HISTORIA = '''222 337 303 302 414 338 393 247 230 231 292 388 297 233 411 167 224 177 174 173 157 228 185 339 60 225 178 396 412 341
179 163 298 170 226 55 229 171 227 240 241 242 293 294 248 295 249 291 296 243 410 328 391 304 255 299 57 331 223 148
144 145 146 147 50'''.split()
BIBLIA = '''187 164 108 63 149 186 68 188 78 150 99 189 88 195 190 192 193 53 165 191 77 86 278 76 235 89 279 64 238 75 280
87 109 236 275 79 65 277 276 271 272 273 274 281 305 306 348 354 351 342 355 367 360 359 358 357 364 356'''.split()
MUSICA = '''184 332 266 232 254 183 252 194 333 261 322 327 267 181 246 258 239 318 326 260 250 237 270 262 263 319 264 265 315 345
386 390 105 259'''.split()

# fechas fijas: (día, puesto 1 a 6) -> número
FIJOS = {('2026-12-24', 2): '117', ('2026-12-24', 3): '71', ('2026-12-24', 4): '172', ('2026-12-24', 5): '346',
         ('2026-12-24', 6): '178', ('2026-12-31', 4): '477', ('2027-01-01', 1): '269',
         ('2027-01-04', 1): '35'}  # 35: antes de Reyes, cuando se compran guitarras
HORAS = ['09:47', '12:47', '15:47', '18:47', '20:47', '22:47']
TIPOS = {**{n: 'practica' for n in PRACTICA}, **{n: 'equipo' for n in EQUIPO}, **{n: 'historia' for n in HISTORIA},
         **{n: 'biblia' for n in BIBLIA}, **{n: 'musica' for n in MUSICA}}


def arma(pend, desde, puesto):
    """Lista ordenada de números, desde el día y puesto que siguen."""
    fijos = {k: n for k, n in FIJOS.items() if n in pend}
    usados = set(fijos.values())
    L = {t: [n for n in lista if n in pend and n not in usados] for t, lista in
         (('practica', PRACTICA), ('equipo', EQUIPO), ('historia', HISTORIA), ('biblia', BIBLIA), ('musica', MUSICA))}
    sueltos = [n for n in pend if n not in TIPOS and n not in usados]
    if sueltos: print('SIN CLASIFICAR (van al final):', sueltos)
    sale, dia, cambia, faltan = [], desde, 0, set(fijos.values())

    def saca(*tipos):
        for t in tipos:
            if L[t]: return L[t].pop(0)

    while any(L.values()) or faltan:
        domingo = dia.weekday() == 6
        for p in range(1, 7):
            if dia == desde and p < puesto: continue
            n = fijos.get((dia.isoformat(), p))
            if n: faltan.discard(n)
            else:
                otro = ('biblia', 'musica') if (cambia % 2 == 0 or domingo) else ('musica', 'biblia')
                clase = {1: 'practica', 2: 'historia', 3: 'otro', 4: 'practica', 5: 'equipo', 6: 'historia'}[p]
                if domingo and p in (1, 3): clase = 'otro' if p == 1 else 'practica'
                # el día de una fecha fija que no es de guitarra no lleva otra más
                if clase == 'otro' and any(d == dia.isoformat() and TIPOS.get(x) is None for (d, _), x in fijos.items()): clase = 'equipo'
                orden = {'practica': ('practica', 'equipo', 'historia'), 'historia': ('historia', 'equipo', 'practica'),
                         'equipo': ('equipo', 'historia', 'practica'), 'otro': otro}[clase]
                n = saca(*orden)
                if clase == 'otro' or not n: cambia += 1
                n = n or saca(*(('biblia', 'musica') if cambia % 2 else ('musica', 'biblia')))
            if n: sale.append((dia, p, n))
        dia += D.timedelta(days=1)
    for n in sueltos: sale.append((dia, 0, n))
    return sale


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    crudo = open('cola_publicacion.json').read(); C = json.loads(crudo)
    pend = [v['num'] for v in C if v['instagram'] == 'pendiente']
    for nombre, lista in (('PRACTICA', PRACTICA), ('EQUIPO', EQUIPO), ('HISTORIA', HISTORIA), ('BIBLIA', BIBLIA), ('MUSICA', MUSICA)):
        assert len(lista) == len(set(lista)), nombre
    todas = PRACTICA + EQUIPO + HISTORIA + BIBLIA + MUSICA
    rep = {n for n in todas if todas.count(n) > 1}
    if rep: sys.exit(f'en dos listas: {rep}')
    ahora = D.datetime.now(D.timezone(D.timedelta(hours=-3)))
    libres = [i for i, h in enumerate(HORAS, 1) if ahora.strftime('%H:%M') < h]
    desde, puesto = (ahora.date(), libres[0]) if libres else (ahora.date() + D.timedelta(days=1), 1)
    sale = arma(pend, desde, puesto)
    assert sorted(n for *_, n in sale) == sorted(pend), 'se perdió o se repitió alguno'
    d = {v['num']: v for v in C if v['instagram'] == 'pendiente'}
    for dia, p, n in sale:
        if p in (0, 1) or (dia == desde and p == puesto): print(f'--- {dia:%a %d/%m}')
        print(f'  {HORAS[p - 1] if p else "?"} {TIPOS.get(n, "FECHA"):9s} #{n:4s} {d[n]["titulo"]}')
    if 'aplicar' in sys.argv:
        orden = iter([d[n] for *_, n in sale])
        nueva = [next(orden) if v['instagram'] == 'pendiente' else v for v in C]
        sangria = len(re.search(r'\n( +)', crudo).group(1))
        with open('cola_publicacion.json.n', 'w') as f:
            f.write(json.dumps(nueva, ensure_ascii=False, indent=sangria) + ('\n' if crudo.endswith('\n') else ''))
        os.replace('cola_publicacion.json.n', 'cola_publicacion.json'); print('guardado:', len(sale), 'pendientes')
