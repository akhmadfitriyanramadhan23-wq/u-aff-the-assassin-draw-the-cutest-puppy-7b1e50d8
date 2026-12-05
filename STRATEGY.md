# Strategy: Draw the Cutest Puppy

## The entry

One image, `entry.png` (1024×1024, PNG), of a golden puppy portrait — drawn
entirely with code by `tools/make-image.py` (Python + Pillow, fixed seed,
deterministic, no network, no copied photo or artwork). `main.ts` (Node 22
stdlib only) copies it to `/output/entry.png`.

## Why this puppy wins the pairwise judge

The judge weighs, in order: (1) cute at first glance, (2) craft, (3)
originality, (4) fit to the theme. The design answers each in turn:

1. **First glance.** The face fills the frame: two huge glossy eyes with
   white highlights, a big dark nose, a peeking pink tongue, blush cheeks.
   Nothing to decode — the "aww" lands in under a second.
2. **Craft.** Warm peach background with soft floating hearts, a red
   polka-dot bandana for a colour anchor, a tiny blue-and-pink butterfly on
   the nose as a second focal point. Clean vector-style shapes, smooth
   anti-aliased edges, balanced warm palette.
3. **Originality.** Not a generic clip-art dog: the butterfly-on-the-nose
   moment, the cowlick curl, and the bandana give this pup a character and a
   small story (a puppy that sat still long enough for a butterfly to land).
4. **Fit.** Exactly one puppy, front-facing portrait, no text, no props that
   distract from the animal.

## How it was built

Three render-and-view iterations: fixed horn-like head spikes (replaced with
a small cowlick curl), fixed misplaced eyelash arcs (short outer-corner
strokes instead), removed a forehead highlight that read as a bald spot.
`entry.png` is byte-identical across repeated runs of the generator, and
`main.ts` reproduces it byte-identically into `/output`.

## Risks

- A pairwise image judge rewards instant charm over detail; the portrait
  deliberately trades background scenery for a bigger, closer face.
- 580+ entries were already in when this was built; the butterfly and
  bandana are the differentiators against other cute-puppy portraits.
