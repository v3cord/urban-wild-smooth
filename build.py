"""Builds the six v8 pages (Option E, watercolour). Run: python build.py
Photos with painted edges live in img/."""
from pathlib import Path
from urllib.parse import quote
from PIL import Image

OUT = Path(__file__).parent
IMG = "assets/"
NAV = [("expeditions", "Expeditions"), ("climb", "Climb"), ("organisations", "Organisations"), ("events", "Events"), ("about", "About")]


def wa(text, number="917763807469"):
    return f"https://wa.me/{number}?text={quote(text)}"


def btn(label, href, cls=""):
    return f'<a class="btn {cls}" href="{href}">{label}</a>'


def paint(src, alt, cls=""):
    """A photo with a painted edge, from img/."""
    w, h = Image.open(OUT / "img" / f"{src}.webp").size
    return f'<img class="paint {cls}" src="img/{src}.webp" width="{w}" height="{h}" alt="{alt}">'


def steps(items):
    return '<ol class="steps">' + "".join(
        f"<li><b>{i:02}</b><strong>{t}</strong><p>{d}</p></li>" for i, (t, d) in enumerate(items, 1)) + "</ol>"


def cards(items, cls=""):
    return f'<div class="cards {cls}">' + "".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t, d in items) + "</div>"


def qa(items):
    return '<dl class="qa">' + "".join(f"<dt>{q}</dt><dd>{a}</dd>" for q, a in items) + "</dl>"


def title(head, line, button, photo, alt):
    return f'''<section class="title"><div class="wrap">
<div><h1>{head}</h1><p>{line}</p>{button}</div>{paint(photo, alt)}
</div></section>'''


def page(slug, name, desc, body):
    links = "".join(f'<li><a href="{s}.html"{" aria-current=page" if s == slug else ""}>{n}</a></li>' for s, n in NAV)
    html = f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name}</title><meta name="description" content="{desc}">
<link rel="icon" href="assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Montserrat:wght@400;500;600&display=swap">
<link rel="stylesheet" href="styles.css"></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="head"><div class="wrap">
<details class="menu"><summary aria-label="Menu"><i></i><i></i><i></i></summary><ul>{links}<li><a href="about.html#contact">Contact</a></li></ul></details>
<nav class="nav" aria-label="Main"><ul>{links}</ul></nav>
<a class="logo" href="index.html"><img src="img/logo-basalt.png" width="374" height="162" alt="UrbanWild home"></a></div></header>
<main id="main">{body}</main>
<footer class="foot"><div class="wrap">
<img src="{IMG}logo-cream.png" alt="UrbanWild">
<div><h2>Contact</h2><p><a href="tel:+917763807469">+91 77638 07469</a><br><a href="mailto:hemant@urbanwild.in">hemant@urbanwild.in</a><br><a href="https://instagram.com/urbanwildindia">Instagram @urbanwildindia</a></p></div>
<div><h2>Explore</h2><ul>{links}<li><a href="about.html#contact">Contact</a></li></ul>
<small>UrbanWild™ is an initiative of Peak Born Pvt. Ltd.</small></div>
</div></footer></body></html>'''
    (OUT / f"{slug}.html").write_text(html, encoding="utf-8")


WAITLIST = wa("Hi, I'd like to join the UrbanWild Climb waitlist.")

# ---------------------------------------------------------------- Home
# Last day, days, month, type, name, place, one line. A card disappears by itself after its last day.
EVENTS = [
    ("2027-01-31", "22–31", "January 2027", "Expedition", "Kilimanjaro: Roof of Africa", "Tanzania", "Stand on the roof of Africa, 5,895&nbsp;m."),
    ("2027-02-21", "21", "February 2027", "Trail race", "Similipal Wild Ultra", "Similipal National Park, Odisha", "50 km and 25 km through a tiger reserve. 100 runners."),
    ("2027-03-14", "7–14", "March 2027", "Expedition", "Patagonia: The Last Wild", "Southern Aysén, Chile", "Glacial lagoons, marble caves and a glacier crossing."),
    ("2027-03-29", "21–29", "March 2027", "Expedition", "South Africa: The Wild South", "South Africa", "A nine-day wilderness journey."),
    ("2027-05-11", "2–11", "May 2027", "Expedition", "Annapurna Base Camp", "Nepal", "A moderate trek to 4,130&nbsp;m."),
]


EVENTS.sort()  # soonest first, whatever order they are typed in


def next_up(days, month, kind, name, place):
    """Date, short name and link for the "Next up" card: 22–31 Jan 2027, Kilimanjaro, Tanzania."""
    m, year = month.split()
    short, country = name.split(":")[0], place.split(", ")[-1]
    label = short if short == country else f"{short}, {country}"
    return f"{days} {m[:3]} {year}", label, "events.html" if kind == "Trail race" else "expeditions.html#departures"


def event_card(end, days, month, kind, name, place, line):
    race = kind == "Trail race"
    link = '<a href="events.html">See the race</a>' if race else f'<a href="{wa(f"Hi, I would like to know about {name}.")}">Enquire</a>'
    first = end == EVENTS[0][0]
    when, label, page_link = next_up(days, month, kind, name, place)
    return f'''<article data-end="{end}" data-when="{when}" data-label="{label}" data-href="{page_link}"{' class="open"' if first else ""}>
<button type="button" aria-expanded="{"true" if first else "false"}"><b>{days}</b><span>{month}</span><strong>{name}</strong></button>
<div class="more"><p class="kind">{kind}</p><h3>{place}</h3><p>{line}</p>{link}</div></article>'''


LOGOS = [
    ("tata-power.svg", "Tata Power"), ("tata-motors.svg", "Tata Motors"), ("air-india.svg", "Air India"), ("apollo-tyres.svg", "Apollo Tyres"),
    ("icici-bank.svg", "ICICI Bank"), ("hul.svg", "Hindustan Unilever"), ("itc.svg", "ITC"), ("iim-indore.svg", "IIM Indore"),
    ("iim-calcutta.svg", "IIM Calcutta (Kolkata)"), ("xlri.png", "XLRI"), ("hockey-india.svg", "Hockey India, Indian Women’s Hockey Team"), ("odisha.svg", "Government of Odisha"),
]


def logo_row(copy=False):
    """The row is printed twice so the loop has no gap. Screen readers skip the copy."""
    items = "".join(f'<li><img src="{IMG}logos/{f}" alt="{"" if copy else n}"></li>' for f, n in LOGOS)
    return f'<ul{" aria-hidden=true" if copy else ""}>{items}</ul>'


REVIEWS = [
    ("The hardest thing I have done, and the best planned. The team read my limits better than I did.", "Sonal Goel, IAS officer, Kilimanjaro"),
    ("I signed up for a trek and came back from a leadership course.", "Ankit Kumar, PGP student, IIM Indore"),
    ("I have joined outdoor leadership programmes with other organisations. Urbanwild has been the most amazing of them all.", "Prof. Ajit Phadnis, IIM Indore"),
    ("When a forest fire broke out on the mountain, the team stayed calm and found a separate route.", "Jeffrey P. Hatch, USA, Kilimanjaro"),
]
panels = [
    ("expeditions", "scramble", "Expeditions", "Small-group journeys in the Himalaya, Africa and beyond, led by an Everest summiteer.", "See 2027 departures"),
    ("climb", "climber", "Climb", "A climbing academy in Bengaluru for every age and level. Opening 2027.", "See the academy"),
    ("organisations", "iim-card", "Organisations", "Leadership programmes that use the outdoors as the classroom.", "Work with us"),
    ("events", "falls-card", "Events", "Similipal Wild Ultra, 21 February 2027. 50 km and 25 km through a tiger reserve.", "See events"),
]
NEXT = next_up(*EVENTS[0][1:6])  # events.js moves this on as each event ends
page("index", "UrbanWild | Climb, explore, lead", "Climb in your city. Journey to the world’s great ranges.", f'''
<section class="hero"><picture><source media="(max-width:760px)" srcset="img/falls-card.webp"><img src="img/falls-wide.webp" alt="A waterfall dropping through thick forest at Similipal" fetchpriority="high"></picture>
<div class="wrap"><h1 class="wide"><span><i aria-hidden="true">01</i>Treks</span> <span><i aria-hidden="true">02</i>Climbs</span> <span><i aria-hidden="true">03</i>Expeditions</span></h1>
<h1 class="small"><small>From</small> <b>Urban</b> <small>spaces to the</small> <b>Wild</b></h1>
<p class="wide">From urban spaces to the wild. Climb in your city, journey to the world’s greatest ranges.</p>
<p class="small">Climb in your city. Journey to the world’s greatest ranges.</p>
{btn("Find your adventure", "expeditions.html#level")}
<a class="next" href="{NEXT[2]}"><span><small>Next up · <time>{NEXT[0]}</time></small><b>{NEXT[1]}</b></span><i aria-hidden="true">→</i></a></div></section>
<section class="offer wrap"><h2>What we offer</h2><div class="panels">''' + "".join(
    f'<a class="panel" href="{s}.html">{paint(p, "")}<h3>{n}</h3><p>{d}</p><span>{l}</span></a>'
    for s, p, n, d, l in panels) + f'''</div></section>
<section class="wrap feature" data-end="2027-02-21">{paint("trekkers-wide", "Three trekkers crossing open grassland towards the Similipal hills")}
<div><p class="kind">21 Feb 2027 · Similipal, Odisha</p><h2>Similipal Wild Ultra</h2><p>Barehipani 50K · Uski 25K · 100 runners</p>
<p class="acts">{btn("Apply now", "events.html#enter")}<a href="expeditions.html#departures">See departures</a></p></div></section>
<div class="wall">
<section class="wrap upcoming"><h2>Upcoming key events</h2>
<div class="events">{"".join(event_card(*e) for e in EVENTS)}</div></section>
<section class="wrap row"><div class="text"><h2>Founded by people who have been there</h2>
<p>Hemant Gupta survived the 2015 Nepal earthquake at Camp 2 on Everest, then summited in 2017. Akanksha Goyal is a climber and high-altitude trekker.</p>
<p>Both left long careers at the Tata Group and moved to Bengaluru to build UrbanWild full-time.</p>
<p><strong>600+ nights in the wilderness. 50+ expeditions led.</strong></p>
<p><a href="about.html">Our story</a></p></div>{paint("founders", "Hemant Gupta and Akanksha Goyal in front of a climbing wall")}</section>
<section class="wrap row stack"><div class="text"><h2>Every journey runs in three parts</h2></div>
{steps([("Prepare", "A fitness plan, gear guidance and a briefing weeks before you leave."), ("Immerse", "Small groups, certified guides, daily health checks and evening reflection circles."), ("Integrate", "Your certificate, photos, and the stories and lessons you bring home.")])}</section>
<section class="wrap row">{paint("community", "A group of young climbers sitting in front of a training wall")}
<div class="text"><h2>New to climbing?</h2>{qa([
    ("I have never climbed. Can I come?", "Yes. Book a first-timer session and a coach takes you through the basics."),
    ("Do I need a partner?", "No. Bouldering and auto-belay lines need no partner."),
    ("Is it safe?", "Every new climber gets a safety briefing, and the floor is fully padded.")])}
{btn("Join the waitlist", WAITLIST)}</div></section>
<section class="wrap reviews" aria-label="Reviews">
<div class="window"><div class="track">{"".join(f'<figure><blockquote>“{q}”</blockquote><figcaption>{n}</figcaption></figure>' for q, n in REVIEWS)}</div></div></section>
<section class="trust"><h2>Trusted by</h2>
<div class="logos"><div class="belt">{logo_row()}{logo_row(copy=True)}</div></div></section>
</div><script src="reviews.js"></script><script src="events.js"></script>''')

# ---------------------------------------------------------------- Expeditions
trips = [
    ("Kilimanjaro: Roof of Africa", "Tanzania", "5,895 m", "Moderate–Strenuous", "22–31 Jan"),
    ("Patagonia: The Last Wild", "Southern Aysén, Chile", "1,430 m", "Moderate", "7–14 Mar"),
    ("South Africa: The Wild South", "South Africa", "", "", "21–29 Mar"),
    ("Annapurna Base Camp", "Nepal", "4,130 m", "Moderate", "2–11 May"),
    ("Manali–Leh Cycling Expedition", "Himachal, Ladakh", "5,328 m", "Strenuous", "2–12 Jul"),
    ("Markha Valley Trek", "Ladakh", "5,260 m", "Moderate", "19–25 Jul"),
    ("Kang Yatse II Summit", "Ladakh", "6,250 m", "Strenuous, technical", "26 Jul–4 Aug"),
    ("Mt Elbrus Climb", "Russia", "5,642 m", "Strenuous", "8–15 Aug"),
    ("Sham Valley Trek", "Ladakh", "", "", "Dates soon"),
    ("Alps: Tour du Mont Blanc", "France, Switzerland, Italy", "2,665 m", "", "Dates soon"),
    ("Trails of Odisha", "Odisha", "1,672 m", "", "Dates soon"),
]
rows = "".join(
    f'<tr><th scope="row">{n}</th><td>{w}</td><td{" data-l=Dates" if d[0].isdigit() else ""}>{d}</td>'
    + (f'<td data-l="Highest point">{h}</td>' if h else "<td></td>")
    + (f'<td data-l="Grade">{g}</td>' if g else "<td></td>")
    + f'<td><a href="{wa(f"Hi, I would like to know about {n}.")}">Enquire</a></td></tr>' for n, w, h, g, d in trips)
page("expeditions", "Expeditions | UrbanWild", "UrbanWild 2027 departures: Kilimanjaro, Patagonia, Ladakh, Elbrus and more.",
     title("Signature expeditions", "Eight to ten journeys a year. Small groups, certified guides, and a plan that starts eight weeks before you fly.",
           btn("See 2027 departures", "#departures"), "uhuru", "UrbanWild team at Uhuru Peak, Kilimanjaro") + f'''
<div class="wall"><section class="wrap block" id="departures"><h2>2027 departures</h2>
<table class="trips"><thead><tr><th>Trip</th><th>Where</th><th>2027 dates</th><th>Highest point</th><th>Grade</th><th>Ask us</th></tr></thead><tbody>{rows}</tbody></table></section>
<section class="wrap block" id="level"><h2>Which trip suits you?</h2>
{cards([
    ("Trail starter", "New to the outdoors. Build a base close to home: a first-timer climbing session and weekend hikes."),
    ("Trekker", "Ready for well-supported multi-day treks. Look at Patagonia or the Odisha trails."),
    ("High-altitude ready", "Ready for long treks above 4,500 m. Look at Kilimanjaro, Annapurna or Tour du Mont Blanc."),
    ("Expedition ready", "Ready for 6,000 m peaks and beyond. Look at Kang Yatse II, Mt Elbrus or Manali–Leh.")], "four")}
<p class="after">{btn("Ask which trip fits you", wa("Hi, can you help me pick a trip that suits my fitness and experience?"))}</p></section>
<section class="wrap block"><h2>More ways to go</h2>
{cards([
    ("Trails of Odisha", "New multi-day treks through Satkosia, Deomali and Tensa–Khandadhar, mapped with Ecotourism Odisha. 220+ km walked so far."),
    ("Private departures", "Your group, your dates. We run any expedition here for friends, family or a team, with the same guides and safety standards."),
    ("The Expedition Club", f'For people who plan their year around a mountain. First access to departures and a training plan. <a href="{wa("Hi, I would like to apply for the Expedition Club.")}">Apply for the Club</a>')])}</section></div>''')

# ---------------------------------------------------------------- Climb
page("climb", "Climb in Bengaluru | UrbanWild", "UrbanWild Climb: a climbing academy in Bengaluru, opening 2027.",
     title("Your weekly dose of the wild", "A climbing academy close to home in Bengaluru, where first-timers, kids and serious climbers train side by side. Opening 2027.",
           btn("Join the waitlist", WAITLIST), "climber", "A climber reaching for a hold on an overhanging wall") + f'''
<div class="wall"><section class="wrap block"><h2>The academy</h2>
{cards([
    ("Bouldering walls", "Short, powerful problems on padded floors. No ropes, no partner needed."),
    ("Rope walls", "Auto-belay and top-rope lines for longer, higher climbs."),
    ("Fresh routes", "New problems set every two weeks, so the wall never gets old."),
    ("Coaching levels", "A clear path from your first climb to leading outdoors."),
    ("Strength and prep", "Hangboards, weights and a training plan for your next expedition."),
    ("Track your progress", "Book, log your climbs and see your level in the app.")])}</section>
<section class="wrap row stack"><div class="text"><h2>First visit</h2><p>Three steps and you are on the wall.</p></div>
{steps([("Book a first-timer session", "60 minutes with a coach, shoes and harness."), ("Sign the waiver online", "Under-18s need a parent to sign."), ("Arrive 15 minutes early", "We lend you shoes and a harness.")])}</section>
<section class="wrap block"><h2>Passes and courses</h2><p>Prices to be announced before opening.</p>
<div class="cards two"><div><h3>Climb</h3><p>Day pass: one visit, all walls</p><p>10-visit pack: valid 3 months</p><p>Monthly membership: unlimited visits, member events</p><p>Annual membership: unlimited visits, 2 guest passes a month, 10% off expeditions</p></div>
<div><h3>Learn</h3><p>Kids’ academy: weekly sessions, levels 1–4</p><p>Learn to boulder: 4 sessions over 2 weeks</p><p>Learn to rope climb: 3 sessions, belay certificate</p><p>Expedition prep: 8-week strength and endurance plan</p></div></div></section></div>''')

# ---------------------------------------------------------------- Organisations
ORG = "mailto:hemant@urbanwild.in?subject=" + quote("Programme enquiry")
page("organisations", "For Organisations | UrbanWild", "Outdoor leadership programmes for companies, campuses and governments.",
     title("Leadership reveals itself when the environment changes", "We take people out of the familiar, so you can see how they really think, decide and work together. Then we bring the lessons back to work.",
           btn("Talk to us", ORG), "iim", "IIM Indore students at a Himalayan camp") + f'''
<div class="wall"><section class="wrap block"><h2>Four formats</h2>
{cards([
    ("Keynotes", "Stories from Everest, elite sport and the boardroom. 30–90 minutes, online or on site."),
    ("Workshops", "Live simulations and team challenges with a facilitated debrief. 2 hours to a day."),
    ("Outdoor offsites", "Rappelling, rafting and hiking with leader rotations. 1–3 days in the Western Ghats."),
    ("Leadership journeys", "A Himalayan or international expedition built as a programme. 3–10 days.")], "four")}</section>
<section class="wrap block"><h2>Who we work with</h2>
{cards([
    ("Companies", "Every programme starts with your goals, your people and your context."),
    ("Campuses", "Himalayan leadership expeditions for MBA and undergraduate cohorts. Rated 4.9/5 by IIM Indore in 2026."),
    ("Executives", "Ascent: an eight-month coached journey ending with five days in the mountains. ₹1,80,000 + 5% GST."),
    ("Governments", "Trail surveys, GPS mapping, carrying-capacity plans and signature events for forest and tourism departments.")], "four")}</section></div>
<section class="band"><div class="wrap"><blockquote>“Hemant turns lessons from the outdoors into the language of management.”</blockquote><cite>Prof. Rohit Kapoor, former Dean, IIM Indore</cite>
<p>{btn("Talk to us", ORG)}</p></div></section>''')

# ---------------------------------------------------------------- Events
RACE = wa("Hi, I'd like to know about the Similipal Wild Ultra.", "919368032759")
race = [("Climb", "About 870 m gain", "About 410 m gain"), ("Places", "40", "60"), ("Start", "7:30 am", "8:30 am"), ("Cut-off", "9 hours", "4 hours 15 minutes"),
        ("Minimum age", "21 years", "18 years"), ("Qualifier", "Chip-timed race of 30 km or more in the last 12 months", "Chip-timed race of 10 km or more in the last 12 months"),
        ("Package from", "₹7,500, with stay and meals", "₹5,500, with stay and meals")]
page("events", "Events | UrbanWild", "Similipal Wild Ultra, climbing nights and community events.",
     title("Similipal Wild Ultra", "Odisha’s first trail race, through a tiger reserve. Sunday 21 February 2027, Similipal National Park. 50 km and 25 km. 100 runners.",
           btn("WhatsApp the race team", RACE), "falls-card", "Waterfall in the forest at Similipal") + f'''
<div class="wall"><section class="wrap block"><h2>Two races</h2>
<table><thead><tr><th><span aria-hidden="true"></span></th><th>Barehipani 50</th><th>Uski 25</th></tr></thead><tbody>{"".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in race)}</tbody></table></section>
<section class="wrap row stack"><div class="text" id="enter"><h2>How to enter</h2><p>Round 1 closes 30 December 2026. Round 2 closes 10 January 2027.</p></div>
{steps([("Apply", "No payment at this stage."), ("Get selected", "Within 3 days of your round closing."), ("Pay", "Within 3 days of selection. You’re in.")])}
<p>{btn("WhatsApp the race team", RACE)}</p></section>
<section class="wrap block"><h2>Also coming up</h2>
{cards([("Climb opening day", "Free taster climbs, meet the coaches, founding memberships. Bengaluru, date to be announced."), ("Community nights", "Talks, films and climbing with the community at UrbanWild Climb. Dates to be announced.")], "two")}</section></div>''')

# ---------------------------------------------------------------- About
page("about", "About | UrbanWild", "The story, founders and contact details of UrbanWild.",
     title("The greatest summit is who you become climbing it", "In the city every week, in the wild when you are ready, and at work, where it matters most.",
           btn("Contact us", "#contact"), "founders", "Hemant Gupta and Akanksha Goyal in front of a climbing wall") + f'''
<div class="wall"><section class="wrap row"><div class="text"><h2>Why UrbanWild exists</h2>
<p>In 2015, while attempting Everest, Hemant Gupta survived the Nepal earthquake at Camp 2. Two years later he went back and stood on the summit. The climb showed him something more powerful than reaching the top: the outdoors changes people.</p>
<p>Over the next ten years he led thousands into the mountains, from first-time trekkers and school students to corporate leaders and Olympians. Every time, he saw the same shift. Confidence replaced doubt. Strangers became teammates.</p></div>
{paint("barafu", "UrbanWild team at Barafu Camp, Kilimanjaro")}</section>
<section class="wrap block"><h2>The founders</h2>
{cards([
    ("Hemant Gupta", "Co-founder and CEO. Everest summiteer, 2017. Fifteen years leading Tata Steel’s sports and adventure programmes. IIT Bombay, NOLS. Visiting faculty, IIM Indore."),
    ("Akanksha Goyal", "Co-founder. Climber and high-altitude trekker. Co-founded the D2C brand Kokedama.in and ran operations and customer relations at Tata Steel USIL.")], "two")}</section>
<section class="wrap block" id="contact"><h2>Let’s plan something</h2>
{cards([
    ("Expeditions", '<a href="mailto:akanksha@urbanwild.in">akanksha@urbanwild.in</a></p><p><a href="tel:+919785449690">+91 97854 49690</a>'),
    ("Similipal Wild Ultra", '<a href="mailto:info@urbanwild.in">info@urbanwild.in</a></p><p><a href="tel:+919368032759">+91 93680 32759</a>'),
    ("Organisations", '<a href="mailto:hemant@urbanwild.in">hemant@urbanwild.in</a></p><p><a href="tel:+917763807469">+91 77638 07469</a>')])}</section></div>''')
