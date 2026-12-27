# Writing Western Armenian

[Alphabet](README.md#alphabet) · [Rules](RULES.md) · [Dictionary](DICTIONARY.md) · [Examples](EXAMPLES.md) · [Tests](TESTS.md) · [AI prompt](AI.md)

Use the [shared rules](../README.md) and this variety’s table. The project has settled the **ո** and **ու** rules. The remaining proposals are for testing.

## From speech to spelling

1. Preserve the speaker’s vocabulary and inflections. For original Western Armenian prose, the first-person form in the examples is **ունիմ**. When respelling existing text, keep the supplied form.
2. Use a supplied pronunciation first, then the [dictionary](DICTIONARY.md). For an unfamiliar word, choose a careful Western reading. If a pronunciation is uncertain and affects the answer, ask for it. Otherwise leave the word unchanged.
3. Resolve **ու** pronounced /u/ before processing **ո**. Write /u/ as **ւ** everywhere, even in the standalone conjunction **ու → ւ**. The letter **ւ** in a traditional spelling like **լաւ** can instead represent /v/. Write **լավ** in that case.
4. Write plain /o/ as **օ**, and /vo/ as **վօ**. Compare **ով → օվ**, **որ → վօր** and **նոր → նօր**. Write /e/ as **է**, /je/ as **յէ**, /ev/ as **էվ** and /jev/ as **յէվ**. Use **հ** for /h/ and **յ** for /j/.
5. Show stable schwas in careful speech. Compare **գրել → քըրէլ**, **փոքր → փօքըր** and **սիրտ → սիրտ**. Do not add a vowel merely because two consonants touch. Exclude optional pauses or reductions across word boundaries.

## Consonants

Choose between two series by sound. For example, /b p/ become **պ փ**. Practice **պա փա** with voice on the first consonant and off on the second. A puff of air does not create a third category here. In *բան → փան*, /p/ takes փ. In *կաթ*, /ɡ/ takes կ. Do not reverse every consonant mechanically, particularly in clusters.

Use **ր** for a single tongue tap and **ռ** for a trill. Retain the original r letter if the speaker's reading is unclear. Treat each affricate as one consonant. A sequence like /t͡ʃ/ has a joined release.

## Editing conventions

Preserve word divisions, sentence punctuation, capitalization, numbers, code, URLs and unconfirmed proper names. Match the position of a question or emphasis sign to the corresponding vowel, even when expanding one letter to two. For example, **ո՞վ → օ՞վ** and **ո՞ր → վօ՞ր**. Omit IPA stress marks from normal output.

Capitalize only the first letter of an initial expansion (**Որ → Վօր**). Capitalize both in all-caps text (**ՈՐ → ՎՕՐ**). The standalone capital for /u/ is **Ւ**. Keep source spellings intact when the letters themselves are being discussed.
