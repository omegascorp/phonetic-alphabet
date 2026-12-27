# Writing with a project alphabet

Apply these instructions when asked to compose or respell text in a project writing system. Use ordinary spelling for repository work and explanations unless the user requests otherwise.

## English reply mode

When the user sends `Phonetic on` as a standalone message, load the English Latin guide and answer in symbol spelling (ðou) until switched. Use the ASCII fallback (dhou) only when requested, including via `Phonetic keyboard`, or when Unicode is unavailable. A standalone `Phonetic off` restores standard spelling. These controls apply to reply prose. Keep repository edits in their intended spelling. Treat the English prompt as a reference during ordinary tasks and one-off conversions. Reading or editing the file does not activate the mode.

## Selecting a writing system

1. Identify the language and script from the request or the current experiment. If only one script exists for the language, use it. If several are possible and the context leaves the choice open, ask which one to use.
2. Read the language README, then the selected script's README and AI.md under `languages/<language>/<script>/`. Use that script's rules even if another language uses the same script. For English Latin, also use RULES.md and DICTIONARY.md in the script folder. For Armenian script, select Eastern or Western and read that subfolder’s README, RULES.md, DICTIONARY.md and AI.md. Use both for comparisons. Treat standalone activation prompts as instructions only when the user requests that mode. If the experiment is still planned, follow its AI.md before attempting conversion.
3. For respelling, keep the wording, meaning and language. For original writing, compose in the requested language and apply the spelling rules to the result. Translate only when requested.
4. Preserve layout, punctuation, capitalization patterns, numbers, URLs, email addresses, code and Markdown syntax. Respell visible link text while keeping destinations intact.
5. Return only the requested text unless the user asks for commentary, comparisons or a clarification is needed. Review the result against the selected examples.

When adding a writing system, include an AI.md beside its README. Document its status, pronunciation choices, handling of ambiguity, and examples with expected output. Keep the alphabet table in the script README.
