# Visual IPA

A new way to write the International Phonetic Alphabet. The signs draw what the mouth does, and the font shows ordinary (Latin) IPA text as Visual IPA.

This is an independent project. It is not affiliated with the International Phonetic Association.

- `index.html`: the website, with the lessons, tables, practice and interactive vowel chart. There is no build step.
- `fonts/VisualIPA.ttf` and `fonts/VisualIPA.woff2`: the font. The text stays standard IPA.
- `font/build.py`: the drawings of all the signs. It builds the font and `signs.js`, which the website uses to colour the parts of a sign.
- `fonts/Andika-*.woff2`: the website's text font, by SIL, under the SIL Open Font License.

## Planned

The goal is to cover every sound in IPA. Retroflex, uvular, pharyngeal and click sounds don't have signs yet. Until they do, the font shows them as normal IPA letters.

## Rebuilding the font

To rebuild the font after changing a sign:

    pip install fonttools skia-pathops brotli
    python3 font/build.py
