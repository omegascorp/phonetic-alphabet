# Russian Cyrillic checks

Run `python3 languages/russian/cyrillic/check.py` from the repository root. The checker validates the alphabet, accent placement, signs, dictionary coverage, examples and prompt against the documented word list. It accepts the listed alternatives during structural checks. A reader must judge which meaning fits the context.

| Input | Expected |
| --- | --- |
| Все пришли. | Все пришли́. |
| Все готово. | Всё гото́во. |
| Это небо. | Э́то не́бо. |
| Молоко и вода. | Молоко́ и вода́. |
| Луг, лук, плод, плот, пруд, прут. | Луг, лук, плод, плот, пруд, прут. |
| Угол и уголь. | У́гол и у́голь. |
| Сел, съел, подъезд, семья. | Сел, съел, подъе́зд, семья́. |
| Полет, польет. | Полёт, польёт. |
| Елка, еж, самолет. | Ёлка, ёж, самолёт. |
| Что он съел? | Што он съел? |
| ЧТО, МОСКВА, ЁЛКА. | ШТО, МОСКВА́, ЁЛКА. |
| Чтение, точный, много. | Чте́ние, то́чный, мно́го. |
| Солнце, солнечный, солнцем. | Со́нце, со́лнечный, со́лнцем. |
| Учится, учиться. | У́чится, учи́ться. |
| Сево́дня всё гото́во. | Сево́дня всё гото́во. |
| Конечно, это число конечно. | Коне́шно, э́то число́ коне́чно. |

## Manual AI checks

1. Paste [AI.md](AI.md) into a fresh chat. Expect **Гото́во!**. Ask for the examples above.
2. Ask for *замок* without context. Expect a question or both readings. Repeat with *на двери* and *на горе* to check the lock and castle senses.
3. Supply a reading of *конечно* with ч. Check that the explicit pronunciation is respected.
4. Ask for a sentence containing `git status`, an email address and a URL. Verify exact preservation.
5. Send `Russian off` and request ordinary spelling of *сегодня*. Send `Russian on` and repeat. Expect **сево́дня** in draft mode.
