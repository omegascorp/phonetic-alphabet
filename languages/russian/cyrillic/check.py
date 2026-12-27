"""Validate the documented Russian draft. This is not a context or stress predictor."""
from collections import defaultdict
from pathlib import Path
import re
from unicodedata import normalize

ROOT = Path(__file__).resolve().parent
LETTERS = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
VOWELS = set("аеёиоуыэюя")
ACUTE = "\u0301"
WORD = re.compile(r"[А-Яа-яЁё][А-Яа-яЁё\u0301]*")


def read(file):
    return (ROOT / file).read_text(encoding="utf-8")


def rows(text):
    for line in text.splitlines():
        if line.startswith("| ") and not line.startswith("| ---"):
            yield [s.strip() for s in line.strip("|").split("|")]


def base(word):
    return word.lower().replace(ACUTE, "").replace("ё", "е")


def stress(word):
    assert word == normalize("NFC", word), word
    word = word.lower()
    n = sum(c in VOWELS for c in word)
    if n < 2:
        assert ACUTE not in word, word
    elif ACUTE not in word:
        assert "ё" in word, word
    else:
        assert word.count(ACUTE) == 1, word
        index = word.index(ACUTE)
        assert index > 0 and word[index-1] in VOWELS - {"ё"}, word


alphabet = list(rows(read("ALPHABET.md")))[1:]
assert "".join(r[1] for r in alphabet) == LETTERS
assert "".join(r[0] for r in alphabet) == LETTERS.upper()
assert {r[1] for r in alphabet if r[2] == "—"} == {"ъ", "ь"}
for row in alphabet:
    assert len(row) == 5 and row[1] in row[4].lower(), row
    for word in WORD.findall(row[4]):
        stress(word)

dictionary = read("DICTIONARY.md")
exceptions = {(a, b) for a, b, _ in rows(dictionary.split("## Context")[0]) if a != "Source"}
forms = defaultdict(set)
for src, out, note in rows(dictionary):
    if src == "Source":
        continue
    stress(out)
    assert note and WORD.fullmatch(out), out
    assert (base(src) != base(out)) == ((src, out) in exceptions), src
    assert [c for c in src if c in "ьъ"] == [c for c in out if c in "ьъ"], src
    assert out.lower() not in forms[src.lower()], src
    forms[src.lower()].add(out.lower())

for word, expected in {"замок": {"за́мок", "замо́к"}, "все": {"все", "всё"},
                       "конечно": {"коне́чно", "коне́шно"}}.items():
    assert forms[word] == expected
assert forms["сегодня"] == {"сево́дня"}


def check_pair(source, result):
    assert WORD.sub("#", source) == WORD.sub("#", result), (source, result)
    for word, actual in zip(WORD.findall(source), WORD.findall(result)):
        stress(actual)
        if word.lower() in forms:
            choices = forms[word.lower()]
        else:
            assert word == actual, (word, actual)
            continue
        if word.isupper():
            choices = {c.upper() for c in choices}
        elif word.istitle():
            choices = {c.capitalize() for c in choices}
        assert actual in choices, (word, actual, choices)


tests = list(rows(read("TESTS.md")))[1:]
for source, result in tests:
    check_pair(source, result)
for source, result, _ in list(rows(read("README.md")))[1:]:
    check_pair(source, result)
passages = re.findall(r"^> (.+)$", read("EXAMPLES.md"), re.M)
assert len(passages) == 12
for source, result in zip(passages[::2], passages[1::2]):
    check_pair(source, result)
prompts = re.findall(r"^(.+) → (.+)$", read("AI.md"), re.M)
assert {pair for pair in prompts if WORD.fullmatch(pair[0])} == exceptions
for source, result in prompts:
    check_pair(source, result)
print(f"Russian: {len(alphabet)} letters, {sum(map(len, forms.values()))} readings, "
      f"{len(exceptions)} exceptions, {len(tests)} tests, {len(passages)//2} passages, "
      f"{len(prompts)} prompt pairs passed")
