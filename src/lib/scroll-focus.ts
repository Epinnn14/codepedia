/**
 * A code block that is wider than its box scrolls sideways, which a keyboard user can only do once the
 * block can take focus. This gives exactly those blocks a tab stop (and takes it away when they fit
 * again), so short blocks do not add tab stops nobody needs.
 */
export function keepScrollablesFocusable(root: HTMLElement = document.body) {
  let queued = false;
  const update = () => {
    queued = false;
    for (const el of root.querySelectorAll<HTMLElement>('pre')) {
      const wide = el.scrollWidth > el.clientWidth + 1;
      if (wide && !el.hasAttribute('tabindex')) {
        el.tabIndex = 0;
        el.dataset.scrollFocus = '';
      } else if (!wide && 'scrollFocus' in el.dataset) {
        el.removeAttribute('tabindex');
        delete el.dataset.scrollFocus;
      }
    }
  };
  const queue = () => {
    if (queued) return;
    queued = true;
    requestAnimationFrame(update);
  };
  new MutationObserver(queue).observe(root, { childList: true, subtree: true });
  addEventListener('resize', queue);
  void document.fonts?.ready.then(queue);
  queue();
}
