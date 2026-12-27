# Can the English vowel table be smaller?

This study compares ASCII keyboard fallbacks. The primary spelling uses symbols such as **ə** and **ðou**. The historical tables use the original keyboard baseline, where **a**, **o** and **aw** correspond to today’s **ae**, **a** and **o**.

**Recommendation for draft 0.1** — Keep the 16 vowel spellings for the default accent. All 120 possible pairs of vowel units have at least one contrast in the dictionary test. A smaller set of printed symbols is still possible. Different sounds can share a letter as long as the full spellings remain distinct.

## What disappears in a merger?

| Change | Newly ambiguous groups | Example before the change |
| --- | ---: | --- |
| Write schwa **uh** as **u** | 38 | discus **diskuhs**, discuss **diskus** |
| Write stressed **ur** as **uhr** | 61 | foreword **fawrwurd**, forward **fawrwuhrd** |
| Write **aw** as **o** everywhere | 841 | stock **stok**, stalk **stawk** |
| Write **aw** as **o** except directly before r | 463 | collar **koluhr**, caller **kawluhr** |

A group counts once when two or more previously distinct sound sequences become identical. Existing homophones do not count. Some differences reflect stress, including secondary stress in *foreword*. The draft normally leaves stress unmarked, so the vowel may be the only visible clue. The figures measure collapsed forms in a dictionary, not misunderstandings in conversation.

The [project dictionary](../american/DICTIONARY.md) alone has 104 distinct default forms. It catches *cot/caught*, *car/core* and *are/or* when **aw** merges with **o**, but misses the **uh/u** problem entirely. Its pronunciation choices differ from the larger dictionary, which already has the same first pronunciation for *cot* and *caught*. Use the speaker's pronunciation for an accent-specific version. Even if *cot* and *caught* sound alike, check *car* and *core* separately.

## Current alphabet

Both modes preserved all 117,493 encoded pronunciations when decoded. The symbol version used 810,571 characters including 34 separator hyphens. The keyboard fallback used 981,115 characters including 603 separators. The contrast *cat, car, core* is **kæt, kar, kor** in symbols and **kaet, kar, kor** in the fallback.

## Historical keyboard experiments

Each spelling was decoded back to its original sound sequence. All entries passed for all five systems. Character counts include separators, with each dictionary entry counted once.

| Keyboard variant | Characters | Separator hyphens | Entries containing changed units |
| --- | ---: | ---: | ---: |
| Original spelling | 962,521 | 597 | 0 |
| Original with **ei, ou** only | 962,458 | 534 | 26,480 |
| Replace **uh** with **q** | 886,242 | 589 | 62,381 |
| Swap **u** and **uh** alone | 914,567 | 21,893 | 65,758 |
| Swap **u** and **uh**, use **uhr** for bird | 898,026 | 829 | 68,066 |

**Adopted spelling.** Both modes use **ai, ei, oi** and **au, ou** for the five diphthongs. This gives *my day* → **mai dei** and *go home* → **gou houm**. In symbol spelling, **ei, ou** replaced **ā, ō**. The pairs are spelling conventions. Read them as units, with a hyphen for separate sounds. The keyboard experiment saves only 63 characters.

**Fewer keystrokes.** Giving schwa the unused letter **q** saves 7.9% in this sample. Compare *about* → **qbaut**, *banana* → **bqnanq** and *teacher* → **teechqr**. The unfamiliar appearance is a reason to test this separately. The result cannot predict savings in ordinary prose because common words have no extra weight.

### A one-letter schwa using ordinary vowel letters

The test counted 76,271 schwas (including unstressed r-colored endings), 7,021 CUP vowels and 4,523 BIRD vowels. Giving the shortest spelling to schwa saves space even if CUP and BIRD get longer.

| Sound | Draft | Trial |
| --- | --- | --- |
| Schwa | uhbaut, buhnanuh, dhuh | ubaut, bunanu, dhu |
| CUP | kup, luv | kuhp, luhv |
| Unstressed ending | teechuhr, singuhr | teechur, singur |
| BIRD | burd, wurd | buhrd, wuhrd |

Swapping **u** and **uh** alone requires **teechu-r** to keep stressed **ur** distinct. The better trial assigns **ur** to the unstressed ending and **uhr** to the stressed vowel. Read the longest match first. Write a separate CUP vowel followed by r as **uh-r**. The trial saves 64,495 characters (6.7%) and preserves **diskus** (discus) versus **diskuhs** (discuss). It permits a three-letter unit, a tradeoff compared with the original two-letter limit.

The schwa trials leave the active alphabet and AI prompt unchanged.

## Method and reproduction

Run [vowels.py](vowels.py) with a local copy of [Carnegie Mellon's CMUdict](https://github.com/cmusphinx/cmudict). The [CMU phoneme chart](https://www.speech.cs.cmu.edu/cgi-bin/cmudict) explains the source notation.

```sh
python3 languages/english/latin/research/vowels.py /path/to/cmudict.dict
```

The input file had SHA-256 `81917843c7f44ce2b094ac63873c2c7a4cf802040792c455ba3ca406891c3d22`. A later dictionary revision may give different totals.

- Keep lowercase alphabetic headwords only. This excludes numbered alternative pronunciations but retains names and rare words. There were 117,493 entries and 102,864 distinct draft sound sequences.
- Map AH0 to **uh**, AH1 and AH2 to **u**. Map ER0 to **uh** plus **r**, and ER1 and ER2 to **ur**. Drop remaining stress digits. These are modeling decisions, not claims about every speaker.
- For each pair of vowel units, look for two sequences that differ only at one position. The test found a witness for every pair. This result applies to the encoding and corpus. It does not establish an official phoneme count.
- For each proposed merger, group entire sequences after substitution. For each reversible spelling, add a hyphen where greedy reading would consume the wrong pair, then decode and compare with the input.
