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
1. Create a Google Form for bookings (and one for testimonials). In each form's **Responses** tab, turn on email notifications for new responses.
2. Paste their links into `BOOKING_FORM_URL` and `TESTIMONIAL_FORM_URL` in `build.py`.
3. Run `python3 build.py`.

## Hosting (free options)
- **Netlify:** drag this folder onto https://app.netlify.com/drop
- **GitHub Pages / Cloudflare Pages:** push the folder to a repo and enable Pages.
Then point your own domain at it from the host's domain settings.
