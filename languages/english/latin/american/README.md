# American Phonetic English

[Shared alphabet](../ALPHABET.md) · [All varieties](../README.md) · [Multi-accent prompt](../AI.md)

**She sees three ships.** → **Šī sīz þrī šips.**

**I thought you knew.** → **Ai þot yū nū.**

Use **symbols** by default. *Though* becomes **ðou** and *about* becomes **əbaut**. If you need plain ASCII, use the keyboard fallback **dhou** and **ehbaut**.

Paste [the AI prompt](AI.md) once to start in symbol mode. Send `Phonetic keyboard` for the fallback and `Phonetic on` to return to symbols.

## Draft 0.1

- [Spelling rules](RULES.md) define the default pronunciation and how to handle exceptions.
- [Dictionary](DICTIONARY.md) lists common words and pronunciation choices.
- [Comparison vocabulary](WORDS.md) lists the same words as the British and Australian dictionaries.
- [Examples](EXAMPLES.md) show the system in connected prose.
- [Tests](TESTS.md) give expected results for writers and AI assistants.
- [Vowel study](../research/) compares mergers and alternative keyboard spellings.

## Consonants

Keep **b d f h k l m n p r s t v w z**. Always use **g** as in *go*, **j** as in *jump* and **y** as in *yes*. Use **k** or **s** for the sounds of c, **kw** for the start of *queen*, and **ks** or **gz** for x as pronounced.

| Symbols | Keyboard fallback | Sound | Example |
| --- | --- | --- | --- |
| š | sh | /ʃ/ | ship → šip |
| ž | zh | /ʒ/ | vision → vižən |
| č | ch | /tʃ/ | chat → čæt |
| þ | th | /θ/ | think → þiŋk |
| ð | dh | /ð/ | this → ðis |
| ŋ | ng | /ŋ/ | sing → siŋ |

Write **ŋ** for the nasal sound in *singer → siŋər*. Add **g** if you hear it separately, as in *finger → fiŋgər* and *English → Iŋgliš*. The keyboard equivalents are **ng** and **ngg**.

## Vowels

Compare *cat → kæt*, *car → kar* and *core → kor*. In keyboard mode these are **kaet**, **kar** and **kor**.

| Symbols | Keyboard fallback | Sound | Example |
| --- | --- | --- | --- |
| æ | ae | /æ/ | cat → kæt |
| e | e | /ɛ/ | bed → bed |
| i | i | /ɪ/ | sit → sit |
| a | a | /ɑ/ | hot → hat |
| ʌ | uh | /ʌ/ | love → lʌv |
| ə | eh | /ə/ | about → əbaut |
| u | u | /ʊ/ | book → buk |
| ū | oo | /u/ | moon → mūn |
| ī | ee | /i/ | see → sī |
| o | o | /ɔ/ | law → lo |
| ɜr | uhr | /ɝ/ | bird → bɜrd |

### Diphthongs

| Symbols | Keyboard fallback | Sound | Example |
| --- | --- | --- | --- |
| ai | ai | /aɪ/ | time → taim |
| ei | ei | /eɪ/ | day → dei |
| oi | oi | /ɔɪ/ | boy → boi |
| au | au | /aʊ/ | house → haus |
| ou | ou | /oʊ/ | go → gou |

Read **ɜr** as one stressed vowel in *bird → bɜrd*. In keyboard mode use **uhr** for **ɜr** (*bird → buhrd*) and **ehr** for **ər** (*teacher → teechehr*). Keep **ur** for *poor → pur*. Otherwise write the vowel followed by **r**, as in *car → kar*. The draft uses the [American pronunciation baseline](RULES.md) and omits stress marks.

## Reading and typing

Both modes write every diphthong with two letters. Read **ai**, **ei**, **oi**, **au** and **ou** as single sounds, as in **taim**, **plei**, **boi**, **haus** and **gou**. Insert a hyphen where adjacent sounds would otherwise form an unintended pair. The fallback has more pairs, so *mishap* becomes **mis-haep** there. Map complete sounds when switching alphabets. In keyboard mode **buk** stays **buk**, **mūn** becomes **moon**, and **kʌp** becomes **kuhp**.

Spell the sounds you hear, including endings. *Knight* and *night* both become **nait**. Compare *cats → kæts*, *dogs → dagz*, *walked → wokt* and *played → pleid*.

| Traditional | Symbols | Keyboard fallback |
| --- | --- | --- |
| play | plei | plei |
| though | ðou | dhou |
| through | þrū | throo |
| thought | þot | thot |
| tough | tʌf | tuhf |
| bough | bau | bau |
| I will read it. | Ai wil rīd it. | Ai wil reed it. |
| I read it last night. | Ai red it læst nait. | Ai red it laest nait. |
| The knight walked through the gate. | Ðə nait wokt þrū ðə geit. | Dheh nait wokt throo dheh geit. |
