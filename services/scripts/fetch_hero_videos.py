"""Download the four hero clips into static/video/.

Free Coverr stock (royalty-free, commercial use, no attribution), same spirit
as scripts/fetch_curated_images.py: placeholder footage until The DMC Caribbean
has its own film. The hero picks up any hero*.mp4 / hero*.webm in static/video/
automatically (see app.py) and crossfades between them every 6 s (hero.js).

Order: a tracking shot over a palm beach, a drone circling a turquoise island,
a drone gliding from a cove out to sea, then a couple's sunset toast on the sand.
The poster (static/img/hero-poster.jpg) is a frame of the first clip.
"""

import os
import urllib.request

CLIPS = {
    "hero-1.mp4": "coverr-flying-over-the-beach-462",
    "hero-2.mp4": "coverr-deserted-island-1184",
    "hero-3.mp4": "coverr-beach-to-the-ocean-170",
    "hero-4.mp4": "coverr-a-loving-couple-clinking-wine-glasses-at-the-beach-7046",
}
QUALITY = "1080p"  # full HD; Coverr's files are already H.264 with faststart
DEST = os.path.join(os.path.dirname(__file__), "..", "..", "static", "video")


def main():
    os.makedirs(DEST, exist_ok=True)
    for name, slug in CLIPS.items():
        url = f"https://cdn.coverr.co/videos/{slug}/{QUALITY}.mp4"
        path = os.path.join(DEST, name)
        print(f"{name} <- {slug}")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=180) as r, open(path, "wb") as f:
            f.write(r.read())
    print(f"Done - {len(CLIPS)} clips in static/video/")


if __name__ == "__main__":
    main()
