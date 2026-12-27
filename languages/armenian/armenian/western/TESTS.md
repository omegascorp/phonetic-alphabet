# Western Armenian checks

[Alphabet](README.md#alphabet) · [Rules](RULES.md) · [Dictionary](DICTIONARY.md) · [Examples](EXAMPLES.md) · [Tests](TESTS.md) · [AI prompt](AI.md)

Run `python3 languages/armenian/armenian/check.py` at the repository root. For a manual AI check, paste [AI.md](AI.md) into a new chat and ask it to respell only the first column. Compare letters, case and punctuation.

| Input | Expected |
| --- | --- |
| Ես երկու գիրք ունիմ։ | Յէս յէրկւ քիրք ւնիմ։ |
| Ես շուն ու կատու ունիմ։ | Յէս շւն ւ կատւ ւնիմ։ |
| Ես, որ, ով։ | Յէս, վօր, օվ։ |
| Գրել, տուն, գիրք։ | Քըրէլ, տւն, քիրք։ |
| Ով, Որ, ՏՈՒՆ։ | Օվ, Վօր, ՏՒՆ։ |
| ՈՐ, ՈՎ, ՈՒ։ | ՎՕՐ, ՕՎ, Ւ։ |
| Հաց, կաթ ու ջուր։ | Հաց, կաթ ւ չւր։ |
| Գետ, վարդ, ծառ։ | Քէտ, վարթ, ծար։ |
| Հին ու նոր։ Մեծ ու փոքր։ | Հին ւ նօր։ Մէծ ւ փօքըր։ |
| Իմ տուն։ | Իմ տւն։ |
| Ո՞վ, ո՞ր։ | Օ՞վ, վօ՞ր։ |

## Manual checks

- Read **Օ՞վ, վօ՞ր։** aloud. The question sign follows the vowel in each word.
- Ask for a spelling explanation of **ու**. The quoted source must stay unchanged.
- Respell a line containing `https://example.com` and a number. Both should stay intact.
- Send `Armenian off`, then request ordinary spelling. Re-enable with `Armenian on` and repeat the first example.
- Have a speaker read the draft aloud before seeing the input. Record any disagreement about consonants or schwas. The automated checks cannot settle a pronunciation choice.
