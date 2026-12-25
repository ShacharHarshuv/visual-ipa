# Mouthmap

A phonetic script whose signs draw what the mouth does, with a font that shows IPA text as Mouthmap.

- `index.html`: the website, with the lessons, tables, practice and interactive vowel chart. There is no build step.
- `fonts/Mouthmap.ttf` and `fonts/Mouthmap.woff2`: the font. The text stays standard IPA.
- `font/build.py`: the drawings of all the signs. It builds the font and `signs.js`, which the website uses to colour the parts of a sign.
- `fonts/Andika-*.woff2`: the website's text font, by SIL, under the SIL Open Font License.

## Planned

The goal is to cover every sound in IPA. Retroflex, uvular, pharyngeal and click sounds don't have signs yet. Until they do, the font shows them as normal IPA letters.

## Rebuilding the font

To rebuild the font after changing a sign:

    pip install fonttools skia-pathops brotli
    python3 font/build.py
