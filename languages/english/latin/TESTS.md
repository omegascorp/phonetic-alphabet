# Checking Phonetic English

Run `python3 languages/english/latin/check.py` from the repository root. The shared checker also runs the original American tests. It needs only Python 3 and the checked-in files.

## Manual switch test

Paste [AI.md](AI.md) once. After each command ask for a respelling of “We play in the park.” Compare the reply to the table.

| Command | Expected reply |
| --- | --- |
| Phonetic on | Wī plei in ðə park. |
| Phonetic UK | Wī plei in ðə pāk. |
| Phonetic AU | Wī plæi in ðə pāk. |
| Phonetic keyboard | Wee play in dheh paak. |
| Phonetic symbols | Wī plæi in ðə pāk. |
| Phonetic US | Wī plei in ðə park. |
| Phonetic off | We play in the park. |

Also compare *car park* with *car is*, and ask for a South Australian reading of *dance* with the long vowel. Confirm the assistant respects the supplied vowel without permanently switching modes.

[American checks](american/TESTS.md) · [British checks](british/TESTS.md) · [Australian checks](australian/TESTS.md)

The tests check documented mappings and examples. They cannot verify a live assistant’s ability to maintain mode or determine which local pronunciation a speaker prefers.
