# Hannah J Photography website

A plain HTML/CSS/JS site. It has no frameworks and nothing to install, and it runs on any static host.

## Preview locally
    cd ~/Desktop/hsjphotoWebsite
    python3 -m http.server 8000
Then open http://localhost:8000

## Edit content
- **Settings, testimonials, page text:** `build.py` (top of file)
- **Photos and albums:** `content.json`. Put new photos in `images/gallery/` and add an entry `{"src": "...", "w": ..., "h": ...}` to the right gallery.
- After any edit, run `python3 build.py` to regenerate the `.html` pages.

## Before going live
1. In `build.py`, set `EMAIL` to your contact email.
2. (Recommended) Create a free form at https://formspree.io and paste its ID into `FORMSPREE_ID`. Contact and testimonial submissions then arrive in your inbox. Without it, the forms open the visitor's email app.
3. Run `python3 build.py`.

## Hosting (free options)
- **Netlify:** drag this folder onto https://app.netlify.com/drop
- **GitHub Pages / Cloudflare Pages:** push the folder to a repo and enable Pages.
Then point your own domain at it from the host's domain settings.
