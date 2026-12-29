// Menu: opens while the mouse is over it, closes when the mouse leaves.
// A click or tap anywhere outside the menu closes it.
document.querySelectorAll('details.menu').forEach((menu) => {
  menu.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') menu.open = true; });
  menu.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') menu.open = false; });
  // With a mouse, hover already opened it: stop the click on the button from closing it again.
  menu.querySelector('summary').addEventListener('click', (e) => {
    if (e.pointerType === 'mouse' && menu.open) e.preventDefault();
  });
  document.addEventListener('click', (e) => { if (!menu.contains(e.target)) menu.open = false; });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') menu.open = false; });
});
