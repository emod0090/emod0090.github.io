const header = document.querySelector('header');
function updateHeader() {
  header.classList.toggle('scrolled', window.scrollY > 0);
}
function measureHeader() {
  document.documentElement.style.setProperty('--header-height', header.offsetHeight + 'px');
}
measureHeader();
new ResizeObserver(measureHeader).observe(header);
updateHeader();
window.addEventListener('scroll', updateHeader, {passive: true});
