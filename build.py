#!/usr/bin/env python3
"""Yorkshire Outdoors static-site generator.
Writes header/footer/call-bar consistently across every page so the demo
stays in sync. Run:  python3 build.py
"""
import os, html, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))

# Live site canonical base (Netlify → custom domain)
BASE = "https://www.yorkshire-outdoors.co.uk"

# Hero background image per experience slug
EXP_HERO = {
    "4x4-off-roading":        "assets/images/4x4.jpg",
    "quad-biking":            "assets/images/quad-action.jpg",
    "clay-pigeon-shooting":   "assets/images/clay.jpg",
    "archery":                "assets/images/archery-wide.jpg",
    "axe-throwing":           "assets/images/axe.jpg",
}

# Shared "more to explore" tiles shown at the foot of each experience page
EXPLORE = [
    ("4x4.jpg",     "4×4 Off-Roading",       "experiences/4x4-off-roading.html"),
    ("quad.jpg",    "Quad Biking",           "experiences/quad-biking.html"),
    ("clay.jpg",    "Clay Pigeon Shooting",  "experiences/clay-pigeon-shooting.html"),
    ("archery.jpg", "Archery",               "experiences/archery.html"),
    ("axe.jpg",     "Axe Throwing",          "experiences/axe-throwing.html"),
    ("group.jpg",   "Corporate & Groups",    "corporate.html"),
]

# Every page on the site, for sitemap.xml
SITE_PAGES = [
    "", "experiences/4x4-off-roading.html", "experiences/quad-biking.html",
    "experiences/clay-pigeon-shooting.html", "experiences/archery.html",
    "experiences/axe-throwing.html", "corporate.html", "families.html",
    "hen-stag.html", "about.html", "contact.html", "booking-enquiry.html",
]

def explore_tiles(prefix):
    return "\n      ".join(
        f'<a class="explore-tile" href="{prefix}{href}"><img src="{prefix}assets/images/{img}" '
        f'alt="{label}" loading="lazy"><span>{label}</span></a>'
        for img, label, href in EXPLORE
    )

NAV_ITEMS = """
      <ul>
        <li class="has-sub">
          <a href="{p}#">Experiences</a>
          <span class="nav-group-label">Experiences</span>
          <ul class="sub">
            <li><a href="{p}experiences/4x4-off-roading.html">4×4 Off-Roading</a></li>
            <li><a href="{p}experiences/quad-biking.html">Quad Biking</a></li>
            <li><a href="{p}experiences/clay-pigeon-shooting.html">Clay Pigeon Shooting</a></li>
            <li><a href="{p}experiences/archery.html">Archery</a></li>
            <li><a href="{p}experiences/axe-throwing.html">Axe Throwing</a></li>
          </ul>
        </li>
        <li class="has-sub">
          <a href="{p}#">Corporate</a>
          <span class="nav-group-label">Corporate</span>
          <ul class="sub">
            <li><a href="{p}corporate.html">Corporate &amp; Team Building</a></li>
            <li><a href="{p}corporate.html#pro-training">Pro Training – 4×4 Off Road</a></li>
          </ul>
        </li>
        <li><a href="{p}families.html">Families</a></li>
        <li><a href="{p}hen-stag.html">Hen &amp; Stag</a></li>
        <li><a href="{p}about.html">About</a></li>
        <li><a href="{p}contact.html">Contact</a></li>
      </ul>
      <div class="nav-cta"><a class="btn btn--call" href="{p}booking-enquiry.html">Booking Enquiry</a></div>
"""

def header(p):
    return f"""<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{p}index.html" aria-label="Yorkshire Outdoors home">
      <img class="brand-logo" src="{p}assets/images/logo-white.png" width="604" height="180" alt="Yorkshire Outdoors">
    </a>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="primary-nav">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
    </button>
    <nav class="primary-nav" id="primary-nav" aria-label="Primary">{NAV_ITEMS.format(p=p)}</nav>
  </div>
</header>
<div class="nav-scrim" aria-hidden="true"></div>"""

def footer(p):
    return f"""<footer class="site-footer">
  <div class="footer-banner">
    <img src="{p}assets/images/footer.jpg" alt="A group enjoying a day out in 50 acres of Yorkshire countryside" loading="lazy">
    <div class="footer-banner__text">
      <p class="eyebrow">Your adventure starts here</p>
      <h2>50 acres of Yorkshire countryside</h2>
    </div>
  </div>
  <div class="wrap footer-grid">
    <div>
      <a class="brand" href="{p}index.html" style="margin-bottom:1rem">
        <img class="brand-logo" src="{p}assets/images/logo-white.png" width="604" height="180" alt="Yorkshire Outdoors">
      </a>
      <p style="font-size:0.85rem;max-width:34ch">Open all year round. The UK's leading outdoor adventure experience centre — 4×4 off-road, clay pigeon &amp; quad biking days out.</p>
    </div>
    <div>
      <h4>Visit</h4>
      <div class="contact-line">📍 Felixkirk, Thirsk, North Yorkshire, YO7 2DP</div>
      <div class="contact-line">📞 <a href="tel:01845537766">01845 537 766</a></div>
      <div class="contact-line">✉️ <a href="mailto:action@yorkshire-outdoors.co.uk">action@yorkshire-outdoors.co.uk</a></div>
      <div class="contact-line">🕗 Open 7 days: 08:30 – 17:00</div>
    </div>
    <div>
      <h4>Explore</h4>
      <ul class="foot-links">
        <li><a href="{p}experiences/4x4-off-roading.html">4×4 Off-Roading</a></li>
        <li><a href="{p}experiences/quad-biking.html">Quad Biking</a></li>
        <li><a href="{p}corporate.html">Corporate Days</a></li>
        <li><a href="{p}hen-stag.html">Hen &amp; Stag</a></li>
        <li><a href="{p}contact.html">Contact Us</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap footer-bottom">
    © <span id="yr"></span> Yorkshire-Outdoors, a trading style of Yorkshire Outdoor Adventures Ltd. Reg 15025922 · VAT 445574081.
  </div>
</footer>"""

def callbar(p):
    return f"""<div class="call-bar">
  <a href="tel:01845537766"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M6.62 10.79a15.05 15.05 0 0 0 6.59 6.59l2.2-2.2a1 1 0 0 1 1.02-.24 11.36 11.36 0 0 0 3.57.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1 11.36 11.36 0 0 0 .57 3.57 1 1 0 0 1-.24 1.02z"/></svg> Call to book</a>
  <a href="{p}booking-enquiry.html">Enquire</a>
</div>"""

def page(path, title, desc, body, prefix):
    """prefix = relative path back to root ('' or '../')"""
    doc = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}/{path}">
<meta name="theme-color" content="#2a3319">
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
<link rel="alternate icon" href="{prefix}assets/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Yorkshire Outdoors">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}/{path}">
<meta property="og:image" content="{BASE}/assets/images/clay.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}css/style.css">
</head>
<body>
{header(prefix)}
{body}
{footer(prefix)}
{callbar(prefix)}
<script>document.getElementById('yr').textContent = new Date().getFullYear();</script>
<script src="{prefix}js/main.js"></script>
</body>
</html>"""
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", path)


# ---------- reusable content helpers ----------
def page_hero(eyebrow, h1, p, img, prefix=""):
    """img is a root-relative path, e.g. 'assets/images/4x4.jpg'."""
    return f"""<section class="page-hero">
  <div class="page-hero__media"><img src="{prefix}{img}" alt=""></div>
  <div class="wrap">
    <p class="breadcrumb">{eyebrow}</p>
    <h1>{h1}</h1>
    <p>{p}</p>
  </div>
</section>"""

def final_cta(prefix, line="The quickest way to book is to call us — we'll help you plan the perfect day."):
    return f"""<section class="section section--moss center">
  <div class="wrap reveal">
    <p class="eyebrow">Ready when you are</p>
    <h2 style="font-size:var(--step-3);margin-bottom:1rem">Book your adventure today</h2>
    <p class="lead" style="margin:0 auto 2rem">{line}</p>
    <div class="hero__cta" style="justify-content:center">
      <a class="btn btn--call btn--lg" href="tel:01845537766">Call 01845 537 766</a>
      <a class="btn btn--ghost btn--lg" href="{prefix}booking-enquiry.html">Send an enquiry</a>
    </div>
  </div>
</section>"""

def experience_page(slug, name, h1, hero_p, price, intro_paras, ticks):
    prefix = "../"
    body = page_hero("Experiences", h1, hero_p, EXP_HERO[slug], prefix)
    body += f"""
<section class="section">
  <div class="wrap prose reveal" style="max-width:760px;margin-inline:auto">
    <p class="eyebrow">{name}</p>
    <h2 style="font-size:var(--step-3)">A VIP experience tailored to you</h2>
    {''.join(f'<p>{para}</p>' for para in intro_paras)}
    <ul class="ticks">{''.join(f'<li>{t}</li>' for t in ticks)}</ul>
    <p style="margin-top:1.25rem;font-family:var(--display);font-weight:800;font-size:var(--step-2);color:var(--moss-dark)">Prices from {price}</p>
    <a class="btn btn--call btn--lg" style="margin-top:0.5rem" href="tel:01845537766">Call 01845 537 766 to book</a>
  </div>
</section>
<section class="section section--bone2">
  <div class="wrap">
    <div class="center" style="margin-bottom:2rem"><p class="eyebrow">More to explore</p><h2 style="font-size:var(--step-2)">Make a day of it</h2></div>
    <div class="explore-grid reveal">
      {explore_tiles(prefix)}
    </div>
  </div>
</section>
{final_cta(prefix)}"""
    page(f"experiences/{slug}.html", f"{name} | Yorkshire Outdoors", hero_p, body, prefix)


# ---------- EXPERIENCE PAGES ----------
experience_page(
    "4x4-off-roading", "4×4 Off-Roading",
    "4×4 Off-Road Driving",
    "Take the wheel of our iconic Land Rover Defender 110 across a purpose-built course. To be enjoyed by all — ages 10 and up.",
    "£159",
    ["Prepare for the ultimate off-road adventure. Behind the wheel of our powerful 4×4 vehicles you'll take on our purpose-built, multi-level course — hill climbs, steep descents, muddy tracks and water obstacles.",
     "A skilled, personable instructor is by your side every step of the way, building your confidence, control and the art of 4×4 driving.",
     "The course was voted 'Best Track Experience' in the UK by the Adventure Awards, and more recently 'Best 4×4 Experience' at the Prestige Awards."],
    ["Drive the legendary Land Rover Defender 110", "One-to-one expert instruction", "Multi-level course: climbs, descents, mud &amp; water", "Suitable from age 10 with supervision"],
)
experience_page(
    "quad-biking", "Quad Biking",
    "Quad Biking Adventures",
    "Take on our award-winning course with your own private instructor — built for everyone from first-timers to seasoned pros.",
    "£89",
    ["Navigate a huge, varied course designed for every level of rider. As your confidence grows, your instructor opens up the trail.",
     "Expect inclines, descents, twists, turns and plenty of mud — an unforgettable, mud-splattered experience in the Yorkshire countryside."],
    ["Award-winning purpose-built course", "Private instructor, your group only", "From first-timers to confident riders", "All safety kit provided"],
)
experience_page(
    "clay-pigeon-shooting", "Clay Pigeon Shooting",
    "Clay Pigeon Shooting",
    "Shatter clays mid-air under the guidance of our expert instructors, with world-class one-to-one coaching.",
    "£69",
    ["Whether you're a first-time shooter or a seasoned shot, our clay pigeon experiences deliver precision, excitement and individual coaching.",
     "Multiple trap positions keep things interesting, and our instructors are famous for their patience and good humour. We recommend at least 25 shots to get the best out of it."],
    ["Expert one-to-one coaching", "Multiple trap positions", "Great for novices and experienced shots", "All equipment and safety briefing included"],
)
experience_page(
    "archery", "Archery",
    "Exhilarating Archery",
    "Take aim, draw your bow and feel the rush of hitting your target — the perfect blend of challenge and fun.",
    "£45",
    ["Archery tests your focus, precision and skill. Our instructors guide you from your first arrow to consistently hitting the mark.",
     "Set in the heart of the great outdoors, it's an ideal addition to any group day, hen or stag, or family visit."],
    ["Friendly expert instruction", "All equipment provided", "Perfect for groups and families", "Combine with other activities for a full day"],
)
experience_page(
    "axe-throwing", "Axe Throwing",
    "Axe Throwing",
    "Unleash your inner Viking as you learn the art of the perfect throw. Wildly fun and fiercely competitive.",
    "£45",
    ["Axe throwing combines raw power with precision and skill. Our coaches teach you the technique, then let the competition begin.",
     "It's a brilliant ice-breaker for corporate groups and a guaranteed highlight of any hen or stag celebration."],
    ["Learn proper throwing technique", "Fiercely competitive — great for groups", "Fully supervised and safe", "A favourite for stags, hens &amp; teams"],
)

print("Experience pages done.")


# ---------- CORPORATE ----------
corp_body = page_hero(
    "Corporate", "Corporate Days &amp; Team Building",
    "We specialise in unforgettable corporate experience days designed to engage, motivate and reward your team.",
    "assets/images/team.jpg")
corp_body += """
<section class="section">
  <div class="wrap split reveal">
    <div>
      <p class="eyebrow">Ditch the boardroom</p>
      <h2 style="font-size:var(--step-3)">Experiences they will remember</h2>
      <p style="margin-top:1rem;color:var(--ink-soft)">A corporate day with Yorkshire Outdoors is more than an away day — it's an investment in your team. Step away from the office and reconnect through team-building challenges, motivation and a well-earned day of fun.</p>
      <ul class="ticks" style="margin-top:1.25rem">
        <li>Strengthen communication and collaboration</li>
        <li>Reward your team or boost morale</li>
        <li>Host an inspiring off-site meeting or launch</li>
        <li>Sole use of our clubhouse with high-speed WiFi</li>
        <li>2–200 guests, fully tailored to your goals</li>
      </ul>
      <a class="btn btn--call btn--lg" style="margin-top:1.25rem" href="tel:01845537766">Call 01845 537 766</a>
    </div>
    <div class="split__media">
      <img src="assets/images/group.jpg" alt="A corporate team enjoying an away day at Yorkshire Outdoors" loading="lazy">
    </div>
  </div>
</section>
<section class="section section--bone2">
  <div class="wrap center" style="margin-bottom:2rem"><p class="eyebrow">Trusted by</p><h2 style="font-size:var(--step-2)">Our corporate clients</h2></div>
  <div class="wrap awards reveal">
    <span class="badge">Simpson Associates</span><span class="badge">Portland</span>
    <span class="badge">Altherm</span><span class="badge">McCain</span><span class="badge">Carwow</span>
  </div>
</section>
<section class="section section--moss center">
  <div class="wrap reveal">
    <p class="eyebrow">Something a little more challenging?</p>
    <h2 style="font-size:var(--step-3);margin-bottom:1rem">The infamous YOA Olympics</h2>
    <p class="lead" style="margin:0 auto">Pit your team against each other in the ultimate experience day. Packed with fun, laughter and a few silly moments — building communication, collaboration and problem-solving skills that transfer straight back to the workplace.</p>
  </div>
</section>
<section class="section" id="pro-training">
  <div class="wrap split split--rev reveal">
    <div class="split__media">
      <img src="assets/images/pro-training.jpg" alt="Professional 4x4 driver training" loading="lazy" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'">
      <div class="media-ph" style="display:none">pro-training.jpg</div>
    </div>
    <div>
      <p class="eyebrow">Pro training</p>
      <h2 style="font-size:var(--step-3)">Professional driver training that makes a difference</h2>
      <p style="margin-top:1rem;color:var(--ink-soft)">With decades of hands-on experience in professional driving, we provide practical, high-quality training that equips your team with the skills, knowledge and confidence to operate safely and effectively in any situation.</p>
      <a class="btn btn--moss" style="margin-top:1.25rem" href="booking-enquiry.html">Enquire about pro training</a>
    </div>
  </div>
</section>
""" + final_cta("", "Tell us your goals and group size — we'll design a day that delivers. Call 01845 537 766.")
page("corporate.html", "Corporate Days & Team Building | Yorkshire Outdoors",
     "Multi-award-winning corporate team building and bonding days in North Yorkshire. 2–200 guests, fully tailored. Call 01845 537 766.",
     corp_body, "")


# ---------- FAMILIES ----------
fam_body = page_hero("Families", "Family Experience Days",
    "Lay the foundations for a lifetime of excitement. Quad biking, clay shooting, archery, axe throwing — and even driving a Land Rover under expert supervision.",
    "assets/images/family.jpg")
fam_body += """
<section class="section">
  <div class="wrap split reveal">
    <div>
      <p class="eyebrow">Memories in the making</p>
      <h2 style="font-size:var(--step-3)">A day the whole family will love</h2>
      <p style="margin-top:1rem;color:var(--ink-soft)">Kids can take part in quad biking, clay pigeon shooting, axe throwing and archery — and, with expert supervision, even take the wheel of one of our Land Rovers (age restrictions apply).</p>
      <p style="margin-top:1rem;color:var(--ink-soft)">Every visit is completely private to your group, so the whole family can relax, cheer each other on and get gloriously muddy together.</p>
      <a class="btn btn--call btn--lg" style="margin-top:1.25rem" href="tel:01845537766">Call to plan your day</a>
    </div>
    <div class="split__media">
      <img src="assets/images/family.jpg" alt="A child driving a Land Rover with an instructor" loading="lazy" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'">
      <div class="media-ph" style="display:none">family.jpg</div>
    </div>
  </div>
</section>
<section class="section section--bone2">
  <div class="wrap">
    <div class="center" style="margin-bottom:2.5rem"><p class="eyebrow">Pick your activities</p><h2 style="font-size:var(--step-3)">Great for ages 10+</h2></div>
    <div class="cards cards--3 reveal">
      <article class="card"><div class="card__media"><img src="assets/images/quad.jpg" alt="Junior quad biking with an instructor" loading="lazy"></div><div class="card__body"><h3>Quad Biking</h3><p>Junior-friendly trails with a private instructor.</p><a class="card__link" href="experiences/quad-biking.html">Discover</a></div></article>
      <article class="card"><div class="card__media"><img src="assets/images/family-drive.jpg" alt="A child driving a Land Rover with an instructor" loading="lazy"></div><div class="card__body"><h3>Land Rover Driving</h3><p>Kids drive under close expert supervision.</p><a class="card__link" href="experiences/4x4-off-roading.html">Discover</a></div></article>
      <article class="card"><div class="card__media"><img src="assets/images/archery.jpg" alt="Family archery on the field" loading="lazy"></div><div class="card__body"><h3>Archery</h3><p>Steady aim, big smiles — a family favourite.</p><a class="card__link" href="experiences/archery.html">Discover</a></div></article>
    </div>
  </div>
</section>
""" + final_cta("", "Birthdays, treats and school holidays sorted. Call 01845 537 766 to build your family day.")
page("families.html", "Family Experience Days | Yorkshire Outdoors",
     "Family days out in North Yorkshire — quad biking, archery, clay shooting and Land Rover driving for kids (age 10+). Call 01845 537 766.",
     fam_body, "")


# ---------- HEN & STAG ----------
hs_body = page_hero("Hen &amp; Stag Parties", "Planning a Hen or Stag Party?",
    "Make your pre-wedding celebration truly unforgettable. Combine our activities for maximum fun — set packages or a fully bespoke day.",
    "assets/images/groups.jpg")
hs_body += """
<section class="section">
  <div class="wrap split reveal">
    <div>
      <p class="eyebrow">Completely VIP</p>
      <h2 style="font-size:var(--step-3)">Your group, your day, your way</h2>
      <p style="margin-top:1rem;color:var(--ink-soft)">Every experience is completely VIP — your group is never mixed with other guests. Choose from set packages or work with our team to create a bespoke day tailored to your group.</p>
      <p style="margin-top:1rem;color:var(--ink-soft)">We'll help you plan the perfect celebration and run it from start to finish — with our on-site clubhouse the ideal base for food, drinks and downtime.</p>
      <a class="btn btn--call btn--lg" style="margin-top:1.25rem" href="tel:01845537766">Call 01845 537 766</a>
    </div>
    <div class="split__media">
      <img src="assets/images/groups.jpg" alt="A stag group on the course" loading="lazy" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'">
      <div class="media-ph" style="display:none">groups.jpg</div>
    </div>
  </div>
</section>
<section class="section section--bone2">
  <div class="wrap">
    <div class="center" style="margin-bottom:2.5rem"><p class="eyebrow">Crowd-pleasers</p><h2 style="font-size:var(--step-3)">Popular party combinations</h2></div>
    <div class="cards cards--3 reveal">
      <article class="card"><div class="card__media"><img src="assets/images/clay.jpg" alt="Clay pigeon shooting and quad biking combo" loading="lazy"></div><div class="card__body"><h3>Shoot &amp; Ride</h3><p>Clay pigeon shooting plus quad biking — our most-booked combo.</p><a class="card__link" href="booking-enquiry.html">Enquire</a></div></article>
      <article class="card"><div class="card__media"><img src="assets/images/4x4.jpg" alt="4x4 driving, quads and clays day" loading="lazy"></div><div class="card__body"><h3>The Triple</h3><p>4×4 driving, quads and clays for the full adrenaline day.</p><a class="card__link" href="booking-enquiry.html">Enquire</a></div></article>
      <article class="card"><div class="card__media"><img src="assets/images/group.jpg" alt="A group on a bespoke day out" loading="lazy"></div><div class="card__body"><h3>Bespoke Day</h3><p>Mix any activities and we'll build it around your group.</p><a class="card__link" href="booking-enquiry.html">Enquire</a></div></article>
    </div>
  </div>
</section>
""" + final_cta("", "The local Carpenters Arms is two minutes away for food and rooms. Call 01845 537 766 to plan it all.")
page("hen-stag.html", "Hen & Stag Parties | Yorkshire Outdoors",
     "VIP hen and stag party experiences in North Yorkshire. Quads, 4x4, clays and more — set packages or bespoke. Call 01845 537 766.",
     hs_body, "")


# ---------- ABOUT ----------
about_body = page_hero("About", "About Yorkshire Outdoors",
    "The UK's leading outdoor adventure experience centre — 35+ years of delivering unforgettable days in the Yorkshire countryside.",
    "assets/images/group.jpg")
about_body += """
<section class="section">
  <div class="wrap prose reveal" style="max-width:760px;margin-inline:auto">
    <p class="eyebrow">Our story</p>
    <h2 style="font-size:var(--step-3)">A family-run adventure, built over decades</h2>
    <p>Set across 50 acres of stunning North Yorkshire countryside, Yorkshire Outdoors is a multi-award-winning, family-run centre. Our purpose-built, multi-terrain course delivers astonishing driving experiences — hill climbs, jaw-dropping descents, side slopes, mud and water.</p>
    <p>Run by Neil, Ben and a brilliant team of instructors, every guest is treated like a VIP. We're proud to be rated 4.9 on Google from over 526 reviews, and to have been featured on TV including The Yorkshire Vet and Reuben: Life in the Dales.</p>
    <h2>Plan your visit</h2>
    <p>We're open seven days a week, 08:30–17:00, all year round. You'll find us at Felixkirk, Thirsk, North Yorkshire, YO7 2DP. There's an on-site clubhouse for briefings, food and downtime, and the Carpenters Arms pub is just two minutes away.</p>
    <ul class="ticks">
      <li>Open 7 days a week, all year round</li>
      <li>On-site clubhouse with WiFi and facilities</li>
      <li>Free parking and a warm welcome</li>
      <li>Easy to reach from Thirsk, York and the A19/A1</li>
    </ul>
    <a class="btn btn--call btn--lg" style="margin-top:1rem" href="tel:01845537766">Call 01845 537 766</a>
  </div>
</section>
<section class="section section--moss">
  <div class="wrap"><div class="stats reveal">
    <div class="stat"><strong>35+</strong><span>Years' experience</span></div>
    <div class="stat"><strong>50</strong><span>Acres of course</span></div>
    <div class="stat"><strong>4.9★</strong><span>From 526+ reviews</span></div>
    <div class="stat"><strong>7</strong><span>Days a week</span></div>
  </div></div>
</section>
""" + final_cta("")
page("about.html", "About Us | Yorkshire Outdoors",
     "About Yorkshire Outdoors — a multi-award-winning, family-run outdoor adventure centre in North Yorkshire. Call 01845 537 766.",
     about_body, "")


# ---------- CONTACT ----------
contact_body = page_hero("Contact", "Contact Us",
    "The quickest way to book is to call us. We'll help you plan the perfect day and run it from start to finish.",
    "assets/images/landrover-2.jpg")
contact_body += """
<section class="section">
  <div class="wrap split reveal">
    <div>
      <p class="eyebrow">Get in touch</p>
      <h2 style="font-size:var(--step-3)">Call, email or pop in</h2>
      <div class="prose" style="margin-top:1rem">
        <p><strong>Phone (best for bookings):</strong><br><a href="tel:01845537766" style="color:var(--moss);font-weight:700;font-size:var(--step-2);font-family:var(--display)">01845 537 766</a><br>or 07943 752143</p>
        <p><strong>Email:</strong><br><a href="mailto:action@yorkshire-outdoors.co.uk" style="color:var(--moss)">action@yorkshire-outdoors.co.uk</a></p>
        <p><strong>Address:</strong><br>Felixkirk, Thirsk, North Yorkshire, YO7 2DP</p>
        <p><strong>Opening hours:</strong><br>Open 7 days a week, 08:30 – 17:00</p>
      </div>
      <a class="btn btn--call btn--lg" style="margin-top:0.5rem" href="tel:01845537766">Call now to book</a>
    </div>
    <div class="split__media">
      <iframe title="Map to Yorkshire Outdoors" width="100%" height="380" style="border:0;border-radius:var(--radius);box-shadow:var(--shadow)" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Yorkshire+Outdoors+Felixkirk+Thirsk+YO7+2DP&output=embed"></iframe>
    </div>
  </div>
</section>
""" + final_cta("")
page("contact.html", "Contact Us | Yorkshire Outdoors",
     "Contact Yorkshire Outdoors — call 01845 537 766 to book, or find us at Felixkirk, Thirsk, North Yorkshire, YO7 2DP.",
     contact_body, "")


# ---------- BOOKING ENQUIRY ----------
booking_body = page_hero("Booking Enquiry", "Booking Enquiry",
    "Craving adventure, need more details, or ready to take the leap? Fill in the form — or call us, the fastest way to book.",
    "assets/images/quad-action.jpg")
booking_body += """
<section class="section">
  <div class="wrap form-grid reveal">
    <div class="form-card">
      <p class="eyebrow">Request a booking</p>
      <h2 style="font-size:var(--step-2);margin-bottom:1.25rem">Tell us about your day</h2>
      <form id="booking-form" name="booking" method="POST" data-netlify="true" netlify-honeypot="bot-field" action="/booking-success.html">
        <input type="hidden" name="form-name" value="booking">
        <p class="hp-field"><label>Leave this field empty if you're human: <input name="bot-field"></label></p>
        <div class="field"><label for="name">Your name *</label><input id="name" name="name" required autocomplete="name"></div>
        <div class="field"><label for="email">Your email *</label><input id="email" name="email" type="email" required autocomplete="email"></div>
        <div class="field"><label for="phone">Your telephone *</label><input id="phone" name="phone" type="tel" required autocomplete="tel"></div>
        <div class="field"><label for="activity">Activity</label>
          <select id="activity" name="activity">
            <option>Please choose an option</option>
            <option>4×4 Off-Road</option><option>Quad Biking</option><option>Clay Pigeon Shooting</option>
            <option>Archery</option><option>Axe Throwing</option><option>Experience Package</option>
            <option>Corporate / Team Building</option><option>Hen / Stag Party</option><option>Family Day</option>
          </select>
        </div>
        <div class="field field--row">
          <div><label for="date">Preferred date</label><input id="date" name="date" type="date"></div>
          <div><label for="people">Number of people</label><input id="people" name="people" type="number" min="1"></div>
        </div>
        <div class="field"><label for="msg">Tell us a little about what you're interested in</label><textarea id="msg" name="message"></textarea></div>
        <button class="btn btn--call btn--lg" type="submit" style="width:100%">Send enquiry</button>
        <p class="form-note" id="form-status" role="status" hidden></p>
        <p class="form-note">Prefer to talk? Call <a href="tel:01845537766">01845 537 766</a> or <a href="tel:07943752143">07943 752143</a>, or email <a href="mailto:action@yorkshire-outdoors.co.uk">action@yorkshire-outdoors.co.uk</a>.</p>
      </form>
    </div>
    <div>
      <div class="split__media"><img src="assets/images/4x4.jpg" alt="Land Rover Defender on the off-road course" loading="lazy" style="aspect-ratio:3/4;object-fit:cover"></div>
      <div class="form-card" style="margin-top:1.5rem">
        <h3 style="font-size:var(--step-1);text-transform:uppercase">Fastest way to book</h3>
        <p style="margin-top:0.5rem;color:var(--ink-soft)">Give us a call and we'll check availability and plan your day on the spot.</p>
        <a class="btn btn--call btn--lg" style="width:100%;margin-top:1rem" href="tel:01845537766">Call 01845 537 766</a>
      </div>
    </div>
  </div>
</section>
"""
page("booking-enquiry.html", "Booking Enquiry | Yorkshire Outdoors",
     "Make a booking enquiry with Yorkshire Outdoors, or call 01845 537 766 — the fastest way to book your adventure.",
     booking_body, "")


# ---------- BOOKING SUCCESS (Netlify Forms redirect target) ----------
success_body = page_hero("Booking Enquiry", "Thank you — enquiry received",
    "Thanks for getting in touch. We've received your enquiry and we'll be back to you very soon.",
    "assets/images/group.jpg")
success_body += """
<section class="section center">
  <div class="wrap reveal" style="max-width:640px">
    <p class="eyebrow">What happens next</p>
    <h2 style="font-size:var(--step-3);margin-bottom:1rem">We'll be in touch shortly</h2>
    <p class="lead" style="margin:0 auto 2rem">A member of the team will confirm availability and help you plan the perfect day. In a hurry? Calling is always the fastest way to lock in your date.</p>
    <div class="hero__cta" style="justify-content:center">
      <a class="btn btn--call btn--lg" href="tel:01845537766">Call 01845 537 766</a>
      <a class="btn btn--moss btn--lg" href="index.html">Back to home</a>
    </div>
  </div>
</section>"""
page("booking-success.html", "Thank You | Yorkshire Outdoors",
     "Thanks — your booking enquiry has been received. We'll be in touch shortly. Call 01845 537 766 for the fastest response.",
     success_body, "")


# ---------- SITEMAP ----------
def write_sitemap():
    today = datetime.date.today().isoformat()
    urls = "\n".join(
        f"  <url><loc>{BASE}/{p}</loc><lastmod>{today}</lastmod></url>" for p in SITE_PAGES
    )
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           f"{urls}\n</urlset>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)
    print("wrote sitemap.xml")

write_sitemap()

print("All pages generated.")
