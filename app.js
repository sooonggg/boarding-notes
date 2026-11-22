(() => {
  const slides = Array.from(document.querySelectorAll('.slide'));
  if (slides.length) {
    const prev = document.querySelector('#prev'), next = document.querySelector('#next');
    const select = document.querySelector('#slide-select'), count = document.querySelector('#progress');
    let current = 0;
    function show(i, updateHash = true) {
      current = Math.max(0, Math.min(slides.length - 1, i));
      slides.forEach((s, n) => { s.hidden = n !== current; });
      prev.disabled = current === 0; next.disabled = current === slides.length - 1;
      select.value = String(current); count.textContent = `${current + 1} / ${slides.length}`;
      if (updateHash) history.replaceState(null, '', '#slide-' + (current + 1));
      window.scrollTo({ top: 0, behavior: 'instant' });
    }
    function fromHash() { const m = location.hash.match(/^#slide-(\d+)$/); show(m ? Number(m[1]) - 1 : 0, false); }
    prev.addEventListener('click', () => show(current - 1));
    next.addEventListener('click', () => show(current + 1));
    select.addEventListener('change', () => show(Number(select.value)));
    document.addEventListener('keydown', e => {
      if (/INPUT|SELECT|TEXTAREA|BUTTON/.test(e.target.tagName)) return;
      if (e.key === 'ArrowRight') { e.preventDefault(); show(current + 1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); show(current - 1); }
    });
    window.addEventListener('hashchange', fromHash); fromHash();
  }
  document.querySelectorAll('.quiz-item').forEach(item => {
    const feedback = item.querySelector('.feedback');
    item.querySelectorAll('button').forEach(button => button.addEventListener('click', () => {
      item.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
      const correct = button.dataset.correct === 'true';
      feedback.textContent = (correct ? '答對了。' : '再想一下。') + item.dataset.explanation;
      feedback.classList.toggle('bad', !correct); feedback.hidden = false;
    }));
  });
  const checks = Array.from(document.querySelectorAll('.checklist input'));
  if (checks.length) checks.forEach(c => c.addEventListener('change', () => {
    document.querySelector('#check-progress').textContent = `已確認 ${checks.filter(x => x.checked).length} / ${checks.length} 項（本頁暫存，重新整理會清除）。`;
  }));
})();
