# Russian spelling rules

Draft 0.1 · [Alphabet](ALPHABET.md) · [Dictionary](DICTIONARY.md) · [Research](research/)

## 1. Establish the reading

Use the supplied reading first. Otherwise use careful Standard Russian with Moscow-style reduction. Resolve meaning, grammatical form and stress from the whole sentence. For example, *нет воды́* and *эти во́ды* use different forms of the same noun. If the input is just *замок*, give the two readings or ask which meaning was intended. Do not silently choose.

## 2. Restore Ё and mark primary stress

Use **Ё ё** wherever the word requires it. Compare **все** “everyone” with **всё** “everything”. A stressed е can remain е, as in **не́бо** “sky”.

- Count vowel letters **а е ё и о у ы э ю я**. Neither sign nor й counts as a vowel.
- In an ordinary multisyllable word, put a combining acute (U+0301) immediately after the primary stressed vowel. Examples include **Москва́**, **мо́ре** and **молоко́**. Capitalization works the same way in **МОСКВА́**.
- Skip the acute on a monosyllable or on a primary stressed ё. Keep both dots in **ёж**, **ёлка** and **ЁЛКА**. If ё has secondary stress, mark the primary vowel too, as in **четырёхсери́йный**.
- Handle independently stressed hyphenated parts separately, as in **то́лько-то́лько**. Leave unstressed attached particles alone. In ordinary reading practice mark the lexical stress of each word. Do not encode optional phrase-level shifts by default.
- Keep accurate source accents. Normalize to Unicode NFC and avoid duplicate accents. Verify uncertain names before changing е to ё.

## 3. Apply only listed exceptions

Use the [exception table](DICTIONARY.md) when the meaning and pronunciation match. Match whole forms, including case. The default reading of **что** gives **што**, **Что → Што**, **ЧТО → ШТО**. Leave unfamiliar forms standard apart from stress and ё. Keep an explicitly supplied standard variant when the exceptional sound is absent.

For **сего́дня → сево́дня**, move no stress. The second syllable stays stressed. Never replace every г, ч, чн or consonant cluster. Preserve related forms such as **со́лнечный** and **серде́чный**.

## 4. Keep predictable changes in speech

- **Vowel reduction.** Keep о in **вода́** and **молоко́**. In a common reading of the latter, the vowels are [ə], [ɐ], [o] in order. The acute gives the reader the relevant location. No new vowel letters are needed.
- **Final devoicing.** Keep **дуб**, **луг**, **пруд** before a pause. The endings sound like [p], [k], [t]. The spellings keep relationships such as **дуб / дубы́** visible.
- **Assimilation.** Keep **с бра́том** and **с па́пой**. Do not change a word's spelling to follow its neighbor.
- **Grammar.** Keep the distinction between **-тся** and **-ться**, including the soft sign in the infinitive. Compare **у́чится** and **учи́ться**. Keep conventional consonant doubling and endings unless the precise form is listed.

## 5. Keep Ъ, Ь and the paired vowel letters

Keep both signs in input and output, including grammatical ь in **ночь**. Never replace **съел** with **сел** or **у́голь** with **у́гол**. In this project, transcription symbols in brackets belong in pronunciation notes only.

At the beginning of a word, after a vowel or after a separating sign, я, ю, е, ё can include a glide. After a paired consonant they usually indicate softness. Compare **юг / люк** and **ёлка / мёд**. Keep those letters in both cases. See the [reading guide](ALPHABET.md) for hard consonants and exceptions.

## 6. Preserve the text

Keep the source language, wording, punctuation, case, numbers, layout and Markdown. Protect code, URLs, identifiers, unverified names, abbreviations and quotations discussing original spellings. For a spelling comparison show both versions. For ordinary conversion return only the respelled text. Keep a copy of the source if exact recovery matters.
