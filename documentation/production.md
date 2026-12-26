# Production notes

## Drawing decisions

The family uses a 1,000-unit em, a cap height of 700 and an x-height of 480. The curves overshoot the flat alignments. The first proofs exposed a weak join in the lower loop of the g and an overly dark breve in Ğ. The revised g separates its counter from the outer contour. The breve has a shallower change in stroke weight across the axis.

Small capitals have a nominal height of 546 units. The optical adjustment starts with heavier source strokes in Light so their hairlines remain visible after scaling. The two i forms use language-specific substitutions in Turkish and Azerbaijani. To evaluate the difference, compare **izmir** and **ışık** with small caps enabled and the language set to Turkish.

## Source map

- `caps.py`, `lower.py`, `figures.py`, `west.py` and `symbols.py` contain the original outline definitions. Coordinates increase upwards.
- `design.py` builds the Unicode map, composites, anchors, OpenType layout, small capitals, kerning and the designspace. `spacing.json` records the exceptions for overhanging terminals and marks.
- The 300, 400 and 800 sources are compressed UFO3 packages. Fontmake interpolates the compatible masters and compiles the variable TTF. `finish.py` sets the style links and rendering tables, writes WOFF2 and removes overlaps in static instances.
- The profile for the catalog is run separately with [Fontspector](https://github.com/fonttools/fontspector). Run `fontspector --profile googlefonts fonts/variable/*.ttf` from the repository root with the CLI installed.

## Credits and production tools

Demir Sürmeli initiated the project, named the family and directed the multilingual serif brief. AI assistance included drawing the glyph outlines in code, developing the variable font and OpenType features, revising proofs, testing and writing documentation. The drawings in this release were generated from the included source definitions without importing outlines from another typeface.

## Validation of version 1.100

- [Fontspector web](https://fonttools.github.io/fontspector/) v1.6.0, Google Fonts profile, INFO threshold, variable TTF only. The final report showed 0 fatal errors, 0 errors, 0 failed checks, 4 warnings and 9 informational results. The web report filters out individual passes at this threshold. It does not certify the repository or imply Google Fonts approval.
- The four warnings concern the unregistered DSRM vendor ID, catalog subset coverage, point alignment near reference heights and atypical contour counts. The last two merit visual review, especially where the variable outlines use overlapping parts. Catalog metadata is maintained separately by Google Fonts.
- The first web pass flagged incomplete small caps and shaping in several orthographies. Version 1.100 adds both small-cap substitutions, hooked letters, open vowels and new anchor positions. The final build also flattens nested accented components and corrects the soft-dotted i with ogonek.
- OpenType Sanitizer 9.2.0 accepted the variable TTF, the six static TTFs and the WOFF2.
- The source checks cover the 319 encoded GF Latin Core characters, proportional and tabular digits, Turkish small caps, composed and decomposed text, and kerning at 21 weight positions. The intersection test covers 6,084 pairs at each of four weights.
- FontBakery 1.1.0 using the offline Google Fonts profile reported 131 passes, 8 informational results, 4 warnings, 93 skipped checks and no failures or errors. The warnings concern potential outline alignment deviations, the unregistered DSRM vendor ID, a catalog article and Google Fonts subset metadata. The latter two concern catalog packaging.
- [Shaperglot coverage](languages.md) measures automated language checks. Native readers should review accents, spacing and usage in context. Small-print and Windows ClearType proofs are still useful.
- A preliminary [Fontdata name search](https://namecheck.fontdata.com/?q=Dubnium+Serif) returned no exact match. This is a name search only.

Google Fonts inclusion requires separate review. Before submitting, the rights holders must review the [contribution criteria](https://googlefonts.github.io/gf-guide/onboarding.html), complete the applicable contributor agreement, disclose AI assistance and confirm the license, rights and maintenance commitments.
