#!/usr/bin/env python3
"""Builds the four TKO Suites location sub-page designs.

Content comes from the live pages (captured Dec 28, 2026 in current-live/).
The header, footer and styles are shared with the new Orlando location page
(~/Documents/tko-orlando-location). Run: python3 build.py
"""
import pathlib, re

ROOT = pathlib.Path(__file__).parent
ORL = pathlib.Path.home() / "Documents/tko-orlando-location/index.html"
src = ORL.read_text()
HEADER = src[src.index('<div class="promo">'):src.index('<!-- ===== END SITE HEADER ===== -->') + 36]
FOOTER = src[src.index('<footer class="site-footer">'):src.index('</footer>') + 9]

P = {  # simple line icons, 24px grid
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "text": '<path d="M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 21l2.1-5.6A8.4 8.4 0 1 1 21 11.5z"/>',
 "wa": '<path d="M20.5 11.7a8.5 8.5 0 0 1-12.6 7.4L3.5 20.5l1.4-4.3a8.5 8.5 0 1 1 15.6-4.5z"/><path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1-1.5-2-1-1 .8a5 5 0 0 1-2.8-2.8l.8-1-1-2z"/>',
 "people": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.4 3.4-5 6.5-5s5.7 1.6 6.5 5M16 4.5a3.5 3.5 0 0 1 0 7M18 15c2 .6 3.2 2.2 3.5 5"/>',
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "sofa": '<path d="M4 11V8a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v3M3 11a2 2 0 0 1 2 2v2h14v-2a2 2 0 1 1 2 2v3H3v-3a2 2 0 0 1 0-4zM6 18v2M18 18v2"/>',
 "train": '<rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M9 21l-2-4M15 21l2-4"/>',
 "car": '<path d="M5 17h14v-5l-2-5H7l-2 5v5zM5 17v2M19 17v2M5 12h14"/>',
 "plane": '<path d="M10.5 13.5 3 11l1.5-1.5 8 1 4-4.5a2 2 0 0 1 3 3L15 13l1 8-1.5 1.5-2.5-7.5-3 3v3L7.5 22 6 18l-4-1.5L3.5 15h3z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "gift": '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7M7.5 8a2.5 2.5 0 0 1 0-5C10 3 12 8 12 8s2-5 4.5-5a2.5 2.5 0 0 1 0 5"/>',
 "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M15 8l2 2"/>',
 "parking": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M10 17V7h3a3 3 0 0 1 0 6h-3"/>',
 "chev": '<path d="M6 9l6 6 6-6"/>',
 "building": '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M10 21v-3h4v3"/>',
 "table": '<rect x="3" y="8" width="18" height="5" rx="1"/><path d="M6 13v7M18 13v7M8 4h8"/>',
}
def ic(n, s=18, w=2):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[n]}</svg>'
ARROW = ic("arrow", 14)

def crumbs(items):
    lis = [f'<li><a href="{h}">{t}</a></li>' for t, h in items[:-1]]
    lis.append(f'<li aria-current="page">{items[-1][0]}</li>')
    return f'<ol class="crumbs" aria-label="Breadcrumb">{"".join(lis)}</ol>'

def hero(img, alt, crumb_items, badge, h1, addr, price_html, chips, ctas):
    chip_html = "".join(f'<li>{ic(i, 15)}{t}</li>' for i, t in chips)
    badge_html = f'<span class="badge">{ic("cal", 14)}{badge}</span>' if badge else ""
    return f'''<section class="hero hero-sub">
  <img class="hero-img" src="images/{img}" alt="{alt}">
  <div class="hero-content wrap">
    {crumbs(crumb_items)}
    {badge_html}
    <h1>{h1}</h1>
    <p class="hero-addr">{ic("pin", 16)}{addr}</p>
    <p class="hero-price">{price_html}</p>
    <ul class="hero-chips">{chip_html}</ul>
    <div class="hero-ctas">{ctas}</div>
  </div>
</section>'''

def offer_band(icon, title, detail, link_text, href, fine=""):
    fine_html = f'<span class="fine">{fine}</span>' if fine else ""
    return f'''<section class="offer-band">
  <div class="wrap offer-inner">
    <span class="offer-icon">{ic(icon, 22)}</span>
    <div class="offer-text"><strong{' class="long"' if len(title) > 16 else ""}>{title}</strong><span>{detail}{fine_html}</span></div>
    <a class="claim" href="{href}">{link_text} {ARROW}</a>
  </div>
</section>'''

def mobile_ctas(primary, primary_href, second, second_href, third=None, third_href=None):
    two = f'<a class="btn btn-outline" href="{second_href}">{second}</a>'
    if third: two += f'<a class="btn btn-outline" href="{third_href}">{third}</a>'
    return f'''<div class="wrap"><div class="cta-block">
  <a class="btn btn-primary" href="{primary_href}">{primary}</a>
  <div class="cta-two">{two}</div>
</div></div>'''

def contact_card(c, extra_top="", tour=True, primary=("Book a tour", "#contact")):
    tour_html = ""
    if tour and c.get("tour"):
        tour_html = f'''<div class="tour-offer"><span class="chip">Tour offer</span><div><strong>Free day pass with your tour</strong><span>{c["tour"]}</span></div></div>'''
    return f'''<aside class="side"><div class="contact-card">
  {extra_top}
  <div class="who"><span class="avatar">{c["initials"]}</span><div><strong>{c["title"]}</strong><span>{c["sub"]}</span></div></div>
  <a class="btn btn-primary btn-block" href="{primary[1]}">{primary[0]} {ARROW}</a>
  <div class="tri">
    <a class="btn btn-outline" href="tel:{c["tel"]}">{ic("phone", 16)}Call</a>
    <a class="btn btn-outline" href="sms:{c["sms"]}">{ic("text", 16)}Text</a>
    <a class="btn btn-outline" href="https://wa.me/{c["wa"]}">{ic("wa", 16)}WhatsApp</a>
  </div>
  <p class="hours">{c["hours"]}</p>
  {tour_html}
</div></aside>'''

def checks(items, two=False):
    lis = "".join(f'<li><span class="ck">{ic("check", 14, 2.5)}</span><span>{t}</span></li>' for t in items)
    return f'<ul class="checks{" two-col" if two else ""}">{lis}</ul>'

def amen_chips(names, show=8):
    chips = "".join(f'<span>{n}</span>' for n in names[:show])
    return f'<div class="amen-chips">{chips}<span class="more-chip">+ {len(names) - show} more</span></div>'

def steps(items, cls="four"):
    lis = "".join(f'<li><span class="n">{i}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(items, 1))
    return f'<ol class="steps {cls}">{lis}</ol>'

def faq(items, show=5, open_first=True):
    out = []
    for k, (q, a) in enumerate(items):
        cls = ' class="more-faq"' if k >= show else ""
        op = " open" if (k == 0 and open_first) else ""
        out.append(f'<details{cls}{op}><summary>{q}{ic("chev", 20, 1.7)}</summary><p>{a}</p></details>')
    more = f'<button type="button" class="see-all" aria-expanded="false">See all {len(items)} questions {ic("chev", 16)}</button>' if len(items) > show else ""
    return f'<div class="faqs">{"".join(out)}</div>{more}'

def getting(rows, directions):
    r = "".join(f'<div class="row"><span class="sq">{ic(i, 20)}</span><div><strong>{a}</strong><span>{b}</span></div></div>' for i, a, b in rows)
    return f'''<div class="loc-grid2">
  <div class="map-ph">{ic("pin", 28)}<span>Google Map · {directions}</span></div>
  <div class="getting">{r}<a class="btn btn-outline btn-block" href="https://www.google.com/maps/dir/?api=1&destination={directions.replace(" ", "+")}">Get directions {ARROW}</a></div>
</div>'''

def office_card(o):
    tag = '<span class="tag">Window</span>' if o.get("window") else ""
    return f'''<article class="office">
  <div class="office-title"><h3>{o["name"]}</h3>{tag}</div>
  <ul class="office-meta"><li>{ic("people", 16)}Fits {o["fits"]}</li><li>{ic("cal", 16)}From {o["avail"]}</li><li>{ic("sofa", 16)}Furnished</li></ul>
  <p class="price-row"><span class="price">{o["price"]}</span><span class="per">/mo</span><s class="was">{o["was"]}</s><span class="save">Save {o["save"]}/mo</span></p>
  <p class="fees">{o["fees"]}</p>
  <div class="office-actions"><a class="btn btn-outline" href="{o["href"]}">Details</a><a class="btn btn-primary" href="#contact">Reserve</a></div>
</article>'''

def form(interest_opts, title="Book a Tour or Get Pricing", sub="Tell us what you need and the team will get back to you."):
    opts = "".join(f"<option>{o}</option>" for o in interest_opts)
    return f'''<section class="band panel" id="contact">
  <div class="wrap narrow">
    <h2>{title}</h2>
    <p class="sub">{sub}</p>
    <form class="form" novalidate>
      <div class="two">
        <label>First name<input name="first" autocomplete="given-name"></label>
        <label>Last name<input name="last" autocomplete="family-name"></label>
      </div>
      <label>Email<input name="email" type="email" autocomplete="email"></label>
      <label>Phone<input name="phone" type="tel" autocomplete="tel"></label>
      <label>I’m interested in<select name="interest">{opts}</select></label>
      <label class="consent"><input type="checkbox" name="sms"> <span>Text me about my inquiry (availability, tours, pricing and follow-ups). Consent isn’t a condition of purchase. Msg frequency varies. Msg &amp; data rates may apply. Reply HELP for help, STOP to opt out. See our <a href="https://www.tkosuites.com/terms-%26-condition">Terms</a> and <a href="https://www.tkosuites.com/privacy-policy">Privacy Policy</a>.</span></label>
      <button class="btn btn-primary btn-block" type="button">Request information</button>
    </form>
  </div>
</section>'''

def action_bar(c, label, href):
    return f'''<nav class="action-bar" aria-label="Quick actions">
  <a href="tel:{c["tel"]}">{ic("phone", 20)}Call</a>
  <a href="sms:{c["sms"]}">{ic("text", 20)}Text</a>
  <a href="https://wa.me/{c["wa"]}">{ic("wa", 20)}WhatsApp</a>
  <a class="btn btn-primary" href="{href}">{label}</a>
</nav>'''

def also(items):
    cards = "".join(f'''<div class="service"><span class="sq">{ic(i, 20)}</span><h3>{t}</h3><p class="hl">{hl}</p><p>{d}</p><a href="{h}">{lt} {ARROW}</a></div>''' for i, t, hl, d, h, lt in items)
    return f'<div class="services">{cards}</div>'

def page(fname, title, desc, body, c, bar_label, bar_href):
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="https://www.tkosuites.com/front/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Josefin+Sans:wght@400;700&family=Nunito:wght@400;700&family=Plus+Jakarta+Sans:wght@700;800&family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/nav.css">
<link rel="stylesheet" href="css/page.css">
<link rel="stylesheet" href="css/sub.css">
</head>
<body>

{HEADER}

<main>
{body}
</main>

{FOOTER}

{action_bar(c, bar_label, bar_href)}

<script src="js/nav.js"></script>
<script src="js/sub.js"></script>
</body>
</html>
'''
    (ROOT / fname).write_text(html)
    print("wrote", fname)

# ---------------------------------------------------------------- shared data
ORL_C = dict(initials="RE", title="Questions? Talk to Rebecca", sub="Rebecca Esses · Manager · 407-377-7065",
             tel="+14073777065", sms="+15164306957", wa="15164306957",
             hours="Tours Mon–Fri, 9 a.m.–5 p.m. Eastern",
             tour="Book a tour and get a free day in a private office once we open on January 1, 2027. One per business, use within 30 days of opening, subject to availability.")
ORL_CRUMBS = [("Office Space", "https://www.tkosuites.com/office-space"), ("Florida", "https://www.tkosuites.com/office-space/florida"), ("Orlando — Downtown", "https://www.tkosuites.com/location/Orlando")]
ORL_AMEN = ["24/7 access", "Phone service", "Handicap accessible", "High-speed internet", "Recycling", "Kitchen with complimentary refreshments", "Furnished offices", "Elevator access", "Meeting rooms", "Mail handling", "Copier", "Private, lockable offices", "Flexible terms", "Central heating", "Air conditioning", "Janitorial services", "IT support", "Reception area", "Live reception answering"]
ORL_GET = [("pin", "201 S. Orange Ave, Suite 200", "Orlando, FL 32801 · Downtown, near Lake Eola Park"),
           ("train", "SunRail · Church Street Station", "LYNX Central Station and the free downtown circulator"),
           ("car", "I-4 and SR 408", "Quick access to the downtown highway network"),
           ("plane", "Orlando International (MCO)", "A convenient drive for business travel")]
ORL_DIR = "201 S Orange Ave Suite 200 Orlando FL 32801"
INCLUDED = ["Furniture ready on day one: a desk and chairs. You can bring your own pieces too.", "24/7 access to your office.",
            "Wi-Fi included with our internet plans. Depending on the plan you choose, internet can be included in your monthly fee.",
            "Reception services, a mailbox, and mail and package handling.", "Kitchen access with complimentary refreshments.",
            "Nightly cleaning, maintenance and utilities in one monthly price."]
OFFICES = [
 dict(name="1–2 Person Office", fits="1–2", avail="Jan 2, 2027", price="$632", was="$853", save="$221", fees="Suite 200-44 · Setup $550 · Deposit $632 · 2-month minimum", href="office-detail.html"),
 dict(name="3–4 Person Office", fits="3–4", avail="Jan 2, 2027", price="$737", was="$965", save="$228", fees="Suite 200-40 · Setup $640 · Deposit $737 · 2-month minimum", href="office-detail.html"),
 dict(name="2–3 Person Window Office", fits="2–3", avail="Jan 2, 2027", price="$1,226", was="$1,606", save="$380", fees="Setup $900 · Deposit $1,226 · 2-month minimum", href="office-detail.html", window=True),
]
ORL_FORM = ["Private office", "Virtual office", "Meeting room", "A tour"]

# ---------------------------------------------------------------- 1. office detail
c = ORL_C
body = hero("photo-1.jpg", "TKO Suites Orlando office interior",
    ORL_CRUMBS + [("Private Offices", "private-offices.html"), ("Suite 200-40", "")],
    "Available from Jan 2, 2027", "3–4 Person Private Office · <span class=\"nowrap\">Suite 200-40</span>",
    "201 S. Orange Ave, Suite 200 · Downtown Orlando",
    "<strong>$737/mo</strong><s>$965</s> · Setup $640 · Deposit $737",
    [("people", "Fits 3–4"), ("sofa", "Furnished"), ("key", "24/7 access"), ("cal", "2-month minimum")],
    f'<a class="btn btn-primary btn-lg" href="#contact">Reserve Suite 200-40 {ARROW}</a><a class="btn btn-outline btn-lg" href="#contact">Book a tour</a><a class="btn btn-outline btn-lg" href="sms:+15164306957">Text us</a>')
body += offer_band("gift", "Free Day Pass With Your Tour", "Book a tour and get a free day in a private office once we open on Jan 1, 2027.", "Book a tour", "#contact", "One per business, use within 30 days of opening, subject to availability.")
body += mobile_ctas(f"Reserve Suite 200-40 {ARROW}", "#contact", "Book a tour", "#contact", "Text us", "sms:+15164306957")
price_top = f'''<div class="price-box"><span class="label">New client pricing</span>
  <p class="price-row"><span class="price">$737</span><span class="per">/mo</span><s class="was">$965</s><span class="save">Save $228/mo</span></p>
  <p class="fees">Setup $640 · Deposit $737 · 2-month minimum<br>Available from January 2, 2027</p></div>'''
main = f'''<div class="main-col">
<section>
  <div class="photos"><img src="images/photo-1.jpg" alt="Furnished private office at TKO Suites Orlando"><img src="images/photo-2.jpg" alt="Workspace at TKO Suites Orlando"><img src="images/photo-3.jpg" alt="Common area at TKO Suites Orlando"></div>
  <p class="caption">Photos of TKO Suites Orlando. Suite 200-40 itself isn’t pictured yet.</p>
</section>
<section>
  <h2>About This Office</h2>
  <div class="facts-table">
    <div class="r"><span class="k">Office</span><span class="v">Suite 200-40, furnished interior</span></div>
    <div class="r"><span class="k">Fits</span><span class="v">3 to 4 people</span></div>
    <div class="r"><span class="k">Price</span><span class="v">$737/month <s style="color:var(--muted);font-weight:400">$965</s></span></div>
    <div class="r"><span class="k">Available</span><span class="v">From January 2, 2027</span></div>
    <div class="r"><span class="k">Fees</span><span class="v">One-time setup fee $640 · Service deposit $737</span></div>
    <div class="r"><span class="k">Term</span><span class="v">2-month minimum, no long-term lease</span></div>
  </div>
  <p class="fine-print">Need more than one office? Reserve each one you want, and we’ll hold them together. The other open offices at TKO Suites Orlando are listed below.</p>
</section>
<section>
  <h2>What Comes With Suite 200-40</h2>
  {checks(INCLUDED, two=True)}
  {amen_chips(ORL_AMEN)}
</section>
<section>
  <h2>Getting to TKO Suites Orlando</h2>
  {getting(ORL_GET, ORL_DIR)}
</section>
<section>
  <h2>Questions About Suite 200-40</h2>
  {faq([("Is Suite 200-40 furnished?", "Yes. It comes with a desk and chairs, and you can bring your own pieces too."),
        ("How many people does Suite 200-40 fit?", "Suite 200-40 fits 3 to 4 people."),
        ("When can I move in to Suite 200-40?", "Suite 200-40 is available from January 2, 2027. Call 407-377-7065 or send the form on this page to book a tour."),
        ("What do I pay besides the monthly fee?", "A one-time setup fee of $640 and a service deposit of $737. The minimum term is 2 months.")], show=4)}
</section>
</div>'''
body += f'<div class="wrap layout">{main}{contact_card(c, price_top, primary=("Reserve Suite 200-40", "#contact"))}</div>'
body += f'''<section class="band panel" id="offices"><div class="wrap">
  <h2>Other Offices at TKO Suites Orlando</h2>
  <p class="sub">6 furnished, lockable offices from 55–500 sq ft. Move in January 2, 2027.</p>
  <div class="offices">{office_card(OFFICES[0])}{office_card(OFFICES[2])}</div>
  <a class="btn btn-outline btn-block" href="private-offices.html">All private offices at TKO Suites Orlando {ARROW}</a>
</div></section>'''
body += f'''<section class="band"><div class="wrap"><h2>Also at TKO Suites Orlando</h2>{also([
  ("building", "Virtual office", "From $24.65/mo", "On yearly plans. Downtown business address + mail handling", "virtual-office.html", "View plans"),
  ("table", "Meeting room", "Seats 10", "TV, whiteboard &amp; conferencing", "https://www.tkosuites.com/meeting-room", "Book a room")])}</div></section>'''
body += form(["Suite 200-40", "Another private office", "Virtual office", "Meeting room", "A tour"], sub="Complete the form and a team member will get in touch. Or call TKO Suites Orlando at 407-377-7065.")
page("office-detail.html", "Private Office for 3–4 People in Orlando, FL · Suite 200-40 | TKO Suites",
     "Furnished 3–4 person private office, Suite 200-40, at 201 S. Orange Ave in Downtown Orlando. $737/month, available January 2, 2027.", body, c, "Reserve", "#contact")

# ---------------------------------------------------------------- 2. private offices
body = hero("hero-orlando.jpg", "Downtown Orlando skyline over Lake Eola", ORL_CRUMBS + [("Private Offices", "")],
    "Now pre-leasing · Opens Jan 1, 2027", "Private Offices &amp; Executive Suites in Orlando, FL",
    "201 S. Orange Ave, Suite 200 · Downtown Orlando",
    "From <strong>$632/mo</strong> · 6 offices available",
    [("train", "SunRail · Church Street"), ("car", "I-4 and SR 408"), ("key", "24/7 access"), ("sofa", "Fully furnished")],
    f'<a class="btn btn-primary btn-lg" href="#offices">See offices &amp; pricing {ARROW}</a><a class="btn btn-outline btn-lg" href="#contact">Book a tour</a><a class="btn btn-outline btn-lg" href="sms:+15164306957">Text us</a>')
body += offer_band("gift", "2 Months Free", "Pre-opening special: sign up online before we open on January 1, 2027.", "Sign up online", "https://www.tkosuites.com/location/Orlando/become_founding_member", "Your service starts on opening day.")
body += mobile_ctas(f"See offices &amp; pricing {ARROW}", "#offices", "Book a tour", "#contact", "Text us", "sms:+15164306957")
main = f'''<div class="main-col">
<section>
  <h2>Private Offices at TKO Suites Orlando</h2>
  <p class="lead">Rent a furnished private office at 201 S. Orange Avenue in downtown Orlando, near Lake Eola Park, the Kia Center and SunRail’s Church Street station.</p>
  <p>Our private, lockable offices range from 55 to 500 sq ft and come professionally furnished, with 24/7 access, a dedicated mailbox and package handling, reception with a full-time manager on site to greet your guests, kitchen access with complimentary refreshments, nightly cleaning and utilities.</p>
</section>
<section>
  <h2>What Comes With a Private Office</h2>
  {checks(INCLUDED, two=True)}
  {amen_chips(ORL_AMEN)}
</section>
</div>'''
side_top = '''<div class="price-box"><span class="label">Private offices</span>
  <p class="price-row"><span class="per">From</span><span class="price">$632</span><span class="per">/mo</span></p>
  <p class="fees">6 offices available · Move in January 2, 2027</p></div>'''
body += f'<div class="wrap layout">{main}{contact_card(c, side_top)}</div>'
filters = '<div class="filters" role="group" aria-label="Filter offices"><button type="button" class="pill on">All (6)</button><button type="button" class="pill">1–2 people</button><button type="button" class="pill">3–4 people</button><button type="button" class="pill">5–6</button><button type="button" class="pill">Window</button></div>'
body += f'''<section class="band panel" id="offices"><div class="wrap">
  <h2>Available Offices</h2>
  <p class="sub">Each office shows how many people it fits, when it’s available, its monthly price and one-time fees, so you know the cost up front.</p>
  {filters}
  <div class="offices">{"".join(office_card(o) for o in OFFICES)}</div>
  <a class="btn btn-outline btn-block" href="#offices">Show all 6 offices {ic("chev", 16)}</a>
</div></section>'''
body += f'''<section class="band"><div class="wrap">
  <h2>How Renting an Office Works</h2>
  {steps([("See what’s open", "Each office lists how many people it fits, when it’s available, its monthly price and its one-time fees."),
          ("Take a tour", "Call 407-377-7065 or send the form, and the Orlando team will show you the open offices and shared spaces."),
          ("Sign online", "Pick your office and your term, then sign your agreement online. No long-term lease to negotiate."),
          ("Move in", "Bring your laptop. Furniture and cleaning are taken care of, and many clients move in the day they sign.")])}
</div></section>'''
body += f'''<section class="band panel"><div class="wrap">
  <h2>Who Rents Our Private Offices</h2>
  <p class="sub" style="margin:0 0 16px">Solo professionals and small teams who want a quiet, private room to work and meet clients, without the cost and commitment of a traditional lease.</p>
  <div class="uses"><span>Consultants</span><span>Therapists &amp; counselors</span><span>Health care businesses</span><span>Insurance agents</span><span>Financial advisors</span><span>Marketing &amp; creative agencies</span><span>Real estate professionals</span><span>Technology companies</span><span>Attorneys</span><span>Remote employees</span></div>
</div></section>'''
body += f'''<section class="band"><div class="wrap"><h2>Getting to TKO Suites Orlando</h2>{getting(ORL_GET, ORL_DIR)}</div></section>'''
body += f'''<section class="band panel"><div class="wrap narrow"><h2>Private Office Questions</h2>{faq([
  ("How much is a private office at TKO Suites Orlando?", "Private offices here start at $632 a month. 6 offices are listed online right now, each with its own price."),
  ("How many people can an office hold?", "Offices here fit from 1 up to 6 people. Each office card shows how many people it fits."),
  ("How long do I have to sign for?", "Terms start at 2 months, with no long-term lease to sign."),
  ("What is included with a private office?", "Offices come furnished, with 24/7 access, a dedicated mailbox and package handling, reception services, kitchen access with complimentary refreshments, nightly janitorial service and utilities."),
  ("Can I bring my own furniture?", "Yes. Every office comes with a desk and chairs, and you’re welcome to bring your own furniture, as long as the office is left the way you found it when you move out."),
  ("Is there a security deposit?", "Yes. It’s usually equal to one to two months of the office fee, and each office lists its own. It’s refunded within 60 days after you move out, as long as the office is left in the same condition."),
  ("Can I see an office before I sign?", "Yes. Call 407-377-7065 or send the form on this page to book a tour of TKO Suites Orlando."),
  ("Can I get my business mail at the office?", "Yes. 201 S. Orange, Suite 200, Orlando, FL 32801 is your business address, and mail and packages are received for you.")])}</div></section>'''
body += f'''<section class="band"><div class="wrap"><h2>Also at TKO Suites Orlando</h2>{also([
  ("building", "Virtual office", "From $24.65/mo", "On yearly plans. Downtown business address + mail handling", "virtual-office.html", "View plans"),
  ("table", "Meeting room", "Seats 10", "TV, whiteboard &amp; conferencing", "https://www.tkosuites.com/meeting-room", "Book a room")])}</div></section>'''
body += form(ORL_FORM, sub="Complete the form and a team member will get in touch. Or call TKO Suites Orlando at 407-377-7065.")
page("private-offices.html", "Private Offices & Executive Suites in Orlando, FL | TKO Suites",
     "Furnished private offices at 201 S. Orange Ave in Downtown Orlando from $632/month. 24/7 access, reception and utilities included.", body, c, "Book a tour", "#contact")

# ---------------------------------------------------------------- 3. virtual office
cv = dict(ORL_C, title="Virtual office questions?", sub="Call us 24/7: (646) 825-6643", tel="+16468256643",
          hours="Manager: Rebecca Esses · rebecca@tkosuites.com")
PLAN_FEATS = ["Professional business address", "Dedicated mailbox", "Mailbox services"]
def plan(name, price, bill, save, feats, intro="", was=""):
    lis = "".join(f'<li>{ic("check", 16, 2.5)}{f}</li>' for f in feats)
    was_html = f'<s class="was">{was}</s>' if was else ""
    intro_html = f'<p class="intro">{intro}</p>' if intro else ""
    return f'''<div class="plan"><h3>{name}</h3>
  <p class="price-row">{was_html}<span class="price">{price}</span><span class="per">/mo</span></p>
  {intro_html}<p class="bill">{bill}</p><p class="save-bar">Save {save}</p>
  <ul>{lis}</ul>
  <a class="btn btn-primary btn-block" href="https://www.tkosuites.com/select-plan?space=124&amp;type=virtual">Choose plan</a></div>'''
body = hero("hero-orlando.jpg", "Downtown Orlando skyline over Lake Eola", ORL_CRUMBS + [("Virtual Office", "")],
    "", "Virtual Office &amp; Business Address in Orlando, FL",
    "201 S. Orange Ave, Suite 200, Orlando, FL 32801",
    "From <strong>$24.65/mo</strong> on yearly plans",
    [("pin", "Real street address"), ("mail", "Mail &amp; packages"), ("building", "Use it for your LLC"), ("clock", "Pick up Mon–Fri, 9–5")],
    f'<a class="btn btn-primary btn-lg" href="#plans">View plans {ARROW}</a><a class="btn btn-outline btn-lg" href="tel:+16468256643">Call 24/7</a><a class="btn btn-outline btn-lg" href="#contact">Book a tour</a>')
body += offer_band("gift", "2 Months Free", "Pay for your first month today, and your next 2 months are free.", "Sign up online", "#plans",
                   "Your service starts on opening day, January 1, 2027.")
body += mobile_ctas(f"View plans {ARROW}", "#plans", "Call 24/7", "tel:+16468256643", "Book a tour", "#contact")
main = f'''<div class="main-col">
<section>
  <h2>A Downtown Orlando Address for Your Business</h2>
  <p class="lead">Get a business address at 201 S. Orange Avenue, Suite 200, near Lake Eola Park, the Kia Center and SunRail’s Church Street station.</p>
  <p>Plans start at $24.65/month on yearly plans, with mail handling and add-ons such as clerical help and a local phone number. A central Orlando address, without renting an office.</p>
</section>
<section>
  <h2>Your Virtual Address and Mailbox</h2>
  {checks(["A real street address at 201 S. Orange, Suite 200, not a PO box.",
           "A dedicated mailbox: we receive your mail and packages.",
           "Ask us to check your mail, scan it or forward it to you.",
           "Pick up mail and packages Monday–Friday, 9 a.m.–5 p.m.",
           "Mail forwarding: monthly $9.95, every two weeks $14.95 or weekly $19.95 a month, plus postage at the carrier’s retail rate + 25%.",
           "Mail scanning is extra, unless your plan includes it.",
           "Use the address on your website, business cards, invoices and letterhead.",
           "Use it on state LLC and corporation filings instead of your home address."], two=True)}
</section>
</div>'''
body += f'<div class="wrap layout">{main}{contact_card(cv)}</div>'
body += f'''<section class="band panel" id="plans"><div class="wrap">
  <h2>Virtual Office Plans in Orlando</h2>
  <div class="toggle"><span>Monthly</span><span class="on">Annual <em class="save" style="font-style:normal">Save 15%</em></span></div>
  <div class="plans">
    {plan("Identity Package", "$24.65", "Billed annually at $295.80", "$52.20", PLAN_FEATS, "Intro price for 6 months (or your prepaid term, if longer), then $41.65/mo on yearly plans", "$41.65")}
    {plan("Small Business Package", "$126.65", "Billed annually at $1,519.80", "$268.20", PLAN_FEATS + ["10 hours of office space every month"])}
    {plan("Corporate Package", "$190.40", "Billed annually at $2,284.80", "$403.20", PLAN_FEATS + ["10 hours of office space every month", "Local area number with receptionist"])}
  </div>
  <p class="fine-print">Pre-opening special: pay for your first month today and your next 2 months are free. TKO Suites Orlando opens Friday, January 1, 2027, and your service starts that day, not today. If our opening moves 30 days or more, you can cancel before we open for a full refund.</p>
</div></section>'''
body += f'''<section class="band"><div class="wrap">
  <h2>How a Virtual Office Works</h2>
  {steps([("Choose a plan", "Compare the plans above and sign up online."),
          ("Complete USPS Form 1583", "The Postal Service requires this form before a business can receive mail for you. We email you a link to fill it out online."),
          ("Use your business address", "Put 201 S. Orange, Suite 200 on your website, cards and invoices. Mail and packages are received for you.")], "three")}
</div></section>'''
body += f'''<section class="band panel"><div class="wrap">
  <div class="callout"><span class="chip">Add-on</span><h3>Add a Virtual Receptionist</h3><p>Our receptionists answer your business calls in your company’s name, from $24.45 a month. Add a plan at checkout.</p><a class="more-text" href="https://www.tkosuites.com/virtual-receptionist">See reception plans and prices {ARROW}</a></div>
</div></section>'''
body += f'''<section class="band"><div class="wrap">
  <h2>Who Uses a Virtual Office</h2>
  <p class="sub" style="margin:0 0 16px">Businesses that work from home but want a professional street address, companies based elsewhere that want a local Orlando address, and new businesses that need an address for their LLC filing, website, cards and mail.</p>
  <div class="uses"><span>Consultants</span><span>Technology &amp; e-commerce</span><span>Financial &amp; insurance advisors</span><span>Marketing agencies</span><span>Health care &amp; counseling</span><span>Real estate professionals</span><span>Attorneys</span></div>
</div></section>'''
body += f'''<section class="band panel"><div class="wrap loc-grid2" style="align-items:start">
  <div><h2>About This Location</h2>
  <p>201 S. Orange Ave places TKO Suites in the heart of Downtown Orlando, giving solo professionals and small teams a polished, client-ready base along one of the city’s most recognizable business corridors. With major downtown venues and civic destinations nearby, it’s a strong fit for client meetings, interviews and focused work.</p>
  <a class="more-text" href="#">Read more {ic("chev", 16)}</a></div>
  <div class="getting">{"".join(f'<div class="row"><span class="sq">{ic(i, 20)}</span><div><strong>{a}</strong><span>{b}</span></div></div>' for i, a, b in ORL_GET[:3])}</div>
</div></section>'''
body += f'''<section class="band"><div class="wrap narrow"><h2>Virtual Office Questions</h2>{faq([
  ("How much is a virtual office in Orlando?", "Plans at TKO Suites Orlando start at $24.65 a month on yearly plans: Identity Package, Small Business Package and Corporate Package."),
  ("What address do I get?", "Your business address is 201 S. Orange, Suite 200, Orlando, FL 32801. Mail and packages are received there for you."),
  ("Can I use this address to register my LLC?", "Yes. Use it on state LLC and corporation filings instead of your home address, and on your website, invoices and business cards. Your registered agent is listed separately on the filing."),
  ("Is this a real street address or a PO box?", "A real street address in Orlando, not a PO box."),
  ("Why do I need to fill out USPS Form 1583?", "The Postal Service requires it from everyone who receives mail through a mail-receiving business. After you sign up, we email you a link to complete it online."),
  ("Can I add meeting room time or other services?", "Yes. Add meeting room time, clerical help or a local phone number to any plan when you need them."),
  ("How much does mail forwarding cost?", "Once a month for $9.95, every two weeks for $14.95 or once a week for $19.95 a month, plus postage at the carrier’s retail rate plus 25%."),
  ("When can I pick up my mail?", "Monday to Friday, 9 a.m. to 5 p.m., at TKO Suites Orlando."),
  ("Is mail scanning included?", "Mail scanning is an extra charge, unless your plan includes scanning."),
  ("Is this a virtual address or a virtual mailbox?", "Both: a real street address to use as your business address, and a dedicated mailbox where we receive your mail and packages."),
  ("Can I add a virtual receptionist?", "Yes. Add a reception answering plan at checkout, from $24.45 a month."),
  ("Do you offer registered agent service in Orlando?", "Yes. Add Registered Agent service at checkout. It’s available with a plan paid 12 months up front.")])}</div></section>'''
NEAR = [("Atlanta · Midtown", "600 W Peachtree St NW, Suite 1700", "403 mi"), ("Atlanta · Buckhead", "3500 Piedmont Road, Suite 450", "407 mi"),
        ("Atlanta · Cumberland", "2700 Cumberland Pkwy SE, Suite 410", "411 mi"), ("Greenville, SC", "777 Lowndes Hill Road, Bldg 2, Suite 300", "440 mi"),
        ("Raleigh, NC", "5540 Centerview Drive, Suite 200", "522 mi"), ("Knoxville, TN", "9111 Cross Park Drive, D200", "534 mi")]
near_html = "".join(f'<a class="near" href="#"><div><strong>{n}</strong><span>{a} · {d}</span></div><em>View {ARROW}</em></a>' for n, a, d in NEAR)
body += f'''<section class="band"><div class="wrap"><h2>Nearby Virtual Offices</h2><div class="nearby">{near_html}</div></div></section>'''
body += form(["Virtual office", "Private office", "Meeting room", "A tour"], title="Questions About a Virtual Office?", sub="Complete the form and a team member will get in touch. Or call us 24/7 at (646) 825-6643.")
page("virtual-office.html", "Virtual Office & Business Address in Orlando, FL | TKO Suites",
     "Downtown Orlando business address at 201 S. Orange Ave from $24.65/month on yearly plans, with mail handling and add-ons.", body, cv, "View plans", "#plans")

# ---------------------------------------------------------------- 4. meeting rooms (Raleigh)
cr = dict(initials=ic("building", 24), title="Questions? Talk to the Raleigh team", sub="TKO Suites Raleigh · 919-443-6533",
          tel="+19194436533", sms="[TEXT NUMBER]", wa="[WHATSAPP NUMBER]", hours="Special requests: table layout, catering or a look at the room first", tour="")
RAL_CRUMBS = [("Office Space", "https://www.tkosuites.com/office-space"), ("North Carolina", "https://www.tkosuites.com/office-space/north-carolina"), ("Raleigh — Crossroads Plaza", "https://www.tkosuites.com/location/raleigh"), ("Meeting Rooms", "")]
def room(img, name, people, seats, sqft, frm, was, full):
    return f'''<article class="room"><img src="images/{img}" alt="{name} at TKO Suites Raleigh">
<div class="room-body"><h3>{name}</h3><p class="feat">Reception area · High-speed Wi-Fi · Free parking</p>
<div class="room-stats"><div><strong>Up to {people}</strong><span>people</span></div><div><strong>{seats} seats</strong><span>at the table</span></div><div><strong>{sqft}</strong><span>sq ft</span></div></div>
<p class="price-row"><span class="per">From</span><span class="price">{frm}</span><span class="per">/hour</span><s class="was">{was}/hour</s><span class="save">Up to 68% off</span></p>
<p class="full-day">Full day: {full} · Dynamic pricing: book by the hour or the day</p>
<a class="btn btn-primary btn-block" href="https://partners.flexspace.ai/offerings/tko-suites-meeting-rooms">Check availability {ARROW}</a></div></article>'''
body = hero("raleigh-hero.jpg", "Lake Johnson Conference Room at TKO Suites Raleigh", RAL_CRUMBS, "",
    "Meeting &amp; Conference Rooms in Raleigh, NC", "5540 Centerview Drive, Suite 200 · Crossroads Plaza",
    "From <strong>$20/hour</strong> · 2 rooms · book online",
    [("people", "Up to 12 people"), ("parking", "Free parking"), ("clock", "Hourly or full day"), ("car", "Off I-40 &amp; I-440")],
    f'<a class="btn btn-primary btn-lg" href="#rooms">See rooms &amp; prices {ARROW}</a><a class="btn btn-outline btn-lg" href="tel:+19194436533">Call 919-443-6533</a>')
body += mobile_ctas(f"See rooms &amp; prices {ARROW}", "#rooms", "Call", "tel:+19194436533", "Text us", "sms:")
main = f'''<div class="main-col">
<section>
  <h2>Meeting Rooms at TKO Suites Raleigh</h2>
  <p class="lead">Two meeting rooms at 5540 Centerview Drive: the Lake Johnson Conference Room, which seats 12, and the Lake Raleigh Conference Room for up to 6.</p>
  <p>Parking is free, and the office is next to I-40 and I-440, so guests from Cary, Garner and downtown Raleigh can get there quickly.</p>
</section>
<section>
  <h2>What Comes With a Meeting Room</h2>
  {checks(["High-speed internet and Wi-Fi.", "A TV screen and whiteboard in most rooms. Each room lists its own features.", "A kitchen area with complimentary coffee and tea.", "Cleaning included, with no setup or cleanup for you.", "Hourly or full-day pricing, shown before you book."])}
</section>
</div>'''
side_top = '''<div class="price-box"><span class="label">Meeting rooms</span>
  <p class="price-row"><span class="per">From</span><span class="price">$20</span><span class="per">/hour</span></p>
  <p class="fees">2 rooms, up to 12 people · Full day from $152</p></div>'''
body += f'<div class="wrap layout">{main}{contact_card(cr, side_top, tour=False, primary=("Check availability", "#rooms"))}</div>'
body += f'''<section class="band panel" id="rooms"><div class="wrap">
  <h2>Choose a Room</h2>
  <p class="sub">Prices change with demand. You always see the exact price before you book, and no membership is needed.</p>
  <div class="rooms">
    {room("raleigh-lake-raleigh.jpg", "Lake Raleigh Conference Room", 6, 5, 150, "$20", "$62.50", "$152")}
    {room("raleigh-lake-johnson.jpg", "Lake Johnson Conference Room", 12, 12, 250, "$28", "$87.50", "$212.80")}
  </div>
</div></section>'''
body += f'''<section class="band"><div class="wrap">
  <h2>How Booking a Meeting Room Works</h2>
  {steps([("Choose a room", "Compare the rooms by size, features and price, by the hour or for the full day."),
          ("Book online", "Pick your date and time and pay online. You get a confirmation right away, and no membership is needed."),
          ("Bring your group", "The room is ready when you arrive, with nothing to set up or break down."),
          ("Ask for anything special", "A different table layout, outside catering or a look at the room first? Call 919-443-6533 or send the form.")])}
</div></section>'''
body += f'''<section class="band panel"><div class="wrap">
  <h2>Popular Uses for Our Meeting Rooms</h2>
  <div class="uses"><span>Client meetings</span><span>Job interviews</span><span>Depositions &amp; mediations</span><span>Board &amp; investor meetings</span><span>Team training &amp; workshops</span><span>Important video calls</span></div>
</div></section>'''
RAL_GET = [("pin", "5540 Centerview Drive, Suite 200", "Raleigh, NC 27606 · off Jones Franklin Road"),
           ("car", "I-40 / I-440 / US 1-64 (Exit 293B)", "About 10 minutes to Downtown Raleigh and RDU Airport"),
           ("parking", "Free parking on site", "15 minutes from Research Triangle Park"),
           ("train", "GoRaleigh bus service", "No rail transit nearby")]
body += f'''<section class="band"><div class="wrap"><h2>Getting to TKO Suites Raleigh</h2>{getting(RAL_GET, "5540 Centerview Drive Suite 200 Raleigh NC 27606")}</div></section>'''
body += f'''<section class="band panel"><div class="wrap narrow"><h2>Meeting Room Questions</h2>{faq([
  ("How much does a meeting room in Raleigh cost?", "Meeting rooms at TKO Suites Raleigh start at $20 an hour or $152 for a full day. You see the exact price before you book."),
  ("How many people do the meeting rooms hold?", "The Lake Raleigh Conference Room holds up to 6 and the Lake Johnson Conference Room up to 12."),
  ("Can I book a meeting room for just one hour?", "Yes. Every room can be booked online by the hour or for the full day, and you get a confirmation right away. No membership is needed."),
  ("What comes with the room?", "High-speed internet, a TV screen and whiteboard in most rooms, and a kitchen area with complimentary coffee and tea. Cleaning is included."),
  ("Can I bring in catering?", "Yes. Let the Raleigh team know about outside catering or any other special request when you book, or call 919-443-6533."),
  ("Is there parking at the Raleigh meeting rooms?", "Yes, parking is free on site, off Jones Franklin Road near I-40, I-440 and US-1/64 (Exit 293B).")])}</div></section>'''
body += f'''<section class="band"><div class="wrap"><h2>Also at TKO Suites Raleigh</h2>{also([
  ("sofa", "Private offices", "From $874/mo", "New client pricing (was $1,171). Furnished, 24/7 access", "https://www.tkosuites.com/location/raleigh", "See offices"),
  ("building", "Virtual office", "From $24.65/mo", "On yearly plans. Raleigh business address + mail handling", "https://www.tkosuites.com/location/raleigh/virtual-office", "View plans")])}</div></section>'''
body += form(["Meeting room", "Private office", "Virtual office", "A tour"], title="Questions or Special Requests?", sub="Complete the form and a team member will get in touch. Or call TKO Suites Raleigh at 919-443-6533.")
page("meeting-rooms.html", "Meeting & Conference Rooms in Raleigh, NC | TKO Suites",
     "Two meeting rooms at 5540 Centerview Drive, Raleigh, from $20/hour or $152 a day. Free parking, book online, no membership.", body, cr, "Check availability", "#rooms")
