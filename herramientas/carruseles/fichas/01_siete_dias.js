const { per, acorde, rasgueo, lab, junto, pasos, tip, dedos } = require('../piezas');
const texto = `¿Te regalaron una guitarra? Guardá esto 🎁🎸

Siete días, diez minutos por día: afinar, dos acordes, el cambio, el ritmo, Do y tu primera vuelta completa. Deslizá y empezá por el día 1.

¿En qué día estás? 👇

Seguí @mundoguitarrab y aprendé algo nuevo de guitarra todos los días 🎸

#guitarra #principiantes #aprenderguitarra #acordes #primeraguitarra`;
const comentario = 'Si las cuerdas son nuevas, se van a desafinar seguido los primeros días: se están estirando. Afinala cada vez que la agarrás y se estabiliza sola 🎸';
const MIm = { puntos: [[5, 2, 2], [4, 2, 3]], arriba: 'O..OOO' };
const LAm = { puntos: [[2, 1, 1], [4, 2, 2], [3, 2, 3]], arriba: 'XO...O' };
const DO = { puntos: [[2, 1, 1], [4, 2, 2], [5, 3, 3]], arriba: 'X..O.O' };
module.exports = {
  dia: '2026-12-25', texto, comentario,
  id: 'siete_dias', ficha: 'FICHA 1', pal: 'oro', fondo: 114, sube: -150,
  css: `.vuelta{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.vuelta div{background:#fff;border:6px solid #2a1a08;border-radius:26px;text-align:center;padding:26px 4px 22px;font-size:39px;font-weight:900;line-height:1.1;box-shadow:0 8px 0 #2a1a08}.vuelta small{display:block;font-size:34px;font-weight:900;color:#2b7bff;margin-top:12px;letter-spacing:3px}.cambio{display:flex;align-items:center;justify-content:center;gap:14px}.cambio .n{font-size:42px;font-weight:900;text-align:center;margin-bottom:4px}.flecha{font-size:92px;font-weight:900;color:#ff8a1f}`,
  laminas: [
    { alt: 'Portada: ¿te regalaron una guitarra? Tus primeros 7 días, 10 minutos por día.', nitido: true, titulo: lab('¿Te regalaron', 'b', -2, 82) + lab('una guitarra?', 'a', 1.4, 90),
      libre: per('toca', 'left:100px;top:424px;height:752px') + `<div class="sello" style="right:58px;top:560px;transform:rotate(4deg)">TUS PRIMEROS<br><span style="font-size:96px;line-height:1">7 DÍAS</span></div><div class="sello" style="right:70px;top:800px;transform:rotate(-2deg);background:#fff;color:#2a1a08;border-color:#ffc93c;font-size:33px">10 minutos por día,<br>paso a paso</div>` },
    { alt: 'Día 1, afinala. Cuerdas de la sexta a la primera: Mi, La, Re, Sol, Si, Mi. Usá un afinador gratis en el celular y llegá a la nota subiendo.', titulo: junto('Día 1', 'Afinala'),
      hoja: `<div class="dos">${acorde({ ancho: 410, numeros: true, trastes: 4 })}<div class="col">${pasos(['Bajate un <b>afinador gratis</b> en el celular.', 'Tocá una cuerda sola y girá su clavija hasta que marque la nota.', '¿Te pasaste? Aflojá y volvé a <b>subir</b>: así no se desafina.'])}</div></div>${tip('La 6ª es la más gruesa y queda arriba cuando agarrás la guitarra.')}` },
    { alt: 'Día 2, Mi menor: dedo mayor en la quinta cuerda y anular en la cuarta, los dos en el traste 2. Se tocan las seis cuerdas.', titulo: junto('Día 2', 'Mi menor'),
      hoja: `<div class="dos">${acorde({ ancho: 430, ...MIm })}<div class="col">${pasos(['<b>Mayor</b> en la 5ª&nbsp;cuerda, traste&nbsp;2.', '<b>Anular</b> en la 4ª&nbsp;cuerda, traste&nbsp;2.', 'Rasgueá las <b>seis</b> cuerdas.'])}</div></div>${tip('Tocalas de a una: todas tienen que sonar limpias.')}${dedos([2, 3])}` },
    { alt: 'Día 3, La menor: mayor en la cuarta cuerda y anular en la tercera, traste 2; índice en la segunda cuerda, traste 1. La sexta no se toca.', titulo: junto('Día 3', 'La menor'),
      hoja: `<div class="dos">${acorde({ ancho: 430, ...LAm })}<div class="col">${pasos(['<b>Mayor</b> en la 4ª&nbsp;cuerda, traste&nbsp;2.', '<b>Anular</b> en la 3ª&nbsp;cuerda, traste&nbsp;2.', '<b>Índice</b> en la 2ª&nbsp;cuerda, traste&nbsp;1.'])}</div></div>${tip('La&nbsp;X marca la cuerda que no se toca. La&nbsp;O, la que suena al aire.', '✋')}${dedos([1, 2, 3])}` },
    { alt: 'Día 4, el cambio entre Mi menor y La menor: el mayor y el anular se mueven juntos una cuerda y el índice se suma al final. Contá los cambios limpios en un minuto.', titulo: junto('Día 4', 'El cambio'),
      hoja: `<div class="cambio"><div><div class="n">Mi menor</div>${acorde({ ancho: 350, ...MIm, nombres: false, trastes: 3 })}</div><div class="flecha">⇄</div><div><div class="n">La menor</div>${acorde({ ancho: 350, ...LAm, nombres: false, trastes: 3 })}</div></div><div class="col" style="justify-content:space-evenly;gap:18px">${pasos(['El mayor y el anular <b>se mueven juntos</b> una cuerda. El índice se suma al final.', 'Poné <b>1 minuto</b> y contá solo los cambios que suenan limpios.'])}${tip('Anotá el número. Mañana, uno más.', '⏱️')}</div>` },
    { alt: 'Día 5, el ritmo: primero cuatro golpes para abajo; después abajo, abajo arriba, arriba, abajo arriba, sin frenar la mano.', titulo: junto('Día 5', 'El ritmo'),
      hoja: `<h3>Primero, todo para abajo</h3>${rasgueo('A.A.A.A.', { ancho: 868 })}<h3>Cuando salga parejo, este</h3>${rasgueo('A.AR.RAR', { ancho: 868 })}<div style="margin-top:auto">${tip('La mano nunca frena: a veces pasa sin tocar las cuerdas.', '👋')}</div>` },
    { alt: 'Día 6, Do mayor: índice en la segunda cuerda traste 1, mayor en la cuarta traste 2, anular en la quinta traste 3. Desde La menor solo se mueve el anular.', titulo: junto('Día 6', 'Do mayor'),
      hoja: `<div class="dos">${acorde({ ancho: 430, ...DO })}<div class="col">${pasos(['<b>Índice</b> en la 2ª&nbsp;cuerda, traste&nbsp;1.', '<b>Mayor</b> en la 4ª&nbsp;cuerda, traste&nbsp;2.', '<b>Anular</b> en la 5ª&nbsp;cuerda, traste&nbsp;3.'])}</div></div>${tip('De La menor a Do movés un solo dedo: el&nbsp;anular.')}${dedos([1, 2, 3])}` },
    { alt: 'Día 7, tu primera vuelta: Mi menor, Do mayor, La menor, Mi menor, cuatro golpes por acorde.', titulo: junto('Día 7', 'Tu primera vuelta', 50, 60),
      hoja: `<div class="col" style="justify-content:space-evenly"><h2 style="text-align:center;font-size:56px">Cuatro golpes por acorde<br>y volvés a empezar</h2><div class="vuelta"><div>Mi<br>menor<small>↓↓↓↓</small></div><div>Do<br>mayor<small>↓↓↓↓</small></div><div>La<br>menor<small>↓↓↓↓</small></div><div>Mi<br>menor<small>↓↓↓↓</small></div></div>${pasos(['Arrancá lento, contando 1-2-3-4.', 'Cuando salga sin frenar, usá el ritmo del&nbsp;<b>día&nbsp;5</b>.', '<b>Grabate</b> con el celular: en un mes te vas a sorprender.'])}</div>` },
    { alt: 'Cierre: ¿en qué día estás? Contanos en los comentarios.', nitido: true, titulo: lab('¿En qué día', 'b', -2, 80) + lab('estás?', 'a', 1.5, 96),
      libre: per('festeja', 'left:64px;top:424px;height:752px') + `<div class="sello" style="right:54px;top:520px;transform:rotate(3deg);font-size:40px">Contanos en<br>los comentarios</div><div class="sello" style="right:62px;top:700px;transform:rotate(-2deg);background:#fff;color:#2a1a08;border-color:#ffc93c;font-size:33px">Mandáselo a quien<br>estrena guitarra 🎁</div><div class="sello" style="right:54px;top:880px;transform:rotate(1.5deg);background:#ffc93c;color:#2a1a08;border-color:#fff;font-size:33px">Seguinos: todos los<br>días, algo nuevo 🎸</div>` },
  ],
};
