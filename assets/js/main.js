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
  nav.querySelectorAll('a:not(.has-menu__link)').forEach((a) => a.addEventListener('click', () => setMenu(false)));

  // Dropdown menus: hover/focus on desktop, tap to expand on mobile
  const mobileNav = window.matchMedia('(max-width: 820px)');
  document.querySelectorAll('.has-menu').forEach((m) => {
    const link = m.querySelector('.has-menu__link');
    link.addEventListener('click', (e) => {
      if (!mobileNav.matches) return;
      e.preventDefault();
      const open = !m.classList.contains('is-open');
      document.querySelectorAll('.has-menu.is-open').forEach((o) => { o.classList.remove('is-open'); o.querySelector('.has-menu__link').setAttribute('aria-expanded', 'false'); });
      m.classList.toggle('is-open', open);
      link.setAttribute('aria-expanded', String(open));
    });
    m.addEventListener('mouseenter', () => { if (!mobileNav.matches) link.setAttribute('aria-expanded', 'true'); });
    m.addEventListener('mouseleave', () => { if (!mobileNav.matches) link.setAttribute('aria-expanded', 'false'); });
  });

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
  const revealEls = document.querySelectorAll('.section__head, .priorities li, .card, .brand-card, .panel:not(.panel--float), .industries li, .form, .tier, .route, .faq details, .group__co, .shared, .phone, .collage, .media-stack, .photo-frame, .prodband__shot');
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

  // ---------------------------------------------------------------
  // Enquiries: sent through FormSubmit (no server needed) to SALES_EMAIL.
  // The first submission triggers a one-time activation email to that
  // inbox, which must be confirmed before enquiries are delivered.
  // If the service can't be reached, we fall back to the visitor's email app.
  const SALES_EMAIL = 'support@karatit.com';
  const SUPPORT_EMAIL = 'support@karatit.com';
  const ENDPOINT = `https://formsubmit.co/ajax/${SALES_EMAIL}`;
  const BASE = (document.currentScript && document.currentScript.src || '').replace(/assets\/js\/main\.js.*$/, '');

  const mailtoFallback = (data) => {
    const body = Object.entries(data).filter(([k]) => !k.startsWith('_')).map(([k, v]) => `${k}: ${v}`).join('\n');
    window.location.href = `mailto:${SALES_EMAIL}?subject=${encodeURIComponent(data._subject || 'Website enquiry')}&body=${encodeURIComponent(body)}`;
  };

  async function sendEnquiry(data) {
    const payload = { ...data, page: location.href, _template: 'table', _captcha: 'false' };
    if (data.email) payload._replyto = data.email;
    const res = await fetch(ENDPOINT, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(payload),
    });
    const json = await res.json().catch(() => ({}));
    if (!res.ok || String(json.success) !== 'true') throw new Error(json.message || `HTTP ${res.status}`);
    return json;
  }
  window.KaratEnquiry = { sendEnquiry, SALES_EMAIL, SUPPORT_EMAIL };

  const form = document.getElementById('contact-form');
  if (form) {
    // Pre-select enquiry type from ?topic=
    const topic = new URLSearchParams(location.search).get('topic');
    const sel = form.querySelector('select[name="topic"]');
    if (topic && sel) {
      const opt = [...sel.options].find((o) => o.text.toLowerCase() === topic.toLowerCase());
      if (opt) sel.value = opt.value;
    }
    const msg = form.querySelector('.form__msg');
    const btn = form.querySelector('button[type="submit"]');
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      const d = Object.fromEntries(new FormData(form).entries());
      if (d._honey) return; // bot
      delete d._honey;
      if (d.consent) d.consent = 'Yes';
      d._subject = `Website enquiry: ${d.topic || 'General'} (${d.name})`;
      btn.disabled = true; btn.textContent = 'Sending…'; msg.textContent = '';
      try {
        await sendEnquiry(d);
        form.reset();
        msg.textContent = "Thanks, your enquiry has been sent. We'll reply within one working day.";
      } catch (err) {
        msg.innerHTML = `Sorry, we couldn't send that just now. Please email <a href="mailto:${SALES_EMAIL}">${SALES_EMAIL}</a>. Opening your email app…`;
        mailtoFallback(d);
      } finally {
        btn.disabled = false; btn.textContent = 'Send enquiry';
      }
    });
  }

  // ---------------------------------------------------------------
  // Karat Assistant: a guided chat widget for FAQs and enquiries.
  const KB = [
    { k: ['hosting', 'vps', 'host my', 'karat cloud', 'domain', 'wordpress', 'server'], a: 'Karat Cloud, our UK hosting platform, offers web hosting from £1.99/month and VPS from £3/month, with NVMe storage, free SSL and daily backups.', url: 'services/web-hosting-vps.html' },
    { k: ['video', 'image', 'stillframe', 'studio', 'clips', 'reels', 'tiktok', 'shorts', 'content'], a: 'Stillframe Studio, our AI production platform (in early access), creates AI video, images and short-form clips with a clear credit cost before every generation.', url: 'services/ai-video-studio.html' },
    { k: ['growcatch', 'small business', 'google listing', 'local', 'seo', 'missed call', 'plumber', 'salon', 'takeaway'], a: 'GrowCatch, our small-business platform, builds and runs your website and Google listing (£149/month + £199 setup), with an AI assistant from free and WhatsApp ordering.', url: 'services/small-business-websites.html' },
    { k: ['whatsapp', 'chatbot', 'chat bot', 'bot'], a: 'We build AI chatbots on the official WhatsApp Business Platform for 24/7 sales, support and bookings, with hand-over to your team.', url: 'services/whatsapp-chatbots.html' },
    { k: ['order', 'ordering', 'restaurant', 'takeaway', 'basket'], a: 'Our WhatsApp Ordering System lets customers browse, order and pay inside WhatsApp, synced with your store and stock.', url: 'services/whatsapp-ordering.html' },
    { k: ['marketplace', 'amazon', 'ebay', 'vendor', 'multi-vendor', 'seller'], a: 'We build multi-vendor marketplaces and connect stores to Amazon, eBay and more, all managed from one stock list.', url: 'services/marketplace.html' },
    { k: ['ai', 'artificial', 'llm', 'rag', 'automation', 'agent', 'gpt'], a: 'Our AI Solutions cover AI agents, private knowledge assistants, document/OCR intelligence, vision AI and analytics.', url: 'services/ai-services.html' },
    { k: ['data centre', 'data center', 'datacenter', 'colocation', 'gpu', 'rack'], a: 'We manage our own data centre: colocation, dedicated servers, private cloud and GPU-ready capacity, monitored 24/7.', url: 'services/data-centre.html' },
    { k: ['cloud', 'backup', 'disaster', 'aws', 'azure'], a: 'We design and manage hybrid cloud, web hosting, and immutable backup with tested disaster recovery.', url: 'services/cloud-hosting.html' },
    { k: ['security', 'cyber', 'phishing', 'mfa', 'ransomware', 'cyber essentials'], a: 'Cyber Security covers endpoint, identity, email and network protection, and starts with a free security assessment.', url: 'services/cyber-security.html' },
    { k: ['network', 'wifi', 'wi-fi', 'vpn', 'sd-wan', 'broadband', 'internet'], a: 'We design, install and manage office, warehouse and event networks, including Wi-Fi, VPN and SD-WAN.', url: 'services/networking.html' },
    { k: ['shop', 'store', 'ecommerce', 'e-commerce', 'website', 'web', 'shopify', 'app'], a: 'We build and run e-commerce stores, websites and web apps. We run our own stores, RC Shopper and RC Kitout.', url: 'services/ecommerce-web.html' },
    { k: ['managed', 'helpdesk', 'help desk', 'it support', 'laptop', 'microsoft 365', 'office 365'], a: 'Managed IT & Helpdesk gives you proactive support, patching and device management for a fixed monthly fee.', url: 'services/managed-it.html' },
    { k: ['rc shopper', 'rc kitout', 'bim', 'karat racing', 'group', 'brands', 'companies'], a: 'Karat IT is the parent company of the Karat group (RC Shopper, RC Kitout, BIM Drawings and Karat Racing), and runs technology for all of them.', url: 'index.html#group' },
    { k: ['phone', 'call', 'number', 'address', 'office', 'where', 'located', 'location', 'visit'], a: 'You can call us on <a href="tel:+447885856921">07885 856921</a>, email <a href="mailto:support@karatit.com">support@karatit.com</a>, or find us at 23 Merlins Avenue, Harrow, HA2 9ET.', html: true },
    { k: ['price', 'pricing', 'cost', 'quote', 'how much'], a: 'Pricing depends on scope. Every plan gets a fixed quote after a free discovery call. Leave your details and we will send one.', lead: true },
    { k: ['support', 'ticket', 'problem', 'issue', 'broken', 'down'], a: `Existing customers can email ${SUPPORT_EMAIL} or call 07885 856921 to raise a ticket. Or leave a message here and we will pass it on.`, lead: true },
  ];
  const QUICK = ['WhatsApp solutions', 'AI solutions', 'Marketplaces', 'Get a quote', 'Support'];

  function initChat() {
    const root = document.createElement('div');
    root.className = 'kchat';
    root.innerHTML = `
      <button class="kchat__fab" aria-expanded="false" aria-controls="kchat-panel" aria-label="Chat with Karat IT">
        <span class="kchat__fab-icon" aria-hidden="true">💬</span><span class="kchat__fab-label">Chat with us</span>
      </button>
      <section class="kchat__panel" id="kchat-panel" role="dialog" aria-label="Karat IT assistant" hidden>
        <header class="kchat__head">
          <img src="${BASE}assets/img/karat-logo.jpg" alt="" width="34" height="34">
          <div><b>Karat Assistant</b><small>Typically replies instantly</small></div>
          <button class="kchat__close" aria-label="Close chat">✕</button>
        </header>
        <div class="kchat__log" aria-live="polite"></div>
        <div class="kchat__quick"></div>
        <form class="kchat__input" autocomplete="off">
          <input name="q" placeholder="Type your question…" aria-label="Message" maxlength="1000">
          <button type="submit" aria-label="Send">➤</button>
        </form>
      </section>`;
    document.body.appendChild(root);
    const fab = root.querySelector('.kchat__fab');
    const panel = root.querySelector('.kchat__panel');
    const log = root.querySelector('.kchat__log');
    const quick = root.querySelector('.kchat__quick');
    const input = root.querySelector('.kchat__input');
    const field = input.querySelector('input');
    let lead = null; // {step, data}
    let started = false;

    const esc = (t) => t.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
    const say = (html, who = 'bot') => {
      const p = document.createElement('p');
      p.className = `kchat__msg kchat__msg--${who}`;
      p.innerHTML = html;
      log.appendChild(p);
      log.scrollTop = log.scrollHeight;
    };
    const chips = (items) => {
      quick.innerHTML = '';
      items.forEach((t) => {
        const b = document.createElement('button');
        b.type = 'button'; b.textContent = t;
        b.addEventListener('click', () => handle(t));
        quick.appendChild(b);
      });
    };
    const setOpen = (open) => {
      panel.hidden = !open;
      fab.setAttribute('aria-expanded', String(open));
      root.classList.toggle('is-open', open);
      if (open && !started) {
        started = true;
        say("Hi 👋 I'm the Karat Assistant. Ask me about our services, or leave a message and the team will get back to you within one working day.");
        chips(QUICK);
      }
      if (open) setTimeout(() => field.focus(), 50);
    };
    fab.addEventListener('click', () => setOpen(panel.hidden));
    root.querySelector('.kchat__close').addEventListener('click', () => setOpen(false));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !panel.hidden) setOpen(false); });

    const startLead = (topic) => {
      lead = { step: 'name', data: { topic: topic || 'Chat enquiry' } };
      say("Happy to help. What's your name?");
      chips(['Cancel']);
    };

    async function leadStep(text) {
      if (/^cancel$/i.test(text)) { lead = null; say('No problem. Anything else I can help with?'); chips(QUICK); return; }
      const d = lead.data;
      if (lead.step === 'name') { d.name = text; lead.step = 'email'; say(`Thanks ${esc(text)}. What's the best email address to reach you?`); return; }
      if (lead.step === 'email') {
        if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(text)) { say("That doesn't look like a valid email address. Could you check it?"); return; }
        d.email = text; lead.step = 'message'; say('And how can we help? Tell us a little about what you need.'); return;
      }
      if (lead.step === 'message') {
        d.message = text; lead.step = 'sending';
        say('Sending your message…');
        quick.innerHTML = '';
        try {
          await sendEnquiry({ ...d, source: 'Website chat', _subject: `Chat enquiry: ${d.topic} (${d.name})` });
          say(`✅ Sent! The Karat IT team will reply to <b>${esc(d.email)}</b> within one working day.`);
        } catch (err) {
          say(`Sorry, I couldn't send that just now. Please email <a href="mailto:${SALES_EMAIL}?subject=${encodeURIComponent('Enquiry: ' + d.topic)}&body=${encodeURIComponent(d.message)}">${SALES_EMAIL}</a>. Your message is included.`);
        }
        lead = null;
        chips(['Ask another question']);
      }
    }

    function answer(text) {
      const t = text.toLowerCase();
      if (/^(get a quote|contact|talk to|speak to|leave a message|call me|book)/.test(t)) return startLead('Quote request');
      if (/^support$/.test(t)) return startLead('Existing customer support');
      if (/^(hi|hello|hey)\b/.test(t)) { say('Hello! What can I help you with today?'); chips(QUICK); return; }
      if (t === 'ask another question') { say('Sure, what would you like to know?'); chips(QUICK); return; }
      const alias = { 'whatsapp solutions': 'whatsapp', 'ai solutions': 'ai', marketplaces: 'marketplace' };
      const q = ` ${(alias[t] || t).replace(/[^a-z0-9\s-]/g, ' ').replace(/\s+/g, ' ')} `;
      const hit = KB.map((e) => ({ e, s: e.k.filter((k) => q.includes(k.length <= 3 ? ` ${k} ` : k)).length })).sort((a, b) => b.s - a.s)[0];
      if (hit && hit.s > 0) {
        say((hit.e.html ? hit.e.a : esc(hit.e.a)) + (hit.e.url ? ` <a href="${BASE}${hit.e.url}">Learn more →</a>` : ''));
        if (hit.e.lead) return startLead(hit.e.k.includes('support') ? 'Existing customer support' : 'Quote request');
        say('Would you like the team to contact you about this?');
        chips(['Yes, contact me', 'Ask another question']);
        lastTopic = hit.e.url;
        return;
      }
      if (/^yes/.test(t)) return startLead(lastTopic ? 'Enquiry from chat: ' + lastTopic.replace(/^.*\/|\.html.*$/g, '') : 'Chat enquiry');
      say("I'm not sure about that one, but our team can help. Shall I take your details so someone gets back to you?");
      chips(['Yes, contact me', 'Ask another question']);
    }
    let lastTopic = null;

    function handle(text) {
      text = text.trim();
      if (!text) return;
      say(esc(text), 'user');
      if (lead && lead.step !== 'sending') leadStep(text); else if (!lead) answer(text);
    }
    input.addEventListener('submit', (e) => { e.preventDefault(); const v = field.value; field.value = ''; handle(v); });
  }
  initChat();

  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();
})();
