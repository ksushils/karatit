(() => {
  // Mobile nav
  const header = document.querySelector('.header');
  const toggle = document.querySelector('.nav-toggle');
  const nav = document.getElementById('nav');
  const setMenu = (open) => {
    nav.classList.toggle('is-open', open);
    header.classList.toggle('menu-open', open);
    toggle.setAttribute('aria-expanded', String(open));
  };
  toggle.addEventListener('click', () => setMenu(!nav.classList.contains('is-open')));
  nav.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => setMenu(false)));

  // Background video: pause/play + respect reduced motion
  const video = document.querySelector('.hero__video');
  const vbtn = document.querySelector('.video-toggle');
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (video && vbtn) {
  if (reduce) video.pause();
  const syncBtn = () => {
    vbtn.textContent = video.paused ? '▶' : '❚❚';
    vbtn.setAttribute('aria-label', video.paused ? 'Play background video' : 'Pause background video');
  };
  vbtn.addEventListener('click', () => { video.paused ? video.play() : video.pause(); syncBtn(); });
  video.addEventListener('play', syncBtn);
  video.addEventListener('pause', syncBtn);
  syncBtn();
  }

  // Service filters
  const buttons = document.querySelectorAll('.filters button');
  const cards = document.querySelectorAll('.card');
  buttons.forEach((b) => b.addEventListener('click', () => {
    buttons.forEach((x) => x.classList.toggle('is-active', x === b));
    const f = b.dataset.filter;
    cards.forEach((c) => c.classList.toggle('is-hidden', f !== 'all' && c.dataset.cat !== f));
  }));

  // Reveal on scroll
  const revealEls = document.querySelectorAll('.section__head, .priorities li, .card, .brand-card, .panel, .industries li, .form, .tier, .route, .faq details, .group__co, .shared, .phone');
  revealEls.forEach((el) => el.classList.add('reveal'));
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('is-visible'); io.unobserve(e.target); } });
  }, { threshold: 0.12 });
  revealEls.forEach((el) => io.observe(el));

  // Count-up stats
  const counters = document.querySelectorAll('[data-count]');
  const cio = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      const el = e.target, end = parseFloat(el.dataset.count), suffix = el.dataset.suffix || '';
      const dec = String(el.dataset.count).includes('.') ? 1 : 0, t0 = performance.now();
      const step = (t) => {
        const p = Math.min((t - t0) / 1400, 1), v = end * (1 - Math.pow(1 - p, 3));
        el.textContent = v.toFixed(dec) + suffix;
        if (p < 1) requestAnimationFrame(step);
      };
      reduce ? (el.textContent = end + suffix) : requestAnimationFrame(step);
      cio.unobserve(el);
    });
  }, { threshold: 0.5 });
  counters.forEach((c) => cio.observe(c));

  // Contact form (draft: no backend yet — opens mail client)
  const form = document.getElementById('contact-form');
  if (form) {
  // Pre-select enquiry type from ?topic=
  const topic = new URLSearchParams(location.search).get('topic');
  const sel = form.querySelector('select[name="topic"]');
  if (topic && sel) {
    const opt = [...sel.options].find((o) => o.text.toLowerCase() === topic.toLowerCase());
    if (opt) sel.value = opt.value;
  }
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const d = new FormData(form);
    const body = `Name: ${d.get('name')}\nEmail: ${d.get('email')}\nPhone: ${d.get('phone') || ''}\nCompany: ${d.get('company')}\nTopic: ${d.get('topic')}\n\n${d.get('message')}`;
    window.location.href = `mailto:hello@karatit.co.uk?subject=${encodeURIComponent('Website enquiry: ' + d.get('topic'))}&body=${encodeURIComponent(body)}`;
    form.querySelector('.form__msg').textContent = 'Thanks! Your email app should open to send the enquiry.';
  });
  }

  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();
})();
