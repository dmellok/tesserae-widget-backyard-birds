# Changelog

## [Unreleased]

- The control panel editor can set the BirdNET-Go address and minimum confidence on a native face. Older servers still offer the address when adding one.

## [0.22.0] - 2026-12-30

- **Native screens**: a card and pages a control panel draws on the screen itself, under Add → Native widgets. Each bird heard today stands freely on the page as a cut-out painting, with the latest marked LAST HEARD; on a lit screen a new bird fades in. Cream is the default look and black the second. Six-ink paper prints neutral feathers in black and white and keeps colour where the bird has it. Needs Tesserae 0.585.0 or later and a screen whose firmware has the matching renderer; not yet seen on a glass.

## [0.21.0] - 2026-12-20

- **Animals shown** can keep the insects BirdNET-Go hears (crickets, katydids, and thousands more with the Perch model) off the page. A new option (under More options) asks BirdNET-Go's built-in taxonomy what each species is, once per species, and shows everything (the default, as before), birds, frogs and bats, or birds only. Sound classes such as Dog and Engine are left out unless everything is shown. A species the taxonomy cannot place is always shown, as is everything on a BirdNET-Go without the taxonomy endpoint. A name BirdNET-Go refuses (a one-word name from the atlas, answered with HTTP 400) is kept as one it cannot place and not asked again, so it no longer holds up the other look-ups. It covers every layout and the atlas, and keeps insects out of the garden log rarity is counted from.

## [0.20.0] - 2026-12-04

- **Confidence** on the other pages that name each bird: a new option (under More options) prints BirdNET's highest confidence for the bird in the window after its name, as a whole percentage (`Anna's Hummingbird · 92%`), on the field log, latest visitor, gallery, day chart, book plate and dawn chorus. Off by default. (#3)
- On the cluster, a chosen Confidence line now also shows where the text under each bird is not printed: after the name under a montage tile, and in the key of a numbered page.

## [0.19.0] - 2026-12-04

- Text under each bird can show **Confidence**: how sure BirdNET was, as a whole percentage (`92% sure`). It is the highest confidence among that bird's detections in the window the widget shows. (#3)

## [0.18.0] - 2026-11-18

- A request the provider turned down (a wrong key, no balance, a refused prompt) no longer holds the bird back for six hours: nothing was bought, so Repaint and the next refresh work at once. A lost or 5xx answer still waits, since it may have been paid for.
- A submission kie.ai refuses hands its charge back, in the widget's day and in Tesserae's spending record. So does a fal.ai request the widget's own key is refused for.
- The new locking works on Windows (no `fcntl` at import).
- Repaint clears kie.ai tasks that have nothing to collect, on current Tesserae.
- A cut-out that failed is no longer kept as an empty result.

- Prevent duplicate painting and cutout requests after a restart; apply shared spending ceilings to every provider.

- Use the image service selected in Tesserae settings, including kie.ai, while keeping existing paintings and daily limits.
