# Phonetic English

**She sees three ships.** → **Šī sīz þrī šips.**

**I thought you knew.** → **Ai þɔt yū nū.**

Use **symbols** by default. *Though* becomes **ðō** and *about* becomes **əbaut**. If you need plain ASCII, use the keyboard fallback **dhoh** and **uhbaut**.

Paste [the AI prompt](AI.md) once to start in symbol mode. Send `Phonetic keyboard` for the fallback and `Phonetic on` to return to symbols.

## Draft 0.1

- [Spelling rules](RULES.md) define the default pronunciation and how to handle exceptions.
- [Dictionary](DICTIONARY.md) lists common words and pronunciation choices.
- [Examples](EXAMPLES.md) show the system in connected prose.
- [Tests](TESTS.md) give expected results for writers and AI assistants.
- [Vowel study](research/) compares mergers and alternative keyboard spellings.

## Consonants

Keep **b d f h k l m n p r s t v w z**. Always use **g** as in *go*, **j** as in *jump* and **y** as in *yes*. Use **k** or **s** for the sounds of c, **kw** for the start of *queen*, and **ks** or **gz** for x as pronounced.

| Symbols | Keyboard fallback | Sound | Example |
| --- | --- | --- | --- |
| š | sh | /ʃ/ | ship → šip |
| ž | zh | /ʒ/ | vision → vižən |
| č | ch | /tʃ/ | chat → čat |
| þ | th | /θ/ | think → þiŋk |
| ð | dh | /ð/ | this → ðis |
| ŋ | ng | /ŋ/ | sing → siŋ |

Write **ŋ** for the nasal sound in *singer → siŋər*. Add **g** if you hear it separately, as in *finger → fiŋgər* and *English → Iŋgliš*. The keyboard equivalents are **ng** and **ngg**.

## Vowels

| Symbols | Keyboard fallback | Sound | Example |
| --- | --- | --- | --- |
| a | a | /æ/ | cat → kat |
| e | e | /ɛ/ | bed → bed |
| i | i | /ɪ/ | sit → sit |
| o | o | /ɑ/ | hot → hot |
| ʌ | u | /ʌ/ | love → lʌv |
| ə | uh | /ə/ | about → əbaut |
| u | uu | /ʊ/ | book → buk |
| ū | oo | /u/ | moon → mūn |
| ī | ee | /i/ | see → sī |
| ā | ay | /eɪ/ | day → dā |
| ō | oh | /oʊ/ | go → gō |
| ɔ | aw | /ɔ/ | law → lɔ |
| ɜ | ur | /ɝ/ | bird → bɜd |
| ai | ai | /aɪ/ | time → taim |
| au | au | /aʊ/ | house → haus |
| oi | oi | /ɔɪ/ | boy → boi |

Use **ɜ** for the stressed vowel in *bird* and **ər** for the unstressed ending in *teacher → tīčər*. Otherwise write the vowel followed by **r**, as in *car → kor*. The draft uses the [English pronunciation baseline](../README.md) and omits stress marks.

## Reading and typing

Read **ai**, **au** and **oi** as pairs. Insert a hyphen where adjacent sounds would otherwise form an unintended pair. The fallback has more pairs, so *mishap* becomes **mis-hap** there. Map complete sounds when switching alphabets. **buk** becomes **buuk**, while **lʌv** becomes **luv**.

Spell the sounds you hear, including endings. *Knight* and *night* both become **nait**. Compare *cats → kats*, *dogs → dogz*, *walked → wɔkt* and *played → plād*.

| Traditional | Symbols | Keyboard fallback |
| --- | --- | --- |
| though | ðō | dhoh |
| through | þrū | throo |
| thought | þɔt | thawt |
| tough | tʌf | tuf |
| bough | bau | bau |
| I will read it. | Ai wil rīd it. | Ai wil reed it. |
| I read it last night. | Ai red it last nait. | Ai red it last nait. |
| The knight walked through the gate. | Ðə nait wɔkt þrū ðə gāt. | Dhuh nait wawkt throo dhuh gayt. |
