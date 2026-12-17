#!/usr/bin/env python3
"""Builds the Miami Troop 143 site into ../site from the page bodies below.
Run:  python3 src/build.py
Every page shares one header, nav and footer, defined once here."""
import os, html, json

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")

NAV = [
    ("TROOP HOME", "/", []),
    ("TROOP CALENDAR", "/troopcalendar", []),
    ("RESOURCES", "/resources", [("Camping Lists", "/campinglists"), ("Class B Shirts", "/swag")]),
    ("SWAG", "/swag", []),
    ("ABOUT US", "/about-us", [("Contact", "/contact"), ("Our Eagle Scouts", "/projects"), ("Donate", "/donate")]),
]

def nav_html(current):
    out = []
    for label, href, subs in NAV:
        here = current == href or current in [s[1] for s in subs]
        cur = ' aria-current="page"' if current == href else ""
        li_cls = ' class="current"' if here and current != href else ""
        sub = ""
        if subs:
            items = "".join(
                f'<li><a href="{h}"{" aria-current=\"page\"" if current == h else ""}>{l}</a></li>' for l, h in subs)
            sub = f'<ul class="sub">{items}</ul>'
        out.append(f'<li{li_cls}><a href="{href}"{cur}>{label}</a>{sub}</li>')
    return "\n        ".join(out)

def page(path, title, body, desc="Miami Troop 143: Scouts BSA troop meeting Wednesdays at 7 pm at Plymouth Congregational Church, Miami.", extra_head="", extra_js="", ribbon=False):
    rib = ""
    if ribbon:
        rib = '''<div class="ribbon">SCOUTING ROCKS! See you on Wednesdays at 7 pm!<br><span class="next" data-next-meeting></span></div>'''
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Miami Troop 143</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)} | Miami Troop 143">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://miamitroop143.com/img/share1.webp">
<meta property="og:type" content="website">
<meta name="theme-color" content="#161515">
<link rel="icon" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/fonts/urban-sketart.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/" aria-label="Miami Troop 143 home">
      <span class="miami">MIAMI</span>
      <span class="troop">TROOP <b>143</b></span>
    </a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="main-nav">MENU</button>
    <nav class="main-nav" id="main-nav" aria-label="Main">
      <ul>
        {nav_html(path)}
      </ul>
    </nav>
  </div>
</header>
{rib}
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap foot">
    <div><span class="label">Call us:</span><a href="tel:+13057905067">305.790.5067</a></div>
    <div><span class="label">We meet at:</span>Plymouth Congregational Church, McNaughton Hall<br>3400 Devon Rd, Miami, FL 33133</div>
    <div>© 2023–<span data-year>2026</span> by Miami Troop 143.<br><a href="mailto:miamitroop143@gmail.com">miamitroop143@gmail.com</a></div>
    <div class="social">
      <a href="https://www.instagram.com/miamitroop143/" target="_blank" rel="noopener" aria-label="Instagram"><img src="/img/instagram.webp" alt="Instagram" width="46" height="46"></a>
      <a href="https://www.facebook.com/groups/169301052173564/" target="_blank" rel="noopener" aria-label="Facebook group"><img src="/img/facebook.webp" alt="Facebook" width="46" height="46"></a>
    </div>
  </div>
</footer>
<button class="to-top" aria-label="Back to top">▲</button>
<script>document.querySelectorAll("[data-year]").forEach(e=>e.textContent=new Date().getFullYear())</script>
<script src="/js/site.js" defer></script>
{extra_js}</body>
</html>
'''
    folder = ROOT if path == "/" else os.path.join(ROOT, path.strip("/"))
    if path.endswith(".html"):
        fn = os.path.join(ROOT, path.strip("/"))
    else:
        os.makedirs(folder, exist_ok=True)
        fn = os.path.join(folder, "index.html")
    with open(fn, "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", os.path.relpath(fn, ROOT))

FAMILY = "https://beascout.scouting.org/units/8197648c-1f1d-46cd-bb14-e5aade5ff9d5"

# ---------------------------------------------------------------- HOME
page("/", "TROOP HOME", ribbon=True, body=f'''
<section class="hero">
  <h1 class="welcome">WELCOME!</h1>
  <div class="eagle eagle-fly" role="img" aria-label="Troop 143 emblem: two eagles forming a heart around the Scouting fleur-de-lis" tabindex="0" title="Tap me!">
    <img class="part body" src="/img/logo.webp" alt="" width="1600" height="1094">
    <img class="part wing-l" src="/img/logo.webp" alt="" width="1600" height="1094">
    <img class="part wing-r" src="/img/logo.webp" alt="" width="1600" height="1094">
  </div>
</section>

<section class="section sky" style="padding-top:1rem">
  <div class="wrap join-row">
    <div class="card reveal">
      <img class="icon" src="/img/welcome_icon.webp" alt="" width="90" height="90">
      <h3>Join The Fun!</h3>
      <p>It's easy!</p>
      <p>✉ <a href="mailto:miamitroop143@gmail.com">miamitroop143@gmail.com</a></p>
      <p>✆ <a href="tel:+13057905067">305.790.5067</a></p>
      <p style="margin-top:1rem"><a class="btn" href="{FAMILY}" target="_blank" rel="noopener">Family Troop</a></p>
    </div>
    <div class="card meet-card reveal">
      <p><strong>Troop meets Wednesdays</strong><strong>from 7 to 8:30 pm</strong></p>
      <p>(Always Check the Chat for Any Changes)</p>
      <p style="margin-top:1rem"><strong>Plymouth Congregational Church</strong><strong>McNaughton Hall</strong><strong>3400 Devon Rd</strong><strong>Miami, FL 33133</strong></p>
      <p style="margin-top:1rem"><a class="btn dark" href="https://www.google.com/maps/search/?api=1&query=Plymouth+Congregational+Church+3400+Devon+Rd+Miami+FL+33133" target="_blank" rel="noopener">Get Directions</a></p>
    </div>
  </div>
</section>

<section class="section stone">
  <div class="wrap values">
    <div class="reveal">
      <h2 class="flag-title" style="font-size:2rem">Let the Fun Begin!</h2>
      <div class="mission">
        <p><strong>Mission</strong>: To prepare young people to make ethical and moral choices over their lifetimes by instilling in them the values of the Scout Oath and Law.</p>
        <p style="margin:0"><strong>Vision</strong>: The Boy Scouts of America will prepare every eligible youth in America to become a responsible, participating citizen and leader who is guided by the Scout Oath and Law.</p>
      </div>
    </div>
    <div class="value-cols">
      <div class="reveal">
        <img src="/img/heart.webp" alt="" width="84" height="84">
        <h3 class="flag-title">WE ARE INCLUSIVE</h3>
        <p>We welcome scouts aged 10-18 years of age, of all walks and needs of life. We open our doors, arms, and hearts to make sure all Scouts enjoy their Scouting experience to the fullest.</p>
      </div>
      <div class="reveal">
        <img src="/img/heart_hands.webp" alt="" width="84" height="84">
        <h3 class="flag-title">WE ARE COMPASSIONATE</h3>
        <p>Scouts put themselves in other people's shoes, empathizing with their situation. We respect all living things on Earth as we grow more conscious of their needs. We realize how crucial it is to recognize how interconnected all living things are.</p>
      </div>
      <div class="reveal">
        <img src="/img/smiley.webp" alt="" width="84" height="84">
        <h3 class="flag-title">WE ARE FRAMILY</h3>
        <p><strong>We are a team, we are friends, we are a framily. We learn and grow and advance and have tons of fun. TOGETHER.<br>AS ONE.</strong></p>
      </div>
    </div>
  </div>
</section>

<section class="section white" style="padding:1.6rem 0 .6rem"><h2 class="street-title" style="margin:0">Facts About Scouting</h2></section>
<section class="section sky">
  <div class="wrap facts">
    <div class="fact reveal"><img src="/img/kids.webp" alt="" width="120" height="120"><div><span class="num" data-count="2218449" data-suffix="+">2,218,449+</span><p>The Scouting organization is composed of over 2.2 million youth members between the ages of 5 and 21 and approximately 800,000 volunteers in local councils throughout the United States and its territories.</p></div></div>
    <div class="fact reveal"><img src="/img/eagle_badge.webp" alt="" width="120" height="120"><div><span class="num" data-count="2500000" data-suffix="+">2,500,000+</span><p>Being an Eagle Scout is a big deal to colleges and hiring companies. Eagle Scouts are valued because they've learned specialized skills, display positive character traits, and are capable leaders. Your Eagle Scout status is an excellent way to add more differentiation to your application.</p></div></div>
    <div class="fact reveal"><img src="/img/fleur.webp" alt="" width="120" height="120"><div><span class="num" data-count="100" data-suffix="%">100%</span><p>A new analysis of an old study corroborates what we’ve been saying for decades: The benefits of Scouting really do last a lifetime. “Children who took part in (organizations) such as the Scouts … were more likely to report higher levels of general health at age 50, compared to their peers,” says one news report.</p></div></div>
    <div class="fact reveal"><img src="/img/hands.webp" alt="" width="120" height="120"><div><span class="num" data-count="13200000" data-suffix="+">13,200,000+</span><p>Scouts complete millions of service hours per year, donating countless efforts to help the community.</p></div></div>
  </div>
</section>

<section class="section white" style="padding:1.6rem 0 .6rem"><h2 class="street-title" style="margin:0">Quick Links</h2></section>
<section class="section sky">
  <div class="wrap grid-2" style="max-width:820px">
    <div class="card reveal">
      <img class="icon" src="/img/welcome_icon.webp" alt="" width="90" height="90">
      <h3>Join The Fun!</h3>
      <p>It's easy!<br>✉ <a href="mailto:miamitroop143@gmail.com">miamitroop143@gmail.com</a><br>✆ <a href="tel:+13057905067">305.790.5067</a></p>
      <a class="btn" href="{FAMILY}" target="_blank" rel="noopener">Family Troop</a>
    </div>
    <div class="card reveal">
      <img class="icon" src="/img/scoutbook_icon.webp" alt="" width="90" height="90">
      <h3>Track Your Progress</h3>
      <p style="font-size:.92rem">Scouters can submit their ranks, merit badges and awards online. You will find this method to be easy, convenient, and accurate because you will enter the information yourself. After your information is entered, Unit leaders can approve all of your earned items and it will automatically update directly into the BSA’s official youth member record.</p>
      <a class="btn" href="https://scoutbook.scouting.org/" target="_blank" rel="noopener">Open Scoutbook</a>
    </div>
  </div>
</section>
''')

# ---------------------------------------------------------------- CALENDAR
page("/troopcalendar", "TROOP CALENDAR", desc="Upcoming Miami Troop 143 meetings, campouts and events.",
     extra_js='<script src="/js/ical.min.js" defer></script>\n<script src="/js/calendar.js" defer></script>\n',
     body='''
<div class="wrap page-head"><h1 class="tag-title">Troop Calendar</h1></div>
<section class="wrap" style="padding-bottom:3rem">
  <div class="cal" id="troop-calendar">
    <div class="cal-bar">
      <div class="seg"><button type="button" data-today>Today</button><button type="button" data-prev aria-label="Previous month">‹ Back</button><button type="button" data-next aria-label="Next month">Next ›</button></div>
      <h2 class="cal-title" aria-live="polite">Calendar</h2>
      <div class="seg"><button type="button" data-view="month" aria-pressed="true">Month</button><button type="button" data-view="agenda" aria-pressed="false">Agenda</button></div>
    </div>
    <div class="cal-body"><div class="cal-status">Loading the troop calendar…</div></div>
  </div>
  <div class="subscribe">
    <a class="btn dark" href="https://calendar.google.com/calendar/u/0?cid=bWlhbWl0cm9vcDE0M0BnbWFpbC5jb20" target="_blank" rel="noopener">＋ Add to my Google Calendar</a>
    <a class="btn" href="webcal://calendar.google.com/calendar/ical/miamitroop143%40gmail.com/public/basic.ics">＋ Add to iPhone / Outlook</a>
  </div>
</section>
<div class="cal-pop" id="cal-pop" hidden role="dialog" aria-modal="true" aria-labelledby="cal-pop-title">
  <div class="box"><h3 id="cal-pop-title"></h3><p class="meta"></p><div class="desc"></div><button class="btn" type="button" data-close>Close</button></div>
</div>
''')

# ---------------------------------------------------------------- RESOURCES
page("/resources", "RESOURCES", desc="Uniform checklist, Scoutbook and merit badge resources for Troop 143 Scouts.", body='''
<div class="wrap page-head"><h1 class="tag-title">Resources</h1></div>
<section class="wrap" style="padding-bottom:2rem">
  <div class="uniform reveal">
    <div class="col"><img src="/img/uniform3.webp" alt="Scout uniform shirt" width="546" height="546"><img src="/img/uniform4.webp" alt="Scout uniform pants" width="400" height="400"></div>
    <div>
      <h2>THE UNIFORM:</h2>
      <p>Here are the articles of clothing that are often needed to complete a full Class A BSA uniform inspection:</p>
      <ul><li>Scout Shirt (long or short sleeved)</li><li>Scout Pants</li><li>Scouts BSA Belt</li><li>Scout Socks</li><li>Appropriate Footwear (such as sneakers or hiking boots, no open-toed shoes)</li></ul>
      <ul><li>Shoulder Loops</li><li>American Flag Patch</li><li>Council Patch</li><li>Scout Insignia Patch</li><li>Patrol Patch</li><li>Troop Number Patch</li></ul>
      <ul><li>Rank Patch</li><li>Merit Badge Sash</li><li>Leadership Position Patch</li><li>Troop neckerchief</li><li>Neckerchief Slide</li></ul>
      <p>These can be purchased brand new at the Scoutshop online at <a href="https://www.scoutshop.org" target="_blank" rel="noopener">www.scoutshop.org</a>. You can also get it secondhand on Ebay and sometimes at Goodwill.</p>
    </div>
    <div class="col"><img src="/img/uniform1.webp" alt="Where patches go on the left sleeve and shoulder" width="632" height="771"><img src="/img/uniform2.webp" alt="Where patches go on the right sleeve and pockets" width="622" height="711"></div>
  </div>
</section>
<section class="section stone">
  <div class="wrap">
    <h2 class="slab-title" style="font-size:2.4rem">Learn How to Use…</h2>
    <a href="https://scoutbook.scouting.org/" target="_blank" rel="noopener" style="display:inline-block"><img src="/img/scoutbook_logo.webp" alt="Scoutbook: Connect. Discover. Advance." width="400" height="118" style="box-shadow:var(--shadow)"></a>
  </div>
</section>
<section class="section sky">
  <div class="wrap split reveal">
    <img src="/img/badges.webp" alt="A pile of colorful merit badges" width="900" height="401">
    <div>
      <h2>List of Merit Badges</h2>
      <p>Here's <a href="https://www.scouting.org/skills/merit-badges/all/" target="_blank" rel="noopener"><strong>a list of all Merit Badges available</strong></a>. Click on this link and it will take you to BSA's site. Find a merit badge that interests you and if you click on its link, you'll be taken to a description of what it's about and the requirements for completing it.</p>
      <p>Only one rule: you must let your Scoutmaster know that you want to start a Merit Badge so that we can connect you with the right counselor to make sure you are fulfilling the requirements according to Scouts BSA.</p>
    </div>
  </div>
</section>
''')

# ---------------------------------------------------------------- CAMPING LISTS
def checklist(prefix, groups):
    out = []
    n = 0
    for grp, items in groups:
        if grp:
            out.append(f'<p class="grp">{grp}</p>')
        out.append("<ul>")
        for it in items:
            if isinstance(it, tuple):
                label, subs = it
                n += 1
                out.append(f'<li><label><input type="checkbox" id="{prefix}{n}"><span>{label}</span></label><ul>')
                for s in subs:
                    n += 1
                    out.append(f'<li><label><input type="checkbox" id="{prefix}{n}"><span>{s}</span></label></li>')
                out.append("</ul></li>")
            else:
                n += 1
                out.append(f'<li><label><input type="checkbox" id="{prefix}{n}"><span>{it}</span></label></li>')
        out.append("</ul>")
    return "".join(out)

kitchen = checklist("k", [(None, ["Canopies or Rain Fly", "Reflective Guyline", "Buckets", "Camping Stove", "Propane Tanks", "Propane Lamps", "Folding Tables",
    ("Dry Box (Large Bin)", ["Cutting Boards", "Knife Set", "Serving Plates", "Ladle", "Spatula", "Fry Pan Stainless Steel", "Large Pots with Lid", "Gallon Ziplocks", "Tin Foil", "Trash Bags", "Lighters", "Cleaning Spray", "Dish Soap", "Bleach"]),
    "Water Jugs", "Griddle", "Dutch Oven", "Garbage Popups", "Three Wash Stations"])])
firstaid = checklist("f", [(None, ["Bandaids", "1 Inch Cloth Wrap", "Compression Wrap", "Moleskin", "Scissors", "Safety Pins", "Antibiotic Cream", "Burn Cream", "Hydrocortisone", "Bug Spray", "Sunscreen", "Nonstick Burn Pads", "Hand Sanitizer"])])
misc = checklist("m", [(None, ["Rope", "Flint and Steel Fire Starter", "Ax", "Saw", "Stakes for Ax Yard (Bundle of 24)", "Games", "Wood for Pioneering"])])
personal = checklist("p", [
    ("CAMPING EQUIPMENT", ["Tent, poles, stakes", "Tent footprint (ground cover for under your tent)", "Extra tarp or canopy", "Sleeping bag or blanket", "Sleeping pad or cot", "Pillow", "Camp chair", "Headlamp or flashlight (extra batteries)", "Fan if applicable"]),
    ("CLOTHES", ["Class A Uniform", "Class B shirts", "Sleepwear", "Shoes: hiking/walking shoes", "Rain jacket or poncho", "Swimsuit if applicable", "Water shoes for shower", "Jacket or hoodie for warmth if applicable"]),
    ("PERSONAL ITEMS", ["Scout Handbook", "Sunscreen", "Insect repellant", "First-aid kit", "Prescription medications", "Toothbrush, toiletries", "Soap", "Water bottle", "Mess kit", "Towel"]),
])
page("/campinglists", "Camping Lists", desc="Troop and personal gear checklists for Troop 143 campouts.", body=f'''
<section class="tent-hero" role="img" aria-label="View out of a tent onto a forest">
  <h1><span>Use These Lists as</span><br><span>Guides for Campouts!</span></h1>
</section>
<section class="section sky">
  <div class="wrap">
    <h2 class="street-title" style="font-family:var(--slab);font-size:2.6rem">Troop Checklist</h2>
    <div class="checklists">
      <div class="checklist reveal"><img src="/img/camp_kitchen.webp" alt="Camp kitchen set up on a table" width="900" height="675"><div class="body"><h3>Patrol Kitchens</h3>{kitchen}</div></div>
      <div class="checklist reveal"><img src="/img/first_aid.webp" alt="First aid kit supplies" width="400" height="400"><div class="body"><h3>First Aid Kits</h3>{firstaid}</div></div>
      <div class="checklist reveal"><img src="/img/camp_games.webp" alt="Giant tic-tac-toe built from sticks at camp" width="504" height="502"><div class="body"><h3>Miscellaneous</h3>{misc}</div></div>
    </div>
  </div>
</section>
<section class="section stone">
  <div class="wrap">
    <h2 class="street-title" style="font-family:var(--slab);font-size:2.6rem">Personal Gear Checklist</h2>
    <div class="split reveal" style="align-items:start">
      <img src="/img/personal_gear.webp" alt="Camping gear laid out on the ground" width="900" height="600">
      <div class="checklist" style="box-shadow:none">{personal}</div>
    </div>
    <p class="list-tools">Tick items off as you pack. Your ticks stay on this device. <button class="btn" type="button" data-clear-lists>Clear my ticks</button> <button class="btn dark" type="button" data-print>Print lists</button></p>
  </div>
</section>
''')

# Class B shirts are ordered on /swag; /class-b-order redirects there (site/_redirects).

# ---------------------------------------------------------------- SWAG
# Class B shirt: one Fourthwall product per chest design. To add a patrol, create the
# product in Fourthwall and add a line here (label, product link, front and back pictures).
SHOP = "https://miami-troop-143-shop.fourthwall.com/products/"
IMG = "https://cdn.fourthwall.com/customizations/sh_b61c2e0c-c379-4df3-bfa4-7ec9841f33a2/"
class_b = [
    ("Cat Herders", "troop-143-class-b-cat-herders-patrol-2",
     "69fa0770-976f-477e-9cdc-7583de33809a.webp", "f90ce460-b451-48bc-846e-7f52957b1354.webp"),
    ("Chairiffs", "troop-143-class-b-chairiffs-patrol",
     "c4e96496-bd39-43bc-a53f-1b6f4c85dbdb.webp", "8a4231ee-9dd6-4781-b082-1312fed0fe45.webp"),
    ("Exploding Dogs", "troop-143-class-b-exploding-dogs-patrol-2",
     "c3fa1bc2-0371-471e-ad23-4ab25bf6c847.webp", "06e8e6d5-dc89-4d90-856e-cf947e8bb9e8.webp"),
    ("Peacocks", "troop-143-class-b-peacocks-patrol",
     "b01c1a30-237b-46d0-9a40-0ce3680783f2.webp", "f1626893-5d0a-4869-81c2-ca80278c46a9.webp"),
    ("Troop Eagle (no patrol)", "troop-143-class-b-troop-eagle",
     "a60e98e4-501b-48fa-ad7f-e23426d1f79f.webp", "32cfbb4f-8f02-48fd-ae77-0efeb544c354.webp"),
]
cb_options = "".join(f"<option>{label}</option>" for label, *_ in class_b)
cb_data = json.dumps([{"url": SHOP + slug, "front": IMG + front, "back": IMG + back} for _, slug, front, back in class_b])
# Other troop gear (all with the troop eagle): (name, starting price, product link, picture).
gear = [
    ('Embroidered Hoodie', "$40", "troop-143-embroidered-hoodie", "dbfa10e2-a4c5-4419-8925-9a58b4265efa.webp"),
    ('World Tour to Eagle Hoodie', "$45", "troop-143-world-tour-to-eagle-hoodie", "e108385b-e31a-446a-b4bf-f80f369aed91.webp"),
    ('World Tour Long Sleeve Tee', "$29", "troop-143-world-tour-to-eagle-long-sleeve-tee", "1bbc1c0a-8e7f-43b6-bf16-aca9210cdb21.webp"),
    ('Embroidered Dad Hat', "$24", "troop-143-embroidered-dad-hat", "94ebcfec-9b25-421d-9c3b-7f4cf6f7271c.webp"),
    ('Embroidered Beanie', "$24", "troop-143-embroidered-beanie", "0e2d419a-4f27-4057-bd07-33df62b0689b.webp"),
    ('Eagle Tote Bag', "$24", "troop-143-eagle-tote-bag", "b7c24788-75b9-4bf4-869b-790028db0d05.webp"),
    ('World Tour Drawstring Bag', "$22", "troop-143-world-tour-to-eagle-drawstring-bag", "36a10142-2d70-480c-b5b0-26122c49f5bc.webp"),
    ('Eagle Laptop Sleeve', "$32", "troop-143-eagle-laptop-sleeve", "b91940c3-1384-441b-b5c9-f7928311d79d.webp"),
    ('Eagle Water Bottle', "$22", "troop-143-eagle-water-bottle", "c9ff66a8-b5fa-4346-9b0c-d33f16705215.webp"),
    ('Logo Sticker', "$6", "troop-143-logo-sticker", "89adbef0-57fe-4a67-a5fc-e057c8c25d71.webp"),
]
swag = "".join(f'<a class="swag-item gear reveal" href="{SHOP + slug}" target="_blank" rel="noopener">'
                f'<img src="{IMG + pic}" alt="Troop 143 {html.escape(n)}" width="768" height="1024" loading="lazy">'
                f'<h3>{html.escape(n)}</h3><p class="gear-price">{p}</p></a>' for n, p, slug, pic in gear)
_, cb_slug, cb_front, cb_back = class_b[0]
page("/swag", "SWAG", desc="Order the Troop 143 Class B shirt with your patrol symbol, plus hoodies, hats, bags and more troop gear.", body=f'''
<div class="wrap page-head"><h1 class="tag-title">Troop 143 Swag</h1></div>
<section class="wrap" style="padding-bottom:3rem">
  <div class="swag-note reveal">
    <h2>Class B Shirts Are Here!</h2>
    <p style="margin:0">Order any time. Each shirt is printed when you order it and shipped to your home.</p>
  </div>
  <div class="classb reveal" id="class-b">
    <div class="classb-pics">
      <img id="cb-front" src="{IMG + cb_front}" alt="Front of the Troop 143 Class B shirt" width="768" height="1024">
      <img id="cb-back" src="{IMG + cb_back}" alt="Back of the Troop 143 Class B shirt: World Tour to Eagle" width="768" height="1024">
    </div>
    <div class="classb-info">
      <h3>Troop 143 Class B Shirt</h3>
      <p class="classb-price">$25 <span>(2XL $27 &middot; 3XL $29 &middot; 4XL $31)</span></p>
      <ul>
        <li><b>Back:</b> World Tour to Eagle</li>
        <li><b>Chest:</b> your scout&rsquo;s patrol symbol, or the Troop 143 eagle</li>
        <li>Ocean blue, unisex sizes XS&ndash;4XL</li>
        <li>DTF printed, so it won&rsquo;t crack or fade in the wash</li>
      </ul>
      <label for="cb-patrol">Choose your patrol</label>
      <select id="cb-patrol">{cb_options}</select>
      <a id="cb-buy" class="btn" href="{SHOP + cb_slug}" target="_blank" rel="noopener">Pick size &amp; order &rarr;</a>
      <p class="classb-small">Opens our Fourthwall shop, where you choose the size and check out. Every purchase supports Troop 143.</p>
    </div>
  </div>
  <h2 class="swag-more">More Troop Gear</h2>
  <p class="swag-sub">Tap any item to pick a size or color and order from our Fourthwall shop.</p>
  <div class="swag-grid">{swag}</div>
</section>
<script>
(function(){{var P={cb_data};var s=document.getElementById("cb-patrol"),b=document.getElementById("cb-buy"),f=document.getElementById("cb-front"),k=document.getElementById("cb-back");
s.addEventListener("change",function(){{var p=P[s.selectedIndex];b.href=p.url;f.src=p.front;k.src=p.back;}});
P.forEach(function(p){{new Image().src=p.front;}});}})();
</script>
''')

# ---------------------------------------------------------------- ABOUT
page("/about-us", "ABOUT US", desc="Meeting times, location and membership costs for Miami Troop 143.", body='''
<div class="wrap page-head"><h1 class="tag-title">About Us</h1></div>
<section class="wrap" style="padding-bottom:3rem">
  <div class="about-grid reveal">
    <iframe title="Map to Plymouth Congregational Church" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
      src="https://maps.google.com/maps?q=Plymouth%20Congregational%20Church%2C%203400%20Devon%20Rd%2C%20Miami%2C%20FL%2033133&z=15&output=embed"></iframe>
    <div class="center">
      <h2>Meetings:</h2>
      <p><strong>Troop 143</strong> meets Wednesdays from 7 to 8:30 pm<br><span class="muted">(Always Check the Chat for Any Changes)</span></p>
      <p>Plymouth Congregational Church<br>McNaughton Hall<br>3400 Devon Rd<br>Miami, FL 33133</p>
    </div>
  </div>
  <div class="costs reveal">
    <div><h2>Costs:</h2><img src="/img/piggy_bank.webp" alt="Piggy bank" width="500" height="500"></div>
    <div>
      <p>The membership fee for Scouting is $140 per year, ($85 National fee, $55 Council fee). There is a $25 One-Time Joining fee when you first sign up. Membership for adults is $115 per year, ($65 National fee, $50 Council fee).</p>
      <table class="fee-table">
        <tr><th>Who</th><th>National</th><th>Council</th><th>Per year</th></tr>
        <tr><td>Scout</td><td>$85</td><td>$55</td><td><strong>$140</strong> (+ $25 one-time joining fee)</td></tr>
        <tr><td>Adult</td><td>$65</td><td>$50</td><td><strong>$115</strong></td></tr>
        <tr><td>Troop 143 dues</td><td colspan="2">$150 in September + $150 in February</td><td><strong>$300</strong></td></tr>
      </table>
      <p>Troop 143 requests $300 in annual membership dues for scouts, payable throughout the year = $150 in September, $150 in February.</p>
      <p>Other costs for uniforms, certain activities, and camping trips are not included in the membership fees or dues.</p>
      <p style="margin:0">Fundraising opportunities will be organized to help keep costs low and help fund more expensive outings, such as summer camp.</p>
    </div>
  </div>
</section>
''')

# ---------------------------------------------------------------- CONTACT
page("/contact", "CONTACT", desc="Contact Miami Troop 143.", body=f'''
<div class="wrap page-head"><h1 class="tag-title">Contact Us</h1></div>
<section class="wrap" style="padding-bottom:3rem">
  <div class="panel contact reveal">
    <div>
      <span class="chip">Info:</span>
      <address>Tel: <a href="tel:+13057905067">305.790.5067</a><br><a href="mailto:miamitroop143@gmail.com">miamitroop143@gmail.com</a></address>
      <span class="chip">Find us:</span>
      <address>Plymouth Congregational Church, McNaughton Hall<br>3400 Devon Rd, Miami, FL 33133</address>
    </div>
    <form id="contact-form" novalidate>
      <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="row">
        <div class="field"><label for="cf-name">Name</label><input id="cf-name" name="name" required autocomplete="name"></div>
        <div class="field"><label for="cf-email">Email</label><input id="cf-email" name="email" type="email" required autocomplete="email"></div>
      </div>
      <div class="field"><label for="cf-subject">Subject</label><input id="cf-subject" name="subject" required></div>
      <div class="field"><label for="cf-msg">Message</label><textarea id="cf-msg" name="message" required></textarea></div>
      <button class="btn dark" type="submit">Submit</button>
      <div class="form-msg" aria-live="polite" hidden></div>
    </form>
  </div>
</section>
''')

# ---------------------------------------------------------------- EAGLES
eagles = [
    ("Federico Galeazzi", "3/2024", "/img/eagle_federico.webp", "Federico Galeazzi in uniform in front of an American flag", False,
     "My project was a 3 part project that helped clear out Microplastics in the Biscayne Bay Area and raise awareness about the issue of microplastics as a whole. It consisted of a first weekend to build our own sieves to use at the project, followed by a big cleanup day, where volunteers kayaked to Clarington Island and spent 7 hours clearing microplastics using the sieves, and cleaning up normal trash as well. The last part of the project is an awareness campaign consisting of making keychains out of resin and the collected microplastics, and distributing them along with microplastic pamphlets to make the issue of microplastics known."),
    ("Justin Pastor", "12/2024", "/img/eagle_justin.webp", "Justin Pastor in uniform in front of an American flag", False,
     "My project consisted of building two bird boxes for Eastern Screech Owls, an owl type native to South Florida. The bird boxes were placed on the Tropical Audubon Society's property, the Doc Thomas House. The primary purpose of bird boxes is to provide protection for owls. Owls will be able to seek shelter in the bird boxes when it is raining, during windy conditions, or in any other heavy weather conditions. The secondary purpose of the bird boxes is to provide a safe area for the owls to raise their offspring. The bird boxes are helpful to the Tropical Audubon Society as they aid them in protecting native species of birds in South Florida."),
    ("Hannah Pascul-Florez", "11/2025", "/img/eagle_hannah_photo.webp", "Hannah Pascul-Florez in uniform in front of an American flag", False,
     "The goal of my project was to educate the community about the urgent need for blood and platelet donors while also hosting a blood drive event. Leading up to the event, I created educational materials, including flyers with QR codes linking to informational videos. With the help of volunteers, we welcomed donors, shared lifesaving facts, and encouraged long-term participation in blood donation. The impact of this project goes beyond just the blood collected that day, which doubled my original goal of 20 donors. By raising awareness, the project inspired members of the community to continue donating in the future, helping to ensure that local hospitals have the blood and platelets they need to save lives."),
]
entries = "".join(
    f'''<article class="eagle-entry reveal"><div class="n">{i}</div><div><h2>{n}</h2><p class="date">{d}</p><p>{t}</p></div>
<figure><img src="{img}" alt="{alt}" {'class="emblem"' if emb else ''} loading="lazy"></figure></article>'''
    for i, (n, d, img, alt, emb, t) in enumerate(eagles, 1))
page("/projects", "OUR EAGLE SCOUTS", desc="Troop 143's Eagle Scouts and their service projects.", body=f'''
<section class="wrap page-sheet">
  <div class="eagles-head"><h1 class="flag-title" style="font-size:1.8rem;margin:0">Troop 143's Eagle Scout Page</h1><img src="/img/eagle_emblem.webp" alt="National Eagle Scout Association emblem" width="110"></div>
  {entries}
</section>
''')

# ---------------------------------------------------------------- DONATE
page("/donate", "DONATE", desc="Support Miami Troop 143 through our 501(c)(3) charter organization, Parents of Miami Scouts.", body='''
<div class="wrap page-head"><h1 class="tag-title">Support Us</h1></div>
<section class="wrap" style="padding-bottom:3rem">
  <div class="panel">
    <div class="donate">
      <p class="reveal">The Charter Organization, PARENTS OF MIAMI SCOUTS, is a grand supporter of the scouting program and takes pride in their mission of inclusivity and compassionate approach to scouting. We strive to teach our young people the importance of living by the Scout Oath and Law, a love of the outdoors, and a commitment to developing leadership skills. Our program is designed to encourage our youth to grow and learn life skills while also having fun and making friends. We are dedicated to creating leaders in our youth and helping them reach their full potential.</p>
      <img class="heart-beat" src="/img/donate_heart.webp" alt="Heart made of words: donate, give, love, giving, money, food" width="900" height="675">
      <div class="reveal"><p>Our Charter Organization relies on donations from generous supporters like you to help us continue their mission. We welcome donations of all kinds, whether monetary or in-kind, to help us raise funds for things like a troop trailer, send a low-income youth to summer camp, or purchase equipment and materials for camping. Your donations are tax deductible since the Charter Organization is a non-profit 501(c)(3). Please consider making a donation to help continue the mission of teaching youth leadership and life skills, and creating lifelong memories.</p><p style="margin:0">Thank you for your support!</p></div>
    </div>
    <div class="cta"><h2>WE WELCOME YOUR DONATION</h2><br><a class="btn dark" style="font-size:1.1rem;padding:.9rem 2.4rem" href="https://checkout.square.site/merchant/MLCZ4XR0TV2K8/checkout/SXPUMGQSFWVSDXA4F72323MI" target="_blank" rel="noopener">DONATE</a></div>
  </div>
</section>
''')

# ---------------------------------------------------------------- 404
page("/404.html", "Page not found", body='''
<section class="wrap" style="text-align:center;padding:4rem 0">
  <h1 class="street-title">Lost on the trail?</h1>
  <p>That page isn't here. It may have moved when we updated the website.</p>
  <p><a class="btn" href="/">Back to Troop Home</a> <a class="btn dark" href="/troopcalendar">Troop Calendar</a></p>
</section>
''')
