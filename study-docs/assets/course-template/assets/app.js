(() => {
  'use strict';
  const $ = (s) => document.querySelector(s);
  const all = (s) => [...document.querySelectorAll(s)];
  // Apple serves the reference's web fonts. Local-file and offline reading
  // retain the complete system-font stack without making font requests.
  const webFonts = $('#web-fonts');
  function enableWebFonts() {
    if (webFonts && navigator.onLine && /^https?:$/.test(location.protocol)) webFonts.media = 'all';
  }
  enableWebFonts();
  addEventListener('online', enableWebFonts);
  const progressInputs = all('[data-progress]');
  const chapters = window.STUDY_CHAPTERS || [];
  const root = document.body.dataset.root || '';
  const config = window.STUDY_CONFIG;
  const storageKey = config.storageKey;
  const progressKeys = new Map(chapters.map(chapter => [chapter.id, chapter.progressKey]));
  const isComplete = id => {
    const key = progressKeys.get(id);
    return Object.hasOwn(saved, key) && Boolean(saved[key]);
  };
  let saved = {};
  try {
    const value = JSON.parse(localStorage.getItem(storageKey) || '{}');
    if (value && typeof value === 'object' && !Array.isArray(value)) saved = value;
  } catch (_) {}
  function updateProgress() {
    const n = chapters.filter(chapter => isComplete(chapter.id)).length;
    $('#completion-text').textContent = `已完成 ${n} / ${chapters.length} 个学习单元`;
    $('#completion').value = n;
    $('#completion').max = chapters.length;
    all('[data-chapter-link], [data-chapter-card]').forEach(el => {
      const done = isComplete(el.dataset.chapterLink || el.dataset.chapterCard);
      el.classList.toggle('done', done);
      const status = el.querySelector('.card-status');
      if (status) status.textContent = done ? '已完成 ✓' : '未完成';
    });
    const start = $('.start-reading');
    const hint = $('#reading-hint');
    if (start && hint) {
      const next = chapters.find(chapter => !isComplete(chapter.id));
      if (next && n > 0) {
        start.href = root + next.url;
        start.textContent = `继续学习：${next.number} · ${next.title} →`;
        hint.textContent = `已完成 ${n} 个单元，接下来是第一个尚未完成的章节。`;
      } else if (next) {
        start.href = root + next.url;
        start.textContent = '从导读开始 →';
        hint.textContent = config.readingHint;
      } else if (chapters.length) {
        const graduation = chapters.find(chapter => chapter.id === config.graduation);
        start.href = root + (graduation ? graduation.url : 'index.html');
        start.textContent = graduation ? '回到毕业任务 →' : '回到课程目录 →';
        hint.textContent = graduation
          ? '已完成全部单元，用综合任务检查自己能否独立走通流程。'
          : '已完成全部学习单元。';
      }
    }
  }
  progressInputs.forEach(el => {
    el.checked = Boolean(saved[el.dataset.progress]);
    el.addEventListener('change', () => {
      saved[el.dataset.progress] = el.checked;
      try { localStorage.setItem(storageKey, JSON.stringify(saved)); } catch (_) {}
      updateProgress();
    });
  });
  updateProgress();
  addEventListener('pageshow', () => {
    try {
      const value = JSON.parse(localStorage.getItem(storageKey) || '{}');
      if (value && typeof value === 'object' && !Array.isArray(value)) saved = value;
    } catch (_) {}
    progressInputs.forEach(el => { el.checked = Boolean(saved[el.dataset.progress]); });
    updateProgress();
  });

  all('.copy-code').forEach(button => button.addEventListener('click', async () => {
    const label = button.dataset.copyLabel || button.textContent;
    button.dataset.copyLabel = label;
    const code = button.closest('.code-block').querySelector('code');
    const value = code.textContent.replace(/\n$/, '');
    try {
      await navigator.clipboard.writeText(value);
      button.textContent = '已复制';
    } catch (_) {
      const range = document.createRange(); range.selectNodeContents(code);
      const selection = window.getSelection(); selection.removeAllRanges(); selection.addRange(range);
      button.textContent = '已选中';
    }
    setTimeout(() => { button.textContent = label; }, 1500);
  }));

  const sidebar = $('.sidebar');
  const topbar = $('.topbar');
  const menuToggle = $('#menu-toggle');
  const backdrop = $('.sidebar-backdrop');
  const compactNavigation = matchMedia('(max-width: 900px)');
  function setNavigator(open) {
    if (compactNavigation.matches) {
      sidebar.classList.toggle('open', open);
      document.body.classList.remove('nav-collapsed');
      backdrop.hidden = !open;
    } else {
      sidebar.classList.remove('open');
      document.body.classList.toggle('nav-collapsed', !open);
      backdrop.hidden = true;
    }
    menuToggle.setAttribute('aria-expanded', String(open));
  }
  function resetNavigator() { setNavigator(!compactNavigation.matches); }
  resetNavigator();
  compactNavigation.addEventListener('change', resetNavigator);
  menuToggle.addEventListener('click', () => setNavigator(menuToggle.getAttribute('aria-expanded') !== 'true'));
  backdrop.addEventListener('click', () => { setNavigator(false); menuToggle.focus(); });
  sidebar.addEventListener('click', event => {
    if (event.target.closest('a') && compactNavigation.matches) {
      setNavigator(false);
      menuToggle.focus({preventScroll: true});
    }
  });
  document.addEventListener('keydown', event => {
    if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') {
      event.preventDefault();
      setNavigator(true);
      $('#search').focus();
      $('#search').select();
    }
    if (event.key === 'Escape' && event.target === $('#search') && event.target.value) {
      event.target.value = '';
      event.target.dispatchEvent(new Event('input', {bubbles: true}));
      return;
    }
    if (event.key === 'Escape' && compactNavigation.matches && sidebar.classList.contains('open')) {
      setNavigator(false);
      menuToggle.focus();
    }
    if (event.key === 'Tab' && compactNavigation.matches && sidebar.classList.contains('open')) {
      const controls = [menuToggle, ...sidebar.querySelectorAll('a[href],input')].filter(el => el.getClientRects().length);
      const current = controls.indexOf(document.activeElement);
      const next = current < 0 ? 0 : (current + (event.shiftKey ? -1 : 1) + controls.length) % controls.length;
      event.preventDefault();
      controls[next].focus();
    }
  });
  const headings = chapters.flatMap(chapter => chapter.headings.map(heading => ({
    title: heading.title,
    chapter: `${chapter.number} · ${chapter.title}`,
    url: root + chapter.url + '#' + heading.id,
  })));
  $('#search').addEventListener('input', event => {
    const query = event.target.value.trim().toLowerCase();
    const box = $('#search-results'); box.replaceChildren();
    $('.toc').hidden = !!query;
    if (!query) return;
    const matches = headings.filter(h => (h.title + ' ' + h.chapter).toLowerCase().includes(query));
    matches.slice(0, 40).forEach(h => {
      const a = document.createElement('a');
      a.href = h.url;
      const label = document.createElement('span'); label.textContent = h.title;
      const context = document.createElement('small'); context.textContent = h.chapter;
      a.append(label, context); box.append(a);
    });
    if (!matches.length) {
      const p = document.createElement('p'); p.className = 'search-empty';
      p.textContent = '没有匹配的标题，可使用浏览器查找搜索正文。'; box.append(p);
    }
  });
  const sectionHeadings = all('.chapter h2');
  const outlineLinks = all('.chapter-outline a');
  const readingPosition = $('#reading-position');
  const chapterPosition = readingPosition.textContent;
  // Keep the active chapter in view when opening later units in the course.
  const activeChapter = $('.toc a[aria-current=page]');
  if (activeChapter && !compactNavigation.matches) activeChapter.scrollIntoView({block: 'nearest', behavior: 'instant'});
  if (readingPosition.matches('a')) {
    readingPosition.addEventListener('click', event => {
      event.preventDefault();
      setNavigator(true);
      const target = $('.chapter-outline [aria-current=location]') || $('.chapter-outline a');
      if (target) { target.scrollIntoView({block: 'nearest', behavior: 'instant'}); target.focus({preventScroll: true}); }
    });
  }
  function position() {
    topbar.classList.toggle('is-scrolled', window.scrollY > 0);
    const navigationBottom = topbar.getBoundingClientRect().bottom;
    document.documentElement.style.setProperty('--nav-offset', navigationBottom + 'px');
    let current = null;
    for (const heading of sectionHeadings) {
      if (heading.getBoundingClientRect().top <= navigationBottom + 40) current = heading;
      else break;
    }
    // Short final sections cannot always reach the heading activation line.
    const scroller = document.scrollingElement;
    if (sectionHeadings.length && scroller.scrollTop > 0 &&
        Math.ceil(scroller.scrollTop + scroller.clientHeight) >= scroller.scrollHeight) {
      current = sectionHeadings[sectionHeadings.length - 1];
    }
    outlineLinks.forEach(link => {
      if (current && link.hash === '#' + current.id) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
    readingPosition.textContent = current ? current.textContent : chapterPosition;
  }
  let positionPending = false;
  function schedulePosition() {
    if (positionPending) return;
    positionPending = true;
    requestAnimationFrame(() => { positionPending = false; position(); });
  }
  addEventListener('scroll', schedulePosition, {passive: true});
  addEventListener('resize', schedulePosition);
  addEventListener('pageshow', schedulePosition);
  document.fonts.ready.then(schedulePosition);
  position();
  let openedForPrint = [];
  addEventListener('beforeprint', () => {
    openedForPrint = all('details:not([open])'); openedForPrint.forEach(d => { d.open = true; });
  });
  addEventListener('afterprint', () => { openedForPrint.forEach(d => { d.open = false; }); });
  $('#print-button').addEventListener('click', () => print());

  function arm() {
    const d1 = Number($('#theta1').value), d2 = Number($('#theta2').value);
    const a = d1 * Math.PI / 180, b = d2 * Math.PI / 180;
    const elbow = [Math.cos(a), Math.sin(a)];
    const wrist = [elbow[0] + Math.cos(a + b), elbow[1] + Math.sin(a + b)];
    const px = p => [250 + 72.5 * p[0], 185 - 72.5 * p[1]];
    const e = px(elbow), w = px(wrist);
    $('#arm-path').setAttribute('d', `M250 185 L${e[0]} ${e[1]} L${w[0]} ${w[1]}`);
    $('#arm-forearm').setAttribute('d', `M${e[0]} ${e[1]} L${w[0]} ${w[1]}`);
    for (const [id, p] of [['elbow-dot', e], ['wrist-dot', w]]) {
      $('#' + id).setAttribute('cx', p[0]); $('#' + id).setAttribute('cy', p[1]);
    }
    $('#theta1-value').textContent = d1; $('#theta2-value').textContent = d2;
    $('#arm-elbow-label').setAttribute('x', e[0] + 12);
    $('#arm-elbow-label').setAttribute('y', e[1] + 20);
    $('#arm-hand-label').setAttribute('x', w[0] + 12);
    $('#arm-hand-label').setAttribute('y', Math.max(18, w[1] - 14));
    // Preserve the math rendered at build time and update only the numeric values.
    $('#arm-angle-shoulder').textContent = d1;
    $('#arm-angle-elbow').textContent = d2 < 0 ? '(' + d2 + ')' : d2;
    $('#arm-angle-total').textContent = d1 + d2;
    const metres = value => (Math.abs(value) < 0.0005 ? 0 : value).toFixed(3);
    $('#arm-result-x').textContent = metres(wrist[0]);
    $('#arm-result-y').textContent = metres(wrist[1]);
  }
  if ($('#theta1')) {
    $('#theta1').addEventListener('input', arm); $('#theta2').addEventListener('input', arm);
    $('#arm-straight').addEventListener('click', () => { $('#theta1').value = 0; $('#theta2').value = 0; arm(); }); arm();
  }
  function age() {
    const ms = Number($('#age-slider').value), pending = $('#rearm-pending').checked;
    $('#age-value').textContent = ms + ' ms';
    const state = ms >= 200 ? 'STALE' : pending ? 'WAIT_REARM' : ms >= 100 ? 'DELAYED' : 'LIVE';
    const allowed = ms < 200 && !pending;
    $('#age-result').textContent = `${state} · ${allowed ? '本次允许输出' : '本次停止最终输出'}`;
  }
  if ($('#age-slider')) {
    $('#age-slider').addEventListener('input', age); $('#rearm-pending').addEventListener('change', age); age();
  }
})();
