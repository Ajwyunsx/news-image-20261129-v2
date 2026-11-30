# Self-critique log — 29 November 2026 front page (typographic variant)

Rendered with headless Chrome, `--force-device-scale-factor=1 --window-size=1024,1024`,
on a fixed 1024×1024 `.page` box (Chrome's layout viewport is 1024×937 under that
window size, so the page is a fixed-size div rather than `inset:0`).

The `image` tool could not be used for the critique passes: every call failed with
`Image model failed (kimi/k2d8-preview): Request was aborted.` (and
`anthropic/claude-sonnet-4-5` → "No API key found for provider"). Visual review was
therefore done by cropping the PNG with PIL at high zoom and reading the crops
directly, plus programmatic measurement of ink bounds, rules and dividers.

## Rounds

1. **Date legibility (r9_date)** — 300×170 crop of the numeral block at 3×. The "29"
   reads cleanly at thumbnail size; the red bar sits 8px clear of the bowl of the 9;
   no glyph is cut by the 6px red rule above. Pass.
2. **Masthead + rules (r6_mast, r7_top)** — masthead letterspacing even, square mark
   aligned to the cap line, thin date-rule/hairline pairing consistent. Pass.
3. **Lead block (r6_lead, r8_dek)** — 62px headline breaks after "Gaza"; the dek is
   three lines inside 930px with no orphan, dateline sits on the baseline grid. Pass.
4. **Grid left column (r2_gridleft, r7_spain)** — kickers, headlines, deks all share
   the same left edge at x=40; no dek overruns the divider. Pass.
5. **Grid right column (r3_gridright)** — same rhythm, 2-line deks, divider at x=512
   verified (columns exactly [40,512] and [512,984]). Pass.
6. **Grid bottom (r6_grid_bottom)** — row rules land at y=511/612/714/815, 3px apart
   in weight from the briefs rule at 841–843; gutter symmetry holds. Pass.
7. **Briefs strip (r6_briefs)** — five single-line items, red part-labels aligned on a
   62px column, no item wraps to a second line. Pass.
8. **Footer (r4/r5_footer, r8_foot)** — 1px rule, two baseline-aligned lines, nothing
   within 20px of the trim. Pass.
9. **Whole page (h1/h2 halves, final_512)** — ink bbox rows 41–1001 / cols 40–983,
   i.e. 40px margin left/right and 22px at the foot; all four border rows are pure
   paper (no clipped edge pixels). Pass.

## Measurements kept as regression checks

- ink rules: 226–227 (2px), 841–843 (3px); red rule 62–67 (6px), all 944px wide.
- grid: divider column x=512, row rules 511/612/714/815, coverage 455px per column.
- contrast: ink on paper 16.46:1, red on paper 4.28:1.
- palette in the PNG is exactly three colours: (246,241,231), (22,19,13), (227,18,11).
- `poster.html`: 0 gradients, 0 shadows, 0 border-radius, 0 emoji, 1 `http` match
  (the SVG namespace), no `src`/`href` at all.

## Delivery-session re-check (rounds 10–13)

Re-run against a fresh clone of `typographic-v2`, on the committed `entry.png`
(not a re-render), because the `image` tool still fails in this environment
(`Image model failed (kimi/k2d8-preview): Request was aborted.`). Same method:
crop with PIL, read the crop, then measure the pixels.

10. **Date block, 2× crop of rows 40–250 (r1_date)** — the "29" fills the left
    third, its top is 8px clear of the red rule and its foot sits above the 2px
    ink rule; "NOVEMBER 2026" starts on the same cap line as the top of the 9;
    the red SUNDAY chip is the only red in the block, so the eye lands on the
    numeral then the month. No glyph is clipped. Pass.
11. **Masthead and lead, 2× crops (r2_mast, r3_lead, r8_leaddek)** — masthead
    tracking is even from the square mark to the last letter; the lead headline
    breaks after "Gaza" and "stabilisation force" sets on one line without
    touching the right edge; the three-line dek ends 500px short of the trim.
    Pass.
12. **Grid, 2× crops (r4_gridtop, r6_gridmid, r7_gridbot)** — kickers, heads and
    deks in both columns share one left edge per column; the divider is a single
    1px grey column at x=512 running unbroken from y=511 to y=815 (305 rows, no
    gaps); text stops 25px short of it on the left and starts 17px after it on
    the right. Row rules at 511/612/714/815 are 944px wide, i.e. they stop at the
    same x as the 2px and 3px rules above and below. Pass.
13. **Briefs and footer, 2× crop (r5_briefs) plus full-page 512 and 256 thumbs** —
    five items, each on one line, part-labels in a 62px column; footer rule clear
    of the last item; at 256px the date still reads and the hierarchy still
    resolves (numeral → lead → grid → briefs). Outer 20px frame contains zero ink
    pixels on all four sides. Pass.

Measured on the committed file: ink bbox rows 41–1001, cols 40–983; 27 ink bands
from the masthead down to the footer; 91.4% of pixels are exactly one of the three
palette colours (the rest are antialiasing on type edges).
