# Armenian spelling experiments

Start with the Armenian script. Choose [Eastern Armenian](armenian/eastern/) or [Western Armenian](armenian/western/) before reading or writing. The [Latin experiment](latin/) is still open.

Both varieties use the [finalized ո and ու rules](armenian/). Write **օ** for /o/, **վօ** for /vo/ and **ւ** for /u/. The remaining spelling proposals are open for review.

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

Run `python3 languages/armenian/armenian/check.py` from the repository root to compare the draft spellings with the IPA samples and both reading exercises. This checks consistency within each proposal. Native speakers still need to review pronunciation choices.
