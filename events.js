// Small event tabs. Hovering, clicking or tapping a tab opens it and closes the others.
// Left alone, the next tab opens every 5 seconds. Events that are over are removed.
const row = document.querySelector('.events');
const now = new Date();
for (const card of document.querySelectorAll('[data-end]')) {
  if (new Date(card.dataset.end + 'T23:59:59') < now) card.remove();
}
const tabs = [...row.children];

// The "Next up" card in the hero always shows the soonest event that is not over.
const nextUp = document.querySelector('.next');
if (tabs.length) {
  const { when, label, href } = tabs[0].dataset;
  nextUp.href = href;
  nextUp.querySelector('time').textContent = when;
  nextUp.querySelector('b').textContent = label;
} else nextUp.remove();

function open(card, scroll) {
  for (const tab of tabs) {
    tab.classList.toggle('open', tab === card);
    tab.firstElementChild.setAttribute('aria-expanded', tab === card);
  }
  if (scroll) {
    // Every tab before the open one is closed, so its final position is simple to work out.
    const step = card.firstElementChild.offsetWidth + 12;
    row.scrollTo({ left: tabs.indexOf(card) * step, behavior: 'smooth' });
  }
}
for (const tab of tabs) {
  tab.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') open(tab); });
  tab.firstElementChild.addEventListener('click', () => open(tab, true));
}
if (tabs.length) open(tabs[0]);
else row.closest('.upcoming').remove();

if (tabs.length > 1 && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  setInterval(() => {
    if (row.matches(':hover, :focus-within')) return;
    const current = tabs.findIndex((tab) => tab.classList.contains('open'));
    open(tabs[(current + 1) % tabs.length], true);
  }, 5000);
}
