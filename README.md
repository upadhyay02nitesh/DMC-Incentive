# The DMC Caribbean — dmccaribbean.com

Flask build for The DMC Caribbean, a boutique Caribbean DMC ("Destination Specialists"). Brand and content come from the client catalogue "The Caribbean Edit" and its colour palette; rebranded from the Caribbean Incentive build (git tag `caribbean-incentive-final`).
See `CLAUDE_CODE_BUILD_PROMPT.md` for the full build spec.

## Setup

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
copy .env.example .env
python app.py
```

App runs at http://127.0.0.1:5000

## .env keys

| Key | Purpose | Fallback if unset |
|---|---|---|
| `FLASK_SECRET_KEY` | Session / CSRF signing | insecure dev key |
| `FLASK_DEBUG` | Debug mode (`1`/`0`) | off |
| `MAIL_SERVER` / `MAIL_PORT` / `MAIL_USE_TLS` / `MAIL_USERNAME` / `MAIL_PASSWORD` / `MAIL_DEFAULT_SENDER` | RFP email delivery | saves upload to `instance/rfps/` |
| `TEAMS_BOOKING_URL` | Microsoft Bookings iframe on Let's Connect | shows a styled placeholder card |
| `WHATSAPP_NUMBER` | WhatsApp CTA on Let's Connect | button is hidden |

## Swapping in real photography / video

Everything image- and video-related is registered in one place: `content/media.py`.
Replace the paths in the `MEDIA` dict (and drop matching files under `static/img` /
`static/video`) — no template changes required.

Stock placeholders come from `services/scripts/fetch_curated_images.py` (Unsplash) and
`services/scripts/fetch_hero_videos.py` (Coverr); client photography from the catalogue
is already in place for the island cards and signature experiences.

**For the real build, the client will need to supply ~95 images:**
54 experience gallery images (9 categories × 6), 21 destination panel images
(7 islands × 3 panels), 7 destination hero images, 7 homepage island cards,
and 5 itinerary day images.

## Project structure

See `CLAUDE_CODE_BUILD_PROMPT.md` §2 for the full annotated tree.
