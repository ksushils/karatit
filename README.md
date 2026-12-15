# Karat IT website (first draft)

Static site for Karat IT, the parent technology company of the Karat group. It manages RC Shopper, RC Kitout, BIM Drawings and Karat Racing, and offers AI solutions, WhatsApp chatbots and ordering, marketplace solutions, managed IT and data centre services.

- `index.html`: homepage
- `services/`: services hub (grouped) plus 13 service pages, including Small Business Websites & SEO (GrowCatch), AI Video & Content Studio (Stillframe Studio) and Web Hosting & VPS (Karat Cloud)
- `contact.html`: contact page with sales, support, security assessment and partner routes, plus an enquiry form
- `scripts/build.py`: **generates the service pages, services hub and contact page, and syncs the shared header/footer into `index.html`.** Edit the content in this file, then run `python3 scripts/build.py`. Don't hand-edit the generated pages. It also links `style.css` and `main.js` with a `?v=` content hash on every page (including `index.html`), so Cloudflare and browsers pick up changes without a cache purge: re-run it after editing either file.
- `assets/css/style.css`: blue and gold theme taken from the logo
- `assets/js/main.js`: mobile nav, service filters, scroll reveal, stats count-up, video pause/play
- `assets/video/hero.{webm,mp4}`: 10 s looping circuit-board background video (original, rendered for this site)

To preview, open `index.html` in a browser, or run `python3 -m http.server` and visit http://localhost:8000.

## Placeholders to confirm
- `support@karatit.com` (Hostinger alias) is the single address for sales, support and all website enquiries. Confirm the one-time FormSubmit activation email sent to it after the first enquiry
- Company registration and VAT numbers in the footer
- Stats figures and BIM Drawings details/URL
- Office address and phone number on the contact page; data centre location and certifications (Data Centre FAQ)
- Service tiers and response times on the contact page are suggested wording; adjust them to match your real SLAs
- Accreditation logos (e.g. ISO 27001, Cyber Essentials) and customer case studies: add once available
- Enquiries (contact form + chat assistant) are sent via FormSubmit to support@karatit.com (see `assets/js/main.js`), falling back to the visitor's email app if it fails
