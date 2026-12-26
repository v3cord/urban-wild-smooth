// Slides the review cards one place to the left every 5 seconds, in an endless loop.
const track = document.querySelector('.track');
const WAIT = 5000, SLIDE = 700;

function next() {
  const step = track.children[1].offsetLeft - track.children[0].offsetLeft;
  track.style.transition = `transform ${SLIDE}ms ease-in-out`;
  track.style.transform = `translateX(-${step}px)`;
  setTimeout(() => {
    track.style.transition = 'none';
    track.style.transform = 'none';
    track.append(track.firstElementChild);
  }, SLIDE + 50);
}
if (!matchMedia('(prefers-reduced-motion: reduce)').matches) setInterval(next, WAIT);
