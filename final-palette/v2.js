// Draft v2: event filters, wishlist, register / call back dialogs, trip page extras.
// No server yet: forms compose an email (and offer WhatsApp). Swap send() for a real endpoint later.
(() => {
  const EMAIL = 'hemant@urbanwild.in';
  const WA = '917763807469';
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  // ---- Event filters ----
  $$('.ev-filter button').forEach((b) => b.addEventListener('click', () => {
    $$('.ev-filter button').forEach((x) => x.setAttribute('aria-pressed', x === b));
    const f = b.dataset.filter;
    $$('.ev-list .ev').forEach((ev) => { ev.hidden = f !== 'all' && ev.dataset.cat !== f; });
  }));

  // ---- Wishlist (saved in this browser) ----
  const KEY = 'uw-wishlist';
  let saved = [];
  try { saved = JSON.parse(localStorage.getItem(KEY)) || []; } catch { saved = []; }
  const store = () => { try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch {} };

  const renderWish = () => {
    $$('.ev').forEach((ev) => {
      const on = saved.some((s) => s.id === ev.dataset.id);
      $$('.heart', ev).forEach((h) => h.setAttribute('aria-pressed', on));
    });
    $$('.wish-count').forEach((c) => { c.textContent = saved.length; c.dataset.n = saved.length; });
    $$('.wish-btn').forEach((b) => b.setAttribute('aria-label', `Wishlist, ${saved.length} saved`));
    const list = $('.wish-list');
    if (!list) return;
    list.innerHTML = '';
    saved.forEach((s) => {
      const li = document.createElement('li');
      li.innerHTML = `<span></span><button class="link-btn" type="button">Remove</button>`;
      li.firstChild.textContent = s.name;
      li.lastChild.addEventListener('click', () => { saved = saved.filter((x) => x.id !== s.id); store(); renderWish(); });
      list.append(li);
    });
    $('.wish-empty').hidden = saved.length > 0;
    $('[data-ask-wishlist]').hidden = saved.length === 0;
  };

  document.addEventListener('click', (e) => {
    const h = e.target.closest('.heart');
    if (!h) return;
    const ev = h.closest('.ev');
    const id = ev.dataset.id;
    if (saved.some((s) => s.id === id)) saved = saved.filter((s) => s.id !== id);
    else saved.push({ id, name: ev.dataset.name });
    store();
    renderWish();
  });

  // ---- Dialogs ----
  const open = (id, ctx = {}) => {
    const d = document.getElementById(id);
    if (!d) return;
    d.classList.remove('sent');
    if (id === 'register') {
      const sel = $('#r-event');
      if (ctx.event) sel.value = ctx.event;
      $('[data-title]', d).textContent = ctx.event ? ctx.event.replace(/,.*$/, '') : 'Save your seat';
      d.dataset.batch = ctx.batch || '';
    }
    if (id === 'callback') {
      $('#c-note').value = ctx.note || ctx.event || '';
      if (ctx.event && !/Bengaluru/.test(ctx.event)) $('#c-about').value = 'A trek or expedition';
      if (ctx.event && /Climbing/.test(ctx.event)) $('#c-about').value = 'Climbing in Bengaluru';
    }
    document.querySelector('.menu[open]')?.removeAttribute('open');
    d.showModal();
  };

  document.addEventListener('click', (e) => {
    const t = e.target.closest('[data-open]');
    if (!t) return;
    const ctx = {};
    if (t.closest('.ev, .book, .batches, .book-bar, .prep-card')) {
      ctx.event = t.closest('.ev')?.dataset.name || $('.book-cta')?.dataset.name;
    }
    ctx.batch = t.dataset.batch || $('input[name="batch"]:checked')?.value || '';
    open(t.dataset.open, ctx);
  });

  $$('dialog').forEach((d) => {
    d.addEventListener('click', (e) => { if (e.target === d || e.target.closest('[data-close]')) d.close(); });
  });

  $('[data-ask-wishlist]')?.addEventListener('click', () => {
    $('#wishlist').close();
    open('callback', { note: 'Wishlist: ' + saved.map((s) => s.name).join('; ') });
  });

  // ---- Form sending (email for now) ----
  const send = (form, extra = {}) => {
    const lines = [...new FormData(form)].map(([k, v]) => `${k}: ${v}`);
    Object.entries(extra).forEach(([k, v]) => v && lines.push(`${k}: ${v}`));
    const subject = `${form.dataset.kind}${form.Event ? ' – ' + form.Event.value : ''}`;
    location.href = `mailto:${EMAIL}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join('\n'))}`;
  };

  $$('.modal form.body').forEach((form) => form.addEventListener('submit', (e) => {
    e.preventDefault();
    const d = form.closest('dialog');
    send(form, { Batch: d.dataset.batch });
    d.classList.add('sent');
  }));

  $$('form.news').forEach((form) => form.addEventListener('submit', (e) => {
    e.preventDefault();
    send(form);
    form.querySelector('button').textContent = 'Thanks';
  }));

  // WhatsApp link inside the register dialog carries the chosen event.
  $('[data-wa]')?.addEventListener('click', (e) => {
    const msg = `Hi UrbanWild, I'd like to register for ${$('#r-event').value}.`;
    e.currentTarget.href = `https://wa.me/${WA}?text=${encodeURIComponent(msg)}`;
  });

  // ---- Floating button: hide over the hero and the footer ----
  const fab = $('.fab');
  if (fab) {
    const foot = $('footer');
    const tick = () => {
      const past = scrollY > innerHeight * 0.6;
      const atFoot = foot && foot.getBoundingClientRect().top < innerHeight;
      fab.classList.toggle('hide', !past || atFoot);
    };
    addEventListener('scroll', tick, { passive: true });
    tick();
  }

  // ---- Trip page: altitude profile from the itinerary ----
  const svg = $('#profile');
  if (svg) {
    const days = $$('.days details').map((d) => +d.dataset.alt);
    const W = 640, H = 200, top = 22, bot = 26, max = 6000;
    const x = (i) => 16 + i * (W - 32) / (days.length - 1);
    const y = (a) => top + (1 - a / max) * (H - top - bot);
    const pts = days.map((a, i) => `${x(i).toFixed(1)} ${y(a).toFixed(1)}`);
    const peak = days.indexOf(Math.max(...days));
    svg.innerHTML = `
      <defs><linearGradient id="pfill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--orange)" stop-opacity=".35"/><stop offset="1" style="stop-color:var(--orange)" stop-opacity="0"/></linearGradient></defs>
      <path class="pa" d="M${pts.join(' L')} L${x(days.length - 1)} ${H - bot} L${x(0)} ${H - bot}Z"/>
      <path class="pl" d="M${pts.join(' L')}"/>
      ${days.map((a, i) => `<circle cx="${x(i)}" cy="${y(a)}" r="${i === peak ? 6 : 4}"/><text x="${x(i)}" y="${H - 6}" text-anchor="middle">D${i + 1}</text>`).join('')}
      <text class="top" x="${x(peak)}" y="${y(days[peak]) - 10}" text-anchor="middle">${days[peak].toLocaleString('en-IN')} m</text>`;
  }

  // ---- Trip page: highlight the current tab ----
  const tabs = $$('.trip-tabs a');
  if (tabs.length && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) tabs.forEach((a) => a.classList.toggle('on', a.hash === '#' + en.target.id));
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    tabs.forEach((a) => { const s = $(a.hash); if (s) io.observe(s); });
  }

  // Close the mobile menu after choosing a link.
  $('.menu')?.addEventListener('click', (e) => { if (e.target.closest('a')) e.currentTarget.open = false; });





  // ---- Image accordion: open the photo under the mouse, finger or keyboard focus ----
  $$('.acc').forEach((acc) => {
    const panels = $$('.acc-panel', acc);
    const openPanel = (p) => panels.forEach((x) => x.classList.toggle('is-open', x === p));
    panels.forEach((p) => {
      p.addEventListener('mouseenter', () => openPanel(p));
      p.addEventListener('focusin', () => openPanel(p));
      p.addEventListener('click', () => openPanel(p));
      p.addEventListener('keydown', (e) => {
        const i = panels.indexOf(p);
        if (e.key === 'ArrowRight' || e.key === 'ArrowDown') { e.preventDefault(); panels[(i + 1) % panels.length].focus(); }
        if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') { e.preventDefault(); panels[(i - 1 + panels.length) % panels.length].focus(); }
      });
    });
  });

  renderWish();
})();
