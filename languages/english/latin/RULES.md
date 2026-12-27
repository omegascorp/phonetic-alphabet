# Phonetic English spelling rules

Draft 0.1 · [Alphabet](README.md) · [Dictionary](DICTIONARY.md) · [Examples](EXAMPLES.md) · [Tests](TESTS.md)

The goal is one predictable spelling for a chosen sequence of sounds. Different pronunciations can yield different spellings. Reading the result cannot always recover the original spelling, meaning or stress.

## 1. Choose a pronunciation

1. Use a supplied pronunciation first. If the user requests a different accent, use its sounds where the alphabet supports them. Ask about an essential missing sound or leave the word unchanged. Avoid inventing a new letter mid-text.
2. Otherwise use careful, conversational General American. Pronounce r, distinguish *cot* from *caught*, and use the [dictionary defaults](DICTIONARY.md) for variants. These are project choices. For a speaker who merges those vowels to /ɑ/, both words become **kat**.
3. Read the sentence for meaning and tense. *I read it every day* uses **rīd**. *I read it yesterday* uses **red**. For isolated ambiguous input, ask which pronunciation is intended if possible. In a batch with no opportunity to ask, preserve the unresolved word.
4. Use broad sounds. Keep t in *city → sitī* even if it sounds like a quick d. Keep the underlying sounds across word boundaries. Preserve *going to → gouiŋ tū* and write **gʌnə** only for an explicit *gonna* or a requested transcription of that pronunciation.

## 2. Turn sounds into letters

Use the [alphabet tables](README.md). Ordinary consonants **b d f h k l m n p r s t v w z** represent /b d f h k l m n p ɹ s t v w z/. Use **g j y** for /ɡ dʒ j/. Treat /tʃ/ and /dʒ/ as single sounds.

- Ignore silent letters. Write a repeated sound twice only when both are pronounced. *Happy* becomes **hæpī**. *Bookkeeper* becomes **bukkīpər** when both k sounds are retained.
- Write /ŋ/ as **ŋ**, /ŋɡ/ as **ŋg**, and /ŋk/ as **ŋk**. Thus *sing*, *English* and *think* become **siŋ**, **Iŋgliš** and **þiŋk**.
- Use symbols by default. In both modes write each diphthong as a pair. Use **ai** /aɪ/, **ei** /eɪ/, **oi** /ɔɪ/, **au** /aʊ/ and **ou** /oʊ/. Read left to right, consuming each pair once, as in *going → gouiŋ* (g + ou + i + ŋ). Add a hyphen when adjacent separate sounds would form an unintended pair. Keep source punctuation.
- Use the [keyboard fallback](README.md) only by request or when Unicode is unavailable. Map each complete sound separately. The fallback also treats **sh** as one sound, so *mishap* needs **mis-haep** there. Read the longest match first. **uhr** represents **ɜr**, **ehr** represents **ə** followed by **r**, and **ur** represents **u** followed by **r**. Use **uh-r** if /ʌ/ and /ɹ/ must be read separately.

## 3. Vowels, stress and reductions

Stress guides vowel selection. Omit stress marks in ordinary output. A contrast that depends only on stress, such as *insight* and *incite* pronounced /ɪnsaɪt/ with different stress, is lost. Write both **insait**.

- Write /æ/ as **æ** (keyboard **ae**), /ɑ/ as **a**, and /ɔ/ as **o**. Compare *hat → hæt* and *hot → hat*.
- Use **ə** for schwa /ə/, **ʌ** for /ʌ/ and **i** for /ɪ/. Unstressed vowels can also keep their full sound, as in the final **ī** of **hæpī**.
- Normalize syllabic n, l and m to **ən**, **əl** and **əm**. Examples include **bʌtən**, **litəl** and **riðəm**.
- Write stressed /ɝ/ as **ɜr** and unstressed /ɚ/ as **ər**. The pair **ɜr** represents one sound. Convert it as a unit to **uhr** in keyboard mode (*word → wɜrd → wuhrd*). For other vowels, append **r**. Use **er** in *bear*, **ir** in *beer*, **ar** in *car*, **or** in *core* and *more*, **ur** in *poor* and **air** in *fire*. An explicitly pronounced extra schwa in *fire* gives **faiər**.
- In ordinary running text, use **ə** for the article *a*, **ən** for *an*, and **ðə** or **ðī** for *the* before a consonant or vowel sound respectively. Compare **ðə yūs** (the use) and **ðī auər** (the hour). For emphasis use **ei**, **æn** and **ðī**.
- To keep written conversions consistent, use full forms for other function words unless a reduction is requested. Examples include **tū** for *to*, **kæn** for *can* and **ænd** for *and*. Explicit reduced speech can give **tə**, **kən** and **ən**.

## 4. Endings and word boundaries

| Ending | Selection | Examples |
| --- | --- | --- |
| Plural, possessive or third-person s | **iz** after s, z, š, ž, č, j. Otherwise **s** after voiceless sounds and **z** elsewhere. | kæts, dagz, dišiz |
| Regular past tense | **id** after t or d. Otherwise **t** after voiceless sounds and **d** elsewhere. | wantid, wokt, pleid |
| Standard -ing | **iŋ** | rʌniŋ, siŋiŋ |

Use the actual pronunciation for irregular forms and stems that change, as in *house → haus*, *houses → hauziz*. Homophones share a spelling, so *right*, *write* and *rite* all become **rait**.

Keep apostrophes. Put a contraction's apostrophe before its final contracted sound or group, as in **Ai'm**, **doun't** and **wudən't**. Keep a possessive apostrophe before the spoken ending, as in **dag'z** and **Jeimz'iz**. A silent plural possessive apostrophe stays at the end, as in **dagz'**.

Preserve word breaks, joined compounds and punctuation. Spell each spoken part in sequence, then check the joins for accidental pairs. *Greenhouse* becomes **grīnhaus** and *ice cream* becomes **ais krīm**.

## 5. Names, formatting and other languages

- Capitalize sentence starts and proper nouns. Keep **Ai** for the pronoun *I*. Capitalize the initial symbol, as in **Ð**. Preserve all-caps emphasis, as in *SHE → ŠĪ*.
- Use known pronunciations for people and places. Follow a person's own pronunciation when provided. Preserve uncertain names, case-sensitive brands and identifiers.
- Keep acronyms, initialisms, abbreviations and numbers as written by default. In requested read-aloud text, spell their spoken forms, such as *NASA → Næsə*, *AI → ei ai* and *Dr. → daktər* for Doctor.
- Use an English pronunciation for established loanwords such as *café → kæfei*. Leave passages in other languages intact unless asked to transcribe them.
- Preserve layout, Markdown syntax, code, commands, URLs, email addresses and link targets. Respell ordinary visible link text. Leave quoted spelling examples unchanged when the spelling itself is the subject.
