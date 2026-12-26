<picture>
  <source media="(prefers-color-scheme: dark)" srcset="documentation/DrawingDark.svg">
  <img src="documentation/Drawing.svg" width="100%" alt="Dubnium Serif. The outlines of Q, ğ and the ampersand take shape from their Bézier control points.">
</picture>

**Dubnium Serif** by [Demir Sürmeli](https://github.com/demirsrmli) is a variable serif for editorial typography. Its six upright weights span Light to ExtraBold, with small caps and language-specific forms for Turkish and Azerbaijani.

[Download the variable TTF](https://github.com/demirsrmli/dubnium-sans-serif-variable/raw/main/fonts/variable/DubniumSerif%5Bwght%5D.ttf) · [Static TTFs](fonts/ttf) · [WOFF2](fonts/webfonts/DubniumSerif.woff2) · [Still specimen](documentation/Specimen.png)

## Drawing the ğ

The first proof had two problems. The lower loop of the **g** pinched at the join, and the breve above **Ğ** looked too heavy. The revised loop has a separate inner contour. The breve gains less weight as the stem thickens, keeping a sliver of space between the accent and the letter.

The animation traces the actual [Regular master](sources/DubniumSerif-Regular.ufoz). The squares sit on the contours. The round points control the bend of each curve. Follow the tail of the **Q** below the baseline, then watch the two loops of the **&** meet.

## From Light to ExtraBold

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="documentation/WeightsDark.png">
  <img src="documentation/Weights.png" width="100%" alt="Aa at 300, 400, 500, 600, 700 and 800">
</picture>

Three master drawings at 300, 400 and 800 define the weight range. The variable font interpolates between them. The six static cuts are Light, Regular, Medium, SemiBold, Bold and ExtraBold.

To try a weight between cuts, [download the project](https://github.com/demirsrmli/dubnium-sans-serif-variable/archive/refs/heads/main.zip), unzip it and open [the specimen](documentation/index.html) in a browser. Set the language to Turkish, turn on small caps and type *İzmir, Iğdır* to see how the dotted and dotless forms differ.

## Language and layout

Version 1.100 contains 765 glyphs and covers 542 Unicode code points, including all 319 encoded characters in GF Latin Core. Shaperglot reported support for [567 language and script combinations](documentation/languages.md).

- `smcp` and `c2sc` select small capitals. Their strokes are slightly heavier than a scaled capital would be, so the hairlines stay visible.
- `locl` positions the middle dot in Catalan *l·l*. The `mark` and `mkmk` features attach accents to letters and other accents.
- `tnum` aligns columns of numbers. The default figures are proportional.

## On the web

Copy the WOFF2 file alongside your stylesheet.

```css
@font-face {
  font-family: "Dubnium Serif";
  src: url("./DubniumSerif.woff2") format("woff2");
  font-weight: 300 800;
  font-style: normal;
  font-display: swap;
}
article { font: 400 1.25rem/1.5 "Dubnium Serif", serif; }
h1 { font: 550 3.5rem/1.08 "Dubnium Serif", serif; }
table { font-variant-numeric: tabular-nums; }
```

## Build and test

Use Python 3.12 and Bash, including Git Bash on Windows. From the repository root, in a fresh virtual environment, run

```sh
python -m pip install -r requirements.txt
bash sources/build.sh
python sources/check.py
```

The editable drawings live in [sources](sources). The build regenerates the three UFOZ masters, so put persistent changes in the Python drawing files. To compile edited UFOZ files directly, skip the `python design.py` step in the build script.

Read the [production notes](documentation/production.md) for the design process, AI assistance, quality checks and limitations. Please [report issues](https://github.com/demirsrmli/dubnium-sans-serif-variable/issues) with the application, font weight, text language and an example of the affected text.

## License

Copyright 2026 The Dubnium Serif Project Authors. The project is distributed under the [SIL Open Font License 1.1](OFL.txt).
