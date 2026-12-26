"""Builds the six v7 pages. Run: python build.py"""
from pathlib import Path
from urllib.parse import quote

OUT = Path(__file__).parent
IMG = "assets/"
NAV = [("expeditions", "Expeditions"), ("climb", "Climb"), ("organisations", "For Organisations"), ("events", "Events"), ("about", "About")]


def wa(text, number="917763807469"):
    return f"https://wa.me/{number}?text={quote(text)}"


def btn(label, href, cls=""):
    return f'<a class="btn {cls}" href="{href}">{label}</a>'


def hold(src, alt, cls=""):
    return f'<img class="hold {cls}" src="{IMG}{src}.webp" alt="{alt}">'


def steps(items):
    return '<ol class="steps">' + "".join(
        f"<li><b>{i}</b><div><strong>{t}</strong>{d}</div></li>" for i, (t, d) in enumerate(items, 1)) + "</ol>"


def cards(items, cls=""):
    return f'<div class="cards {cls}">' + "".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t, d in items) + "</div>"


def qa(items):
    return '<dl class="qa">' + "".join(f"<dt>{q}</dt><dd>{a}</dd>" for q, a in items) + "</dl>"


def title(colour, head, line, button, photo, alt):
    return f'''<section class="title c-{colour}"><div class="wrap">
<div><h1>{head}</h1><p>{line}</p>{button}</div>{hold(photo, alt, "b")}
</div></section>'''


def page(slug, name, desc, body):
    links = "".join(f'<li><a href="{s}.html"{" aria-current=page" if s == slug else ""}>{n}</a></li>' for s, n in NAV)
    html = f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name}</title><meta name="description" content="{desc}">
<link rel="icon" href="assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Montserrat:wght@500;600;700&display=swap">
<link rel="stylesheet" href="styles.css"></head><body>
<header class="head"><div class="wrap"><a href="index.html"><img src="{IMG}logo-cream.png" alt="UrbanWild home"></a>
<nav class="nav" aria-label="Main"><ul>{links}</ul></nav>
<details class="menu"><summary>Menu</summary><ul>{links}</ul></details></div></header>
<main>{body}</main>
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
    ("2027-01-31", "22–31", "January 2027", "Expedition", "Kilimanjaro: Roof of Africa", "Tanzania", "Stand on the roof of Africa, 5,895 m."),
    ("2027-02-21", "21", "February 2027", "Trail race", "Similipal Wild Ultra", "Similipal National Park, Odisha", "50 km and 25 km through a tiger reserve. 100 runners."),
    ("2027-03-14", "7–14", "March 2027", "Expedition", "Patagonia: The Last Wild", "Southern Aysén, Chile", "Glacial lagoons, marble caves and a glacier crossing."),
    ("2027-03-29", "21–29", "March 2027", "Expedition", "South Africa: The Wild South", "South Africa", "A nine-day wilderness journey."),
    ("2027-05-11", "2–11", "May 2027", "Expedition", "Annapurna Base Camp", "Nepal", "A moderate trek to 4,130 m."),
]


def event_card(end, days, month, kind, name, place, line):
    race = kind == "Trail race"
    link = '<a href="events.html">See the race</a>' if race else f'<a href="{wa(f"Hi, I would like to know about {name}.")}">Enquire</a>'
    first = end == EVENTS[0][0]
    return f'''<article data-end="{end}"{' class="open"' if first else ""}>
<button type="button" class="c-{"amber" if race else "sky"}" aria-expanded="{"true" if first else "false"}"><b>{days}</b><span>{month}</span><strong>{name}</strong></button>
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
    ("expeditions", "sky", "kili/rock-scramble", "Expeditions", "Small-group journeys in the Himalaya, Africa and beyond, led by an Everest summiteer.", "See 2027 departures"),
    ("climb", "orange", "climber", "Climb", "A climbing academy in Bengaluru for every age and level. Opening 2027.", "See the academy"),
    ("organisations", "charcoal", "iim-indore-himalaya", "Organisations", "Leadership programmes that use the outdoors as the classroom.", "Work with us"),
    ("events", "amber", "ig/similipal-falls", "Events", "Next: Similipal Wild Ultra, 21 February 2027. 50 km and 25 km through a tiger reserve.", "See events"),
]
page("index", "UrbanWild | Climb, explore, lead", "Climb in your city. Journey to the world’s great ranges.", f'''
<section class="hero"><div class="wrap"><h1>From urban spaces to the wild outdoors</h1>
<p>Climb in your city. Journey to the world’s great ranges. Come back a stronger version of yourself.</p>
{btn("Find your adventure", "expeditions.html#level")}</div>
<svg class="ridge" viewBox="0 0 1440 130" preserveAspectRatio="none" aria-hidden="true"><path d="M0 40C120 20 190 34 300 84S520 126 700 120 960 112 1090 66 1330 4 1440 22V130H0Z"/></svg></section>
<section class="offer"><h2>What we offer</h2><div class="panels">''' + "".join(
    f'<a class="panel c-{c}" href="{s}.html"><div class="pic" style="--p:url({IMG}{p}.webp)"></div><div class="in"><h3>{n}</h3><p>{d}</p><span>{l}</span></div></a>'
    for s, c, p, n, d, l in panels) + f'''</div></section>
<div class="wall">
<section class="wrap upcoming"><h2>Upcoming <span class="blue">key events</span></h2>
<div class="events">{"".join(event_card(*e) for e in EVENTS)}</div></section>
<section class="wrap row"><div class="text"><h2>Founded by people who have <span class="blue">been there</span></h2>
<p>Hemant Gupta survived the 2015 Nepal earthquake at Camp 2 on Everest, then summited in 2017. Akanksha Goyal is a climber and high-altitude trekker.</p>
<p>Both left long careers at the Tata Group and moved to Bengaluru to build UrbanWild full-time.</p>
<p><strong>600+ nights in the wilderness. 50+ expeditions led.</strong></p>
<p><a href="about.html">Our story</a></p></div>{hold("founders", "Hemant Gupta and Akanksha Goyal in front of a climbing wall")}</section>
<section class="wrap row narrow top"><div class="text"><h2><span class="blue">Every journey</span> runs in three parts</h2></div>
{steps([("Prepare", "A fitness plan, gear guidance and a briefing weeks before you leave."), ("Immerse", "Small groups, certified guides, daily health checks and evening reflection circles."), ("Integrate", "Your certificate, photos, and the stories and lessons you bring home.")])}</section>
<section class="wrap row">{hold("community", "A group of young climbers sitting in front of a training wall", "b")}
<div class="text"><h2><span class="blue">New to</span> climbing?</h2>{qa([
    ("I have never climbed. Can I come?", "Yes. Book a first-timer session and a coach takes you through the basics."),
    ("Do I need a partner?", "No. Bouldering and auto-belay lines need no partner."),
    ("Is it safe?", "Every new climber gets a safety briefing, and the floor is fully padded.")])}
{btn("Join the waitlist", WAITLIST)}</div></section>
<section class="wrap reviews" aria-label="Reviews">
<div class="window"><div class="track">{"".join(f'<figure><blockquote>“{q}”</blockquote><figcaption>{n}</figcaption></figure>' for q, n in REVIEWS)}</div></div></section>
<section class="trust"><h2>Trusted <span class="blue">by</span></h2>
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
     title("sky", "Signature expeditions", "Eight to ten journeys a year. Small groups, certified guides, and a plan that starts eight weeks before you fly.",
           btn("See 2027 departures", "#departures"), "ig/kili-uhuru-group", "UrbanWild team at Uhuru Peak, Kilimanjaro") + f'''
<div class="wall"><section class="wrap block" id="departures"><h2>2027 <span class="blue">departures</span></h2>
<table class="trips"><thead><tr><th>Trip</th><th>Where</th><th>2027 dates</th><th>Highest point</th><th>Grade</th><th>Ask us</th></tr></thead><tbody>{rows}</tbody></table></section>
<section class="wrap block" id="level"><h2>Which trip <span class="blue">suits you?</span></h2>
{cards([
    ("Trail starter", "New to the outdoors. Build a base close to home: a first-timer climbing session and weekend hikes."),
    ("Trekker", "Ready for well-supported multi-day treks. Look at Patagonia or the Odisha trails."),
    ("High-altitude ready", "Ready for long treks above 4,500 m. Look at Kilimanjaro, Annapurna or Tour du Mont Blanc."),
    ("Expedition ready", "Ready for 6,000 m peaks and beyond. Look at Kang Yatse II, Mt Elbrus or Manali–Leh.")], "four")}
<p class="after">{btn("Ask which trip fits you", wa("Hi, can you help me pick a trip that suits my fitness and experience?"))}</p></section>
<section class="wrap block"><h2>More ways <span class="blue">to go</span></h2>
{cards([
    ("Trails of Odisha", "New multi-day treks through Satkosia, Deomali and Tensa–Khandadhar, mapped with Ecotourism Odisha. 220+ km walked so far."),
    ("Private departures", "Your group, your dates. We run any expedition here for friends, family or a team, with the same guides and safety standards."),
    ("The Expedition Club", f'For people who plan their year around a mountain. First access to departures and a training plan. <a href="{wa("Hi, I would like to apply for the Expedition Club.")}">Apply for the Club</a>')])}</section></div>''')

# ---------------------------------------------------------------- Climb
page("climb", "Climb in Bengaluru | UrbanWild", "UrbanWild Climb: a climbing academy in Bengaluru, opening 2027.",
     title("orange", "Your weekly dose of the wild", "A climbing academy close to home in Bengaluru, where first-timers, kids and serious climbers train side by side. Opening 2027.",
           btn("Join the waitlist", WAITLIST), "climber", "A climber reaching for a hold on an overhanging wall") + f'''
<div class="wall"><section class="wrap block"><h2>The <span class="blue">academy</span></h2>
{cards([
    ("Bouldering walls", "Short, powerful problems on padded floors. No ropes, no partner needed."),
    ("Rope walls", "Auto-belay and top-rope lines for longer, higher climbs."),
    ("Fresh routes", "New problems set every two weeks, so the wall never gets old."),
    ("Coaching levels", "A clear path from your first climb to leading outdoors."),
    ("Strength and prep", "Hangboards, weights and a training plan for your next expedition."),
    ("Track your progress", "Book, log your climbs and see your level in the app.")])}</section>
<section class="wrap row narrow top" style="padding-top:0"><div class="text"><h2><span class="blue">First</span> visit</h2><p>Three steps and you are on the wall.</p></div>
{steps([("Book a first-timer session", "60 minutes with a coach, shoes and harness."), ("Sign the waiver online", "Under-18s need a parent to sign."), ("Arrive 15 minutes early", "We lend you shoes and a harness.")])}</section>
<section class="wrap block"><h2>Passes and <span class="blue">courses</span></h2><p>Prices to be announced before opening.</p>
<div class="cards two"><div><h3>Climb</h3><p>Day pass: one visit, all walls</p><p>10-visit pack: valid 3 months</p><p>Monthly membership: unlimited visits, member events</p><p>Annual membership: unlimited visits, 2 guest passes a month, 10% off expeditions</p></div>
<div><h3>Learn</h3><p>Kids’ academy: weekly sessions, levels 1–4</p><p>Learn to boulder: 4 sessions over 2 weeks</p><p>Learn to rope climb: 3 sessions, belay certificate</p><p>Expedition prep: 8-week strength and endurance plan</p></div></div></section></div>''')

# ---------------------------------------------------------------- Organisations
ORG = "mailto:hemant@urbanwild.in?subject=" + quote("Programme enquiry")
page("organisations", "For Organisations | UrbanWild", "Outdoor leadership programmes for companies, campuses and governments.",
     title("charcoal", "Leadership reveals itself when the environment changes", "We take people out of the familiar, so you can see how they really think, decide and work together. Then we bring the lessons back to work.",
           btn("Talk to us", ORG), "iim-indore-himalaya", "IIM Indore students at a Himalayan camp") + f'''
<div class="wall"><section class="wrap block"><h2>Four <span class="blue">formats</span></h2>
{cards([
    ("Keynotes", "Stories from Everest, elite sport and the boardroom. 30–90 minutes, online or on site."),
    ("Workshops", "Live simulations and team challenges with a facilitated debrief. 2 hours to a day."),
    ("Outdoor offsites", "Rappelling, rafting and hiking with leader rotations. 1–3 days in the Western Ghats."),
    ("Leadership journeys", "A Himalayan or international expedition built as a programme. 3–10 days.")], "four")}</section>
<section class="wrap block"><h2>Who we <span class="blue">work with</span></h2>
{cards([
    ("Companies", "Every programme starts with your goals, your people and your context."),
    ("Campuses", "Himalayan leadership expeditions for MBA and undergraduate cohorts. Rated 4.9/5 by IIM Indore in 2026."),
    ("Executives", "Ascent: an eight-month coached journey ending with five days in the mountains. ₹1,80,000 + 5% GST."),
    ("Governments", "Trail surveys, GPS mapping, carrying-capacity plans and signature events for forest and tourism departments.")], "four")}</section></div>
<section class="band"><div class="wrap"><blockquote>“Hemant turns lessons from the outdoors into the language of management.”</blockquote><cite>Prof. Rohit Kapoor, former Dean, IIM Indore</cite>
<p style="margin-top:32px">{btn("Talk to us", ORG)}</p></div></section>''')

# ---------------------------------------------------------------- Events
RACE = wa("Hi, I'd like to know about the Similipal Wild Ultra.", "919368032759")
race = [("Climb", "About 870 m gain", "About 410 m gain"), ("Places", "40", "60"), ("Start", "7:30 am", "8:30 am"), ("Cut-off", "9 hours", "4 hours 15 minutes"),
        ("Minimum age", "21 years", "18 years"), ("Qualifier", "Chip-timed race of 30 km or more in the last 12 months", "Chip-timed race of 10 km or more in the last 12 months"),
        ("Package from", "₹7,500, with stay and meals", "₹5,500, with stay and meals")]
page("events", "Events | UrbanWild", "Similipal Wild Ultra, climbing nights and community events.",
     title("amber", "Similipal Wild Ultra", "Odisha’s first trail race, through a tiger reserve. Sunday 21 February 2027, Similipal National Park. 50 km and 25 km. 100 runners.",
           btn("WhatsApp the race team", RACE), "ig/similipal-falls", "Waterfall in the forest at Similipal") + f'''
<div class="wall"><section class="wrap block"><h2>Two <span class="blue">races</span></h2>
<table><thead><tr><th><span aria-hidden="true"></span></th><th>Barehipani 50</th><th>Uski 25</th></tr></thead><tbody>{"".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in race)}</tbody></table></section>
<section class="wrap row narrow top" style="padding-top:0"><div class="text"><h2><span class="blue">How to</span> enter</h2><p>Round 1 closes 30 December 2026. Round 2 closes 10 January 2027.</p></div>
{steps([("Apply", "No payment at this stage."), ("Get selected", "Within 3 days of your round closing."), ("Pay", "Within 3 days of selection. You’re in.")])}</section>
<section class="wrap block"><h2>Also <span class="blue">coming up</span></h2>
{cards([("Climb opening day", "Free taster climbs, meet the coaches, founding memberships. Bengaluru, date to be announced."), ("Community nights", "Talks, films and climbing with the community at UrbanWild Climb. Dates to be announced.")], "two")}</section></div>''')

# ---------------------------------------------------------------- About
page("about", "About | UrbanWild", "The story, founders and contact details of UrbanWild.",
     title("sky", "The greatest summit is who you become climbing it", "In the city every week, in the wild when you are ready, and at work, where it matters most.",
           btn("Contact us", "#contact"), "founders", "Hemant Gupta and Akanksha Goyal in front of a climbing wall") + f'''
<div class="wall"><section class="wrap row"><div class="text"><h2>Why UrbanWild <span class="blue">exists</span></h2>
<p>In 2015, while attempting Everest, Hemant Gupta survived the Nepal earthquake at Camp 2. Two years later he went back and stood on the summit. The climb showed him something more powerful than reaching the top: the outdoors changes people.</p>
<p>Over the next ten years he led thousands into the mountains, from first-time trekkers and school students to corporate leaders and Olympians. Every time, he saw the same shift. Confidence replaced doubt. Strangers became teammates.</p></div>
{hold("kilimanjaro-barafu", "UrbanWild team at Barafu Camp, Kilimanjaro")}</section>
<section class="wrap block"><h2>The <span class="blue">founders</span></h2>
{cards([
    ("Hemant Gupta", "Co-founder and CEO. Everest summiteer, 2017. Fifteen years leading Tata Steel’s sports and adventure programmes. IIT Bombay, NOLS. Visiting faculty, IIM Indore."),
    ("Akanksha Goyal", "Co-founder. Climber and high-altitude trekker. Co-founded the D2C brand Kokedama.in and ran operations and customer relations at Tata Steel USIL.")], "two")}</section>
<section class="wrap block" id="contact"><h2>Let’s plan <span class="blue">something</span></h2>
{cards([
    ("Expeditions", '<a href="mailto:akanksha@urbanwild.in">akanksha@urbanwild.in</a></p><p><a href="tel:+919785449690">+91 97854 49690</a>'),
    ("Similipal Wild Ultra", '<a href="mailto:info@urbanwild.in">info@urbanwild.in</a></p><p><a href="tel:+919368032759">+91 93680 32759</a>'),
    ("Organisations", '<a href="mailto:hemant@urbanwild.in">hemant@urbanwild.in</a></p><p><a href="tel:+917763807469">+91 77638 07469</a>')])}</section></div>''')
