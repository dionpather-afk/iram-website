#!/usr/bin/env python3
"""Builds the static IRAM site pages from shared header/footer.
Run:  python3 build.py   (writes the .html files next to this script)"""
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "Institute for Responsible Artisanal Mining"
PHONE1, PHONE1_INTL = "068 025 8804", "+27680258804"
PHONE2, PHONE2_INTL = "073 707 9254", "+27737079254"
EMAIL = "info@iram.org.za"
WA = "https://wa.me/27680258804"

NAV = [("index.html", "Home"), ("about.html", "About"), ("our-work.html", "Our Work"),
       ("news.html", "News"), ("get-involved.html", "Get Involved"), ("contact.html", "Contact")]

ICON = {
 "shield": '<svg viewBox="0 0 24 24"><path d="M12 2l8 3v6c0 5-3.4 9.4-8 11-4.6-1.6-8-6-8-11V5z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg>',
 "drop": '<svg viewBox="0 0 24 24"><path d="M12 2.5S5 10 5 14.5a7 7 0 0014 0C19 10 12 2.5 12 2.5z"/><path d="M12 18a3.5 3.5 0 01-3.5-3.5"/></svg>',
 "people": '<svg viewBox="0 0 24 24"><circle cx="12" cy="7" r="3"/><circle cx="5" cy="9" r="2.2"/><circle cx="19" cy="9" r="2.2"/><path d="M6.5 20v-1.5a5.5 5.5 0 0111 0V20"/><path d="M1.5 19v-1a3.5 3.5 0 015-3.2M22.5 19v-1a3.5 3.5 0 00-5-3.2"/></svg>',
 "leaf": '<svg viewBox="0 0 24 24"><path d="M4 20c0-9 6-15 16-16 0 10-6 16-15 16"/><path d="M4 20l8-8"/></svg>',
 "scale": '<svg viewBox="0 0 24 24"><path d="M12 3v18M5 21h14M4 7h16"/><path d="M4 7l-3 7a3.5 3.5 0 006 0zM20 7l-3 7a3.5 3.5 0 006 0z"/></svg>',
 "book": '<svg viewBox="0 0 24 24"><path d="M4 4h6a3 3 0 013 3v13a2 2 0 00-2-2H4zM20 4h-6a3 3 0 00-3 3v13a2 2 0 012-2h7z"/></svg>',
 "handshake": '<svg viewBox="0 0 24 24"><path d="M2 12l4-4 4 2 3-2 3 1 4 3"/><path d="M6 8l-4 4 6 6 2-1 2 2 2-1 2 1 4-5"/><path d="M10 13l2 2M12 11l3 3"/></svg>',
 "phone": '<svg viewBox="0 0 24 24"><path d="M5 3h4l2 5-3 2a12 12 0 006 6l2-3 5 2v4a2 2 0 01-2 2A17 17 0 013 5a2 2 0 012-2z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
 "pin": '<svg viewBox="0 0 24 24"><path d="M12 22s7-7.2 7-12.5A7 7 0 005 9.5C5 14.8 12 22 12 22z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 "chat": '<svg viewBox="0 0 24 24"><path d="M21 12a8.5 8.5 0 01-12.6 7.4L3 21l1.6-5.2A8.5 8.5 0 1121 12z"/></svg>',
}
WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3a13 13 0 00-11.2 19.6L3 29l6.6-1.7A13 13 0 1016 3zm0 23.6a10.6 10.6 0 01-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1116 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 01-4.3-3.7c-.3-.6.3-.5.9-1.7a.6.6 0 000-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 00-.9.4 3.6 3.6 0 00-1.1 2.7 6.3 6.3 0 001.3 3.3 14.4 14.4 0 005.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 002.1-1.5 2.7 2.7 0 00.2-1.5c-.1-.2-.3-.3-.6-.4z"/></svg>'


def header(active):
    items = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <nav class="nav container" aria-label="Main">
    <a class="brand" href="index.html">
      <img src="assets/iram-emblem.webp" alt="IRAM emblem" width="52" height="52">
      <div><strong>IRAM</strong><span>Institute for Responsible Artisanal Mining</span></div>
    </a>
    <button class="menu-btn" aria-label="Open menu" aria-expanded="false">&#9776;</button>
    <ul class="nav-links">{items}<li><a class="btn btn-gold btn-sm" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></li></ul>
  </nav>
</header>'''


FOOTER = f'''<footer class="site-footer">
  <div class="container footer-grid">
    <div>
      <a class="brand" href="index.html"><img src="assets/iram-emblem.webp" alt="" width="52" height="52"><div><strong>IRAM</strong><span>Institute for Responsible Artisanal Mining</span></div></a>
      <p style="margin-top:1rem">Together we can mine responsibly, protect our health, care for our environment and build stronger communities for a better tomorrow.</p>
    </div>
    <div>
      <h3>Explore</h3>
      <ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
    </div>
    <div>
      <h3>Contact</h3>
      <ul>
        <li><a href="tel:{PHONE1_INTL}">{PHONE1}</a></li>
        <li><a href="tel:{PHONE2_INTL}">{PHONE2}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>Virginia, Free State, South Africa</li>
      </ul>
    </div>
  </div>
  <div class="container footer-bottom">
    <span>&copy; <span id="year">2026</span> Institute for Responsible Artisanal Mining (IRAM). All rights reserved.</span>
    <span>Website by <a href="https://talentlearnconsult.com" target="_blank" rel="noopener">TLC – Talent Learn Consult</a></span>
  </div>
</footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="Chat with IRAM on WhatsApp">{WA_SVG}</a>
<script src="js/main.js?v=3"></script>'''


def page(fname, title, desc, body):
    html = f'''<!DOCTYPE html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="assets/iram-emblem.webp">
<link rel="icon" href="assets/iram-emblem.webp" type="image/webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v=3">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"NGO","name":"{SITE}","alternateName":"IRAM","email":"{EMAIL}","telephone":["{PHONE1_INTL}","{PHONE2_INTL}"],"address":{{"@type":"PostalAddress","addressLocality":"Virginia","addressRegion":"Free State","addressCountry":"ZA"}},"logo":"assets/iram-emblem.webp"}}</script>
</head>
<body>
{header(fname)}
<main id="main">
{body}
</main>
{FOOTER}
</body>
</html>
'''
    (ROOT / fname).write_text(html, encoding="utf-8")


def card(icon, title, text):
    return f'<article class="card"><div class="icon">{ICON[icon]}</div><h3>{title}</h3><p>{text}</p></article>'


CTA = f'''<section class="cta-band">
  <div class="container">
    <span class="eyebrow">Work with us</span>
    <h2>Let's build a safer, fairer future for artisanal miners</h2>
    <p class="center" style="max-width:38em">Whether you are a miner, a co-operative, a community leader, a funder or a partner organisation, we would like to hear from you.</p>
    <div class="hero-actions">
      <a class="btn btn-gold" href="contact.html">Get in touch</a>
      <a class="btn btn-outline" href="{WA}" target="_blank" rel="noopener">WhatsApp {PHONE1}</a>
    </div>
  </div>
</section>'''

# ---------------- HOME ----------------
page("index.html",
     "IRAM | Institute for Responsible Artisanal Mining – Virginia, Free State",
     "IRAM promotes safer gold recovery, mercury reduction and community support for artisanal miners in South Africa. Based in Virginia, Free State.",
     f'''<section class="hero">
  <div class="container hero-grid">
    <div>
      <span class="eyebrow">Virginia · Free State · South Africa</span>
      <h1>Together we can mine <em>responsibly</em></h1>
      <p class="lead">The Institute for Responsible Artisanal Mining (IRAM) works alongside artisanal miners and their communities to protect our health, care for our environment and build stronger communities for a better tomorrow.</p>
      <div class="hero-actions">
        <a class="btn btn-gold" href="our-work.html">See our work</a>
        <a class="btn btn-outline" href="get-involved.html">Get involved</a>
      </div>
    </div>
    <img class="hero-emblem" src="assets/iram-emblem.webp" alt="IRAM emblem: an artisanal miner panning for gold at sunset" width="380" height="380">
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">What we focus on</span>
      <h2>Three commitments to miners and communities</h2>
    </div>
    <div class="pillars">
      {card("shield", "Safer gold recovery methods", "Promoting practical, safer ways to recover gold that protect the people doing the work and those living around mining sites.")}
      {card("drop", "Mercury reduction", "Helping miners move away from mercury, in line with the Minamata Convention on Mercury – a global treaty to protect people and the environment.")}
      {card("people", "Community support", "Standing with mining communities through awareness, training and a stronger, united voice.")}
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container split">
    <figure class="photo"><img src="assets/field-day.webp" alt="IRAM team members and miners in safety vests and hard hats at a field site" loading="lazy" width="680" height="468"><figcaption>IRAM in the field with miners and partners.</figcaption></figure>
    <div>
      <span class="eyebrow">Who we are</span>
      <h2>Responsible mining starts on the ground</h2>
      <p>Artisanal mining is a livelihood for many families in South Africa. IRAM believes that livelihood can be safer, cleaner and recognised – when miners, communities, government and partners work together.</p>
      <ul class="tick-list">
        <li>Practical safety and health awareness</li>
        <li>Cleaner, mercury-free gold processing</li>
        <li>Care for land, water and the environment</li>
        <li>A clear path towards legal, formal mining</li>
      </ul>
      <a class="btn btn-outline" href="about.html">About IRAM</a>
    </div>
  </div>
</section>

<section class="quote-band">
  <div class="container">
    <blockquote>"See us as <span>people</span> before you see us as criminals."</blockquote>
    <p style="color:#e3f1e5;margin-top:1rem;margin-bottom:0">From the joint statement by NAAM, IRAM, FERM and MACUA, November 2026</p>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">In the news</span>
      <h2>National Artisanal Miners Lekgotla</h2>
      <p>In November 2026 IRAM co-organised the National Artisanal Miners Lekgotla in Johannesburg with the National Association of Artisanal Miners (NAAM), the Foundation for Environmentally Responsible Mining (FERM) and Mining Affected Communities United in Action (MACUA). Miners, co-operatives and community groups came together to call for legal recognition, clearer permits and formalisation of small-scale mining.</p>
      <a class="btn btn-outline" href="news.html">Read more</a>
    </div>
  </div>
</section>

{CTA}''')

# ---------------- ABOUT ----------------
page("about.html",
     "About IRAM | Institute for Responsible Artisanal Mining",
     "Learn about the Institute for Responsible Artisanal Mining (IRAM), our mission, values and work with artisanal miners in Virginia, Free State.",
     f'''<section class="page-hero">
  <div class="container">
    <span class="eyebrow">About IRAM</span>
    <h1>Mining with dignity, safety and care</h1>
    <p>The Institute for Responsible Artisanal Mining (IRAM) is based in Virginia, in the heart of the Free State goldfields. We work with artisanal miners and their communities to make mining safer, cleaner and more responsible.</p>
  </div>
</section>

<section>
  <div class="container split">
    <div>
      <span class="eyebrow">Our mission</span>
      <h2>Why IRAM exists</h2>
      <p>Many South Africans depend on artisanal mining to feed their families. Too often this work happens without safety support, with harmful chemicals such as mercury, and without a clear legal pathway.</p>
      <p>IRAM exists to change that. We bring miners, communities and partners together to promote safer gold recovery, reduce mercury use, care for the environment and support miners on the road to recognised, legal mining.</p>
    </div>
    <figure class="photo"><img src="assets/iram-tent.webp" alt="IRAM branded gazebo at a community field event" loading="lazy" width="480" height="351"><figcaption>An IRAM community field event.</figcaption></figure>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">What we stand for</span>
      <h2>Our values</h2>
    </div>
    <div class="pillars">
      {card("shield", "Safety first", "Every miner deserves to return home safely. Health and safety come before everything else.")}
      {card("leaf", "Care for the environment", "Land and water belong to future generations. We promote methods that protect them.")}
      {card("handshake", "Working together", "Lasting change happens when miners, communities, government and partners work as one.")}
    </div>
  </div>
</section>

<section>
  <div class="container split">
    <img class="hero-emblem" src="assets/iram-emblem.webp" alt="IRAM emblem" loading="lazy" width="380" height="380" style="width:min(320px,70vw);height:min(320px,70vw)">
    <div>
      <span class="eyebrow">Our emblem</span>
      <h2>Rooted in the work of the miner</h2>
      <p>Our emblem shows an artisanal miner panning for gold at sunset, framed by a golden laurel. It honours the skill and hard work of miners – and the responsible future we are building with them.</p>
      <a class="btn btn-gold" href="our-work.html">See our work</a>
    </div>
  </div>
</section>

{CTA}''')

# ---------------- OUR WORK ----------------
page("our-work.html",
     "Our Work | IRAM – Safer Gold Recovery, Mercury Reduction, Community Support",
     "IRAM's work: safer gold recovery methods, mercury reduction under the Minamata Convention, community support and advocacy for formal artisanal mining.",
     f'''<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Our work</span>
    <h1>Practical help where it matters</h1>
    <p>Our work focuses on the real, everyday needs of artisanal miners and the communities around them.</p>
  </div>
</section>

<section>
  <div class="container split">
    <div>
      <div class="card" style="margin-bottom:1.4rem"><div class="icon">{ICON["shield"]}</div>
        <h3>1. Safer gold recovery methods</h3>
        <p>We promote safer ways of recovering gold – from protective equipment like hard hats, high-visibility vests and masks, to processing methods that reduce harm to miners and their families.</p></div>
      <div class="card"><div class="icon">{ICON["drop"]}</div>
        <h3>2. Mercury reduction (Minamata Convention)</h3>
        <p>Mercury is often used to separate gold, and it can seriously harm people, water and soil. We support miners to reduce and move away from mercury, in line with the Minamata Convention on Mercury.</p></div>
    </div>
    <figure class="photo"><img src="assets/field-day.webp" alt="Miners in protective gear working at a field site" loading="lazy" width="680" height="468"><figcaption>Safety gear and responsible methods in practice.</figcaption></figure>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="pillars">
      {card("people", "3. Community support", "We stand with mining communities through awareness sessions, field days and a strong, united voice for miners.")}
      {card("scale", "4. Advocacy & formalisation", "We work with partner organisations to call for legal recognition, clearer permits and a fair path to formal, small-scale mining.")}
      {card("book", "5. Awareness & training", "We share practical knowledge on health, safety and the environment so miners can make informed choices.")}
    </div>
  </div>
</section>

{CTA}''')

# ---------------- NEWS ----------------
page("news.html",
     "News | IRAM – Institute for Responsible Artisanal Mining",
     "Latest news from IRAM, including the National Artisanal Miners Lekgotla held in Johannesburg in November 2026.",
     f'''<section class="page-hero">
  <div class="container">
    <span class="eyebrow">News</span>
    <h1>Latest from IRAM</h1>
    <p>Updates on our work and the national conversation about artisanal mining.</p>
  </div>
</section>

<section>
  <div class="container stack" style="max-width:860px">
    <article class="card news-card">
      <div class="news-date">24–25<small>Nov 2026</small></div>
      <div>
        <h3>National Artisanal Miners Lekgotla, Johannesburg</h3>
        <p>IRAM was one of the organisations that convened the two-day National Artisanal Miners Lekgotla, together with NAAM, FERM and MACUA. The gathering brought artisanal miners, co-operatives, community organisations and civil society together to push for legal recognition, clearer permitting pathways and the formalisation of small-scale mining.</p>
        <p>Delegates called for a supported route from artisanal work into small-scale enterprises, better access to permits, land, finance and legal markets, and a clear difference in law between livelihood miners and organised criminal syndicates.</p>
        <p class="sources">Reported by <a href="https://thenational.co.za/news/2026-12-02-community-miners-demand-legal-recognition-and-practical-formalisation-reforms/" target="_blank" rel="noopener">The National</a> and <a href="https://www.snl24.com/news/zama-zamas-demand-to-be-heard-20261123/" target="_blank" rel="noopener">Daily Sun</a>.</p>
      </div>
    </article>

    <article class="card news-card">
      <div class="news-date">19<small>Nov 2026</small></div>
      <div>
        <h3>Joint statement: "See us as people before you see us as criminals"</h3>
        <p>In a joint media statement, NAAM, IRAM, FERM and MACUA asked South Africa to reconsider an approach to artisanal mining built on criminalisation and policing, and to create legal pathways for historically excluded communities to take part in the mineral economy.</p>
        <p>The organisations support tackling organised criminal syndicates, while warning against treating all artisanal miners as criminals.</p>
        <p class="sources">Reported by <a href="https://newsnote.co.za/artisanal-miners-to-challenge-governments-crackdown-on-illegal-mining/" target="_blank" rel="noopener">Newsnote</a>.</p>
      </div>
    </article>
  </div>
</section>

{CTA}''')

# ---------------- GET INVOLVED ----------------
page("get-involved.html",
     "Get Involved | IRAM – Partner, Fund or Join",
     "Miners, co-operatives, communities, funders and partners: find out how to work with the Institute for Responsible Artisanal Mining (IRAM).",
     f'''<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Get involved</span>
    <h1>There is a place for you in this work</h1>
    <p>Responsible artisanal mining needs everyone at the table. Here is how you can take part.</p>
  </div>
</section>

<section>
  <div class="container">
    <div class="pillars">
      {card("people", "Miners & co-operatives", "Learn about safer, mercury-free methods and join a growing network of miners working towards recognised, legal mining.")}
      {card("handshake", "Partners & government", "Work with us on field programmes, training and policy that support a fair and formal artisanal mining sector.")}
      {card("leaf", "Funders & sponsors", "Help us reach more miners and communities with safety equipment, training and mercury-reduction programmes.")}
    </div>
    <div class="hero-actions" style="justify-content:center;margin-top:2.5rem">
      <a class="btn btn-gold" href="contact.html">Contact us</a>
      <a class="btn btn-green" href="{WA}" target="_blank" rel="noopener">Chat on WhatsApp</a>
    </div>
  </div>
</section>''')

# ---------------- CONTACT ----------------
page("contact.html",
     "Contact IRAM | Virginia, Free State",
     "Contact the Institute for Responsible Artisanal Mining (IRAM) in Virginia, Free State. Call 068 025 8804 or 073 707 9254, or email info@iram.org.za.",
     f'''<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Contact</span>
    <h1>Talk to IRAM</h1>
    <p>Call, WhatsApp, email or send us a message below. We will get back to you as soon as we can.</p>
  </div>
</section>

<section>
  <div class="container contact-grid">
    <div>
      <div class="contact-item"><div class="icon">{ICON["phone"]}</div><div><strong>Phone</strong><a href="tel:{PHONE1_INTL}">{PHONE1}</a><br><a href="tel:{PHONE2_INTL}">{PHONE2}</a></div></div>
      <div class="contact-item"><div class="icon">{ICON["chat"]}</div><div><strong>WhatsApp</strong><a href="{WA}" target="_blank" rel="noopener">Chat on {PHONE1}</a></div></div>
      <div class="contact-item"><div class="icon">{ICON["mail"]}</div><div><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
      <div class="contact-item"><div class="icon">{ICON["pin"]}</div><div><strong>Where we are</strong><span>Virginia, Free State, South Africa</span></div></div>
      <div class="map-wrap"><iframe title="Map of Virginia, Free State" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=Virginia,%20Free%20State,%20South%20Africa&z=12&output=embed"></iframe></div>
      <a class="btn btn-outline btn-sm" style="margin-top:1rem" href="https://www.google.com/maps/search/?api=1&query=Virginia%2C%20Free%20State%2C%20South%20Africa" target="_blank" rel="noopener">Open in Google Maps</a>
    </div>
    <div class="card">
      <h2 style="font-size:1.6rem">Send us a message</h2>
      <form id="enquiry-form" novalidate>
        <div class="form-row">
          <div><label for="name">Your name *</label><input id="name" name="name" required autocomplete="name"></div>
          <div><label for="phone">Phone *</label><input id="phone" name="phone" type="tel" required autocomplete="tel"></div>
        </div>
        <label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email">
        <label for="type">I am a…</label>
        <select id="type" name="type">
          <option>Miner / co-operative</option><option>Community member</option><option>Partner organisation</option>
          <option>Government / municipality</option><option>Funder / sponsor</option><option>Media</option><option>Other</option>
        </select>
        <label for="message">Message *</label><textarea id="message" name="message" rows="5" required></textarea>
        <div class="hero-actions" style="margin-top:0">
          <button class="btn btn-green" type="submit">Send via WhatsApp</button>
          <button class="btn btn-outline" type="button" id="send-email">Send via email</button>
        </div>
        <p class="form-note" style="margin-top:1rem">Your message opens in WhatsApp or your email app, ready to send. We only use your details to reply to you.</p>
      </form>
    </div>
  </div>
</section>''')

print("Built:", ", ".join(h for h, _ in NAV))
