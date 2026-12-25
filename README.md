# Visual IPA

**An alternative to the International Phonetic Alphabet (IPA), with signs that show you how to make the sound.**

[**visualipa.org**](https://visualipa.org) · [Download the font](https://github.com/ShacharHarshuv/visual-ipa/raw/main/fonts/VisualIPA.ttf)

This is the word "moon":

![The word moon, [mun], in Visual IPA. m: lips closed, air through the nose. u: tongue high at the back, lips rounded. n: tongue on the ridge, air through the nose.](images/moon.svg)

[m] and [n] both end in the same curl, because in both the air goes through the nose.

## Why Visual IPA?

- **Similar sounds look similar.** [p], [b] and [m] are all made with the lips, so they share a shape.
- **Learn just a few principles.** Tongue on the ridge + air stopped = [t]. Once you know the parts, you can understand a new sound without looking it up in a chart.
- **The full range of vowels.** Your tongue can stop anywhere, but IPA has a fixed set of vowel letters. Visual IPA can draw every vowel, even the ones in between.
- **Truly international.** Latin IPA is based on one alphabet. Visual IPA is based on the mouth, so its signs make sense whatever alphabet you grew up with.

![Three groups of sounds in Latin IPA, with the Visual IPA signs below: p, b, m; t, d, n; k, g, ŋ. In Visual IPA, the signs in each group share a shape.](images/families.svg)

## How it works

A consonant's main shape is where the sound is made, and what you add to it is how the air gets out. In a vowel, the curve is your tongue.

**[Learn it on visualipa.org](https://visualipa.org/#consonants)**, with all the signs, example words and an interactive vowel chart. Then [practice reading](https://visualipa.org/practice).

## Using the font

You type ordinary IPA, and the font shows it as Visual IPA. The text underneath doesn't change, so you can still search it, copy it and switch back. [Try it on the website](https://visualipa.org/#font).

**On your computer:** install [`VisualIPA.ttf`](fonts/VisualIPA.ttf), then pick Visual IPA in your font menu.

**On a website:** use [`VisualIPA.woff2`](fonts/VisualIPA.woff2):

```css
@font-face {
  font-family: "Visual IPA";
  src: url(VisualIPA.woff2) format("woff2");
}
.phonetic { font-family: "Visual IPA", sans-serif; }
```

## Work in progress

Version 0.3 has 39 consonants, 28 vowels and 4 glides. The goal is to cover every sound in IPA. These don't have signs yet, so the font shows them as normal IPA letters:

- Retroflex sounds, such as [ʈ] in Hindi
- Uvular and pharyngeal sounds, such as [q] and [ħ] in Arabic
- Clicks, such as [ǃ] in Zulu

Ideas and corrections are welcome, especially from linguists and language learners. Please [open an issue](https://github.com/ShacharHarshuv/visual-ipa/issues).

## What's in this repository

- `index.html`: the main page of the website, and `practice/index.html`: the practice page. They share `style.css` and `sounds.js`. There is no build step.
- `font/build.py`: the drawings of all the signs. It makes the font, `signs.js` (the drawings the website uses) and the pictures on this page.
- `fonts/`: the Visual IPA font, and Andika, the website's text font, by SIL ([SIL Open Font License](fonts/Andika-LICENSE.txt)).

To rebuild everything after changing a sign:

```sh
pip install fonttools skia-pathops brotli
python3 font/build.py
```

---

Visual IPA is an independent project. It is not affiliated with the International Phonetic Association.
