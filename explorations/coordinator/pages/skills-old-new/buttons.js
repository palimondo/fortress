{
  // A button selects a text for the reading voice. A section's button takes what is said about it, and stops before the
  // two folds. A part's button takes in its sections, and stops before the references. An open fold has its own button.
  const button = (label, from, start, end) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'sel';
    b.setAttribute('aria-label', label);
    b.addEventListener('click', e => {
      e.preventDefault();
      const r = document.createRange();
      r.setStart(start, 0);
      const last = end();
      if (last) r.setEndBefore(last); else r.setEnd(from, from.childNodes.length);
      const s = window.getSelection();
      s.removeAllRanges();
      s.addRange(r);
    });
    return b;
  };
  document.querySelectorAll('section.part').forEach(sec => {
    const h = sec.querySelector(':scope > h2, :scope > h3');
    if (!h) return;
    const item = sec.classList.contains('item');
    h.appendChild(button(item ? 'Select what is said about this section' : 'Select this part to have it read aloud', sec, h,
      () => sec.querySelector(item ? ':scope > details, :scope > .none' : ':scope > .refs')));
  });
  document.querySelectorAll('details.text').forEach(d => {
    const w = d.querySelector('.words');
    d.addEventListener('toggle', () => {
      if (d.open && !w.querySelector(':scope > .sel')) w.prepend(button('Select this text to have it read aloud', w, w.children[0], () => null));
    });
  });
}
