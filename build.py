import re,pathlib,random
V="1.0.0"; WA="910000000000"  # replace with your WhatsApp number (country code + number)
I=pathlib.Path("../lucide-static/package/icons")
def ic(n): return re.sub(r'<!--.*?-->|\s(width|height|class)="[^"]*"','',(I/f"{n}.svg").read_text(),flags=re.S).replace('<svg','<svg class="i" aria-hidden="true"').strip()
WAI=pathlib.Path("../simple-icons/package/icons/whatsapp.svg").read_text().replace('<svg','<svg class="wa-i" aria-hidden="true"')
def wa(t): return f"https://wa.me/{WA}?text="+t.replace(' ','%20').replace('&','%26')
# slug, name, short, icon, hue, two sample businesses
C=[l.split('|') for l in """real-estate|Real Estate & Property Management|Real Estate|house|212|Skyline Residences|KeyStone Property Care
hotels|Hotels & Travel|Hotels|bed|2|The Amber Courtyard|Blue Route Travels
restaurants|Restaurants & Cafes|Restaurants|utensils|42|Saffron Table|Corner Brew Cafe
healthcare|Healthcare & Hospitals|Healthcare|hospital|174|CityCare Hospital|Sunrise Clinic
education|Education & Coaching|Education|graduation-cap|262|BrightPath Academy|Scholar Point
shopping|Shopping & Retail|Shopping|shopping-bag|335|Market Square|Thread & Loom
automobiles|Automobiles|Automobiles|car|215|Torque Motors|GearUp Service Hub
beauty|Beauty & Lifestyle|Beauty|flower-2|328|Lotus Studio|Urban Glow Salon
entertainment|Entertainment & Events|Events|ticket|270|Starlight Events|PlayArena
professional|Professional Services|Professional|briefcase-business|204|Ledger & Co|Clearview Consultants
home-services|Home Services|Home Services|wrench|165|FixNest|SparkleHome Cleaning
technology|Technology & Electronics|Technology|monitor|222|Circuit House|ByteCare Repairs
finance|Finance & Banking|Finance|landmark|36|Northbridge Finance|Trustline Advisors
jobs|Jobs & Careers|Jobs|briefcase|345|HireWell Partners|CareerCraft""".split('\n')]
CITY=["Mumbai","Jaipur","Delhi","Bengaluru","Pune","Thane"]
B=[]
for n,c in enumerate(C):
    for k in (0,1):
        j=n*2+k; B.append((f"{c[0]}-{k+1}",c[5+k],c,CITY[j%6],round(4.9-(j*7%10)/10,1),40+j*37%400))
def ph(l="Photo"): return f'<div class="ph">{ic("image")}<span>{l}</span></div>'
def card(b):
    i,n,c,city,r,cnt=b
    return f'<a class="card biz" href="business.html?id={i}" data-cat="{c[0]}" data-city="{city}" data-rating="{r}" data-name="{n}" data-catname="{c[1]}">{ph()}<div class="body"><span class="rate">{ic("star")}<b>{r}</b> ({cnt})</span><h3>{n}</h3><p>{c[1]}</p><p class="loc">{ic("map-pin")}{city}</p></div></a>'
def cats(): return '<div class="cats">'+''.join(f'<a class="cat reveal" style="--h:{c[4]}" href="listings.html?cat={c[0]}"><span class="tile">{ic(c[3])}</span><span class="long">{c[1]}</span><span class="short">{c[2]}</span></a>' for c in C)+'</div>'
def head(t,more="",link=""): return f'<div class="sh reveal"><div><h2>{t}</h2>'+(f'<p>{more}</p>' if more else '')+'</div>'+(f'<a class="more" href="{link}">View all {ic("arrow-right")}</a>' if link else '')+'</div>'
def cityopt(): return '<option value="">All cities</option>'+''.join(f'<option>{c}</option>' for c in CITY)
def search(): return f'<form class="search" action="listings.html"><label>{ic("search")}<input name="q" placeholder="Search businesses or services" aria-label="Search"></label><select name="city" aria-label="City">{cityopt()}</select><button class="btn">Search</button></form>'
def logo(): return f'<a class="logo" href="index.html"><img src="assets/logo.svg?v={V}" alt="Review360" width="140" height="40"></a>'
NAV=[("categories.html","Categories"),("write-review.html","Write a review"),("for-business.html","For business"),("about.html","About")]
def page(f,t,main):
    nav=''.join(f'<a href="{h}"{" class=on" if h==f else ""}>{x}</a>' for h,x in NAV)
    tabs=''.join(f'<a href="{h}"{" class=on" if h==f else ""}>{ic(i)}<span>{x}</span></a>' for h,i,x in [("index.html","house","Home"),("categories.html","layout-grid","Browse"),("write-review.html","square-pen","Review"),("login.html","user","Account")])
    foot=''.join(f'<a href="listings.html?cat={c[0]}">{c[2]}</a>' for c in C[:6])
    pathlib.Path(f).write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{t} | Review360</title><meta name="description" content="Discover, review and choose trusted businesses in your city."><link rel="icon" href="assets/logo.svg?v={V}"><link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="assets/style.css?v={V}"></head><body>
<header class="top"><div class="wrap">{logo()}<nav id="nav">{nav}<a class="btn ghost" href="login.html">Log in</a><a class="btn" href="login.html?mode=signup">Sign up</a></nav><button class="burger" aria-label="Menu" aria-expanded="false">{ic("menu")}</button></div></header>
<main>{main}</main>
<footer><div class="wrap fg"><div><span class="chip">{logo()}</span><p>Real reviews from real people, for every business around you.</p></div><div><h4>Popular</h4>{foot}</div><div><h4>Company</h4>{nav}</div><div><h4>Talk to us</h4><a href="{wa("Hi Review360")}" target="_blank" rel="noopener">WhatsApp</a><a href="about.html#contact">Contact</a></div></div><p class="wrap copy">© 2026 Review360. Business names, ratings and reviews are sample content.</p></footer>
<a class="fab" href="{wa("Hi Review360, I need help")}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{WAI}</a><nav class="tabs">{tabs}</nav><script src="assets/app.js?v={V}"></script></body></html>''')
def phero(t,s): return f'<section class="phero"><div class="wrap"><h1>{t}</h1><p>{s}</p></div></section>'
def sec(x,cl=""): return f'<section class="sec {cl}"><div class="wrap">{x}</div></section>'
def feats(l,cl=""): return f'<div class="grid {cl}">'+''.join(f'<div class="card feat reveal"><span class="tile">{ic(i)}</span><h3>{h}</h3><p>{p}</p></div>' for i,h,p in l)+'</div>'
def faq(l): return ''.join(f'<details class="reveal"><summary>{q}{ic("chevron-down")}</summary><p>{a}</p></details>' for q,a in l)
FAQ=[("Who can write a review?","Anyone who signs in with a mobile number or email."),("Is it free?","Browsing and reviewing are free."),("How do I list my business?","Use the form on the For business page or message us on WhatsApp.")]
quotes=[("Aarav S.",5,"Saffron Table","Food arrived hot and the staff remembered our request."),("Neha K.",4,"CityCare Hospital","Short wait and the doctor explained everything clearly."),("Imran P.",5,"FixNest","The plumber came on time and charged what was quoted.")]
def q(): return '<div class="rail">'+''.join(f'<figure class="card quote"><span class="stars">{ic("star")*s}</span><blockquote>{t}</blockquote><figcaption><b>{n}</b> on {b}</figcaption></figure>' for n,s,b,t in quotes)+'</div>'
cta=sec(f'<div class="cta reveal"><div><h2>Own a business?</h2><p>Claim your page, reply to reviews and get found by nearby customers.</p></div><a class="btn light" href="for-business.html">List your business</a></div>')
trend=''.join(f'<a href="listings.html?cat={c[0]}">{c[2]}</a>' for c in [C[2],C[1],C[0],C[3],C[11]])
page("index.html","Discover and review local businesses",
 f'<section class="hero"><div class="wrap"><h1>Discover, Review &amp; Choose the Best Around You</h1><p>Real reviews from real people. Find trusted businesses, services and experiences in your city.</p>{search()}<div class="trend"><span>{ic("flame")}Trending</span>{trend}</div></div></section>'
 +sec(head("Browse by category","Explore businesses and services across every category.","categories.html")+cats())
 +sec(head("Recent reviews","", "listings.html")+'<div class="rail">'+''.join(card(B[i]) for i in (2,4,6,0))+'</div>',"alt")
 +sec(head("Top rated near you","","listings.html?sort=rating")+'<div class="grid">'+''.join(card(b) for b in sorted(B,key=lambda b:-b[4])[:4])+'</div>')
 +sec(head("How Review360 works")+feats([("search","Search","Find a business by name, category or city."),("messages-square","Compare","Read ratings and experiences side by side."),("star","Review","Share a five-star rating to help the next person.")]),"alt")
 +sec(head("Explore by city")+'<div class="cities">'+''.join(f'<a class="city reveal" href="listings.html?city={c}">{ic("building-2")}{c}</a>' for c in CITY)+'</div>')
 +sec(head("What people are saying")+q(),"alt")+cta
 +sec(head("Common questions")+faq(FAQ)))
page("categories.html","All categories",phero("All categories","Pick a category to see rated businesses.")+sec(cats()))
opts='<option value="">All categories</option>'+''.join(f'<option value="{c[0]}">{c[1]}</option>' for c in C)
page("listings.html","Listings",phero("Find a business","Filter by category, city and rating.")+sec(f'<div class="filters"><input id="fq" placeholder="Search by name or service" aria-label="Search"><select id="fc" aria-label="Category">{opts}</select><select id="fy" aria-label="City">{cityopt()}</select><select id="fs" aria-label="Sort"><option value="">Recommended</option><option value="rating">Highest rated</option></select></div><p id="count" aria-live="polite"></p><div class="grid" id="list">'+''.join(map(card,B))+'</div><p id="empty" hidden>No matches. Try another city or category.</p>'))
stars='<div class="pick" role="radiogroup" aria-label="Rating">'+''.join(f'<button type="button" role="radio" aria-checked="false" aria-label="{n} stars" data-v="{n}">{ic("star")}</button>' for n in range(1,6))+'</div>'
def rform(sel=""): return f'<form id="rform" class="panel">{sel}<h3>Your rating</h3>{stars}<label>Headline<input name="title" required maxlength="80"></label><label>Your experience<textarea name="text" required minlength="20" rows="5"></textarea></label><button class="btn">Post review</button><p class="msg" role="status"></p></form>'
pick='<label>Business<select name="biz" required><option value="">Choose a business</option>'+''.join(f'<option value="{b[0]}">{b[1]}, {b[3]}</option>' for b in B)+'</select></label>'
page("write-review.html","Write a review",phero("Write a review","Rate your experience from one to five stars.")+sec(rform(pick),"narrow"))
data=''.join(f'<template data-id="{b[0]}"><div class="bh">{ph("Cover photo")}<div><h1>{b[1]}</h1><p>{b[2][1]} in {b[3]}</p><span class="rate">{ic("star")}<b>{b[4]}</b> ({b[5]} reviews)</span><div class="acts"><a class="btn" href="#write">Write a review</a><a class="btn ghost" target="_blank" rel="noopener" href="{wa("I want to enquire about "+b[1])}">{WAI}Enquire</a></div></div></div><div class="gal">{ph()}{ph()}{ph()}</div></template>' for b in B)
page("business.html","Business",sec(f'<div id="biz"></div>{data}')+sec(head("Reviews")+'<div id="reviews" class="grid two"></div>',"alt")+f'<div id="write">{sec(rform(),"narrow")}</div>')
page("login.html","Log in or sign up",sec(f'<form id="auth" class="panel"><h1 id="atitle">Log in</h1><div class="seg"><button type="button" class="on" data-m="mobile">{ic("smartphone")}Mobile OTP</button><button type="button" data-m="email">{ic("mail")}Email OTP</button></div><label id="nm" hidden>Full name<input name="name"></label><label><span id="idl">Mobile number</span><input name="id" type="tel" required placeholder="10-digit mobile number"></label><label id="otpw" hidden>6-digit code<input name="otp" inputmode="numeric" maxlength="6" autocomplete="one-time-code"></label><button class="btn">Send code</button><p class="msg" role="status"></p><a id="swap" href="login.html?mode=signup">New here? Create an account</a></form>',"narrow"))
def lead(t): return f'<form class="panel lead"><h3>{t}</h3><label>Name<input name="name" required></label><label>Phone<input name="phone" type="tel" required></label><label>Message<textarea name="message" rows="4" required></textarea></label><button class="btn wa">{WAI}Send on WhatsApp</button></form>'
page("for-business.html","For business",phero("Grow with honest reviews","Be found by people searching in your city.")+sec(feats([("badge-check","Claim your page","Keep your details, photos and hours accurate."),("reply","Reply to reviews","Thank customers and resolve complaints in public."),("chart-column","See what people say","Spot what customers praise and what to fix.")]))+sec(lead("List your business"),"alt narrow"))
page("about.html","About and contact",phero("About Review360","Helping people choose with confidence.")+sec(head("What we stand for")+feats([("shield-check","Trust first","Ratings come from signed-in people."),("scale","Fair to all","Businesses can reply but not rewrite reviews."),("map-pin","Local focus","Built around the city you live in.")]))+sec(faq(FAQ),"alt")+f'<div id="contact">{sec(lead("Contact us"),"narrow")}</div>')
# assets
pathlib.Path("assets/logo.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 140 40"><g font-family="Arial,Helvetica,sans-serif" font-weight="800" font-size="24"><text x="2" y="28" fill="#07132b">Review</text><text x="89" y="28" fill="#0b5ed7">360</text></g><path d="M118 4a17 17 0 1 1-24 30" fill="none" stroke="#0b5ed7" stroke-width="2.5" stroke-linecap="round"/></svg>')
random.seed(3); s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" preserveAspectRatio="xMidYMax slice"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#0a1730"/><stop offset=".65" stop-color="#2b3b62"/><stop offset="1" stop-color="#b87560"/></linearGradient></defs><path fill="url(#s)" d="M0 0h1600v700H0z"/>'
x=0
while x<1600:
    w,h=random.randint(45,100),random.randint(90,360); s+=f'<path fill="#0b1327" d="M{x} {700-h}h{w}v{h}h-{w}z"/>'
    for _ in range(h//22): s+=f'<path fill="#ffc978" opacity=".7" d="M{x+random.randint(6,w-10)} {random.randint(710-h,690)}h4v5h-4z"/>'
    x+=w+8
pathlib.Path("assets/hero-bg.svg").write_text(s+'</svg>')
