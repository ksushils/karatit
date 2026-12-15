#!/usr/bin/env python3
"""Generate Karat IT service pages, services hub and contact page.

Run from the repo root:  python3 scripts/build.py
Edit the SERVICES data below, then re-run. The shared header and footer are
also written into index.html between the <!-- HEADER --> / <!-- FOOTER --> markers.

style.css and main.js are linked as e.g. assets/js/main.js?v=<hash of the file>,
on every page including index.html, so Cloudflare and browsers fetch a fresh copy
whenever the file changes. Re-run this script after editing either file.
"""
from pathlib import Path
import hashlib
import html
import re

ROOT = Path(__file__).resolve().parent.parent
VERSIONED_ASSETS = ("assets/css/style.css", "assets/js/main.js")


def asset_url(rel, r=""):
    """URL for a cached asset with a ?v= content hash (line endings normalised,
    so Windows and Linux checkouts give the same hash)."""
    data = (ROOT / rel).read_bytes().replace(b"\r\n", b"\n")
    return f"{r}{rel}?v={hashlib.sha256(data).hexdigest()[:10]}"


SALES = "support@karatit.com"
SUPPORT = "support@karatit.com"
PHONE = "07885 856921"
PHONE_TEL = "+447885856921"
ADDRESS_LINES = ["23 Merlins Avenue", "Harrow", "HA2 9ET", "United Kingdom"]

# ---------------------------------------------------------------- content
SERVICES = [
    {
        "slug": "managed-it",
        "icon": "●",
        "title": "Managed IT & Helpdesk",
        "short": "Managed IT",
        "summary": "Device management, user support and IT lifecycle for a fixed monthly fee.",
        "headline": "IT that just works, so your team can too",
        "intro": [
            "Karat IT becomes your IT department, or works alongside the one you already have. We take on day-to-day support, monitoring, patching, licensing and the planning that keeps technology ahead of the business.",
            "We use the same tooling and processes to keep our own retail, engineering and motorsport businesses running every day.",
        ],
        "pains": [
            "Staff losing hours to slow laptops, logins and printer problems",
            "No clear owner for IT, so issues bounce between suppliers",
            "Unpatched devices and unknown software creating risk",
            "Starters and leavers handled manually and inconsistently",
            "IT spend that is hard to predict or justify",
        ],
        "approach": [
            ("Assess", "We audit devices, users, licences and risks, then agree priorities with you."),
            ("Stabilise", "We onboard everything into monitoring, fix quick wins and document the estate."),
            ("Run & improve", "Proactive support with monthly reporting and a quarterly technology roadmap."),
        ],
        "tiers": [
            ("Essential", "Remote helpdesk during business hours", ["Unlimited remote support", "Patch & antivirus management", "Microsoft 365 administration", "Monthly health report"]),
            ("Professional", "Our most popular plan for growing teams", ["Everything in Essential", "On-site visits", "Starter/leaver automation", "Backup monitoring", "Quarterly roadmap reviews"]),
            ("Enterprise", "Co-managed IT with extended cover", ["Everything in Professional", "Extended-hours & 24/7 options", "Named service manager", "Custom SLAs", "Project & change management"]),
        ],
        "benefits": [
            ("Fast response", "Tickets triaged within minutes by engineers who know your setup."),
            ("Predictable cost", "Per-user pricing with no surprise call-out bills."),
            ("Proactive monitoring", "We often spot failing disks, full drives and expiring certificates before you notice them."),
            ("Device lifecycle", "Procurement, build, deployment, refresh and secure disposal."),
            ("Microsoft 365 & Google", "Licensing, Teams, SharePoint, Intune and email managed for you."),
            ("Clear reporting", "Plain-English reports on tickets, risks and recommendations."),
        ],
        "proof": "Karat IT supports the staff, workshop and devices behind RC Shopper, RC Kitout, BIM Drawings and Karat Racing.",
        "faqs": [
            ("Do you replace our in-house IT person?", "Not necessarily. Many clients use our co-managed plan, where we handle the helpdesk, monitoring and out-of-hours cover so their internal team can focus on projects."),
            ("How is pricing worked out?", "Mostly per user per month, with servers and network devices priced separately. You'll get a fixed quote after the initial assessment."),
            ("Is there a minimum contract?", "We typically work on 12-month agreements after an onboarding period. Contact us to discuss shorter terms."),
            ("Can you support remote and hybrid staff?", "Yes. Devices are managed from the cloud, so we can support users wherever they work."),
        ],
        "related": ["cyber-security", "networking", "cloud-hosting"],
        "cat": "managed",
    },
    {
        "slug": "ai-services",
        "icon": "◆",
        "title": "AI Solutions",
        "short": "AI Solutions",
        "summary": "AI agents, private assistants, document intelligence and data analytics.",
        "headline": "Practical AI that pays for itself",
        "intro": [
            "We help organisations move from AI curiosity to AI in production. That starts with finding the highest-value use cases, then building secure, measurable solutions that plug into the systems you already use.",
            "We use AI across our own brands every day, for product content, customer service, stock forecasting and drawing data extraction. You get lessons from live deployments, not theory.",
        ],
        "pains": [
            "Lots of AI ideas, but no clear starting point or business case",
            "Staff pasting sensitive data into public AI tools",
            "Knowledge locked away in documents, manuals and inboxes",
            "Repetitive admin: data entry, email triage and order queries",
            "Pilots that never make it into day-to-day use",
        ],
        "approach": [
            ("Discover", "A half-day workshop to map processes, data and quick wins, scored by value and effort."),
            ("Prototype", "A working proof of concept on your own data in weeks, with agreed success metrics."),
            ("Deploy & govern", "Secure rollout, staff training, monitoring and ongoing improvement."),
        ],
        "tiers": [
            ("AI Workshop", "Find your best opportunities", ["Use-case discovery session", "Data & risk review", "Prioritised AI roadmap", "Business-case estimates"]),
            ("AI Pilot", "Prove the value fast", ["One production-ready use case", "Integration with your systems", "Success metrics & reporting", "User training"]),
            ("AI Managed Service", "Run AI like any other system", ["Multiple agents & assistants", "Model hosting (cloud or our data centre)", "Monitoring, evaluation & tuning", "Governance & usage policies"]),
        ],
        "benefits": [
            ("AI agents", "Agents that resolve customer and staff queries, update systems and hand off to humans when needed."),
            ("Private knowledge assistants", "Retrieval-augmented (RAG) assistants that answer from your own documents, with sources cited."),
            ("Document & OCR intelligence", "Extract data from invoices, forms and technical drawings automatically."),
            ("Vision AI", "Image classification, quality checks and product imagery workflows."),
            ("Data & analytics", "Dashboards, forecasting and pipelines that turn raw data into decisions."),
            ("Secure by design", "Your data stays yours, with options for private hosting in our UK data centre."),
        ],
        "proof": "We built AI-written product content and customer-support assistants for RC Shopper and RC Kitout, drawing-data extraction for BIM Drawings, and telemetry analytics for Karat Racing.",
        "faqs": [
            ("Is our data used to train public models?", "No. We use enterprise AI services and private deployments where your data is not used for training, and we document where it is processed."),
            ("Do we need clean data before starting?", "No. Part of the workshop is assessing what you have. Many valuable use cases work with your existing documents and systems."),
            ("Which AI models do you use?", "We choose models to fit the job, cost and data-sensitivity needs, from leading cloud models to open models hosted privately."),
            ("How quickly can we see results?", "A focused pilot is usually live within a few weeks of the workshop."),
        ],
        "related": ["data-centre", "cloud-hosting", "ecommerce-web"],
        "cat": "ai",
    },
    {
        "slug": "whatsapp-chatbots",
        "icon": "◆",
        "title": "WhatsApp Chatbots",
        "short": "WhatsApp Chatbots",
        "summary": "AI-powered WhatsApp assistants for sales, support and bookings, available 24/7.",
        "headline": "Meet your customers where they already chat",
        "intro": [
            "Most of your customers already use WhatsApp every day. We build AI chatbots on the official WhatsApp Business Platform that answer questions, qualify leads, book appointments and resolve support requests instantly, at any hour.",
            "Our bots connect to your website, catalogue, CRM and helpdesk, and hand over to a real person with the full conversation when a human is needed.",
        ],
        "pains": [
            "Customers waiting hours for replies to simple questions",
            "Staff answering the same questions again and again",
            "Leads lost outside office hours",
            "Personal WhatsApp numbers used for business, with no oversight",
            "No record of customer conversations in your CRM",
        ],
        "approach": [
            ("Design", "We map your top customer questions and journeys, then agree tone, scope and hand-off rules."),
            ("Build & connect", "We set up your verified business number, train the AI on your content and connect your systems."),
            ("Launch & improve", "Go live, review conversation analytics and keep improving answers every month."),
        ],
        "tiers": [
            ("Starter Bot", "FAQs and lead capture", ["WhatsApp Business Platform setup", "AI answers from your website & FAQs", "Lead capture to email or CRM", "Human hand-off"]),
            ("Business Bot", "Sales & support automation", ["Everything in Starter", "Order status & tracking lookups", "Appointment booking", "Shared team inbox", "Multi-language replies"]),
            ("Enterprise Bot", "Fully integrated assistant", ["Everything in Business", "CRM, ERP & helpdesk integration", "Broadcasts & opt-in campaigns", "Custom workflows & APIs", "Advanced analytics"]),
        ],
        "benefits": [
            ("24/7 instant replies", "Answer customers in seconds, day or night."),
            ("AI that knows your business", "Trained on your products, policies and FAQs, with guardrails."),
            ("Smooth human hand-off", "Your team takes over seamlessly, with the full chat history."),
            ("Rich messages", "Buttons, lists, images, documents and location sharing."),
            ("Campaigns & notifications", "Opt-in broadcasts, reminders and order updates."),
            ("Compliant & secure", "Built on the official WhatsApp Business Platform, with GDPR-aware data handling."),
        ],
        "proof": "Built by the team that runs customer service for the Karat group, on the same AI stack that powers our support assistants.",
        "faqs": [
            ("Do we need a new phone number?", "You need a number dedicated to the WhatsApp Business Platform. This can be a new number or an existing business line that isn't already used on the WhatsApp app."),
            ("Can the bot speak multiple languages?", "Yes. The AI can detect the customer's language and reply in it."),
            ("Are there WhatsApp messaging fees?", "WhatsApp charges per conversation or message, depending on the type. We'll explain current pricing and estimate your costs up front."),
            ("Can our team still reply manually?", "Yes. A shared inbox lets your staff see every conversation and step in at any time."),
        ],
        "related": ["whatsapp-ordering", "ai-services", "ecommerce-web"],
        "cat": "whatsapp",
    },
    {
        "slug": "whatsapp-ordering",
        "icon": "◆",
        "title": "WhatsApp Ordering System",
        "short": "WhatsApp Ordering",
        "summary": "Let customers browse, order and pay directly inside WhatsApp.",
        "headline": "Turn every chat into an order",
        "intro": [
            "Our WhatsApp ordering system lets customers browse your catalogue, build a basket, pay and track delivery without leaving WhatsApp. It suits retailers, restaurants, takeaways, wholesalers and trade counters.",
            "Orders flow straight into your store, stock and kitchen or warehouse systems, so there's no copying messages into spreadsheets.",
        ],
        "pains": [
            "Orders arriving as free-text messages that staff retype by hand",
            "Mistakes in quantities, addresses and payment",
            "Marketplace and delivery-app commissions eating your margin",
            "Repeat customers who find ordering online too fiddly",
            "No easy way to send offers to customers who want them",
        ],
        "approach": [
            ("Set up catalogue", "We sync your products, prices and stock from your store or POS into WhatsApp."),
            ("Connect checkout", "We add secure payment links, delivery or collection options and order confirmations."),
            ("Automate fulfilment", "Orders go straight to your dashboard, store, printer or warehouse, with status updates back to the customer."),
        ],
        "tiers": [
            ("Order Lite", "Small businesses & restaurants", ["WhatsApp catalogue & basket", "Payment links", "Order dashboard", "Order confirmations"]),
            ("Order Pro", "Growing retailers", ["Everything in Lite", "Store/POS stock sync", "Delivery slots & tracking updates", "Reorder & favourites", "Abandoned-basket reminders"]),
            ("Order Enterprise", "Multi-branch & wholesale", ["Everything in Pro", "Multi-location routing", "Trade pricing & accounts", "ERP & accounts integration", "AI order assistant"]),
        ],
        "benefits": [
            ("Order in the chat", "Browse, add to basket and check out in one conversation."),
            ("Secure payments", "Card and digital-wallet payment links through your payment provider."),
            ("Live stock & pricing", "Synced with your e-commerce store or POS."),
            ("Automatic updates", "Confirmation, dispatch and delivery messages sent for you."),
            ("Keep your margin", "Take direct orders without third-party marketplace commission."),
            ("AI order assistant", "Customers can type their order naturally and the AI builds the basket."),
        ],
        "proof": "Built on the same e-commerce stack that runs RC Shopper and RC Kitout, and ready to plug into your existing store, stock and payments.",
        "faqs": [
            ("Which businesses is this for?", "Any business that takes repeat or local orders, such as restaurants, takeaways, grocers, retailers, wholesalers and trade suppliers."),
            ("Does it work with our current online store?", "Yes. We integrate with common e-commerce and POS platforms, or provide a standalone order dashboard."),
            ("How do customers pay?", "Through secure payment links from your chosen provider, or cash or card on delivery where you allow it."),
            ("How quickly can we launch?", "A standard set-up is usually live within a few weeks, depending on catalogue size and integrations."),
        ],
        "related": ["whatsapp-chatbots", "marketplace", "ecommerce-web"],
        "cat": "whatsapp",
    },
    {
        "slug": "marketplace",
        "icon": "■",
        "title": "Marketplace Solutions",
        "short": "Marketplaces",
        "summary": "Multi-vendor marketplace platforms, and selling across Amazon, eBay and more.",
        "headline": "Build a marketplace, or win on someone else's",
        "intro": [
            "We help businesses grow through marketplaces in two ways. We build multi-vendor marketplace platforms where many sellers trade under your brand. We also connect your store to major marketplaces such as Amazon and eBay, so you can sell everywhere from one place.",
            "Both are built on the same e-commerce experience behind our own retail brands, with stock, orders and pricing kept in sync automatically.",
        ],
        "pains": [
            "Managing stock separately on every channel, and overselling",
            "Listing products one by one on each marketplace",
            "A marketplace idea with no platform to run it on",
            "Vendor onboarding, commissions and payouts handled in spreadsheets",
            "No single view of sales across channels",
        ],
        "approach": [
            ("Strategy", "We choose the right channels or marketplace model, commission structure and vendor journey."),
            ("Build & integrate", "We build the platform or connectors, migrate catalogues and set up payments and payouts."),
            ("Scale", "Listing optimisation, AI product content, automation and channel analytics."),
        ],
        "tiers": [
            ("Multichannel Selling", "Sell on existing marketplaces", ["Amazon, eBay & other channel integration", "Central stock & order sync", "Bulk listing & pricing rules", "AI-optimised listings"]),
            ("Multi-vendor Marketplace", "Your own marketplace platform", ["Vendor sign-up & dashboards", "Commission & payout management", "Product approval workflows", "Reviews, search & filters"]),
            ("Marketplace Enterprise", "Scale & automate", ["Everything in Multi-vendor", "B2B & trade features", "ERP, PIM & logistics integration", "Mobile apps & WhatsApp ordering", "Dedicated growth team"]),
        ],
        "benefits": [
            ("Vendor management", "Onboarding, verification, dashboards and storefronts for every seller."),
            ("Commissions & payouts", "Flexible commission rules and automated split payments."),
            ("Channel sync", "One catalogue and stock pool across your store and marketplaces."),
            ("AI product content", "Titles, descriptions and attributes generated at scale for every channel."),
            ("Search & discovery", "Fast faceted search, filters and recommendations."),
            ("Hosted & managed", "Hosted in our data centre or the cloud, monitored 24/7."),
        ],
        "proof": "Our retail brands RC Shopper and RC Kitout manage large catalogues of kits, spares and hop-ups. We bring that catalogue and stock-sync experience to every marketplace project.",
        "faqs": [
            ("Can you build a marketplace from scratch?", "Yes. We build multi-vendor platforms on proven open-source and commercial frameworks, customised to your model."),
            ("Which marketplaces can you connect to?", "Major channels such as Amazon and eBay, plus others through integrations. Tell us which channels you need."),
            ("How do vendor payouts work?", "We set up split payments through your payment provider, so commissions are deducted and vendors are paid automatically."),
        ],
        "related": ["ecommerce-web", "whatsapp-ordering", "ai-services"],
        "cat": "commerce",
    },
    {
        "slug": "data-centre",
        "icon": "▣",
        "title": "Data Centre Services",
        "short": "Data Centre",
        "summary": "Colocation, dedicated servers and full-stack data centre management.",
        "headline": "Infrastructure you can rely on, managed end to end",
        "intro": [
            "Karat IT manages a data centre environment that hosts our own portfolio and our clients' workloads. We look after the full stack: facility, power and cooling, hardware, virtualisation, and the applications on top.",
            "Whether you need rack space, dedicated servers, GPU capacity for AI, or a team to run your existing on-premises estate, we take responsibility for uptime.",
        ],
        "pains": [
            "Ageing servers in a comms cupboard with no redundancy",
            "Unpredictable public-cloud bills for steady, always-on workloads",
            "No in-house expertise for hardware, storage and virtualisation",
            "Data residency or compliance needs that rule out some clouds",
            "AI workloads that need GPU capacity without hyperscaler pricing",
        ],
        "approach": [
            ("Design", "We size compute, storage, network and resilience for your workloads and growth."),
            ("Migrate", "We plan and carry out migration with minimal downtime, including testing and rollback plans."),
            ("Operate", "24/7 monitoring, maintenance, capacity planning and hardware lifecycle management."),
        ],
        "tiers": [
            ("Colocation", "Your hardware, our facility", ["Rack & part-rack space", "Redundant power & cooling", "Resilient connectivity", "Remote hands"]),
            ("Dedicated & Private Cloud", "Infrastructure as a service", ["Dedicated servers", "Virtualised private cloud", "Managed storage & backup", "GPU-ready options"]),
            ("Fully Managed", "We run it all", ["OS, hypervisor & app management", "24/7 monitoring & on-call", "Patching & security hardening", "Capacity & lifecycle planning"]),
        ],
        "benefits": [
            ("24/7 monitoring", "Alerting and on-call engineers around the clock."),
            ("Resilience", "Redundant power, cooling and network paths, designed to remove single points of failure."),
            ("GPU-ready", "Capacity for AI inference and training workloads."),
            ("Predictable pricing", "Fixed monthly costs for always-on workloads."),
            ("Hybrid connectivity", "Private links to public clouds for hybrid architectures."),
            ("Lifecycle services", "Procurement, installation, refresh and certified secure disposal."),
        ],
        "proof": "Our data centre hosts the platforms, databases and AI workloads behind the Karat portfolio, including our e-commerce stores and BIM rendering and storage.",
        "faqs": [
            ("Where is the data centre?", "Location and facility details are shared during the sales process. [Add location and certifications here.]"),
            ("Can we visit?", "Yes. Contact us and we'll arrange a site tour."),
            ("Do you support hybrid with AWS or Azure?", "Yes. We design and manage hybrid set-ups, so each workload runs where it makes most sense."),
            ("What happens to old hardware?", "We offer certified data wiping and environmentally responsible disposal."),
        ],
        "related": ["cloud-hosting", "ai-services", "cyber-security"],
        "cat": "infra",
    },
    {
        "slug": "cloud-hosting",
        "icon": "▣",
        "title": "Cloud, Hosting & Backup",
        "short": "Cloud & Backup",
        "summary": "Hybrid and public cloud, web hosting, backup and disaster recovery.",
        "headline": "The right workload in the right place",
        "intro": [
            "Not everything belongs in the public cloud, and not everything belongs on-premises. We design hybrid platforms across our data centre and the major public clouds, then manage them for performance, security and cost.",
            "Backup and disaster recovery come as standard, because every business needs a tested way back from a bad day.",
        ],
        "pains": [
            "Cloud costs growing faster than the business",
            "Backups that have never been tested",
            "Websites and apps slowing down at peak traffic",
            "No documented disaster-recovery plan",
            "Multiple hosting providers and logins to manage",
        ],
        "approach": [
            ("Review", "We map workloads, costs and dependencies, then recommend where each one should run."),
            ("Build & migrate", "We build infrastructure as code, migrate in phases and test performance."),
            ("Optimise", "Ongoing cost reviews, right-sizing, patching and regular recovery tests."),
        ],
        "tiers": [
            ("Managed Hosting", "Websites & applications", ["High-performance web hosting", "SSL, CDN & caching", "Daily backups", "Uptime monitoring"]),
            ("Hybrid Cloud", "Data centre + public cloud", ["AWS / Azure / private cloud", "Cost optimisation", "Identity & network integration", "Infrastructure as code"]),
            ("Backup & DR", "Resilience as a service", ["Immutable, off-site backups", "Microsoft 365 backup", "Documented recovery plans", "Scheduled DR testing"]),
        ],
        "benefits": [
            ("Cost control", "Monthly reviews to remove waste and right-size resources."),
            ("Immutable backups", "Backup copies that ransomware can't encrypt or delete."),
            ("Tested recovery", "Recovery tests on a schedule, not just when disaster strikes."),
            ("Peak-ready", "Auto-scaling and caching for sales and launches."),
            ("Single point of contact", "One team across all of your hosting and cloud."),
            ("Security baked in", "Hardened builds, least-privilege access and logging."),
        ],
        "proof": "We host and scale the RC Shopper and RC Kitout storefronts through seasonal peaks, and run backup and DR across the whole Karat group.",
        "faqs": [
            ("Which clouds do you work with?", "Our own data centre and private cloud, plus major public clouds such as AWS and Microsoft Azure."),
            ("Can you take over our existing hosting?", "Yes. We'll audit what you have and migrate it with a planned cut-over."),
            ("How often are backups tested?", "We agree a testing schedule with you, typically quarterly for critical systems."),
        ],
        "related": ["data-centre", "cyber-security", "ecommerce-web"],
        "cat": "infra",
    },
    {
        "slug": "cyber-security",
        "icon": "▲",
        "title": "Cyber Security",
        "short": "Cyber Security",
        "summary": "Endpoint, identity, email and network security, with a free assessment.",
        "headline": "Security built in, not bolted on",
        "intro": [
            "Cyber attacks target businesses of every size. We cover the controls that matter most: identity, devices, email, backup, network and people, then monitor them continuously.",
            "Start with a free security assessment and get a clear, prioritised action plan.",
        ],
        "pains": [
            "Phishing emails reaching staff inboxes",
            "Accounts without multi-factor authentication",
            "Unpatched devices and unsupported software",
            "Customer or insurer security questionnaires you can't answer",
            "No plan for what to do if you're breached",
        ],
        "approach": [
            ("Assess", "A free security review benchmarked against recognised frameworks."),
            ("Harden", "Close the biggest gaps first: MFA, patching, email filtering and backups."),
            ("Monitor & respond", "Continuous monitoring, threat detection and an incident-response plan."),
        ],
        "tiers": [
            ("Security Assessment", "Free, no obligation", ["External & internal review", "Microsoft 365 security score", "Prioritised action plan", "Executive summary"]),
            ("Protect", "Core controls managed", ["Endpoint detection & response", "Email security & phishing filtering", "MFA & conditional access", "Patch management"]),
            ("Protect + Monitor", "Continuous defence", ["Everything in Protect", "Security monitoring & alerting", "Vulnerability scanning", "Staff awareness training", "Incident-response plan"]),
        ],
        "benefits": [
            ("Endpoint protection", "Detection and response on every laptop and server."),
            ("Identity security", "MFA, conditional access and privileged-access controls."),
            ("Email security", "Advanced filtering, impersonation protection and DMARC."),
            ("Vulnerability management", "Regular scanning with prioritised remediation."),
            ("Security awareness", "Phishing simulations and short training for staff."),
            ("Compliance support", "Help with Cyber Essentials, insurer questionnaires and GDPR."),
        ],
        "proof": "Our security stack protects Karat Group customer data, payment flows and engineering files across all four brands.",
        "faqs": [
            ("Is the assessment really free?", "Yes. You get a written report and action plan with no obligation to buy."),
            ("Can you help us get Cyber Essentials?", "Yes. We'll prepare your environment, fix gaps and guide you through certification."),
            ("What happens if we're attacked?", "Managed clients get an agreed incident-response process. We'll contain, investigate and recover with you."),
        ],
        "related": ["managed-it", "cloud-hosting", "networking"],
        "cat": "security",
    },
    {
        "slug": "networking",
        "icon": "●",
        "title": "Networking & Connectivity",
        "short": "Networking",
        "summary": "Office, workshop and site networks, Wi-Fi, VPN and SD-WAN.",
        "headline": "Fast, secure connections everywhere you work",
        "intro": [
            "From a single office to warehouses, workshops and temporary sites, we design, install and manage networks that are fast, secure and visible.",
            "We've built connectivity for warehouses, design studios and even race paddocks, so we know how to make networks work in demanding places.",
        ],
        "pains": [
            "Wi-Fi black spots and dropped video calls",
            "A single internet line with no backup",
            "Flat networks where every device can reach everything",
            "Slow or unreliable remote access",
            "No visibility of what's connected",
        ],
        "approach": [
            ("Survey", "Site and Wi-Fi surveys, with traffic analysis and requirements gathering."),
            ("Design & install", "Structured cabling, switching, firewalls and Wi-Fi, installed and documented."),
            ("Manage", "24/7 monitoring, firmware updates and change management."),
        ],
        "tiers": [
            ("Site Network", "Single location", ["Firewall, switching & Wi-Fi", "Guest & staff segmentation", "Installation & documentation", "Monitoring"]),
            ("Multi-site", "Connected locations", ["SD-WAN between sites", "Backup connectivity", "Centralised management", "Secure remote access"]),
            ("Event & Temporary", "Pop-up connectivity", ["4G/5G bonded links", "Rapid deployment kits", "On-site engineering", "Trackside & event Wi-Fi"]),
        ],
        "benefits": [
            ("Wi-Fi that works", "Survey-led design for coverage and capacity."),
            ("Built-in resilience", "Dual connections and automatic failover."),
            ("Segmentation", "Separate networks for staff, guests, CCTV and IoT."),
            ("Secure remote access", "Zero-trust and VPN access for hybrid teams."),
            ("Visibility", "Dashboards showing devices, usage and alerts."),
            ("One supplier", "Lines, hardware and support from a single partner."),
        ],
        "proof": "We run the network for the RC Shopper workshop and warehouse, plus trackside connectivity for Karat Racing race weekends.",
        "faqs": [
            ("Can you supply internet lines?", "Yes. We source business broadband, leased lines and 4G/5G backup through our partners."),
            ("Do you work with existing equipment?", "Where it's supported and secure, yes. Otherwise we'll recommend replacements."),
        ],
        "related": ["managed-it", "cyber-security", "data-centre"],
        "cat": "managed",
    },
    {
        "slug": "ecommerce-web",
        "icon": "■",
        "title": "E-commerce & Web Development",
        "short": "E-commerce & Web",
        "summary": "Online stores, websites, web apps and integrations, proven on our own brands.",
        "headline": "E-commerce built by people who run their own stores",
        "intro": [
            "We don't just build online stores, we run them. RC Shopper and RC Kitout are Karat brands, so every feature we recommend has been tested on real customers, real orders and real peak trading.",
            "We design, build, host and grow websites and stores, and connect them to your stock, accounts, shipping and marketing systems.",
        ],
        "pains": [
            "A slow store that loses customers at checkout",
            "Manual order processing and stock updates",
            "Selling internationally without proper currency and shipping",
            "Agencies that build, then disappear",
            "Poor search visibility and product data",
        ],
        "approach": [
            ("Plan", "We define goals, customer journeys, catalogue structure and integrations."),
            ("Build", "Design, development, data migration and integrations, with testing throughout."),
            ("Grow", "Hosting, optimisation, SEO, conversion testing and AI-powered content."),
        ],
        "tiers": [
            ("Website", "Brochure & lead generation", ["Custom design", "CMS for your team", "SEO foundations", "Hosting & care plan"]),
            ("Online Store", "Full e-commerce", ["Store build & migration", "Payments & multi-currency", "Shipping & stock integrations", "Product search & filters"]),
            ("Commerce Platform", "Scale & automate", ["ERP / accounts integration", "Custom tools (e.g. part finders)", "AI product content", "Performance & conversion programme"]),
        ],
        "benefits": [
            ("Fast by default", "Performance-first builds that load quickly on mobile."),
            ("Global selling", "Multi-currency pricing, tax and international shipping."),
            ("Integrations", "Connections to stock, accounts, shipping, CRM and marketplaces."),
            ("Custom tools", "Product finders, configurators and bundle builders."),
            ("AI content", "Product descriptions and SEO at catalogue scale."),
            ("Ongoing care", "Hosting, security updates and monthly improvements."),
        ],
        "proof": "We built and run RC Shopper, including its spares finder and setup bundles, and RC Kitout, a worldwide store with local-currency pricing. Both run on Karat IT infrastructure.",
        "faqs": [
            ("Which platforms do you build on?", "We recommend the platform to fit your needs, from hosted platforms such as Shopify to custom and open-source stacks."),
            ("Can you migrate our existing store?", "Yes. We move products, customers, orders and SEO redirects with a planned launch."),
            ("Do you offer ongoing support?", "Yes. Every build includes a care plan option for hosting, updates and improvements."),
        ],
        "related": ["ai-services", "cloud-hosting", "cyber-security"],
        "cat": "commerce",
    },
]

# Karat IT's own platforms (external sites)
PRODUCTS = [
    {
        "key": "growcatch", "name": "GrowCatch", "url": "https://growcatch.com/", "status": "Live",
        "tag": "Websites, Google & AI for small businesses",
        "summary": "Websites and Google listings set up and run for UK small businesses, plus an AI assistant and WhatsApp ordering that catch the customers they'd otherwise miss.",
        "price": "£149/month + £199 setup · AI assistant from free",
        "service": "small-business-websites",
    },
    {
        "key": "stillframe", "name": "Stillframe Studio", "url": "https://studio.karatit.com/", "status": "Early access",
        "tag": "AI video, image & short-form studio",
        "summary": "One studio for AI video, images and short-form clips, with a timeline editor, long-video-to-clips and a clear credit cost before every generation.",
        "price": "Credit-based · early access",
        "service": "ai-video-studio",
    },
    {
        "key": "karatcloud", "name": "Karat Cloud", "url": "https://hosting.karatit.com/", "status": "Early access",
        "tag": "UK web hosting & VPS",
        "summary": "Fast NVMe web hosting and VPS from a UK data centre, with free SSL, daily backups and simple monthly pricing in GBP.",
        "price": "Web hosting from £1.99/month · VPS from £3/month",
        "service": "web-hosting-vps",
    },
]
PRODUCT = {x["key"]: x for x in PRODUCTS}

# Menu groups for the Solutions mega menu
GROUPS = [
    ("ai", "AI & Automation"),
    ("digital", "Websites & Commerce"),
    ("infra", "Hosting & Infrastructure"),
    ("it", "IT & Security"),
]

SERVICES += [
    {
        "slug": "small-business-websites",
        "icon": "■",
        "title": "Small Business Websites & SEO",
        "short": "Websites & SEO",
        "summary": "Websites, Google listings and SEO for local businesses, run for you through GrowCatch.",
        "headline": "Get found. Capture customers. Grow.",
        "intro": [
            "Through GrowCatch, our small-business platform, we build your website, sort your Google listing and keep both improving every month. You approve every change before it goes live.",
            "Add the GrowCatch AI assistant and it answers customers on your website chat and WhatsApp, day and night. It takes enquiries, bookings and orders you would otherwise miss while you're busy.",
        ],
        "pains": [
            "Customers can't find you on Google, or find out-of-date details",
            "Calls and messages missed while you're on a job or serving",
            "An old website that's slow, hard to update or not on your own domain",
            "Paying a marketplace commission on every takeaway order",
            "No idea whether ChatGPT and other AI assistants recommend you",
        ],
        "approach": [
            ("Free check", "Tell us your business name and town. We show how you appear on Google, on your website and in AI assistants."),
            ("Preview", "We build your new website from your own details and show you before you pay."),
            ("Approve & grow", "Approve it and we go live. Then monthly Google listing improvements and a report."),
        ],
        "tiers": [
            ("Local Business Plan", "£149/month + £199 setup", ["Website on your own domain", "Google listing care", "Enquiry alerts to your phone", "Monthly report", "No minimum term"], ("See GrowCatch plans", "https://growcatch.com/pricing")),
            ("AI Assistant", "Free plan · paid from £29/month", ["Website chat & WhatsApp", "Answers from your own information", "Takes enquiries & bookings", "Hands over to you when needed"], ("Try the AI assistant", "https://growcatch.com/ai-assistant")),
            ("SEO for any website", "For the site you already have", ["WordPress, Shopify, Wix and more", "Monthly checks & fixes", "You approve changes first", "Monthly report"], ("See SEO plan", "https://growcatch.com/seo")),
        ],
        "benefits": [
            ("Your own domain", "Your website and domain stay yours, with no exit fee."),
            ("Google listing care", "Hours, photos, services and posts kept up to date, with your approval."),
            ("AI assistant", "Answers customers 24/7 on your website and WhatsApp."),
            ("WhatsApp ordering", "Orders and payment links in WhatsApp, with no marketplace commission."),
            ("Free tools", "Business check, missed-call cost and WhatsApp cost calculators."),
            ("Made for trades & local services", "Plumbers, salons, takeaways, garages, clinics and more."),
        ],
        "proof": "GrowCatch is a Karat IT platform, built and run by the same team that manages the Karat group's own websites, AI and WhatsApp systems.",
        "faqs": [
            ("Is there a contract?", "No. GrowCatch plans are month to month. You can cancel any time, with no exit fee."),
            ("I already have a website. What happens to it?", "GrowCatch maps your old pages to the new ones with redirects before go-live, so you keep your Google rankings. Or use the SEO plan to improve the site you have."),
            ("Can I see it before paying?", "Yes. You see your new website and your AI assistant answering from your own information before you pay."),
        ],
        "related": ["whatsapp-chatbots", "whatsapp-ordering", "ecommerce-web"],
        "cat": "commerce", "group": "digital", "product": "growcatch",
    },
    {
        "slug": "ai-video-studio",
        "icon": "◆",
        "title": "AI Video & Content Studio",
        "short": "AI Video Studio",
        "summary": "AI video, images and short-form clips for brands and creators, in Stillframe Studio.",
        "headline": "Every frame, on demand",
        "intro": [
            "Stillframe Studio is Karat IT's AI production platform. It is one studio for AI video, images and short-form content, with a private library and a clear credit cost shown before every generation.",
            "Make clips from a prompt or an image, turn long recordings into captioned short clips, and edit everything on a timeline that keeps a full revision history. Output is ready for YouTube Shorts, Instagram Reels, Facebook Reels and TikTok.",
        ],
        "pains": [
            "Social channels that need fresh video every week",
            "Video production that's slow and expensive for every format",
            "Long recordings and webinars that never get clipped and posted",
            "AI tools with unclear pricing and surprise bills",
            "Assets scattered across apps with no version history",
        ],
        "approach": [
            ("Describe it", "Write a prompt, drop in a reference image or start from a saved template."),
            ("See the cost first", "Every generation shows its credit cost before you confirm."),
            ("Generate & keep", "Results land in your private library, ready to edit, download or publish."),
        ],
        "tiers": [
            ("Self-serve Studio", "Create it yourself", ["AI Video & AI Image workspaces", "Templates & effects", "Credit cost shown up front", "16:9, 9:16 and 1:1 outputs"], ("Open Stillframe Studio", "https://studio.karatit.com/")),
            ("Clips & Editing", "Long video to short clips", ["Clipping Studio with explainable scores", "Word-by-word caption editing", "Timeline editor with revisions", "Platform presets"], ("See pricing", "https://studio.karatit.com/pricing")),
            ("Managed Content", "We produce it for you", ["Product videos & ads in every format", "Brand templates & logos", "Monthly content packs", "Publishing support"], None),
        ],
        "benefits": [
            ("AI Video", "Short clips from a prompt or an image."),
            ("AI Image", "Generate stills, edit images or work from a reference."),
            ("Clipping Studio", "Long recordings into captioned, vertical short clips."),
            ("Timeline editor", "Trim, caption and brand, with every change kept as a revision."),
            ("Clear credit costs", "A cost quote before every generation and render."),
            ("Private by default", "Your library stays private, and nothing is published without your approval."),
        ],
        "proof": "Stillframe Studio is built and hosted by Karat IT on our own infrastructure. The AI Movie Studio, Marketing Studio and AI Audio workspaces are coming soon.",
        "faqs": [
            ("Is Stillframe live?", "It's in early access. Some tools are marked as coming soon, and the site shows exactly what is ready."),
            ("Who owns what I create?", "Your generations are saved to your private library for you to download, edit and publish."),
            ("Can you produce content for us?", "Yes. Ask us about managed content packs for your brand."),
        ],
        "related": ["ai-services", "small-business-websites", "marketplace"],
        "cat": "ai", "group": "ai", "product": "stillframe",
    },
    {
        "slug": "web-hosting-vps",
        "icon": "▣",
        "title": "Web Hosting & VPS",
        "short": "Hosting & VPS",
        "summary": "UK web hosting from £1.99/month and VPS from £3/month, through Karat Cloud.",
        "headline": "Web hosting & VPS, built for speed",
        "intro": [
            "Karat Cloud is our UK hosting platform. Launch a website in minutes on managed web hosting, or get a full virtual server with root access.",
            "Every plan runs on NVMe storage with free SSL and simple monthly pricing in GBP. There are no contracts, and you can cancel any time.",
        ],
        "pains": [
            "Slow, oversold shared hosting",
            "Hosting prices that jump after the first year",
            "No root access when you need to run an app or a bot",
            "Support that's hard to reach or offshore",
            "Backups you've never tested",
        ],
        "approach": [
            ("Choose a plan", "Web hosting for websites, or a VPS for full control. Add backups if you want."),
            ("Create your account", "Sign up and pay securely by card with Stripe."),
            ("Manage everything", "Services, invoices and support tickets in one dashboard."),
        ],
        "tiers": [
            ("Web Hosting", "From £1.99/month", ["Starter £1.99: 1 site, 10 GB", "Business £3.99: 10 sites, 50 GB", "Pro £6.99: 50 sites, 100 GB", "Free SSL, email & daily backups", "1-click WordPress"], ("See web hosting", "https://hosting.karatit.com/web-hosting")),
            ("VPS", "From £3/month", ["Nano £3: 1 vCPU, 1 GB RAM", "Small £4: 1 vCPU, 2 GB RAM", "Medium £7: 2 vCPU, 4 GB RAM", "NVMe, dedicated IPv4, full root", "Backups +£1/month"], ("See VPS plans", "https://hosting.karatit.com/vps")),
            ("Managed Hosting", "We run it for you", ["Migration from your current host", "Patching & monitoring", "Performance tuning", "Backup & DR testing"], None),
        ],
        "benefits": [
            ("NVMe storage", "Quick page loads and snappy databases on every plan."),
            ("Full root on VPS", "Install anything: containers, bots, game servers or apps."),
            ("Daily backups", "Included on web hosting, and £1/month on VPS, kept 7 days."),
            ("Secure by default", "Free SSL, firewalled servers and two-factor login."),
            ("Simple billing", "Monthly card billing in GBP, and cancel from your dashboard."),
            ("UK support", "Open a ticket and talk to real engineers in the UK."),
        ],
        "proof": "Karat Cloud runs in the UK data centre Karat IT manages. It's the same infrastructure that hosts the Karat group's own sites and platforms.",
        "faqs": [
            ("What's the difference between web hosting and a VPS?", "Web hosting is managed for you: upload your site and go. A VPS is your own virtual server with root access, so you can install anything."),
            ("Can I upgrade later?", "Yes. You can move to a bigger plan from your dashboard at any time."),
            ("Which operating systems can I use on a VPS?", "Ubuntu and Debian at launch, with more to follow."),
        ],
        "related": ["data-centre", "cloud-hosting", "managed-it"],
        "cat": "infra", "group": "infra", "product": "karatcloud",
    },
]

# Menu group, and the platform behind each existing service
for _s in SERVICES:
    if "group" not in _s: _s["group"] = ({"managed-it": "it", "ai-services": "ai", "whatsapp-chatbots": "ai", "whatsapp-ordering": "ai",
                            "marketplace": "digital", "data-centre": "infra", "cloud-hosting": "infra",
                            "cyber-security": "it", "networking": "it", "ecommerce-web": "digital"}[_s["slug"]])
for _slug, _prod in {"whatsapp-chatbots": "growcatch", "whatsapp-ordering": "growcatch", "data-centre": "karatcloud", "cloud-hosting": "karatcloud"}.items():
    next(x for x in SERVICES if x["slug"] == _slug)["product"] = _prod

PHOTO = {"managed-it": "managed-it", "ai-services": "ai", "whatsapp-chatbots": "whatsapp-chatbots", "whatsapp-ordering": "whatsapp-ordering",
         "marketplace": "marketplace", "data-centre": "data-centre", "cloud-hosting": "cloud", "cyber-security": "security",
         "networking": "networking", "ecommerce-web": "ecommerce", "small-business-websites": "small-business",
         "ai-video-studio": "video", "web-hosting-vps": "hosting"}
SITE_SHOT = {"growcatch": "growcatch", "stillframe": "stillframe", "karatcloud": "karatcloud"}


def photo(name, r, cls="", alt=""):
    return f'<img class="{cls}" src="{r}assets/img/photos/{name}.webp" alt="{e(alt)}" loading="lazy" decoding="async">'


def hero_bg(name, r):
    return f' style="background-image: linear-gradient(90deg, rgba(2,6,23,.96) 0%, rgba(2,6,23,.82) 45%, rgba(2,6,23,.45) 100%), url(\'{r}assets/img/photos/{name}.webp\')"'


def browser(shot, r, url):
    host = url.split("//")[1].rstrip("/")
    return (f'<div class="browser"><div class="browser__bar"><i></i><i></i><i></i><span>{e(host)}</span></div>'
            f'<img src="{r}assets/img/sites/{shot}.webp" alt="Screenshot of {e(host)}" loading="lazy" decoding="async"></div>')

BY_SLUG = {s["slug"]: s for s in SERVICES}
e = html.escape


# ---------------------------------------------------------------- layout
def header(r):
    cols = ""
    for g, label in GROUPS:
        links = "".join(
            f'<a href="{r}services/{x["slug"]}.html"><b>{e(x["title"])}</b><small>{e(x["summary"])}</small></a>'
            for x in SERVICES if x["group"] == g
        )
        cols += f'<div class="mega__col"><h5>{e(label)}</h5>{links}</div>'
    prods = "".join(
        f'<a href="{x["url"]}" target="_blank" rel="noopener" class="mega__prod">'
        f'<b>{e(x["name"])} <em class="pill{" pill--live" if x["status"] == "Live" else ""}">{e(x["status"])}</em></b>'
        f'<small>{e(x["tag"])}</small></a>'
        for x in PRODUCTS
    )
    group = "".join(
        f'<a href="{u}"{" target=_blank rel=noopener" if u.startswith("http") else ""}><b>{n}</b><small>{d}</small></a>'
        for n, d, u in [
            ("RC Shopper", "RC drift cars & parts, UK", "https://rcshopper.com/"),
            ("RC Kitout", "Worldwide RC hobby store", "https://rckitout.com/"),
            ("BIM Drawings", "BIM modelling & drawings", f"{r}index.html#bim"),
            ("Karat Racing", "Junior single-seater motorsport", "https://karatracing.com/"),
        ]
    )
    return f"""<!-- HEADER -->
<div class="topbar">
  <div class="container topbar__inner">
    <span>Parent company of the Karat group · IT · AI · Hosting · WhatsApp</span>
    <nav aria-label="Utility">
      <a href="tel:{PHONE_TEL}">{PHONE}</a>
      <a href="{r}contact.html#support">Support</a>
      <a href="https://hosting.karatit.com/login" target="_blank" rel="noopener">Client login</a>
    </nav>
  </div>
</div>
<header class="header" id="top">
  <div class="container header__inner">
    <a class="brand" href="{r}index.html" aria-label="Karat IT home">
      <img src="{r}assets/img/karat-logo.jpg" alt="" width="44" height="44">
      <span>KARAT<b>IT</b></span>
    </a>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="nav">
      <span></span><span></span><span></span>
    </button>
    <nav class="nav" id="nav" aria-label="Main">
      <div class="has-menu has-menu--wide">
        <a href="{r}services/index.html" class="has-menu__link" aria-haspopup="true" aria-expanded="false">Solutions <span aria-hidden="true">▾</span></a>
        <div class="mega mega--wide">{cols}<a class="mega__all" href="{r}services/index.html">View all solutions →</a></div>
      </div>
      <div class="has-menu">
        <a href="{r}index.html#platforms" class="has-menu__link" aria-haspopup="true" aria-expanded="false">Products <span aria-hidden="true">▾</span></a>
        <div class="mega mega--narrow">{prods}<a class="mega__all" href="{r}index.html#platforms">About our platforms →</a></div>
      </div>
      <div class="has-menu">
        <a href="{r}index.html#group" class="has-menu__link" aria-haspopup="true" aria-expanded="false">Karat Group <span aria-hidden="true">▾</span></a>
        <div class="mega mega--narrow">{group}<a class="mega__all" href="{r}index.html#group">About the group →</a></div>
      </div>
      <a href="{r}contact.html">Contact</a>
      <a href="{r}contact.html?topic=Quote%20request" class="btn btn--gold btn--sm">Get a quote</a>
    </nav>
  </div>
</header>
<!-- /HEADER -->"""


def footer(r):
    svc = "".join(f'<a href="{r}services/{s["slug"]}.html">{e(s["short"])}</a>' for s in SERVICES)
    return f"""<!-- FOOTER -->
<footer class="footer">
  <div class="container footer__inner">
    <div>
      <a class="brand" href="{r}index.html"><img src="{r}assets/img/karat-logo.jpg" alt="" width="40" height="40"><span>KARAT<b>IT</b></span></a>
      <p>The parent technology company of the Karat group, running IT, AI and digital platforms for our own brands and for clients.</p>
      <address class="footer__contact">{", ".join(ADDRESS_LINES[:3])}<br><a href="tel:{PHONE_TEL}">{PHONE}</a> · <a href="mailto:{SUPPORT}">{SUPPORT}</a></address>
    </div>
    <div><h4>Services</h4>{svc}</div>
    <div><h4>Products</h4>{"".join(f'<a href="{x["url"]}" target="_blank" rel="noopener">{e(x["name"])}</a>' for x in PRODUCTS)}</div>
    <div><h4>Our brands</h4><a href="https://rcshopper.com/" target="_blank" rel="noopener">RC Shopper</a><a href="https://rckitout.com/" target="_blank" rel="noopener">RC Kitout</a><a href="{r}index.html#bim">BIM Drawings</a><a href="https://karatracing.com/" target="_blank" rel="noopener">Karat Racing</a></div>
    <div><h4>Company</h4><a href="{r}index.html#group">About the group</a><a href="{r}contact.html">Contact</a><a href="{r}contact.html#support">Support</a><a href="#">Privacy</a><a href="#">Terms</a></div>
  </div>
  <div class="container footer__legal">© <span id="year">2026</span> Karat IT. All rights reserved. · Company reg. no. [TBC] · VAT [TBC]</div>
</footer>
<!-- /FOOTER -->"""


def page(title, desc, body, r):
    return f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)} | Karat IT</title>
  <meta name="description" content="{e(desc)}">
  <link rel="icon" href="{r}assets/img/favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Rajdhani:wght@500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{asset_url('assets/css/style.css', r)}">
</head>
<body>
{header(r)}
<main>
{body}
</main>
{footer(r)}
<script src="{asset_url('assets/js/main.js', r)}"></script>
</body>
</html>
"""


def topic_options(selected=None):
    topics = ["Quote request"] + [s["title"] for s in SERVICES] + ["BIM Drawings", "Free Security Assessment", "Existing customer support", "Partnerships", "Careers", "Other"]
    return "".join(f'<option{" selected" if t == selected else ""}>{e(t)}</option>' for t in topics)


def enquiry_form(selected=None, title="Send us an enquiry"):
    return f"""<form class="form" id="contact-form">
      <h3 class="form__full">{e(title)}</h3>
      <label>Name *<input name="name" required autocomplete="name"></label>
      <label>Email *<input type="email" name="email" required autocomplete="email"></label>
      <label>Phone<input type="tel" name="phone" autocomplete="tel"></label>
      <label>Company<input name="company" autocomplete="organization"></label>
      <label class="form__full">Enquiry type
        <select name="topic">{topic_options(selected)}</select>
      </label>
      <label class="form__full">How can we help? *<textarea name="message" rows="5" required></textarea></label>
      <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <label class="form__check form__full"><input type="checkbox" name="consent" required> I agree to Karat IT contacting me about this enquiry. See our <a href="#">privacy policy</a>.</label>
      <button class="btn btn--gold form__full" type="submit">Send enquiry</button>
      <p class="form__msg form__full" role="status" aria-live="polite"></p>
    </form>"""


def service_page(s):
    r = "../"
    intro = "".join(f"<p>{e(p)}</p>" for p in s["intro"])
    pains = "".join(f"<li>{e(p)}</li>" for p in s["pains"])
    steps = "".join(
        f'<li><span>0{i}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (t, d) in enumerate(s["approach"], 1)
    )
    def tier_btn(i, link):
        cls = "btn--gold" if i == 1 else "btn--ghost"
        if link:
            return f'<a class="btn {cls}" href="{link[1]}" target="_blank" rel="noopener">{e(link[0])} ↗</a>'
        return f'<a class="btn {cls}" href="{r}contact.html?topic={e(s["title"])}">Get a quote</a>'
    tiers = "".join(
        f'<article class="tier{" tier--featured" if i == 1 else ""}">'
        f'{"<span class=tier__badge>Most popular</span>" if i == 1 and not s.get("product") else ""}'
        f'<h3>{e(t[0])}</h3><p class="tier__sub">{e(t[1])}</p><ul class="ticks">'
        + "".join(f"<li>{e(f)}</li>" for f in t[2])
        + "</ul>" + tier_btn(i, t[3] if len(t) > 3 else None) + "</article>"
        for i, t in enumerate(s["tiers"])
    )
    prod = PRODUCT.get(s.get("product"))
    prod_band = ""
    if prod:
        prod_band = f"""
<section class="prodband">
  <div class="container prodband__inner">
    <div><p class="eyebrow">Powered by a Karat IT platform <em class="pill{" pill--live" if prod["status"] == "Live" else ""}">{e(prod["status"])}</em></p>
    <h3>{e(prod["name"])}: {e(prod["tag"])}</h3><p>{e(prod["summary"])}</p><p class="prodband__price">{e(prod["price"])}</p>
    <a class="btn btn--gold" href="{prod["url"]}" target="_blank" rel="noopener">Visit {e(prod["name"])} ↗</a></div>
    <a class="prodband__shot" href="{prod["url"]}" target="_blank" rel="noopener" aria-label="Visit {e(prod["name"])}">{browser(SITE_SHOT[prod["key"]], r, prod["url"])}</a>
  </div>
</section>"""
    benefits = "".join(
        f'<article class="card"><div class="card__icon">{s["icon"]}</div><h3>{e(t)}</h3><p>{e(d)}</p></article>'
        for t, d in s["benefits"]
    )
    faqs = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in s["faqs"])
    related = "".join(
        f'<a class="card card--img" href="{BY_SLUG[x]["slug"]}.html">{photo(PHOTO[x], r, "card__img")}<div class="card__icon">{BY_SLUG[x]["icon"]}</div>'
        f'<h3>{e(BY_SLUG[x]["title"])}</h3><p>{e(BY_SLUG[x]["summary"])}</p><span class="link">Learn more →</span></a>'
        for x in s["related"]
    )
    body = f"""
<section class="page-hero"{hero_bg(PHOTO[s["slug"]], r)}>
  <div class="container">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{r}index.html">Home</a> / <a href="index.html">Services</a> / <span>{e(s["title"])}</span></nav>
    <p class="eyebrow">{e(s["title"])}</p>
    <h1>{e(s["headline"])}</h1>
    <p class="lead">{e(s["summary"])}</p>
    <div class="hero__cta"><a class="btn btn--gold" href="{r}contact.html?topic={e(s["title"])}">Speak to our team</a>{f'<a class="btn btn--ghost" href="{prod["url"]}" target="_blank" rel="noopener">Visit {e(prod["name"])} ↗</a>' if prod else '<a class="btn btn--ghost" href="#plans">See plans</a>'}</div>
  </div>
</section>
{prod_band}

<section class="section">
  <div class="container split__inner split__inner--top">
    <div class="prose">{intro}<figure class="photo-frame">{photo(PHOTO[s["slug"]], r, alt=s["title"])}</figure></div>
    <div class="panel">
      <h3 class="panel__title">Sound familiar?</h3>
      <ul class="crosses">{pains}</ul>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="container">
    <div class="section__head"><p class="eyebrow">Our approach</p><h2>How we work</h2></div>
    <ol class="priorities priorities--3">{steps}</ol>
  </div>
</section>

<section class="section" id="plans">
  <div class="container">
    <div class="section__head"><p class="eyebrow">Service options</p><h2>Choose the level that fits</h2><p>{"Prices are from the live " + e(prod["name"]) + " site and may change. Need something bespoke? Talk to us." if s.get("product") in ("growcatch", "karatcloud", "stillframe") and any(len(t) > 3 and t[3] for t in s["tiers"]) else "Every plan is tailored after a free discovery call. Pricing is fixed and agreed up front."}</p></div>
    <div class="tiers">{tiers}</div>
  </div>
</section>

<section class="section section--alt">
  <div class="container">
    <div class="section__head"><p class="eyebrow">What's included</p><h2>Capabilities</h2></div>
    <div class="cards">{benefits}</div>
  </div>
</section>

<section class="proof">
  <div class="container proof__inner">
    <img src="{r}assets/img/karat-logo.jpg" alt="" width="72" height="72">
    <div><p class="eyebrow">{"Built by Karat IT" if s.get("product") and s["slug"] in ("small-business-websites", "ai-video-studio", "web-hosting-vps") else "Proven on our own brands"}</p><p class="proof__text">{e(s["proof"])}</p></div>
    <a class="btn btn--ghost" href="{r}index.html#portfolio">See our brands</a>
  </div>
</section>

<section class="section">
  <div class="container faq">
    <div class="section__head"><p class="eyebrow">FAQs</p><h2>Common questions</h2></div>
    <div class="faq__list">{faqs}</div>
  </div>
</section>

<section class="section section--alt">
  <div class="container">
    <div class="section__head"><p class="eyebrow">Related services</p><h2>You may also need</h2></div>
    <div class="cards cards--3">{related}</div>
  </div>
</section>

<section class="cta-band">
  <div class="container cta-band__inner">
    <div><h2>Ready to talk about {e(s["short"] if s["short"].startswith(("AI", "WhatsApp")) else s["short"].lower())}?</h2><p>Book a free, no-obligation discovery call with a Karat IT engineer.</p></div>
    <a class="btn btn--gold" href="{r}contact.html?topic={e(s["title"])}">Speak to our team</a>
  </div>
</section>
"""
    return page(s["title"], s["summary"], body, r)


def services_index():
    r = "../"
    card = lambda s: (f'<a class="card card--img" href="{s["slug"]}.html">{photo(PHOTO[s["slug"]], r, "card__img")}<div class="card__icon">{s["icon"]}</div><h3>{e(s["title"])}</h3>'
                      f'<p>{e(s["summary"])}</p><span class="link">Learn more →</span></a>')
    cards = "".join(
        f'<div class="svc-group"><h2>{e(label)}</h2><div class="cards cards--3">{"".join(card(x) for x in SERVICES if x["group"] == g)}</div></div>'
        for g, label in GROUPS
    )
    prods = "".join(
        f'<a class="card prod-card" href="{x["url"]}" target="_blank" rel="noopener">{browser(SITE_SHOT[x["key"]], r, x["url"])}<em class="pill{" pill--live" if x["status"] == "Live" else ""}">{e(x["status"])}</em>'
        f'<h3>{e(x["name"])}</h3><p class="prod-card__tag">{e(x["tag"])}</p><p>{e(x["summary"])}</p><p class="prodband__price">{e(x["price"])}</p><span class="link">Visit {e(x["name"])} ↗</span></a>'
        for x in PRODUCTS
    )
    body = f"""
<section class="page-hero"{hero_bg("office", r)}>
  <div class="container">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{r}index.html">Home</a> / <span>Services</span></nav>
    <p class="eyebrow">Solutions &amp; Services</p>
    <h1>Everything your business runs on</h1>
    <p class="lead">AI and automation, websites and commerce, hosting and infrastructure, and IT and security, from one accountable partner and its own platforms.</p>
  </div>
</section>
<section class="section">
  <div class="container">{cards}</div>
</section>
<section class="section section--alt">
  <div class="container"><div class="section__head"><p class="eyebrow">Our products</p><h2>Platforms you can sign up to today</h2></div><div class="cards cards--3">{prods}</div></div>
</section>
<section class="cta-band">
  <div class="container cta-band__inner">
    <div><h2>Not sure where to start?</h2><p>Tell us your challenge and we'll recommend the right mix.</p></div>
    <a class="btn btn--gold" href="{r}contact.html">Contact us</a>
  </div>
</section>
"""
    return page("Services", "Karat IT services: managed IT, AI, data centre, cloud, cyber security, networking and e-commerce.", body, r)


def contact_page():
    r = ""
    body = f"""
<section class="page-hero"{hero_bg("handshake", r)}>
  <div class="container">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span>Contact us</span></nav>
    <p class="eyebrow">Contact us</p>
    <h1>Let's talk about your <span class="gold-text">technology.</span></h1>
    <p class="lead">Whether you're planning a project, need support or just have a question, the right person at Karat IT will get back to you within one working day.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="routes">
      <article class="route">
        <div class="card__icon">◆</div>
        <h3>New business &amp; sales</h3>
        <p>Talk to us about managed IT, AI, data centre, cloud or e-commerce projects.</p>
        <a class="link" href="mailto:{SALES}">{SALES}</a>
        <p class="route__meta">Mon–Fri, 9:00–17:30 (UK)</p>
      </article>
      <article class="route" id="support">
        <div class="card__icon">●</div>
        <h3>Existing customer support</h3>
        <p>Raise a ticket with our service desk. Managed customers with 24/7 cover should use their priority line.</p>
        <a class="link" href="mailto:{SUPPORT}">{SUPPORT}</a>
        <p class="route__meta">Service desk: Mon–Fri, 8:00–18:00 · 24/7 for P1 incidents on eligible plans</p>
      </article>
      <article class="route">
        <div class="card__icon">▲</div>
        <h3>Free security assessment</h3>
        <p>Get a no-obligation review of your security posture and a prioritised action plan.</p>
        <a class="link" href="contact.html?topic=Free%20Security%20Assessment#contact-form">Request an assessment →</a>
        <p class="route__meta">Report delivered within 10 working days</p>
      </article>
      <article class="route">
        <div class="card__icon">■</div>
        <h3>Partners, press &amp; careers</h3>
        <p>Vendors, media enquiries and people who'd like to join the team.</p>
        <a class="link" href="contact.html?topic=Partnerships#contact-form">Get in touch →</a>
        <p class="route__meta">We reply to all genuine enquiries</p>
      </article>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="container split__inner split__inner--top">
    <div>
      <p class="eyebrow">Enquiry form</p>
      <h2>Tell us what you need</h2>
      <p class="muted">Share a little about your organisation and what you're trying to achieve. The more detail you give, the more useful our first conversation will be.</p>
      <ul class="ticks">
        <li>Reply within one working day</li>
        <li>Free discovery call with an engineer, not a salesperson</li>
        <li>Fixed, transparent quote</li>
      </ul>
      <div class="office">
        <figure class="office__img">{photo("team", r, alt="The Karat IT team at work")}</figure>
        <h3>Karat IT</h3>
        <address>{"<br>".join(ADDRESS_LINES)}</address>
        <p><b>Phone:</b> <a href="tel:{PHONE_TEL}">{PHONE}</a><br><b>Email:</b> <a href="mailto:{SALES}">{SALES}</a></p>
      </div>
    </div>
    {enquiry_form()}
  </div>
</section>

<section class="section">
  <div class="container faq">
    <div class="section__head"><p class="eyebrow">Before you get in touch</p><h2>Quick answers</h2></div>
    <div class="faq__list">
      <details><summary>How quickly will you respond?</summary><p>We aim to reply to all enquiries within one working day. Support tickets are handled according to the priority and SLA on your plan.</p></details>
      <details><summary>Do you work with small businesses?</summary><p>Yes. We work with organisations from a handful of users to multi-site businesses, and our plans scale with you.</p></details>
      <details><summary>Which areas do you cover?</summary><p>We support clients remotely across the UK, with on-site services available by arrangement.</p></details>
      <details><summary>I'm an existing customer. How do I log a ticket?</summary><p>Email <a href="mailto:{SUPPORT}">{SUPPORT}</a>. A ticket is created automatically and you'll receive a reference number.</p></details>
    </div>
  </div>
</section>
"""
    return page("Contact us", "Contact Karat IT for sales, support, a free security assessment, partnerships or careers.", body, r)


def main():
    (ROOT / "services").mkdir(exist_ok=True)
    for s in SERVICES:
        (ROOT / "services" / f"{s['slug']}.html").write_text(service_page(s))
    (ROOT / "services" / "index.html").write_text(services_index())
    (ROOT / "contact.html").write_text(contact_page())

    # Keep homepage header/footer in sync
    idx = ROOT / "index.html"
    src = idx.read_text()
    src = re.sub(r"<!-- HEADER -->.*?<!-- /HEADER -->", lambda _: header(""), src, flags=re.S)
    src = re.sub(r"<!-- FOOTER -->.*?<!-- /FOOTER -->", lambda _: footer(""), src, flags=re.S)
    for rel in VERSIONED_ASSETS:
        src = re.sub(rf'(?<=")({re.escape(rel)})(\?v=[0-9a-f]+)?(?=")', lambda _, rel=rel: asset_url(rel), src)
    idx.write_text(src)
    print(f"Built {len(SERVICES)} service pages, services/index.html and contact.html")


if __name__ == "__main__":
    main()
