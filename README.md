# Visual IPA

**An alternative to the International Phonetic Alphabet (IPA), with signs that show you how to make the sound.**

[**visualipa.org**](https://visualipa.org) · [Download the font](https://github.com/ShacharHarshuv/visual-ipa/raw/main/fonts/VisualIPA.ttf)

Latin IPA gives a sound a letter. Visual IPA shows you how to make it: where your tongue is, what your lips do and how the air gets out. This is the word "moon":

![The word moon, [mun], in Visual IPA. m: lips closed, air through the nose. u: tongue high at the back, lips rounded. n: tongue on the ridge, air through the nose.](images/moon.svg)

[m] and [n] both end in the same curl, because in both the air goes through the nose.

## Sounds that are alike look alike

[p], [b] and [m] are all made with the lips. Latin letters don't show that. In Visual IPA they share a shape, and the same small changes work everywhere.

![Three groups of sounds in Latin IPA, with the Visual IPA signs below: p, b, m; t, d, n; k, g, ŋ. In Visual IPA, the signs in each group share a shape.](images/families.svg)

## How it works

**Consonants** are drawn with the lips on the left and the throat on the right, like a face looking left. The main shape is where the sound is made. What you add to it is how the air gets out:

| Kind of sound | What you add |
|---|---|
| Stop, like [t] | a cross |
| Nasal, like [n] | a curl |
| Fricative, like [s] | a short line |
| Approximant, like [ɹ] | a gap |
| Lateral, like [l] | nothing |
| Tap, like [ɾ] | a short double |
| Trill, like [r] | the shape is doubled |

A dot means that the voice is on: it turns [t] into [d].

**Vowels** have an arc for the tongue, which moves the way your tongue does. A small circle on the left means the lips are rounded.

[Learn Visual IPA](https://visualipa.org/#consonants), with examples and an interactive vowel chart, or [practice reading](https://visualipa.org/practice).

## Using the font

You type ordinary IPA, and the font shows it as Visual IPA. The text underneath doesn't change, so you can still search it, copy it and switch back.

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
- Secondary stress, [ˌ]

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
