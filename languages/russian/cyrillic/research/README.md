# How much pronunciation should Russian spelling show?

Working reference for this study: careful contemporary Standard Russian with Moscow-style vowel reduction, words read in isolation unless otherwise indicated. A speaker’s own reading takes priority. This study records the design alternatives. The [active draft](../RULES.md) retains **Ъ ъ** and **Ь ь**, adopts stress and ё and tests selected consonant changes.

## Keep the signs and distinguish their uses

In ordinary modern Cyrillic **ъ** separates sounds, as in *сел* and *съел*. **ь** can show softness (*у́гол* and *у́голь*), separation (*семья́*) or grammar (*ночь*). The signs do not add a syllable in these words. In Russian phonetic transcription the bracketed symbols **[ъ]** and **[ь]** can instead stand for reduced vowels. Keep transcription separate from the text a reader types. Compare [Gramota’s account of the letters](https://gramota.ru/spravka/vopros/294101) with [its explanation of transcription](https://gramota.ru/spravka/vopros/319609).

## First trial: give readers the missing information

| Input or meaning | Trial spelling | Why |
| --- | --- | --- |
| все, everyone | все | One syllable, no extra mark |
| все, everything | всё | The two dots change the reading |
| небо, sky | не́бо | Show stress on е |
| небо, palate | нёбо | ё supplies the vowel and stress |
| замок, castle | за́мок | Stress the first syllable |
| замок, lock | замо́к | Stress the second syllable |
| мука, torment | му́ка | Stress the first syllable |
| мука, flour | мука́ | Stress the second syllable |
| плачу, I cry | пла́чу | First syllable |
| плачу, I pay | плачу́ | Second syllable |
| вода, water | вода́ | Stress follows the inflected word |
| воды, waters | во́ды | Same stem, different stress |
| воды, of water | воды́ | Resolve grammar before marking stress |
| молоко, milk | молоко́ | Stress guides both reduced vowels |
| ёлка, fir tree | ёлка | Avoid a redundant acute |
| четырёхсерийный | четырёхсери́йный | ё can indicate secondary stress in a compound |

Use the combining acute U+0301 immediately after the vowel with primary stress. Keep **ё** wherever pronounced, including in names whose spelling is known. Do not turn every stressed е into ё. Skip the acute in monosyllables and when ё already bears primary stress. An unknown name or an isolated ambiguous word needs context before respelling. Preserve existing lexical distinctions in the source text.

The proposal extends [Gramota’s guidance on ё](https://gramota.ru/biblioteka/spravochniki/pravila-russkoy-orfografii-i-punktuatsii/upotreblenie-bukvy-e-v-tekstakh-raznogo-naznacheniya) and uses the [Russian stress dictionary’s convention](https://gramota.ru/biblioteka/slovari/russkoe-slovesnoe-udarenie/udareniya).

## Second trial: exceptions a reader cannot predict from stress alone

Each row isolates one change. The right column keeps ordinary vowel reduction rules. It is a proposed spelling, not IPA.

| Standard with stress | Candidate | Constraint |
| --- | --- | --- |
| [что](https://en.wiktionary.org/wiki/что) | што | For the common [ʂto] reading. Keep ч in words like чте́ние. |
| [его́](https://en.wiktionary.org/wiki/его) | ево́ | For the pronoun. Do not change every г before о. |
| [сего́дня](https://en.wiktionary.org/wiki/сегодня) | сево́дня | The stressed vowel is о. |
| [коне́чно](https://en.wiktionary.org/wiki/конечно) | коне́шно | Use for the usual “of course” reading with ш. Retain ч when heard, including in the sense “finite”. |
| [со́лнце](https://en.wiktionary.org/wiki/солнце) | со́нце | Only when л is absent. Compare со́лнечный. |
| [се́рдце](https://en.wiktionary.org/wiki/сердце) | се́рце | The д reappears in серде́чный. |
| [ле́стница](https://en.wiktionary.org/wiki/лестница) | ле́сница | The т is silent in the selected reading. |
| [чу́вствовать](https://en.wiktionary.org/wiki/чувствовать) | чу́ствовать | Drop only the first в. Keep ь. |

Test a small pronunciation dictionary before adopting these changes. A global **чн → шн** would damage *то́чный*. A global **г → в** would damage *мно́го*. Keep a link to the standard spelling for search and for related forms. A reader-facing pronunciation hint is another way to show the exception while retaining the recognizable root.

## Predictable changes to leave to reading rules

**Vowel reduction.** In [молоко́](https://en.wiktionary.org/wiki/молоко) a common reading is [məɫɐˈko]. From the end, the final о is stressed, the preceding о is [ɐ], and the first о is [ə]. Writing both as а or both as ә fails to explicitly distinguish the two qualities. Writing stress once preserves the stem in *молоко́* and *моло́чный*. After soft consonants, different reductions occur. Avoid a universal substitution for unstressed vowels. See [Duke’s introduction to Russian phonetics](https://slaviccenters.duke.edu/sites/slaviccenters.duke.edu/files/site-images/LeapingIntoRussian-i.pdf#page=15).

**Final devoicing.** Keep paired consonant letters even when they sound voiceless before a pause. *Дуб* ends in [p], while *дубы́* has [b]. Compare the deliberately selected pairs below. A spelling based only on the final sound collapses each pair.

| First | Second | If both encode the final sound | Meanings |
| --- | --- | --- | --- |
| луг | лук | лук | meadow / onion |
| плод | плот | плот | fruit / raft |
| пруд | прут | прут | pond / rod |

**Assimilation.** The sound of a consonant can depend on the following sound, even across word boundaries. Keep *с братом* and *с папой* as the same preposition with different readings. Preserve a stable spelling instead of changing the word each time its neighbor changes. See [Gramota on positional voicing](https://gramota.ru/biblioteka/spravochniki/russkij-yazyk-kratkij-teoreticheskij-kurs-dlya-shkolnikov/pozicionnoe-oglushenie-ozvonchenie) and [University of Texas audio examples](https://embed.la.utexas.edu/russian-online/1-3-phonetics-voicing-b/).

## Я, Ю, Е and Ё

Keep the four letters. For ordinary native readings at word onset, after a vowel or after a separating sign, they can include a [j] glide. After a paired consonant they usually cue softness. See [Gramota on the separating signs](https://gramota.ru/biblioteka/spravochniki/russkij-yazyk-kratkij-teoreticheskij-kurs-dlya-shkolnikov/funkcii-i-pravopisanie-myagkogo-i-tverdogo-znakov). Always-hard consonants and some loanwords need separate treatment. Compare *жить* with *нить* before assuming that и always softens a consonant.

| Letter | With a glide | After a paired consonant | Control |
| --- | --- | --- | --- |
| я | я́ма | мяч | мять / мать |
| ю | юг | люк | люк / лук |
| е | ель | мел | сел / съел |
| ё | ёлка | мёд | полёт / польёт |

*Полёт* “flight” has a soft л followed by a vowel. *Польёт* “will water” adds a glide. Keeping both ё and ь makes the contrast visible without a new symbol.

## Recommendation

Pilot mandatory ё and primary stress first. Then compare the eight exception spellings with the same text using pronunciation hints. Test reading unfamiliar words aloud, writing from dictation and recognizing related forms. The small sets above illustrate specific tradeoffs. They give no estimate of how often collisions occur in unrestricted text.
