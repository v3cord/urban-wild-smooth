// Altitude line: scrolling past each camp draws the route up to that camp.
// Without JavaScript the full route and the summit altitude are shown.
(() => {
  const line = document.getElementById('line');
  const dot = document.getElementById('dot');
  const alt = document.getElementById('alt');
  const camps = [...document.querySelectorAll('.camps-list li')];
  if (!line || !camps.length) return;

  const total = line.getTotalLength();
  line.style.strokeDasharray = total;

  // The route always moves right, so find each camp's distance along it by x.
  const distanceAtX = (x) => {
    let lo = 0, hi = total;
    for (let i = 0; i < 30; i++) {
      const mid = (lo + hi) / 2;
      if (line.getPointAtLength(mid).x < x) lo = mid; else hi = mid;
    }
    return (lo + hi) / 2;
  };
  const stops = camps.map((el) => ({ el, d: distanceAtX(+el.dataset.x), alt: +el.dataset.alt }));

  const draw = () => {
    const eye = innerHeight * 0.55;
    const pos = stops.map((s) => {
      const r = s.el.getBoundingClientRect();
      return r.top + r.height / 2 - eye;
    });
    let d, exact;
    if (pos[0] >= 0) { d = stops[0].d; exact = stops[0].alt; }
    else if (pos.at(-1) <= 0) { d = stops.at(-1).d; exact = stops.at(-1).alt; }
    else {
      const i = pos.findIndex((p) => p > 0) - 1;
      // Rest briefly at each camp, then climb.
      const raw = -pos[i] / (pos[i + 1] - pos[i]);
      const t = Math.min(1, Math.max(0, (raw - 0.18) / 0.64));
      d = stops[i].d + (stops[i + 1].d - stops[i].d) * t;
      if (t === 0) exact = stops[i].alt;
      if (t === 1) exact = stops[i + 1].alt;
    }
    const p = line.getPointAtLength(d);
    line.style.strokeDashoffset = total - d;
    dot.setAttribute('cx', p.x);
    dot.setAttribute('cy', p.y);
    alt.textContent = Math.round(exact ?? (470 - p.y) * 9000 / 440).toLocaleString('en-IN');
  };

  let queued = false;
  const request = () => {
    if (queued) return;
    queued = true;
    requestAnimationFrame(() => { queued = false; draw(); });
  };
  addEventListener('scroll', request, { passive: true });
  addEventListener('resize', request);
  draw();
})();

// Close the mobile menu after choosing a section.
document.querySelector('.menu')?.addEventListener('click', (e) => {
  if (e.target.closest('a')) e.currentTarget.open = false;
});

// Waitlist: no server yet, so compose an email with the details filled in.
document.getElementById('waitlist')?.addEventListener('submit', (e) => {
  e.preventDefault();
  const f = new FormData(e.currentTarget);
  const body = `Name: ${f.get('name')}\nContact: ${f.get('contact')}`;
  location.href = `mailto:hemant@urbanwild.in?subject=${encodeURIComponent('UrbanWild Climb waitlist')}&body=${encodeURIComponent(body)}`;
  document.getElementById('wl-note').textContent = 'Press send in your email app to join. Nothing opened? Write to hemant@urbanwild.in.';
});
