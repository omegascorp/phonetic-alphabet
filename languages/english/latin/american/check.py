"""Check the documented examples using the alphabet tables. Run with Python 3."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def rows(name):
    for line in read(name).splitlines():
        if line.startswith("|") and not line.startswith("| ---"):
            yield [cell.strip() for cell in line[1:-1].split("|")]


letters = "b d f g h j k l m n p r s t v w y z".split()
sounds = "b d f ɡ h dʒ k l m n p ɹ s t v w j z".split()
alphabet = {sound: (letter, letter) for sound, letter in zip(sounds, letters)}
for row in rows("README.md"):
    if len(row) == 4 and row[2].startswith("/"):
        alphabet[row[2].strip("/")] = tuple(row[:2])

compact, keyboard = zip(*alphabet.values())
assert len(set(keyboard)) == len(set(compact)) == len(alphabet) == 40
conversion = dict(zip(keyboard, compact))
max_width = max(map(len, keyboard))


def spell(units, column):
    symbols = [alphabet[unit][column] for unit in units]
    pairs = compact if column == 0 else keyboard
    result = ""
    for previous, symbol in zip([""] + symbols, symbols):
        if previous and previous + symbol[0] in pairs:
            result += "-"
        result += symbol
    return result


def to_compact(text):
    result = ""
    while text:
        key = text[:max_width].lower()
        while len(key) > 1 and key not in conversion:
            key = key[:-1]
        symbol = conversion.get(key, key)
        result += symbol.capitalize() if text[0].isupper() else symbol
        text = text[len(key):]
    return result


def check(actual, expected):
    if actual != expected:
        raise ValueError(f"{actual!r} differs from expected {expected!r}")


count = 0
cases = {}
covered = set()
for row in rows("TESTS.md"):
    if row[0] == "Input":
        continue
    if len(row) == 3:
        cases[row[0]] = row[1]
        continue
    word, units, *expected = row
    covered.update(units.split())
    for index, output in enumerate(expected):
        value = spell(units.split(), index)
        check(value.capitalize() if word.istitle() else value, output)
    count += 1

assert covered == set(alphabet), set(alphabet) - covered

samples = [(r[1], r[2]) for r in rows("README.md")
           if len(r) == 3 and r[0] != "Traditional"]
for section in read("EXAMPLES.md").split("## "):
    passages = re.findall(r"^> (.*)$", section, re.M)
    if passages:
        size, remainder = divmod(len(passages), 3)
        assert not remainder
        samples.extend(zip(passages[size:2 * size], passages[2 * size:]))
for row in rows("DICTIONARY.md"):
    if row[0] not in ("Traditional", "Word"):
        samples.append((row[1], row[2]))
for short, typed in samples:
    check(to_compact(typed), short)

prompt = read("AI.md")
check(cases["though"], "ðou")
check(alphabet["æ"], ("æ", "ae"))
check(alphabet["ɑ"], ("a", "a"))
check(alphabet["ɔ"], ("o", "o"))
check(alphabet["ɝ"], ("ɜr", "uhr"))
check(spell(["ʌ", "ɹ"], 1), "uh-r")
check(to_compact("buk moon kuhp ehbaut buhrd pur teechehr"), "buk mūn kʌp əbaut bɜrd pur tīčər")
for sound, pair in zip(("aɪ", "eɪ", "ɔɪ", "aʊ", "oʊ"), ("ai", "ei", "oi", "au", "ou")):
    check(alphabet[sound], (pair, pair))
    assert pair in prompt
for column in (0, 1):
    check(spell(["ɑ", "ɛ"], column), "ae" if column == 0 else "a-e")
    check(spell(["ɛ", "ɪ"], column), "e-i")
    check(spell(["ɔ", "ʊ"], column), "o-u")
check(dict(re.findall(r"(\w+)=([a-z]+)", prompt)), {
    symbol: typed for symbol, typed in alphabet.values() if symbol != typed
})
examples = re.findall(r"^(.+) -> (.+)$", prompt, re.M)
assert examples
for source, output in examples:
    check(output, cases[source])
print(f"Passed {count} sound sequences, {len(samples)} paired examples "
      f"and {len(examples)} prompt examples.")
