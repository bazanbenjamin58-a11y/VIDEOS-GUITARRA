const { per, sello, acorde, lab, junto, pasos, tip, dedos } = require('../piezas'), A = require('../acordes');
const texto = `8 acordes y tocás cientos de canciones 🎸

Mi menor, La menor, Do, Sol, Re, La, Mi y un Fa sin cejilla, con los dedos marcados. En la lámina 8 está la ficha completa: guardala y tenela a mano cuando practicás.

¿Cuál te cuesta más? 👇

Seguí @mundoguitarrab y aprendé algo nuevo de guitarra todos los días 🎸

#guitarra #acordes #aprenderguitarra #principiantes #clasesdeguitarra`;
const comentario = 'Para saber si un acorde está bien, tocá las cuerdas de a una. La que suena apagada te dice qué dedo acomodar 🎯';
const uno = (k, q) => `<div><div class="n">${A[k].nombre} <span style="opacity:.55;font-size:34px">${A[k].cifra}</span></div>${acorde({ ancho: 392, trastes: 3, ...A[k] })}<div class="q">${q}</div></div>`;
const dos = (a, qa, b, qb, t, ic) => `<div class="par" style="flex:1;align-content:center">${uno(a, qa)}${uno(b, qb)}</div>${tip(t, ic)}`;
module.exports = {
  dia: '2026-12-24', texto, comentario,
  id: 'ocho_acordes', ficha: 'FICHA 2', pal: 'azul', fondo: 88, sube: -120,
  css: `.chu{display:grid;grid-template-columns:repeat(4,1fr);gap:18px 6px;margin:0 -22px;flex:1;align-content:space-evenly;justify-items:center}.chu .n{font-size:34px;font-weight:900;text-align:center;line-height:1.05;white-space:nowrap;letter-spacing:-.5px;margin-bottom:4px}.chu small{font-size:25px;opacity:.6;font-weight:800;letter-spacing:0}
  .leer{display:flex;gap:30px;align-items:center;flex:1}.leer svg{flex:none}.leer li b{font-weight:900;color:#1b62e0}.leer ul{list-style:none;display:flex;flex-direction:column;gap:30px;font-size:39px;font-weight:600;line-height:1.2}.leer li{display:flex;gap:18px;align-items:center}.leer li>i{flex:none;width:62px;height:62px;border-radius:18px;background:#101f4a;color:#fff;display:flex;align-items:center;justify-content:center;font:900 34px Inter}
  .cam{display:grid;gap:20px;flex:1;align-content:space-evenly}.cam div{display:grid;grid-template-columns:330px 1fr;gap:24px;align-items:center;font-size:35px;font-weight:600;line-height:1.2}.cam b.p{background:#101f4a;color:#fff;border-radius:22px;padding:20px 8px;text-align:center;font-size:37px;font-weight:900;white-space:nowrap}.cam em{font-style:normal;font-weight:900;color:#1b62e0}`,
  laminas: [
    { nitido: true, titulo: lab('8 acordes', 'a', -1.6, 104) + lab('y tocás cientos', 'b', 1, 68) + lab('de canciones', 'b', -.8, 68), alt: 'Portada: 8 acordes y tocás cientos de canciones. El personaje frente a una pared de guitarras.',
      libre: per('explica', 'left:70px;top:500px;height:690px') + sello('CON DIBUJO<br>Y DEDOS', 'right:64px;top:660px;transform:rotate(4deg);font-size:46px') + sello('Al final, la ficha<br>completa para guardar', 'right:60px;top:850px;transform:rotate(-2deg);font-size:32px', 'b') },
    { titulo: junto('Antes', 'Cómo se lee'), alt: 'Cómo leer el dibujo de un acorde: líneas verticales son cuerdas, horizontales son trastes, el número es el dedo, la X no se toca y la O suena al aire.',
      hoja: `<div class="leer">${acorde({ ancho: 420, ...A.Do, trastes: 4 })}<ul><li><i>|</i><span>Las líneas paradas son las <b>cuerdas</b></span></li><li><i>—</i><span>Las acostadas, los <b>trastes</b></span></li><li><i style="background:#2b7bff;border-radius:50%">1</i><span>El número es el <b>dedo</b></span></li><li><i style="background:#fff;color:#e63946;border:4px solid #e63946">✕</i><span>Esa cuerda <b>no</b> se toca</span></li><li><i style="background:#fff;color:#1fa968;border:4px solid #1fa968">○</i><span>Esa suena <b>al aire</b></span></li></ul></div>${dedos([1, 2, 3])}` },
    { titulo: junto('1 y 2', 'Los menores'), alt: 'Mi menor: dedo mayor en la quinta cuerda y anular en la cuarta, traste 2. La menor: índice en la segunda cuerda traste 1, mayor en la cuarta y anular en la tercera, traste 2.',
      hoja: dos('Mim', 'Se tocan las seis cuerdas', 'Lam', 'Arrancá desde la 5ª', 'Suenan más tristes. Son los más fáciles para empezar.', '🌧️') },
    { titulo: junto('3 y 4', 'Do y Sol'), alt: 'Do mayor: índice segunda cuerda traste 1, mayor cuarta cuerda traste 2, anular quinta cuerda traste 3. Sol mayor: índice quinta cuerda traste 2, mayor sexta cuerda traste 3, anular primera cuerda traste 3.',
      hoja: dos('Do', 'Arrancá desde la 5ª', 'Sol', 'Se tocan las seis cuerdas', 'En Do, arqueá el índice: si la 1ª no suena, la está tapando.') },
    { titulo: junto('5 y 6', 'Re y La'), alt: 'Re mayor: índice tercera cuerda traste 2, mayor primera cuerda traste 2, anular segunda cuerda traste 3. La mayor: índice, mayor y anular en el traste 2 de la cuarta, tercera y segunda cuerda.',
      hoja: dos('Re', 'Solo las cuatro más finas', 'La', 'Arrancá desde la 5ª', 'En La los tres dedos van apretados en el mismo traste.', '🤏') },
    { titulo: junto('7 y 8', 'Mi y Fa fácil'), alt: 'Mi mayor: índice tercera cuerda traste 1, mayor quinta cuerda y anular cuarta cuerda traste 2. Fa fácil, Fa con séptima mayor: índice segunda cuerda traste 1, mayor tercera cuerda traste 2, anular cuarta cuerda traste 3.',
      hoja: dos('Mi', 'Se tocan las seis cuerdas', 'FaF', 'Solo las cuatro más finas', 'Ese Fa es un Fa con séptima mayor: suena dulce y te salva de la cejilla.', '😌') },
    { titulo: junto('Truco', 'Cambios fáciles', 52, 64), alt: 'Cuatro cambios fáciles: de Mi a Mi menor levantás el índice; de La menor a Do movés solo el anular; de Mi a La menor es la misma forma una cuerda más abajo; de Do a Fa fácil el índice no se mueve.',
      hoja: `<div class="cam"><div><b class="p">Mi → Mi menor</b><span>Levantás <em>un dedo</em>: el índice.</span></div><div><b class="p">La menor → Do</b><span>Movés <em>uno solo</em>: el anular.</span></div><div><b class="p">Mi → La menor</b><span><em>La misma forma</em>, corrida una cuerda.</span></div><div><b class="p">Do → Fa fácil</b><span>El índice <em>no se mueve</em>.</span></div></div>${tip('Practicá de a pares, un minuto cada par.', '⏱️')}` },
    { titulo: junto('Guardala', 'Los 8 juntos', 52, 66), alt: 'Ficha con los ocho acordes juntos: Mi menor, La menor, Do, Sol, Re, La, Mi y Fa fácil.',
      hoja: `<div class="chu">${['Mim', 'Lam', 'Do', 'Sol', 'Re', 'La', 'Mi', 'FaF'].map(k => `<div><div class="n">${A[k].nombre.replace(' mayor', '')} <small>${A[k].cifra}</small></div>${acorde({ ancho: 226, trastes: 3, mini: true, nombres: false, ...A[k] })}</div>`).join('')}</div>${dedos([1, 2, 3])}` },
    { nitido: true, titulo: lab('¿Cuál te', 'b', -2, 86) + lab('cuesta más?', 'a', 1.5, 92), alt: 'Cierre: ¿cuál te cuesta más? Contanos en los comentarios.',
      libre: per('piensa', 'left:110px;top:424px;height:752px') + sello('Decilo en los<br>comentarios', 'right:62px;top:540px;transform:rotate(3deg);font-size:42px') + sello('Guardala y practicá<br>un par por día', 'right:58px;top:720px;transform:rotate(-2deg);font-size:33px', 'b') + sello('Seguinos: todos los<br>días, algo nuevo 🎸', 'right:58px;top:890px;transform:rotate(1.5deg);font-size:33px', 'a') },
  ],
};
