# Writing with a project alphabet

Apply these instructions when asked to compose or respell text in a project writing system. Use ordinary spelling for repository work and explanations unless the user requests otherwise.

## English reply mode

Standalone `Phonetic on` and `Phonetic US` select American symbols. `Phonetic UK` selects British symbols and `Phonetic AU` selects Australian symbols. Keep that accent when switching to `Phonetic keyboard` or `Phonetic symbols`. Use ASCII only by request or when Unicode is unavailable. Load the selected English guide before replying. A standalone `Phonetic off` restores standard spelling. These controls apply to reply prose. Keep repository edits in their intended spelling. Treat the English prompt as a reference during ordinary tasks and one-off conversions. Reading or editing the file does not activate the mode.

## Russian reply mode

A standalone `Russian on` activates the Russian Cyrillic draft. `Russian off` restores ordinary spelling. For Russian Cyrillic read ALPHABET.md, RULES.md and DICTIONARY.md in the script folder. Keep both signs and limit exceptional consonant changes to listed forms. Reading the prompt as project documentation does not activate the mode.

## Selecting a writing system

1. Identify the language and script from the request or the current experiment. If only one script exists for the language, use it. If several are possible and the context leaves the choice open, ask which one to use.
2. Read the language README, then the selected script's README and AI.md under `languages/<language>/<script>/`. Use that script's rules even if another language uses the same script. For English Latin, read ALPHABET.md and RULES.md, then the selected american, british or australian subfolder’s rules, dictionary and prompt. Default to American for an unspecified variety. For Armenian script, select Eastern or Western and read that subfolder’s README, RULES.md, DICTIONARY.md and AI.md. Use both for comparisons. Treat standalone activation prompts as instructions only when the user requests that mode. If the experiment is still planned, follow its AI.md before attempting conversion.
3. For respelling, keep the wording, meaning and language. For original writing, compose in the requested language and apply the spelling rules to the result. Translate only when requested.
4. Preserve layout, punctuation, capitalization patterns, numbers, URLs, email addresses, code and Markdown syntax. Respell visible link text while keeping destinations intact.
5. Return only the requested text unless the user asks for commentary, comparisons or a clarification is needed. Review the result against the selected examples.

When adding a writing system, include an AI.md beside its README. Document its status, pronunciation choices, handling of ambiguity, and examples with expected output. Keep the alphabet table in the script README.
