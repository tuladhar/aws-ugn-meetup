#!/usr/bin/env python3
"""Build deck/index.html, a standalone HTML deck, from deck/source/.

Reads source/deck.json for slide order, title and fonts, inlines deck.css and
every slide in source/slides/, maps the artifact's /_blob/ image ids to files
in images/, and turns <x-icon>/<x-shape> into plain SVG/CSS.

    python3 deck/build.py
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "source"

# Artifact blob ids -> local image files (relative to deck/index.html)
BLOBS = {
    "baf89c7bddcfa2845c57575db803344e": "images/aws-logo.png",
    "d4f7ba248ae25e99d474fab66d57c2d1": "images/terraform-logo.png",
    "f8479022d9b27871ec0f151586a8e3ed": "images/headshot.png",
    # Image on the "Infrastructure as Click" slide; not in the repo yet.
    "2f60e3b7872cfbfc1ccf6216683ea487": "images/infra-as-click.png",
}

# Lucide icons (24x24, stroke)
ICONS = {
    "Lightbulb": '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
    "Link": '<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>',
    "Laptop": '<path d="M20 16V7a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v9m16 0H4m16 0 1.28 2.55a1 1 0 0 1-.9 1.45H3.62a1 1 0 0 1-.9-1.45L4 16"/>',
    "Key": '<path d="M2.586 17.414A2 2 0 0 0 2 18.828V21a1 1 0 0 0 1 1h3a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h1a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h.172a2 2 0 0 0 1.414-.586l.814-.814a6.5 6.5 0 1 0-4-4z"/><circle cx="16.5" cy="7.5" r=".5" fill="currentColor"/>',
    "FileCode": '<path d="M10 12.5 8 15l2 2.5"/><path d="m14 12.5 2 2.5-2 2.5"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7z"/>',
    "Clock": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    "Cloud": '<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/>',
    "Code": '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
    "Database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/>',
    "Globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
    "GraduationCap": '<path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
    "Search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "Settings": '<path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/>',
    "Terminal": '<polyline points="4 17 10 11 4 5"/><line x1="12" x2="20" y1="19" y2="19"/>',
    "Users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "Warning": '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
}


def blob(m):
    bid = m.group(1)
    if bid not in BLOBS:
        raise SystemExit(f"unknown blob id {bid}: add it to BLOBS")
    return BLOBS[bid]


def icon(m):
    attrs, name = m.group(1), m.group(2)
    if name not in ICONS:
        raise SystemExit(f"unknown icon {name}: add it to ICONS")
    attrs = re.sub(r'\s*name="[^"]*"', "", attrs)
    return (f'<svg{attrs} viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


WATERMARK = ('<div class="wm" aria-hidden="true"><p>AWS User Group Nepal · From Cloud to Code</p><p class="wm-date">10 December 2026</p>'
             '<p>Terraform on AWS by Puru Tuladhar</p></div>')


BACKDROP = re.search(r'<div class="pat">.*?</div>', (SRC / "slides" / "about.html").read_text(), re.S).group(0).replace('class="pat"', 'class="pat bgpat" aria-hidden="true"', 1)


def slide_html(sid):
    html = (SRC / "slides" / f"{sid}.html").read_text()
    if sid not in ("cover", "about") and 'class="pat"' not in html:
        # the blurred AWS and Terraform logo backdrop from the about slide
        j = html.index(">") + 1
        html = html[:j] + "\n" + BACKDROP + html[j:]
    html = re.sub(r"/_blob/([0-9a-f]{32})", blob, html)
    html = re.sub(r'<x-icon([^>]*?name="([^"]+)"[^>]*)></x-icon>', icon, html)
    html = re.sub(r'<x-icon([^>]*?name="([^"]+)"[^>]*)>', icon, html)
    if sid not in ("cover", "about", "thanks"):
        i = html.rindex("</section>")
        html = html[:i] + WATERMARK + "\n" + html[i:]
    return html


def main():
    meta = json.loads((SRC / "deck.json").read_text())
    css = (SRC / "deck.css").read_text()
    fonts = "\n".join(
        f'<link rel="stylesheet" href="{f["href"]}">' for f in meta["faces"].values()
    )
    slides = "\n".join(slide_html(s) for s in meta["order"])
    template = (HERE / "template.html").read_text()
    out = (template
           .replace("{{TITLE}}", meta["title"])
           .replace("{{FONTS}}", fonts)
           .replace("{{DECK_CSS}}", css)
           .replace("{{SLIDES}}", slides))
    (HERE / "index.html").write_text(out)
    print(f"wrote {HERE / 'index.html'}: {len(meta['order'])} slides")


if __name__ == "__main__":
    main()
