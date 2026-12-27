# Phonetic English acceptance tests

Draft 0.1 · [Rules](RULES.md) · [AI prompt](AI.md)

For a manual check, paste the prompt into a fresh chat, then request a verbatim respelling of the input column only. Compare case, spaces, punctuation and spelling exactly, ignoring a final newline. Use the default accent unless a test specifies otherwise. Expect symbols by default. Repeat in keyboard mode to test the fallback.

Run `python3 languages/english/latin/check.py` from the repository root to check the alphabet inventory, both spellings of the supplied sound sequences, paired examples and prompt examples. The script checks consistency. Pronunciation choices, context and live assistant behavior need human review.

## Sound boundaries

Each space in the sounds column separates one alphabet unit. These are broad sounds without stress marks.

| Input | Sounds | Symbols | Keyboard fallback |
| --- | --- | --- | --- |
| yes | j ɛ s | yes | yes |
| wet | w ɛ t | wet | wet |
| zoo | z u | zū | zoo |
| play | p l eɪ | plei | plei |
| going | ɡ oʊ ɪ ŋ | gouiŋ | gouing |
| though | ð oʊ | ðou | dhou |
| English | ɪ ŋ ɡ l ɪ ʃ | Iŋgliš | Ingglish |
| singer | s ɪ ŋ ə ɹ | siŋər | singehr |
| finger | f ɪ ŋ ɡ ə ɹ | fiŋgər | finggehr |
| think | θ ɪ ŋ k | þiŋk | thingk |
| mishap | m ɪ s h æ p | mishæp | mis-haep |
| unhappy | ʌ n h æ p i | ʌnhæpī | uhnhaepee |
| vision | v ɪ ʒ ə n | vižən | vizhehn |
| chat | tʃ æ t | čæt | chaet |
| this | ð ɪ s | ðis | dhis |
| judge | dʒ ʌ dʒ | jʌj | juhj |
| cat | k æ t | kæt | kaet |
| car | k ɑ ɹ | kar | kar |
| core | k ɔ ɹ | kor | kor |
| hat | h æ t | hæt | haet |
| hot | h ɑ t | hat | hat |
| father | f ɑ ð ə ɹ | faðər | fadhehr |
| park | p ɑ ɹ k | park | park |
| pork | p ɔ ɹ k | pork | pork |
| cot | k ɑ t | kat | kat |
| caught | k ɔ t | kot | kot |
| cup | k ʌ p | kʌp | kuhp |
| poor | p ʊ ɹ | pur | pur |
| book | b ʊ k | buk | buk |
| moon | m u n | mūn | moon |
| bird | b ɝ d | bɜrd | buhrd |
| word | w ɝ d | wɜrd | wuhrd |
| world | w ɝ l d | wɜrld | wuhrld |
| first | f ɝ s t | fɜrst | fuhrst |
| search | s ɝ tʃ | sɜrč | suhrch |
| teacher | t i tʃ ə ɹ | tīčər | teechehr |
| about | ə b aʊ t | əbaut | ehbaut |
| boy | b ɔɪ | boi | boi |
| night | n aɪ t | nait | nait |
| gate | ɡ eɪ t | geit | geit |
| go | ɡ oʊ | gou | gou |
| bed | b ɛ d | bed | bed |
| hour | aʊ ə ɹ | auər | auehr |
| bookkeeper | b ʊ k k i p ə ɹ | bukkīpər | bukkeepehr |

## Context and formatting

| Input | Expected symbols | Keyboard fallback |
| --- | --- | --- |
| Cat, car, core. | Kæt, kar, kor. | Kaet, kar, kor. |
| The first word. | Ðə fɜrst wɜrd. | Dheh fuhrst wuhrd. |
| play | plei | plei |
| though | ðou | dhou |
| She sees three ships. | Šī sīz þrī šips. | Shee seez three ships. |
| I will read it. | Ai wil rīd it. | Ai wil reed it. |
| I read it last night. | Ai red it læst nait. | Ai red it laest nait. |
| How can I help you? | Hau kæn Ai help yū? | Hau kaen Ai help yoo? |
| Record the record. | Rikord ðə rekərd. | Rikord dheh rekehrd. |
| The hour. The use. | Ðī auər. Ðə yūs. | Dhee auehr. Dheh yoos. |
| A book and an egg. | Ə buk ænd ən eg. | Eh buk aend ehn eg. |
| Two cats, two dogs, two dishes. | Tū kæts, tū dagz, tū dišiz. | Too kaets, too dagz, too dishiz. |
| They walked, played and wanted more. | Ðei wokt, pleid ænd wantid mor. | Dhei wokt, pleid aend wantid mor. |
| I'm going to read. | Ai'm gouiŋ tū rīd. | Ai'm gouing too reed. |
| I'm gonna read. | Ai'm gʌnə rīd. | Ai'm guhneh reed. |
| I wouldn't. Don't! | Ai wudən't. Doun't! | Ai wudehn't. Doun't! |
| The dog's ball. The dogs' ball. | Ðə dag'z bol. Ðə dagz' bol. | Dheh dag'z bol. Dheh dagz' bol. |
| The button, the little cat, the rhythm. | Ðə bʌtən, ðə litəl kæt, ðə riðəm. | Dheh buhtehn, dheh litehl kaet, dheh ridhehm. |
| Greenhouse, ice cream, bookkeeper. | Grīnhaus, ais krīm, bukkīpər. | Greenhaus, ais kreem, bukkeepehr. |
| Right, write, rite. | Rait, rait, rait. | Rait, rait, rait. |
| Bear, beer, fire, poor. | Ber, bir, fair, pur. | Ber, bir, fair, pur. |
| Either route. | Īðər rūt. | Eedhehr root. |
| George and Michael live in London. | Jorj ænd Maikəl liv in Lʌndən. | Jorj aend Maikehl liv in Luhndehn. |
| Café, résumé, ballet. | Kæfei, rezəmei, bælei. | Kaefei, rezehmei, baelei. |
| NASA, AI, HTML, 42. | NASA, AI, HTML, 42. | NASA, AI, HTML, 42. |
| See `git status` and https://example.com. | Sī `git status` and https://example.com. | See `git status` and https://example.com. |
| **She** sees AI. | **Šī** sīz AI. | **Shee** seez AI. |

## Overrides and mode changes

- With an explicit /raʊt/ pronunciation, *route* must become **raut**.
- With a speaker who uses /ɑ/ in both words, *cot, caught* must become **kat, kat**.
- For an isolated *read* with no context, ask which tense is meant.
- With read-aloud mode requested, *NASA, AI* becomes **Næsə, ei ai**.
- After loading the prompt alone, expect **Redī!**. Send **Phonetic off**, then ask for the number 2 in words. Expect **two**. Send **Phonetic on**, then repeat the same request. Expect **tū**. Switch with **Phonetic keyboard** and expect **too** for the same request.
