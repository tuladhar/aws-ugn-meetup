# Deck: Terraform on AWS: Your First Infrastructure as Code Project

Open `index.html` in a browser to present. It needs no server; fonts load from Google Fonts, so open it once while online.

| Key | Action |
| --- | --- |
| `→` `Space` / `←` | next / previous (click or swipe also works) |
| `Home` / `End` | first / last slide |
| `F` | fullscreen |
| `N` | speaker notes at the bottom of the screen |
| `S` | speaker view in a new window (current, next, notes, timer), kept in sync |
| `?` | help |

To make a PDF, print it (⌘P), choose "Save as PDF" and turn on background graphics. You get one slide per page.

## Editing

The slides live in `source/`: `deck.json` sets the order, `deck.css` holds the styles, and each slide is a file in `source/slides/`. Speaker notes go in each slide's `<aside>`. After you edit, rebuild:

    python3 deck/build.py

`build.py` writes `index.html` from `template.html` (the player) and `source/`.
- `images/`: the headshot and the AWS and Terraform logos used on the slides. `images/linkedin-qr.svg` is the LinkedIn QR code on the about slide.
- Old artifact version: https://claude.ai/artifact/1VtzuSJR8TKVP54caqryTc
