# Profile elements

**Status:** for review, draft 3 · **As of:** 2026-12-29 · **Baseline:** the owner's
Jamesernet engineering-profile direction and the published personal site's
neutral/brass palette, plus the existing repository-owned avatar · **Scope:**
the profile portrait, wordmark alternatives and navigation artwork ·
**Author:** Codex, for Jamesernet · **Supersedes:** draft 2

The SVGs are editable, static, and
self-contained, with no scripts, animation, external fonts, or remote image
dependencies. The charcoal canvas and lighter brass are an adaptation for
contrast on both light and dark GitHub pages.

- `avatar-ascii.svg`: character art derived from
  [`avatar-600.png`](../profile-images/avatar-600.png), using a 52 by 34 grid
  and a small warm palette. `avatar-ascii.txt` keeps the character drawing
  without color or layout. Both are saved for later iteration and are not
  displayed in the current profile.
- `wordmark.svg`: ASCII lettering of the Jamesernet handle, retained as an
  option for later use. It is not displayed in the current profile.
- `wordmark-compact.svg`: a terminal prompt counterpart, also saved for later.
- `field-notes.svg`, `my-setup.svg`, `collaboration.svg`: navigation artwork;
  the actual links and descriptive alternatives are in the profile README.

Rendered design previews stay local and uncommitted. The artwork was inspected
with ImageMagick using Menlo. The source check validates image alternatives and
local references; text and button-border contrast were measured on the explicit
charcoal background. GitHub browser rendering, keyboard navigation, and
screen-reader behavior have not yet been checked.
