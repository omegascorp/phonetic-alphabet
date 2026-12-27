# Armenian spelling experiments

Start with the Armenian script. Choose [Eastern Armenian](armenian/eastern/) or [Western Armenian](armenian/western/) before reading or writing. The [Latin experiment](latin/) is still open.

Both varieties use the [finalized ո and ու rules](armenian/). Write **օ** for /o/, **վօ** for /vo/ and **ւ** for /u/. The remaining spelling proposals are open for review.

## Guides and practice

[Compare the 36-letter Eastern and 31-letter Western alphabets](armenian/ALPHABET.md). The chart shows uppercase, lowercase, IPA and reading hints. These counts apply to the project drafts.

| Resource | Eastern | Western |
| --- | --- | --- |
| Alphabet | [Eastern letters](armenian/eastern/) | [Western letters](armenian/western/) |
| Writing rules | [Eastern rules](armenian/eastern/RULES.md) | [Western rules](armenian/western/RULES.md) |
| Dictionary | [Eastern words](armenian/eastern/DICTIONARY.md) | [Western words](armenian/western/DICTIONARY.md) |
| Reading practice | [Eastern examples](armenian/eastern/EXAMPLES.md) | [Western examples](armenian/western/EXAMPLES.md) |
| Standalone AI prompt | [Eastern prompt](armenian/eastern/AI.md) | [Western prompt](armenian/western/AI.md) |
| Checks | [Eastern tests](armenian/eastern/TESTS.md) | [Western tests](armenian/western/TESTS.md) |

Copy one complete prompt into a chat. Try asking for a respelling of **Ես երկու գիրք ունեմ։** in the Eastern chat or **Ես երկու գիրք ունիմ։** in the Western chat. Send `Armenian off` to return to ordinary spelling and `Armenian on` to resume the chosen draft.

## Same words, two readings

These are proposed spellings, not current conventions. Click a source word to compare its dictionary pronunciations. The table uses broad IPA without stress marks. The Western column treats aspiration as a pronunciation detail.

| Source word | Meaning | Eastern IPA | Eastern draft | Western IPA | Western draft |
| --- | --- | --- | --- | --- | --- |
| [որ](https://en.wiktionary.org/wiki/որ) | which | /voɾ/ | վօր | /voɾ/ | վօր |
| [ով](https://en.wiktionary.org/wiki/ով) | who | /ov/ | օվ | /ov/ | օվ |
| [գրել](https://en.wiktionary.org/wiki/գրել) | to write | /ɡəɾel/ | գըրէլ | /kəɾel/ | քըրէլ |
| [տուն](https://en.wiktionary.org/wiki/տուն) | house | /tun/ | տւն | /dun/ | տւն |
| [սիրտ](https://en.wiktionary.org/wiki/սիրտ) | heart | /siɾt/ | սիրտ | /siɾd/ | սիրտ |
| [բան](https://en.wiktionary.org/wiki/բան) | thing | /bɑn/ | բան | /pɑn/ | փան |
| [գիրք](https://en.wiktionary.org/wiki/գիրք) | book | /ɡiɾkʰ/ | գիրք | /kiɾk/ | քիրք |
| [ջուր](https://en.wiktionary.org/wiki/ջուր) | water | /d͡ʒuɾ/ | ջւր | /t͡ʃuɾ/ | չւր |

The same letters can have different readings in the two proposals. For example, both spell *տուն* as **տւն**. If readers need one pronunciation across both varieties, the alternative would be to write Western /dun/ as **դւն** using Eastern letter values. That would change many familiar Western spellings.

[Shared rules](armenian/) · [AI instructions](armenian/AI.md)

Run `python3 languages/armenian/armenian/check.py` from the repository root to compare the draft spellings with the IPA samples, alphabet charts, dictionaries, exercises and AI prompts. This checks consistency within each proposal. Native speakers still need to review pronunciation choices.
