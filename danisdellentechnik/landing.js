const pairs = [
  ['Dellenentfernung', [17,'Vorher','Delle unter der Prüfleuchte'], [16,'Nachher','Gleichmäßiger Lichtverlauf nach dem Ausbeulen']],
  ['Lackierung am Kotflügel', [11,'Vorbereitung','Abgeklebter blauer Kotflügel'], [12,'Lackiert','Frisch lackierter blauer Kotflügel']],
  ['Arbeiten am Heck', [4,'Vorbereitung','Abgedecktes Heck mit vorbereiteter Stoßstange'], [3,'Ergebnis','Lackierte rote Heckstoßstange']],
  ['Schadensprüfung im Streiflicht', [1,'Detail 1','Knick in einem silbernen Karosserieteil'], [2,'Detail 2','Verformung an einer Blechkante']]
];
const photos = document.querySelector('.photos');
let current = 0;
function move(step) {
  current = (current + step + pairs.length) % pairs.length;
  const [title,...images] = pairs[current];
  images.forEach(([id,label,alt],i) => {
    const figure = photos.children[i];
    figure.querySelector('img').src = 'images/web/' + id + '.webp';
    figure.querySelector('img').alt = alt;
    figure.querySelector('figcaption').textContent = label;
  });
  document.querySelector('#caption').textContent = '0' + (current+1) + ' / 04 · ' + title;
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
    photos.animate([{opacity:.55},{opacity:1}], {duration:300});
  }
}
document.querySelectorAll('.controls button').forEach((button,i) => {
  button.onclick = () => move(i ? 1 : -1);
});
let startX;
photos.ontouchstart = event => {startX = event.touches[0].clientX};
photos.ontouchend = event => {
  const delta = event.changedTouches[0].clientX - startX;
  if (Math.abs(delta)>50) move(delta<0 ? 1 : -1);
};
