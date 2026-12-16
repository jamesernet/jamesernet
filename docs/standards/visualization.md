---
standard: visualization
differs-from: "1.3"
inherits: none
maintainer: James Richardson
---

# Profile visualization differences

Base: the [agent-harness visualization standard, version 1.3](https://github.com/jamesernet/agent-harness/blob/main/standards/visualization.md).
These are the differences for the personal profile.

## Changes

### Section 3, rule 9: "Add a provenance line"

Replacement: for the evergreen profile graphic, keep the baseline, as-of date,
status, author, and sources in each SVG's metadata and in the accompanying
asset record. The reader-facing caption identifies the workflow as intended.
Copies of the SVG retain the metadata.

Why: the profile stays focused on the working model, while its source and
review status remain inspectable with the asset.

## Additions

### Size the workflow for the profile

Use a 640 × 136 canvas with 26 px stage labels. Inspect at 640 px and 280 px
display widths. Keep explanations in Markdown beneath the image.

Why: at 280 px, the stage labels remain above the standard's 10 px floor.

### Use one stage treatment in both themes

Use the standard's primary entity, ink, and neutral connector colors. Light
canvas: `#FFFFFF`; dark canvas: `#14181F`. Stage fills mix the primary entity
color into the canvas at 10 percent in light mode and 16 percent in dark mode.
Keep literal colors in the SVGs and use a system sans-serif font stack.

Why: the stages are peers. Their labels and arrows convey the sequence, with
color providing a consistent treatment across GitHub themes.

### Keep the graphic self-contained

Each published SVG is also its editable source, at most 64 KiB. Include a
title, description, and provenance metadata. Keep light and dark variants
semantically equivalent, with no fetched resources or animation.

Why: the profile graphic remains readable, portable, and easy to review.
