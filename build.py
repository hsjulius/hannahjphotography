#!/usr/bin/env python3
"""Builds the static site from content.json.

Usage:  python3 build.py
Edit content.json (photos, albums) or the settings/TEXT sections below, then re-run.
"""
import json, html
from pathlib import Path

ROOT = Path(__file__).parent
C = json.loads((ROOT / "content.json").read_text())

# ---------------------------------------------------------------- settings
EMAIL = "YOUR-EMAIL@example.com"   # <- put your contact email here, then re-run build.py
INSTAGRAM = "hsj.photo"
FACEBOOK = "hannahJphotography"
# Paste your Formspree form ID here (https://formspree.io, free) to have forms
# send straight to your inbox. While blank, forms open the visitor's email app.
FORMSPREE_ID = ""
# tawk.to visitor alerts (the chat bubble is hidden in tawk_script below). Paste the part of your widget code that comes
# after "https://embed.tawk.to/", e.g. "PROPERTY_ID/WIDGET_ID".
# While blank, no chat, tracking or privacy note is added to the site.
TAWK_ID = "6b0f4e5d34cb763cfc39f57a/1k8psk713"

NAV = [
    ("index.html", "Home"),
    ("portraits.html", "Portraits"),
    ("families.html", "Families"),
    ("events.html", "Events"),
    ("pets.html", "Pets"),
    ("albums.html", "Albums"),
    ("testimonials.html", "Kind Words"),
    ("contact.html", "Contact"),
]

GALLERIES = [
    ("portraits", "Portraits", "Individual sessions, seniors and graduates."),
    ("families", "Families", "Kids, siblings and the people you love most."),
    ("events", "Events", "Performances, dances, celebrations and weddings."),
    ("pets", "Pets", "Dogs, cats and every furry family member."),
]

TESTIMONIALS = [
    ("Hannah is without a doubt one of the best photographers out there! She made me feel so comfortable with her that I was able to get out of my comfort zone. She kept calling me a “natural” and “so beautiful” and that made me feel so good about myself! My favorite part of the shoot is after every single time she would take a picture (I literally mean every single time) she would run up to me, camera in hand, saying “omg you have to look at these, you’re gorgeous!!!” She’s both professional and incredibly nice, 100% would recommend her!", "Maria", "Portrait session"),
    ("Shooting with Hannah feels natural and fun. She allows you to test out different poses and locations and she makes the whole experience exciting. She gives really good suggestions for nice shots and her photography is amazing, before AND after she edits them, which turns out awesome too. I feel safe with her, she's always so nice regardless.", "Matthew", "Portrait session"),
    ("We have two very active kids who are 2 and 7. It’s almost impossible to get them to look at the camera at the same time. Hannah made the picture taking process fun for them and took some lovely pictures that we will treasure. She’s excellent with kids and can get them relaxed in no time. My husband and I didn’t have to get involved at all until we needed to be in the pictures! She met us at our home and took pictures there and as we walked around the neighborhood. The fact that she travelled to us made it a breeze and I highly recommend that to anyone with little kids. She was extremely responsive with the editing process and was very professional and easy to work with. Thank you Hannah for your amazing pics!", "Sahani", "Family session"),
    ("We were amazed with Hannah’s work. She did a fantastic job with my 12 and 10 year old daughters, who had a blast working with her. She was both brimming with ideas on what they should do for great shots, but was also very open and enthusiastic with their input as well. Her ability to capture her subject’s personality, the moment’s mood and colors, and to extract the beautiful out of even the most seemingly mundane was especially a gift. We gazed happily at her work for days after we received the initial round of images, and our biggest challenge was deciding which ones to go with, we wanted them all!! I immediately recommended her to other friends of mine. She was very professional about keeping in touch, and we received the images quickly after the shoot. Thanks, Hannah!!!", "Kat", "Family session"),
    ("Hannah did such an awesome job with my daughter and I! She was super creative and worked with all angles and lighting. My daughter is a year and a half and was just playing at the park but Hannah captured photos that were just so cute and beautiful. Hannah was very cooperative throughout the whole shoot and even brought props/toys to keep my daughter engaged. She got the photos back to me super quick and was highly professional throughout the whole thing! Hannah is definitely talented and this is just the beginning for her, we are so excited to have had the opportunity to work with her.", "Chyna and Mia", "Family session"),
    ("She has such a professional quality to each of her pictures. I’ve worked with photographers who are much older and more experienced but I still felt the same level of professionalism which was greatly appreciated.", "Jordan", "Portrait session"),
    ("During the photo shoot, I felt Hannah was a very cooperative, experimental, and creative photographer! She had me do some of her own pose ideas for the shots (which all ended up looking very nice) and she also was positively receptive when shooting some of my pose ideas. We switched backgrounds frequently, going from indoors to outdoors, and she never ran out of ideas! When my glasses became foggy when we switched indoors, she was also very patient. I would recommend Hannah to anyone looking to get quality portraits!", "Jared", "Portrait session"),
    ("Omg the shoot was amazing!!! I am notoriously unphotogenic, but Hannah helped me know exactly what to do. She got a million options for me, so the hardest part was choosing which gorgeous photos I wanted to keep!!! Also, I got like 30 more likes on my instagram post than usual sooooo she's amazing! 10/10 would recommend", "Sarah", "Portrait session"),
    ("I did a portrait session with Hannah and it went super well. The place we went had a summertime vibe and had lots of flowers so it was a really good background. I was really happy with how the photos turned out unedited, but edited they were 1000000x more amazing. 10/10 would recommend!", "Miranda", "Portrait session"),
    ("I like the different variations of poses Hannah put me in, I wasn't nervous because I love having my photo taken and Hannah just gives off really peaceful vibes and it's never stressful taking pics with her. She's very talented, both at taking photos and editing them. Once I got the photos I paid for, they were all edited and I was so satisfied with all of them, they're beautiful!!!", "Rali", "Portrait session"),
]

e = html.escape


# ---------------------------------------------------------------- layout
def tawk_script():
    if not TAWK_ID:
        return ""
    return f"""
<script>
var Tawk_API = Tawk_API || {{}}, Tawk_LoadStart = new Date();
// Visitor alerts only: hide the whole chat widget. Remove this line to show chat.
Tawk_API.onLoad = function () {{ Tawk_API.hideWidget(); }};
(function () {{
  var s = document.createElement("script");
  s.async = true;
  s.src = "https://embed.tawk.to/{e(TAWK_ID)}";
  s.charset = "UTF-8";
  s.setAttribute("crossorigin", "*");
  document.head.appendChild(s);
}})();
</script>"""


def privacy_note():
    if not TAWK_ID:
        return ""
    return """
  <p class="privacy">This site uses tawk.to for visitor alerts. It may use cookies and collect
  information about your visit, such as your IP address, approximate location, device and the pages you view.
  <a href="https://www.tawk.to/privacy-policy/" target="_blank" rel="noopener">tawk.to privacy policy</a></p>"""


def page(fname, title, body, desc="Boulder photographer for portraits, families, events and pets."):
    nav = "\n".join(
        f'<a href="{href}"{" aria-current=" + chr(34) + "page" + chr(34) if href == fname else ""}>{label}</a>'
        for href, label in NAV
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Inter:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<header class="site-header">
  <a class="brand" href="index.html"><span>Hannah J</span><small>Photography</small></a>
  <button class="nav-toggle" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span><span></span></button>
  <nav id="nav">{nav}</nav>
</header>
<main>
{body}
</main>
<footer class="site-footer">
  <div class="footer-brand">Hannah J Photography</div>
  <p>Boulder, CO</p>
  <ul class="footer-links">
    <li><a href="https://instagram.com/{INSTAGRAM}" target="_blank" rel="noopener">Instagram · @{INSTAGRAM}</a></li>
  </ul>
  <p class="copy">© <span id="year"></span> Hannah J Photography</p>{privacy_note()}
</footer>
<script src="script.js"></script>{tawk_script()}
</body>
</html>
"""


def img_tag(im, alt, eager=False):
    return (f'<img src="{im["src"]}" width="{im["w"]}" height="{im["h"]}" alt="{e(alt)}" '
            f'loading="{"eager" if eager else "lazy"}" decoding="async">')


def gallery_grid(images, label):
    items = "\n".join(
        f'<a class="g-item" href="{im["src"]}" data-lightbox>{img_tag(im, f"{label} photo {i+1}")}</a>'
        for i, im in enumerate(images)
    )
    return f'<div class="masonry">{items}</div>'


def form_attrs():
    if FORMSPREE_ID:
        return f'action="https://formspree.io/f/{FORMSPREE_ID}" method="POST"'
    return f'data-mailto="{EMAIL}"'


# ---------------------------------------------------------------- pages
def home():
    g = C["galleries"]
    slides = "\n".join(
        f'<div class="slide{" is-active" if i == 0 else ""}">'
        f'<div class="slide-bg" style="background-image:url({im["src"]})" aria-hidden="true"></div>'
        f'{img_tag(im, "Photograph by Hannah J", eager=i == 0)}</div>'
        for i, im in enumerate(g["home"])
    )
    cards = "\n".join(
        f'''<a class="cat-card" href="{key}.html">
  {img_tag(C["covers"][key], name)}
  <span class="cat-label">{name}</span>
</a>''' for key, name, _ in GALLERIES
    )
    body = f"""
<section class="hero">
  <div class="slides" data-slideshow>{slides}</div>
  <div class="hero-text">
    <p class="eyebrow">Boulder photographer</p>
    <h1>Real moments,<br><em>beautifully kept.</em></h1>
    <a class="btn btn-light" href="contact.html">Book a session</a>
  </div>
</section>

<section class="section intro">
  <p class="lede">Portraits, families, events and pets: relaxed, natural sessions around Boulder, with photos you'll want to keep forever.</p>
</section>

<section class="section">
  <h2 class="section-title">Galleries</h2>
  <div class="cat-grid">{cards}</div>
</section>

<section class="section quote-band">
  <blockquote>
    <p>“We were amazed with Hannah’s work. She did a fantastic job with my 12 and 10 year old daughters, who had a blast working with her.”</p>
    <cite>Kat · Family session</cite>
  </blockquote>
  <a class="link-arrow" href="testimonials.html">Read more kind words →</a>
</section>

<section class="section cta">
  <h2>Let's make something you'll love.</h2>
  <p>Tell me a little about what you have in mind, and I'll get back to you with availability.</p>
  <a class="btn" href="contact.html">Get in touch</a>
</section>
"""
    return page("index.html", "Hannah J Photography · Boulder Photographer", body)


def gallery_page(key, name, blurb):
    others = " · ".join(f'<a href="{k}.html">{n}</a>' for k, n, _ in GALLERIES if k != key)
    singular = {"Portraits": "portrait", "Families": "family", "Events": "event", "Pets": "pet"}[name]
    body = f"""
<section class="page-head">
  <p class="eyebrow">Gallery</p>
  <h1>{name}</h1>
  <p>{blurb}</p>
</section>
<section class="section wide">{gallery_grid(C["galleries"][key], name)}</section>
<section class="section more-galleries">
  <p>More galleries: {others}</p>
  <a class="btn" href="contact.html">Book a {singular} session</a>
</section>
"""
    return page(f"{key}.html", f"{name} · Hannah J Photography", body,
                f"{name} photography in Boulder by Hannah J. {blurb}")


def albums():
    cards = "\n".join(
        f'''<a class="album" href="{e(a["link"])}" target="_blank" rel="noopener" data-title="{e(a["title"].lower())} {e(a["date"].lower())}">
  <div class="album-img">{img_tag(a["cover"], a["title"])}</div>
  <h3>{e(a["title"])}</h3>
  <p>{e(a["date"])}</p>
</a>''' for a in C["albums"]
    )
    body = f"""
<section class="page-head">
  <p class="eyebrow">Client albums</p>
  <h1>Albums</h1>
  <p>Full sessions from weddings, graduations, performances and more. Click an album to view all of its photos.</p>
  <input class="album-search" type="search" placeholder="Search albums…" aria-label="Search albums" data-album-search>
</section>
<section class="section wide"><div class="album-grid">{cards}</div><p class="no-results" hidden>No albums match that search.</p></section>
"""
    return page("albums.html", "Albums · Hannah J Photography", body)


def testimonials():
    quotes = "\n".join(
        f'''<figure class="testimonial">
  <blockquote><p>{e(t)}</p></blockquote>
  <figcaption><strong>{e(n)}</strong><span>{e(s)}</span></figcaption>
</figure>''' for t, n, s in TESTIMONIALS
    )
    body = f"""
<section class="page-head">
  <p class="eyebrow">Testimonials</p>
  <h1>Kind words</h1>
  <p>What clients have said about their sessions.</p>
</section>
<section class="section testimonials">{quotes}</section>

<section class="section form-section" id="write">
  <h2 class="section-title">Write a testimonial</h2>
  <p class="center">Had a session with me? I'd love to hear how it went.</p>
  <form class="form" {form_attrs()} data-subject="New testimonial">
    <div class="row">
      <label>First name<input name="first_name" required autocomplete="given-name"></label>
      <label>Last name<input name="last_name" autocomplete="family-name"></label>
    </div>
    <div class="row">
      <label>Email<input type="email" name="email" required autocomplete="email"></label>
      <label>Phone<input type="tel" name="phone" autocomplete="tel"></label>
    </div>
    <label>What did you think of the experience overall?<textarea name="experience" rows="4" required></textarea></label>
    <label>Anything else you'd like to add? <span class="hint">Things I can improve on, people you know who might want sessions, etc.</span><textarea name="anything_else" rows="3"></textarea></label>
    <button class="btn" type="submit">Submit review</button>
    <p class="form-status" role="status"></p>
  </form>
</section>
"""
    return page("testimonials.html", "Kind Words · Hannah J Photography", body)


def contact():
    side = C["galleries"]["portraits"][0]
    body = f"""
<section class="contact">
  <div class="contact-img">{img_tag(side, "Portrait by Hannah J", eager=True)}</div>
  <div class="contact-body">
    <p class="eyebrow">Contact</p>
    <h1>Let's shoot together</h1>
    <p>Thank you for your interest in shooting with me! Use the form below to book a session or get more information about booking.</p>
    <form class="form" {form_attrs()} data-subject="New booking inquiry">
      <div class="row">
        <label>Name<input name="name" required autocomplete="name"></label>
        <label>Email<input type="email" name="email" required autocomplete="email"></label>
      </div>
      <label>Type of session
        <select name="session_type">
          <option>Portrait</option><option>Family</option><option>Event</option><option>Pet</option><option>Graduation</option><option>Other</option>
        </select>
      </label>
      <label>Message<textarea name="message" rows="5" required placeholder="Dates, location, number of people, anything you have in mind…"></textarea></label>
      <button class="btn" type="submit">Send</button>
      <p class="form-status" role="status"></p>
    </form>
    <ul class="contact-list">
      <li><span>Instagram</span><a href="https://instagram.com/{INSTAGRAM}" target="_blank" rel="noopener">@{INSTAGRAM}</a></li>
    </ul>
  </div>
</section>
"""
    return page("contact.html", "Contact · Hannah J Photography", body)


def write(name, text):
    (ROOT / name).write_text(text)
    print("wrote", name)


if __name__ == "__main__":
    write("index.html", home())
    for key, name, blurb in GALLERIES:
        write(f"{key}.html", gallery_page(key, name, blurb))
    write("albums.html", albums())
    write("testimonials.html", testimonials())
    write("contact.html", contact())
