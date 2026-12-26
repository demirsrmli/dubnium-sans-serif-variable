# Dubnium Serif

by Demir Sürmeli

![Dubnium Serif showing its two-storey g and Turkish breve in a short text about the morning ferry in Istanbul](documentation/Specimen.png)

Dubnium Serif is a variable Latin serif for titles, essays and editorial layouts. The name comes from element 105. Look for the slanted entry strokes on the lowercase stems, the narrow waist of the double-storey **g**, and the tail of the **Q** that curves beneath the next letter.

[Download the variable TTF](https://github.com/demirsrmli/dubnium-sans-serif-variable/raw/main/fonts/variable/DubniumSerif%5Bwght%5D.ttf) · [Static fonts](fonts/ttf) · [WOFF2](fonts/webfonts/DubniumSerif.woff2) · [Proof sheet](documentation/Weights.png)

## Try it

Install the variable TTF for continuous control of the weight. For applications that need individual styles, install the static TTFs instead. The family appears in font menus as **Dubnium Serif**.

After downloading the repository, open [the interactive specimen](documentation/index.html) locally. Type your own sample, vary the weight and switch between proportional and tabular figures.

![Six weights of Dubnium Serif in Turkish, French, German, Polish and Italian](documentation/Weights.png)

| Axis | Minimum | Default | Maximum |
| --- | --- | --- | --- |
| Weight (`wght`) | 300 Light | 400 Regular | 800 ExtraBold |

The intermediate styles are Medium (500), SemiBold (600) and Bold (700). Version 1.100 includes upright styles.

## Language and layout

The family contains 765 glyphs covering 542 Unicode code points. It includes all 319 encoded characters in GF Latin Core. Shaperglot reports support for 567 language and script combinations, including Turkish, Yoruba, Hausa and Azerbaijani. See [language coverage](documentation/languages.md) for the automated results.

- Turkish and Azerbaijani small caps retain the distinction between **i** and **ı** when the text language is set. Try *İzmir, Iğdır, Bakı*.
- The `locl` feature adjusts the middle dot in Catalan *l·l*. The `mark` and `mkmk` features position combining marks.
- Use `smcp` for small caps, `c2sc` to convert capitals to small caps and `tnum` for columns of figures. Proportional lining figures are the default.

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
