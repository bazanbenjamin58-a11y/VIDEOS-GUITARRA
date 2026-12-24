const { per, sello, rasgueo, lab, junto, pasos, tip } = require('../piezas');
const texto = `5 ritmos para acompañar casi todo 🎸\n\nEl parejo, el comodín, la balada, el vals y el reggae, con las flechas y la cuenta. En la lámina 8 están los cinco juntos para guardar.\n\n¿Cuál te sale mejor? 👇\n\nSeguí @mundoguitarrab y aprendé algo nuevo de guitarra todos los días 🎸\n\n#guitarra #rasgueo #ritmo #aprenderguitarra #principiantes`;
const comentario = 'Probalos primero con las cuerdas tapadas con la mano izquierda: escuchás solo el ritmo y no te distrae el acorde 🥁';
const R = { parejo: 'A.A.A.A.', comodin: 'A.AR.RAR', balada: 'A.A.ARAR', vals: '>A.A.A.', reggae: '..A...A.' };
const uno = (k, L, t, ic, ancho = 868) => `<div style="text-align:center">${rasgueo(R[k], { ancho })}</div><div style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly">${pasos(L)}</div>${tip(t, ic)}`;
module.exports = {
  dia: '2027-01-07', texto, comentario,
  id: 'cinco_ritmos', ficha: 'FICHA 6', pal: 'rojo', fondo: 96, sube: -210,
  css: `.cin{flex:1;display:flex;flex-direction:column;justify-content:space-between}.cin>div{display:grid;grid-template-columns:300px 1fr;align-items:center;gap:18px;border-bottom:4px dotted rgba(74,15,24,.25);padding-bottom:4px}.cin>div:last-child{border:0}.cin h3{font-size:46px;line-height:1.02}.cin h3 small{display:block;font-size:31px;font-weight:600;opacity:.75;letter-spacing:0;margin-top:5px}`,
  laminas: [
    { alt: 'Portada: 5 ritmos para acompañar casi todo, con flechas y cuenta.', nitido: true, titulo: lab('5 ritmos', 'a', -1.6, 112) + lab('para acompañar', 'b', 1, 72) + lab('casi todo', 'b', -.8, 72),
      libre: per('electrica', 'left:76px;top:480px;height:700px') + sello('CON FLECHAS<br>Y CUENTA', 'right:62px;top:640px;transform:rotate(4deg);font-size:44px') + sello('Al final, los cinco<br>juntos para guardar', 'right:56px;top:830px;transform:rotate(-2deg);font-size:33px', 'b') },
    { alt: 'Cómo leer las flechas: azul hacia abajo, naranja hacia arriba, punteada la mano pasa sin tocar. Se cuenta 1 y 2 y 3 y 4 y.', titulo: junto('Antes', 'Cómo se lee'),
      hoja: `<div>${rasgueo('A.AR.RAR', { ancho: 868 })}</div><div style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly">${pasos(['Flecha <b>azul</b>: la mano baja, de la gruesa a la fina.', 'Flecha <b>naranja</b>: la mano sube.', '<b>Punteada</b>: la mano pasa igual, pero no toca.', 'Contá en voz alta: <b>1 y 2 y 3 y 4 y</b>.'])}</div>${tip('La mano es un péndulo: baja en el número, sube en el “y”.', '🕰️')}` },
    { alt: 'Ritmo 1, el parejo: cuatro golpes hacia abajo, uno por número.', titulo: junto('Ritmo 1', 'El parejo'),
      hoja: uno('parejo', ['Un golpe para abajo en cada <b>número</b>.', 'Que los cuatro suenen <b>iguales</b>.', 'Cuando salga, acentuá apenas el <b>2</b> y el <b>4</b>.'], 'Rock simple, canciones de fogón y tu primera semana.', '🔥') },
    { alt: 'Ritmo 2, el comodín: abajo en el 1, abajo arriba en el 2, arriba en el y del 3, abajo arriba en el 4.', titulo: junto('Ritmo 2', 'El comodín'),
      hoja: uno('comodin', ['Decilo: “abajo, abajo‑arriba, arriba, abajo‑arriba”.', 'En el <b>3</b> la mano baja <b>sin tocar</b>. Ahí está el secreto.', 'Lento hasta que salga sin pensar.'], 'Pop, rock, folk: es el que más vas a usar.', '🃏') },
    { alt: 'Ritmo 3, la balada: abajo en el 1, abajo en el 2, abajo arriba en el 3 y abajo arriba en el 4.', titulo: junto('Ritmo 3', 'La balada'),
      hoja: uno('balada', ['Los dos primeros, <b>largos</b>. Los otros empujan hacia el acorde que sigue.', 'Rozá las cuerdas: <b>suave</b> suena mejor.', 'Cambiá de acorde siempre en el <b>1</b>.'], 'Para temas lentos y para cantar encima.', '🌙') },
    { alt: 'Ritmo 4, el vals: tres golpes hacia abajo, el primero más fuerte. Se cuenta 1, 2, 3.', titulo: junto('Ritmo 4', 'El vals'),
      hoja: uno('vals', ['Se cuenta hasta <b>tres</b>, no hasta cuatro.', 'El <b>1</b>, fuerte y en las cuerdas gruesas.', 'El 2 y el 3, <b>livianos</b> y en las finas.'], 'Un, dos, tres: valses, y muchas canciones de cuna.', '💃', 700) },
    { alt: 'Ritmo 5, el reggae: golpes cortos hacia abajo solo en el 2 y en el 4.', titulo: junto('Ritmo 5', 'El reggae'),
      hoja: uno('reggae', ['Solo el <b>2</b> y el <b>4</b>. El 1 y el 3 son <b>silencio</b>.', 'Golpe corto: aflojá los dedos enseguida para <b>cortar el sonido</b>.', 'Usá las tres cuerdas más finas.'], 'El silencio también es ritmo.', '🌴') },
    { alt: 'Ficha con los cinco ritmos juntos: parejo, comodín, balada, vals y reggae.', titulo: junto('Guardala', 'Los 5 juntos', 52, 66),
      hoja: `<div class="cin">${[['parejo', 'Parejo', 'rock simple'], ['comodin', 'Comodín', 'pop y folk'], ['balada', 'Balada', 'temas lentos'], ['vals', 'Vals', 'se cuenta 3'], ['reggae', 'Reggae', 'solo 2 y 4']].map(([k, n, d]) => `<div><h3>${n}<small>${d}</small></h3>${rasgueo(R[k], { ancho: k === 'vals' ? 356 : 474 })}</div>`).join('')}</div>` },
    { alt: 'Cierre: ¿cuál te sale mejor? Contanos del 1 al 5.', nitido: true, titulo: lab('¿Cuál te', 'b', -2, 90) + lab('sale mejor?', 'a', 1.5, 92),
      libre: per('saluda', 'left:96px;top:430px;height:746px') + sello('Contanos:<br>del 1 al 5', 'right:80px;top:560px;transform:rotate(3deg);font-size:46px') + sello('Mandáselo a quien<br>toca siempre el mismo', 'right:48px;top:740px;transform:rotate(-2deg);font-size:32px', 'b') + sello('Seguinos: todos los<br>días, algo nuevo 🎸', 'right:58px;top:910px;transform:rotate(1.5deg);font-size:33px', 'a') },
  ],
};
