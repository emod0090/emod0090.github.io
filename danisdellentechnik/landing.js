const pairs = [
  [[17,'Delle unter der Prüfleuchte'], [16,'Gleichmäßiger Lichtverlauf nach dem Ausbeulen']],
  [[11,'Abgeklebter blauer Kotflügel'], [12,'Frisch lackierter blauer Kotflügel']],
  [[4,'Abgedecktes Heck mit vorbereiteter Stoßstange'], [3,'Lackierte rote Heckstoßstange']],
  [[1,'Knick in einem silbernen Karosserieteil'], [2,'Verformung an einer Blechkante']]
];
const photos = document.querySelector('.photos');
let current = 0;
function move(step) {
  current = (current + step + pairs.length) % pairs.length;
  pairs[current].forEach(([id, alt], i) => {
    const image = photos.children[i];
    image.src = 'images/web/' + id + '.webp';
    image.alt = alt;
  });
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
