# Phonetic alphabet experiments

How would we spell words if we designed writing systems around how people speak today?

| Language | Reform of the existing script | Alternative script |
| --- | --- | --- |
| [English](languages/english/) | [Latin](languages/english/latin/) | |
| [Russian](languages/russian/) | [Cyrillic](languages/russian/cyrillic/) | [Latin](languages/russian/latin/) |
| [Armenian](languages/armenian/) | [Armenian](languages/armenian/armenian/) | [Latin](languages/armenian/latin/) |

## Comparing experiments

Each language folder holds the pronunciation choices and examples shared by its experiments. Each script folder holds its own alphabet, spelling rules and worked examples. Letters can have different sound values across languages, even when they use the same script.

To compare two scripts, start with the same spoken variety and sample words. Record the pronunciation in IPA when useful, then spell it independently in each script. A Latin spelling can represent speech directly even when the traditional spelling obscures it.

## Try Phonetic English

**How can I help you?** → **Hau kæn Ai help yū?**

1. Copy the entire [English prompt](languages/english/latin/AI.md) into a chat. It contains the rules and starts the mode immediately.
2. Ask questions in ordinary English. The assistant should answer in [symbol spelling](languages/english/latin/).
3. Choose `Phonetic US`, `Phonetic UK` or `Phonetic AU`. Each starts in symbol spelling. `Phonetic on` selects American English.
4. Send `Phonetic keyboard` or `Phonetic symbols` to change the writing mode without switching accents. Send `Phonetic off` for ordinary English.

[Compare the three pronunciation profiles](languages/english/latin/ALPHABET.md) · [Hear the differences through spelling](languages/english/latin/EXAMPLES.md)

A new chat needs the prompt again unless your assistant has it in saved instructions or can read this repository's [AGENTS.md](AGENTS.md). The switches are prompt conventions, so they depend on the assistant following the instructions.

For Armenian, start with the [alphabet comparison](languages/armenian/armenian/ALPHABET.md) or choose the [Eastern](languages/armenian/armenian/eastern/) or [Western](languages/armenian/armenian/western/) script reform draft. The [Armenian writing instructions](languages/armenian/armenian/AI.md) cover both. The Armenian Latin experiment remains open.

## Try Russian Cyrillic

The [Russian draft](languages/russian/cyrillic/) keeps all 33 letters, restores ё, marks stress and lists a small set of consonant changes. Paste the [Russian prompt](languages/russian/cyrillic/AI.md) into a chat. Use `Russian on` and `Russian off` to switch. The Russian Latin experiment remains open.
