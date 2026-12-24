const { per, sello, lab, junto, pasos, tip } = require('../piezas');
const texto = `¿Qué acordes van juntos? Esta tabla te lo dice 🎸

Elegí una fila y combiná: los que están en la misma fila suenan bien entre ellos. Adentro hay cuatro vueltas para probar hoy: la del pop, la de las baladas, la del rock y la andaluza.

¿Cuál te gustó más: 1, 2, 3 o 4? 👇

Seguí @mundoguitarrab y aprendé algo nuevo de guitarra todos los días 🎸

#guitarra #acordes #componer #aprenderguitarra #musica`;
const comentario = '¿Te quedó muy agudo o muy grave para cantar? Cambiá de fila y mantené los mismos números: es la misma vuelta en otro tono 🎤';
const C = { M: '#7340e8', m: '#e0489f' };
const caja = (n, g) => `<div class="cj ${/m$/.test(n) ? 'me' : ''}"><small>${g}</small>${n.replace('#', '♯').replace(/m$/, '')}${/m$/.test(n) ? '<i>menor</i>' : ''}</div>`;
const vuelta = (nums, filas) => `<div class="vs">${filas.map(([t, L]) => `<div class="fl"><div class="ton">En ${t}</div><div class="cs">${L.map((n, i) => caja(n, nums[i])).join('<b class="fx">›</b>')}</div></div>`).join('')}</div>`;
module.exports = {
  dia: '2026-12-28', texto, comentario,
  id: 'van_juntos', ficha: 'FICHA 3', pal: 'violeta', fondo: 99, sube: -130,
  css: `.cj{flex:1;background:${C.M};color:#fff;border-radius:22px;text-align:center;font-size:52px;font-weight:900;padding:12px 2px 16px;line-height:1.02;min-height:142px;display:flex;flex-direction:column;justify-content:center;box-shadow:0 7px 0 #24104d}.cj.me{background:${C.m}}.cj small{font-size:26px;font-weight:800;opacity:.85;margin-bottom:4px}.cj i{font-style:normal;font-size:27px;font-weight:700;margin-top:4px}
  .cs{display:flex;align-items:center;gap:8px}.fx{font-size:48px;font-weight:900;opacity:.45}.vs{display:flex;flex-direction:column;gap:26px;flex:1;justify-content:center}.ton{font-size:33px;font-weight:800;margin-bottom:10px;opacity:.75}
  .t td{border-radius:16px;font-size:41px;font-weight:900;color:#fff;background:${C.M};padding:27px 0;box-shadow:0 6px 0 #24104d}.t td.me{background:${C.m}}.t td:first-child{background:#24104d}.t{table-layout:fixed;border-spacing:9px 17px;margin:0 -10px;width:888px}.t th{font-size:28px}.t td i{font-style:normal;font-size:27px;margin-left:1px}
  .fam{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}.fam .cj{font-size:66px;min-height:196px}`,
  laminas: [
    { nitido: true, titulo: lab('¿Qué acordes', 'b', -1.8, 88) + lab('van juntos?', 'a', 1.4, 100), alt: 'Portada: ¿qué acordes van juntos? La tabla para armar tus canciones.',
      libre: per('electrica', 'left:80px;top:430px;height:746px') + sello('LA TABLA<br>PARA ARMAR<br>TUS TEMAS', 'right:62px;top:560px;transform:rotate(4deg);font-size:46px') + sello('Sin saber<br>teoría', 'right:120px;top:830px;transform:rotate(-2.5deg);font-size:36px', 'b') },
    { titulo: junto('La idea', 'Son familia'), alt: 'Cada tono tiene su familia de acordes. La de Do: Do, Fa y Sol mayores; La menor, Re menor y Mi menor.',
      hoja: `<p style="font-size:41px;font-weight:600">Cada tono tiene su <b>familia de acordes</b>. Si usás los de la misma familia, suenan bien juntos. Esta es la de Do:</p><div class="fam">${caja('Do', '1 · la casa')}${caja('Fa', '4')}${caja('Sol', '5')}${caja('Lam', '6')}${caja('Rem', '2')}${caja('Mim', '3')}</div>${tip('El número dice qué lugar ocupa en la familia. Con eso alcanza para todo lo que sigue.', '🔢')}` },
    { titulo: junto('Guardala', 'La tabla'), alt: 'Tabla de acordes por tono. Do: Do Fa Sol La menor Re menor Mi menor. Sol: Sol Do Re Mi menor La menor Si menor. Re: Re Sol La Si menor Mi menor Fa sostenido menor. La: La Re Mi Fa sostenido menor Si menor Do sostenido menor. Mi: Mi La Si Do sostenido menor Fa sostenido menor Sol sostenido menor.',
      hoja: `<table class="t"><tr>${['1', '4', '5', '6', '2', '3'].map(x => `<th>${x}</th>`).join('')}</tr>${[['Do', 'Fa', 'Sol', 'Lam', 'Rem', 'Mim'], ['Sol', 'Do', 'Re', 'Mim', 'Lam', 'Sim'], ['Re', 'Sol', 'La', 'Sim', 'Mim', 'Fa#m'], ['La', 'Re', 'Mi', 'Fa#m', 'Sim', 'Do#m'], ['Mi', 'La', 'Si', 'Do#m', 'Fa#m', 'Sol#m']].map(f => `<tr>${f.map(n => `<td class="${/m$/.test(n) ? 'me' : ''}">${n.replace('#', '♯').replace(/m$/, '<i>m</i>')}</td>`).join('')}</tr>`).join('')}</table>${tip('Elegí una fila y combiná como quieras. La&nbsp;“m”&nbsp;es&nbsp;menor.', '🎯')}` },
    { titulo: junto('Vuelta 1', 'La del pop'), alt: 'Vuelta 1, la del pop: 1, 5, 6 menor, 4. En Do: Do, Sol, La menor, Fa. En Sol: Sol, Re, Mi menor, Do. En Re: Re, La, Si menor, Sol.',
      hoja: vuelta([1, 5, 6, 4], [['Do', ['Do', 'Sol', 'Lam', 'Fa']], ['Sol', ['Sol', 'Re', 'Mim', 'Do']], ['Re', ['Re', 'La', 'Sim', 'Sol']]]) + tip('Cuatro golpes por acorde y ya reconocés un montón de canciones.', '🎧') },
    { titulo: junto('Vuelta 2', 'La balada'), alt: 'Vuelta 2, la de las baladas de los años 50: 1, 6 menor, 4, 5. En Do: Do, La menor, Fa, Sol. En Sol: Sol, Mi menor, Do, Re. En La: La, Fa sostenido menor, Re, Mi.',
      hoja: vuelta([1, 6, 4, 5], [['Do', ['Do', 'Lam', 'Fa', 'Sol']], ['Sol', ['Sol', 'Mim', 'Do', 'Re']], ['La', ['La', 'Fa#m', 'Re', 'Mi']]]) + tip('La de las baladas de los años 50. Probala lenta.', '🕺') },
    { titulo: junto('Vuelta 3', 'Rock y blues'), alt: 'Vuelta 3, rock and roll y blues: 1, 4, 5, 1. En La: La, Re, Mi, La. En Sol: Sol, Do, Re, Sol. En Mi: Mi, La, Si, Mi.',
      hoja: vuelta([1, 4, 5, 1], [['La', ['La', 'Re', 'Mi', 'La']], ['Sol', ['Sol', 'Do', 'Re', 'Sol']], ['Mi', ['Mi', 'La', 'Si', 'Mi']]]) + tip('Con estos tres acordes se toca la mayoría de los blues.', '🎸') },
    { titulo: junto('Vuelta 4', 'La andaluza'), alt: 'Vuelta 4, la cadencia andaluza: La menor, Sol, Fa, Mi. En otro tono: Mi menor, Re, Do, Si.',
      hoja: vuelta(['1', '7', '6', '5'], [['La menor', ['Lam', 'Sol', 'Fa', 'Mi']], ['Mi menor', ['Mim', 'Re', 'Do', 'Si']]]) + `<p style="font-weight:600;font-size:38px">Baja como una escalera y termina en tensión: por eso siempre pide <b>volver a empezar</b>.</p>` + tip('Es el sonido del flamenco.', '💃') },
    { titulo: junto('Tu turno', 'Armá la tuya', 50, 62), alt: 'Pasos para armar una vuelta propia: elegí una fila, arrancá y terminá en el 1, sumá dos o tres acordes de la misma fila y dejá el 5 para el final.',
      hoja: `<div style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly">${pasos(['Elegí <b>una fila</b> de la tabla. Solo una.', 'Arrancá en el <b>1</b>: es la casa.', 'Sumá <b>dos o tres</b> acordes de la misma fila, en el orden que te guste.', 'Poné el <b>5</b> al final: te empuja a volver a casa.', 'Tarareá algo encima. Eso ya es <b>una canción</b>.'])}</div>${tip('Grabala en el celular antes de que se te olvide.', '🎙️')}` },
    { nitido: true, titulo: lab('¿Qué vuelta', 'b', -2, 84) + lab('te gustó más?', 'a', 1.4, 84), alt: 'Cierre: ¿qué vuelta te gustó más, la 1, la 2, la 3 o la 4?',
      libre: per('arriba', 'left:90px;top:424px;height:752px') + sello('Contanos:<br>1, 2, 3 o 4', 'right:70px;top:560px;transform:rotate(3deg);font-size:44px') + sello('Guardala para cuando<br>te falte un acorde', 'right:54px;top:740px;transform:rotate(-2deg);font-size:33px', 'b') + sello('Seguinos: todos los<br>días, algo nuevo 🎸', 'right:58px;top:910px;transform:rotate(1.5deg);font-size:33px', 'a') },
  ],
};
