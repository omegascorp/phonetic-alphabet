# Australian acceptance tests

[Alphabet](../ALPHABET.md) · [Rules](RULES.md) · [Dictionary](DICTIONARY.md) · [Examples](EXAMPLES.md) · [Tests](TESTS.md) · [AI](AI.md)

Run `python3 languages/english/latin/check.py` from the repository root. For a manual check, paste [AI.md](AI.md) into a fresh chat. Ask it to respell the first column in each mode. Check capitalization, punctuation and the r before a vowel.

| Input | Symbols | Keyboard |
| --- | --- | --- |
| Cat, car, core. | Kæt, kā, ko. | Kaet, kaa, ko. |
| The first word. | Ðə fɜst wɜd. | Dheh furst wurd. |
| How can I help you? | Hæu kæn Ai help yū? | Haw kaen Ai help yoo? |
| She sees three ships. | Šī sīz þrī šips. | Shee seez three ships. |
| My car is red. | Mai kār iz red. | Mai kaar iz red. |
| I can see the moon. | Ai kæn sī ðə mūn. | Ai kaen see dheh moon. |
| The teacher can dance. | Ðə tīčə kæn dæns. | Dheh teecheh kaen daens. |
| We play in the park. | Wī plæi in ðə pāk. | Wee play in dheh paak. |
| I will go home after school. | Ai wil gəu həum āftə skūl. | Ai wil geu heum aafteh skool. |
| The house is near the park. | Ðə hæus iz niə ðə pāk. | Dheh haws iz nia dheh paak. |
| The teacher is here. | Ðə tīčər iz hiə. | Dheh teechehr iz hia. |

## Manual checks

- Ask for *I read it yesterday*. The second word should be **red**. For *I will read it*, expect **rīd**.
- Compare *car park* with *car is*. Expect **kā pāk** and **kār iz**.
- Ask for an explanation containing `git status`. The command must remain unchanged.
- Switch to keyboard mode, then send `Phonetic symbols`. The accent must stay the same. Send `Phonetic off` for ordinary spelling.
