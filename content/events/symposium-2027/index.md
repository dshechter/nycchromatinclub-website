---
title: NYC Chromatin Club Symposium 2027
summary: Summer 2027. Date, host campus, keynotes, and abstract deadline to be announced.
date: 2027-07-01
# `lastmod` is set explicitly because the layout's "Last updated on" line
# falls back to `date`, which here is a placeholder — without this the page
# footer advertised "Last updated on Jul 1, 2027", a date in the future.
# It does NOT update itself: bump it when you edit this page, or the footer
# claims the page is older than it is. Delete it once `date` is a real date.
lastmod: 2026-12-08
type: events

# NOTE: `date:` above is a PLACEHOLDER. Hugo needs a date to sort this
# page and to count it as upcoming, but the club has not picked one. The
# events layout prints a Date row for every event with no way to turn it
# off, so `date_text` below (a local addition — see
# layouts/_partials/functions/get_event_dates.html) overrides what that
# row displays. Once the real date is fixed: set `date` and `event_start`
# to it and DELETE `date_text`.
date_text: 'To be announced — summer 2027'
show_date: false

location: To be announced
abstract: The 2027 gathering of the New York City chromatin community, with the program built from submitted abstracts.

tags:
  - Symposium

featured: true

# ---------------------------------------------------------------------
# REGISTRATION AND ABSTRACTS
#
# Fill these in and the buttons appear automatically, both on this page
# (via the {{< event-actions >}} shortcode below) and as a "Registration
# open" badge on /events/. Leave a field empty and its button stays
# hidden — which is why this page is safe to publish before anything is
# open.
#
# Any URL works: Google Forms, Eventbrite, a Qualtrics survey, a mailto:.
# There is no form to build — point at whatever the committee already
# uses.
# ---------------------------------------------------------------------
registration_url: ''
abstract_url: ''
abstract_deadline: ''
registration_closed: false
registration_note: 'Registration opens in the spring.'

# The theme prints an author box at the foot of the page, labelled
# "Authors". On a symposium page the people in `authors:` are keynote
# speakers, not authors of the page, and the body already introduces them
# properly under "Keynote speakers". `authors:` stays because it is what
# generates their /authors/<slug>/ profile pages and drives the speaker
# showcases; this just suppresses the mislabelled box.
profile: false
---

The next symposium is planned for **summer 2027**. The date, the host campus, the keynote speakers, and the abstract deadline are announced on the [mailing list](/join/).

{{< event-actions >}}

## What to expect

A full day on a rotating New York campus: keynote speakers, a program of selected talks, and a poster session. Talks and posters are chosen from **submitted abstracts**, with priority given to graduate students, postdocs, and new investigators. There is no invitation list.

## Agenda

The running order is published here once the program is set. For a sense of the shape of the day, see the [2026 agenda](/events/symposium-2026/).

<!--
  TODO (organizers): when the program is ready, create agenda.csv in this
  folder — copy the one from symposium-2026/ and edit it — then add:

      <div class="ncc-schedule">

      {{</* table path="agenda.csv" header="true" */>}}

      </div>

  in place of the paragraph above. The CSV is three columns
  (Time, Session, Location) and opens in Excel or Numbers.
-->

## Sponsoring

Sponsors cover the room, the catering, and the poster boards. If your company would like to support the symposium, see [sponsors](/sponsors/).
