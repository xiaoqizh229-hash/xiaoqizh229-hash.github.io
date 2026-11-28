(() => {
  'use strict';
  const root = document.documentElement;
  const themeButton = document.querySelector('[data-theme-toggle]');
  let storedTheme;
  try { storedTheme = localStorage.getItem('xz-theme'); } catch (_) {}
  const theme = storedTheme || (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  function setTheme(value) {
    root.dataset.theme = value;
    themeButton?.setAttribute('aria-label', value === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
    themeButton?.setAttribute('aria-pressed', String(value === 'dark'));
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.content = value === 'dark' ? '#111e24' : '#f8f9f6';
  }
  setTheme(theme);
  themeButton?.addEventListener('click', () => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    setTheme(next);
    try { localStorage.setItem('xz-theme', next); } catch (_) {}
  });
  const nav = document.querySelector('#main-navigation');
  const menu = document.querySelector('[data-menu-toggle]');
  function closeMenu() { nav?.classList.remove('is-open'); menu?.setAttribute('aria-expanded', 'false'); }
  menu?.addEventListener('click', () => {
    const open = nav.classList.toggle('is-open');
    menu.setAttribute('aria-expanded', String(open));
  });
  nav?.querySelectorAll('a').forEach(a => a.addEventListener('click', closeMenu));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') closeMenu(); });
  window.addEventListener('resize', () => { if (innerWidth > 820) closeMenu(); });
  const navLinks = [...document.querySelectorAll('.nav-links a[href^="#"]')];
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      const visible = entries.filter(e => e.isIntersecting).sort((a,b) => b.intersectionRatio - a.intersectionRatio)[0];
      if (!visible) return;
      navLinks.forEach(a => {
        const active = a.hash === '#' + visible.target.id;
        a.classList.toggle('is-active', active);
        if (active) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current');
      });
    }, {rootMargin: '-15% 0px -55% 0px', threshold: [0,.2,.5]});
    navLinks.forEach(a => { const el = document.querySelector(a.hash); if (el) observer.observe(el); });
  }
  const projects = [...document.querySelectorAll('[data-project]')];
  const projectCount = document.querySelector('[data-project-count]');
  document.querySelectorAll('[data-project-filter]').forEach(button => {
    button.addEventListener('click', () => {
      const category = button.dataset.projectFilter;
      document.querySelectorAll('[data-project-filter]').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
      let count = 0;
      projects.forEach(card => { card.hidden = category !== 'all' && card.dataset.category !== category; if (!card.hidden) count++; });
      if (projectCount) projectCount.textContent = count + (count === 1 ? ' project' : ' projects');
    });
  });
  const search = document.querySelector('#publication-search');
  const year = document.querySelector('#publication-year');
  const publications = [...document.querySelectorAll('[data-publication]')];
  const publicationCount = document.querySelector('[data-publication-count]');
  const empty = document.querySelector('[data-publication-empty]');
  function filterPublications() {
    const query = (search?.value || '').normalize('NFKC').toLocaleLowerCase().trim();
    const selectedYear = year?.value || 'all';
    let count = 0;
    publications.forEach(item => {
      const matches = (selectedYear === 'all' || item.dataset.year === selectedYear) && item.textContent.normalize('NFKC').toLocaleLowerCase().includes(query);
      item.hidden = !matches;
      if (matches) count++;
    });
    if (publicationCount) publicationCount.textContent = count + ' of ' + publications.length + ' selected publications';
    if (empty) empty.hidden = count !== 0;
  }
  search?.addEventListener('input', filterPublications);
  year?.addEventListener('change', filterPublications);
  filterPublications();
})();
