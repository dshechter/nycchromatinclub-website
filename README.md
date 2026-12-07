# nycchromatinclub.org

Source for the [NYC Chromatin Club](https://www.nycchromatinclub.org/) website — Hugo + [Hugo Blox Kit](https://github.com/HugoBlox/kit) + Tailwind CSS v4.

Same stack as [shechterlab.org](https://github.com/Shechterlab/shechterlab-website), so anything you have learned editing that site applies here.

## Run it locally

```bash
pnpm install
pnpm dev          # http://localhost:1313
pnpm build        # production build into public/
```

Built and tested with Hugo 0.158.0 and Go 1.21+ (Hugo pulls the theme as a Go
module). Netlify is pinned to that exact version in `netlify.toml`, which is what
actually builds the site; `config/_default/module.yaml` sets `hugoVersion.min` as
a local guard, so an older Hugo says so instead of quietly producing a build that
differs from production. Note that Hugo treats a version mismatch as a **warning,
not an error** — the build still completes. Add `--panicOnWarning` if you want it
to fail, bearing in mind that makes every other warning fatal too.

**Use the extended build.** The blox module declares `hugoVersion.extended: true`
in its own `hugo.yaml`, so Hugo reports a compatibility warning without it. In
practice the site does not currently depend on an extended-only feature — blox
ships no `.scss` and calls no `toCSS`, styling goes through the Tailwind CLI, and
a cold build with non-extended 0.158.0 (with `resources/` and the Hugo cache both
cleared) produced byte-identical output, all 28 WebP files included. Treat that
as a happy accident rather than a guarantee: the module asks for extended, so
install extended.

## Where things live

| What | Where |
|---|---|
| Site title, colors, nav, SEO, CSP | `config/_default/` |
| Homepage | `content/_index.md` |
| Symposium and meeting pages | `content/events/<slug>/index.md` |
| About, History, Speakers, Sponsors, Gallery, Join, Code of conduct | `content/*.md` |
| Agendas | `content/events/<slug>/agenda.csv` (the /agenda/ page just links to them) |
| Sponsor list | `data/sponsors.yaml` |
| Gallery photo list | `data/gallery.yaml` |
| Gallery image files | `assets/media/gallery/<year>/` |
| Organizing committee and speaker profiles | `data/authors/<slug>.yaml` |
| Logo, favicon, custom CSS | `assets/` |
| Images referenced from raw HTML | `static/media/` |
| Local theme overrides | `layouts/` |

`layouts/_shortcodes/mailchimp.html` renders the mailing-list signup on `/join/`
and `/subscribe/`, configured under `mailchimp:` in
`config/_default/params.yaml`. It posts the audience's real field names —
`EMAIL`, `FNAME`, `LNAME`, `MMERGE5` (the PI), and the institution group — from
the site's own form, so the audience fills in exactly as it would from
Mailchimp's embed.

What is deliberately left out of the embed code is the stylesheet from
`cdn-images.mailchimp.com` and `mc-validate.js` from `s3.amazonaws.com`. Neither
is needed — `mc-validate` only does client-side validation that `required` and
`type="email"` already cover — and both are external requests the CSP does not
allow. Leaving them out is why the site still makes no third-party request.
`form-action` in the CSP must keep allowing `list-manage.com`, or the browser
blocks the submission with no visible error.

Two things to know before editing it:

- The institution `value`s are Mailchimp's **group bitmask**, not names. Change
  the list in Mailchimp first and mirror it here; a number that does not exist
  in the audience files signups into the wrong group or none at all.
- The dropdown and the participating-institutions list on `/about/` **disagree**,
  and both are reproduced as their owners maintain them. Mailchimp offers
  CUNY/Hunter/CCNY, which `/about/` does not list, and `/about/` lists the New
  York Genome Center, which Mailchimp does not offer — even though an organizing
  committee member sits there. CUNY speakers appear in the 2024 and 2025
  agendas. Worth reconciling; not something to guess at from the repo.

Clear `action` and the form is replaced by a note to the organizers, so the
pages stay publishable if the audience is ever retired.

`layouts/_partials/hbx/blocks/` holds two blocks written for this site —
`sponsors` and `gallery`. Both read from `data/`, so adding a sponsor or a photo
is a YAML edit, never a template edit. The rest of `layouts/` patches bugs in the
upstream theme; each file explains itself at the top:

- `index.headers` — the vendored Netlify `_headers` generator collapses its own
  whitespace and emits a file that sets **no headers at all**. Copied from the
  Shechter Lab site, which hit the same bug.
- `_partials/views/card--start.html` — the card view hardcodes `grid-cols-1`, so
  a collection's `design.columns` is silently ignored.

## Typography

Everything is set in **Inter**, which the theme already self-hosts at
`/dist/font/Inter.var.woff2`. The logo wordmark is Helvetica, and Inter is the
screen-native neo-grotesque in that lineage — so the page reads as the same
voice as the logo. The site makes **zero external requests**: no Google Fonts,
no CDN, nothing for the CSP to allow.

To change the heading face, override `--hb-font-heading` in
`assets/css/custom.css` — it is the only place to touch, and the comment there
explains what else has to change if the new face is not self-hosted.

## The hero, and the generated art

The home page hero is deliberately unlike shechterlab.org: full-bleed navy,
left-aligned display type, and the numbers sitting *inside* the hero. That is
the shape of the Hugo Blox premium **Conference** template's `hero-with-stats`,
rebuilt here on the current stack (see the note at the end of this file).

All of the artwork descends from one committed file:
`assets/media/sources/save-the-date-2024.pdf`, the club's own 2024 flyer. In it
the wordmark is live Helvetica and the roundels are vector, so it re-renders
sharp at any size — which no bitmap the club has would.

Nothing else is drawn by hand. Each step is a script kept beside its output, and
running them in the order below reproduces every image in the repo byte for
byte. Replace the PDF (or the artwork inside it) and re-run the chain, and the
new logo flows through the hero and the event cards together.

| Generated | Script | What it does |
|---|---|---|
| `assets/media/logo/lockup.png` `assets/media/skyline.png` | `artwork.build.py` | Extracts the two masters from the PDF: the lockup at 3888px (900 dpi over the logo's page rectangle) and the skyline at 5100px. Counters inside the letters are made transparent so the wordmark can be recoloured; the white N/Y/C glyphs are kept. **Run this first** — the rest read its output. |
| `assets/media/logo/lockup-dark.png` | `logo/lockup-dark.build.py` | The lockup for dark grounds: wordmark recoloured white, and the navy "C" roundel lifted to a lighter tint of the same hue so it does not vanish into the navy hero. Set `LIFT_C = False` to keep the exact brand navy. |
| `assets/media/hero-skyline.jpg` | `hero-skyline.build.py` | Drops the reflection and the wordmark baked into the skyline art, then composites the silhouette over a navy gradient with a warm low-left glow. |
| `content/events/<slug>/featured.png` | `featured-cards.build.py` | The card image for each symposium. Rendered through headless Chromium from `featured-card.build.html` so the cards are set in the site's own Inter; run `hugo` once first so the font exists. Add a row to `CARDS` in the script for a new symposium. |

Run each with `python3 <script>` from the repo root. `artwork.build.py` needs
`pymupdf` as well as `pillow`, `numpy` and `scipy`; the others need everything
but `pymupdf`. If the hero image is replaced with a photograph, keep it dark
enough for white text, or set `text_color_light: false` on the block.

Only the Save-the-Date is committed. The agenda, schedule and
program-and-abstracts PDFs are deliberately **not** in the repo: this
repository is public, and those carry every talk title and, in the 2025
program, the full abstracts — the same unpublished work the agendas leave out
on purpose (see above). Keep them wherever the organizers keep their files.

Note that the wordmark is **baked into the skyline artwork** in every PDF the
club has published, so `hero-skyline.build.py` has to mask it off — the hero
draws its own lockup on top. It finds it by colour rather than by coordinates:
within the masthead band the skyline is flat mid grey, so anything saturated or
near-black there is logo.

`static/media/logo/lockup-dark.png` is a **copy** of the asset version: the
hero uses a raw `<img src="/media/...">`, which resolves against `static/`, not
`assets/`. Update both if you change it.

## Naming the symposia

Meetings are named by year — "Symposium 2026", `content/events/symposium-2026/`
— not by ordinal. The club's printed programs say "2nd Annual", "3rd Annual"
and so on, but the site drops that: the ordinal has to be recounted everywhere
each time a year is added, and it crowded the club's own name in the hero. The
word "annual" still appears where it is simply describing the cadence ("the
annual summer symposium"), which is accurate and not a label.

## Brand colors

Sampled from the club logo and set in `config/_default/params.yaml`:

| | Hex | Used for |
|---|---|---|
| Navy | `#003884` | `primary` — links, buttons, headings |
| Orange | `#FF6600` | `secondary` — date badge, accents |
| Gray | `#919191` | skyline, muted text |

They are also exposed to hand-written markup as `--ncc-navy`, `--ncc-orange`, and `--ncc-gray` in `assets/css/custom.css`.

## Adding an event

Create `content/events/<slug>/index.md`:

```yaml
---
title: 4th Annual NYC Chromatin Club Symposium
summary: One line for the card on the events page.
date: 2027-07-20            # drives sort order and past/upcoming
type: events                # REQUIRED — selects the event layout
event_start: 2027-07-20T09:00:00
event_end: 2027-07-20T18:00:00
location: Venue name
address:
  street: 123 Example Ave
  city: New York
  region: NY
  postcode: '10001'
  country: United States
abstract: Shown in the event metadata block above the body text.
authors:                    # slugs from data/authors/
  - some-keynote-speaker
tags:
  - Symposium
featured: true              # pins it on the homepage
---
```

> **Future dates:** `buildFuture: true` is set in `config/_default/hugo.yaml`, and the
> Netlify preview/branch builds pass `--buildFuture`. Without it Hugo silently drops
> future-dated pages — which would delete the upcoming symposium page, the one thing
> the site exists to announce. Do not remove it.

## Agendas, registration and abstracts

**The agenda for each symposium is a CSV** sitting next to that symposium's
`index.md`, rendered by the theme's `table` shortcode:

```
content/events/symposium-2026/agenda.csv
```

```csv
Time,Session,Location
9:00,"Registration, coffee and poster setup",Foyer
10:00,Keynote I — Brian Strahl,Auditorium
```

It opens in Excel or Numbers, so the program can be handed to whoever is running
the day without them touching Markdown. Quote any cell containing a comma. The
page pulls it in with:

```
<div class="ncc-schedule">

{{</* table path="agenda.csv" header="true" */>}}

</div>
```

Past agendas therefore stay with their symposium and never need migrating.

> **Talk titles are deliberately left out.** Unpublished work presented at the
> symposium is a personal communication, so the agendas list the speaker and
> their affiliation and stop there. Keep it that way when adding a year, unless
> a speaker has asked for their title to appear.

**Registration and abstract links** are front matter on the event page:

```yaml
registration_url: 'https://forms.gle/...'   # any URL: Google Forms, Eventbrite, mailto:
abstract_url: 'https://forms.gle/...'
abstract_deadline: '2027-05-14'
registration_closed: false                  # true greys the button out after the event
registration_note: 'Registration is free.'
```

`{{</* event-actions */>}}` in the body renders them as buttons. Empty fields
drop their button, so the page is safe to publish before anything opens — with
only `registration_note` set it shows the note alone, which is what an announced
but not-yet-open symposium needs. Because the URLs live in front matter rather
than in body text, the events list can also read them.

**A symposium with no date yet** still needs a `date:` so Hugo sorts it and
counts it as upcoming. Set `date_text: 'To be announced'` so that placeholder is
never shown to a reader, and set `lastmod:` too — the "Last updated on" line
falls back to `date` and would otherwise print a date in the future. Delete both
once the real date is set.

## Adding a sponsor

Edit `data/sponsors.yaml`. Only `name` is required:

```yaml
years:
  - year: 2027
    current: true              # this year's list, shown at the top of /sponsors/
    sponsors:
      - name: Acme Epigenetics
        tier: lead             # lead | supporting | exhibitor (rename in `tiers:`)
        url: https://example.com/
        logo: sponsors/acme.svg   # OPTIONAL — assets/media/sponsors/acme.svg
```

A sponsor with no `logo` renders as a typographic card, deliberately: the page
should never be blocked on chasing a vector file. Use artwork the sponsor
supplies; don't scrape a logo off their site. A sponsor whose `tier` doesn't
match any entry in `tiers:` is still displayed, under a generic heading, so a
typo shows up instead of silently dropping the sponsor.

Years without `current: true` fall into "Sponsors over the years", newest first.

## Adding gallery photos

1. Drop the files into `assets/media/gallery/<year>/`.
2. List them in `data/gallery.yaml` under that year.

```yaml
albums:
  - year: 2026
    photos:
      - src: gallery/2026/posters-01.jpg
        caption: Poster session, Vagelos Education Center
```

Upload at full size — Hugo generates the thumbnails. `caption` doubles as the
alt text, so it is worth writing. An album with no photos shows an empty state
rather than disappearing, so it stays obvious where photos are still wanted.

The lightbox is CSS-only (`:target`), so it works without JavaScript and the
back button closes it. The trade-off is that every full-size image is in the
page HTML — fine for tens of photos, worth revisiting past a few hundred.

**Before posting:** these are photographs of identifiable people. Make sure
attendees were told photos would be published, pull any photo on request, and
don't post a slide or poster without the presenter's say-so.

## The navigation

Six top-level items, none of them a dropdown. `/history/` and
`/code-of-conduct/` are reached from the bottom of the About page and from the
footer rather than a submenu. `/speakers/` is still built and still linked from
the Agenda page, but it is deliberately not in the navbar.

## Adding a person

Create `data/authors/<slug>.yaml`:

```yaml
schema: hugoblox/author/v1
slug: jane-doe
weight: 3                   # manual ordering within a group
name:
  display: Jane Doe
  family: Doe
role: Organizing Committee
bio: One or two sentences.
affiliations:
  - name: Some University
    url: https://example.edu/
interests:
  - Topic one
  - Topic two
user_groups:                # drives which team-showcase blocks show them
  - Organizing Committee
```

Drop a headshot at `assets/media/authors/<slug>.jpg` and it is picked up
automatically — note that the filename must match the author's **slug**, which
is not always their name (`steve-josefowicz.jpg`, not `steven-josefowicz.jpg`).
Without one the theme falls back to a letter avatar.

The organizing-committee headshots are cropped from the organizing-committee slide
of the club's own July 2025 intro deck.
`user_groups` currently in use: `Organizing Committee`, `2026 Keynote Speakers`, `2025 Keynote Speakers`.

## Outstanding content

Search the repo for `TODO (organizers)`. Currently:

- `content/events/symposium-2027/index.md` — placeholder date, no agenda or registration URLs yet.
- `data/sponsors.yaml` — 2025 and 2027 sponsor lists are empty. The 2025 program PDF does not name sponsors; ask the organizers who supported that year.
- `data/gallery.yaml` — no photos yet.
- `content/subscribe.md` — replace the `mailto:` with a hosted signup form if the club uses one.
- `content/join.md` — Slack invite link.

2024, 2025 and 2026 are all populated from the official PDFs: each agenda is
transcribed from that year's final schedule, the 2026 sponsors and their logos
come from the program, the 2024 sponsors from the Save-the-Date and agenda, and
the 2026 registration/abstract link and June 5 deadline from the registration
sheet.

Two 2025 sources disagree on the rooms — the program book says coffee and the
reception were on the Central Courtyard, the final schedule says the Library
Lawn Tent. The agenda lists neither, so nothing on the site depends on which is
right; check with the organizers before adding them.
- `data/authors/chenxu-zhu.yaml` — no headshot. The 2025 slide deck pictures Gamze Gürsoy in the New York Genome Center seat, which has since changed hands, so there is no photo of the current member to crop. Everyone else on the committee has one.
- `content/history.md` — the online era is dated 2020-22 and the venues are
  recorded on `/join/`, but the speaker list from those years, what happened in
  2023, and the date the Slack forum started are still not written down anywhere.
- `info@nycchromatinclub.org` is used throughout as the contact address. Change it everywhere if that is not the right inbox.

## Deploying

Netlify: point it at this repo, no build settings needed — `netlify.toml` has them.
The `netlify-plugin-hugo-cache-resources` plugin needs installing once from the Netlify UI.
