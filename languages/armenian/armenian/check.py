"""Check the Armenian drafts against the IPA samples in the language guide."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def guide(folder):
    return (ROOT / folder / "README.md").read_text(encoding="utf-8")


def rows(folder, file="README.md"):
    for line in (ROOT / folder / file).read_text(encoding="utf-8").splitlines():
        if line.startswith("| "):
            yield [cell.strip() for cell in line.strip("|").split("|")]


def sound_map(variety):
    result = {}
    for row in rows("."):
        if len(row) in (2, 3) and row[0].startswith("/"):
            sounds = row[0].strip("/").split()
            letters = row[1].split()
            assert len(sounds) == len(letters)
            result.update(zip(sounds, letters))
    for letter, sound in re.findall(r"([ա-ֆ]) /([^/ ]+)/", guide(variety)):
        result[sound] = letter
    return result


def spell(ipa, mapping):
    output = ""
    remaining = ipa.strip("/")
    while remaining:
        unit = max((s for s in mapping if remaining.startswith(s)), key=len, default="")
        if not unit:
            raise ValueError(f"Unmapped sound in {ipa} at {remaining}")
        output += mapping[unit]
        remaining = remaining[len(unit):]
    return output


for variety, index in [("eastern", 2), ("western", 4)]:
    mapping = sound_map(variety)
    alphabet = [row for row in rows(variety) if len(row) == 3 and row[2].startswith("/")]
    assert len(alphabet) == len(mapping) == (36 if variety == "eastern" else 31)
    assert [row[1] for row in alphabet] == sorted(mapping.values())
    for upper, lower, ipa in alphabet:
        assert lower.upper() == upper and upper.lower() == lower
        assert mapping[ipa.strip("/")] == lower
    for row in rows("."):
        if len(row) == 4 and row[0].startswith("/"):
            lower = spell(row[0], mapping)
            assert row[1:] == [lower, lower.capitalize(), lower.upper()]
    vowels = [mapping[s] for s in ("ɑ", "e", "ə", "i", "o", "u")]
    assert "".join(vowels) == "աէըիօւ"
    assert spell("/vo/", mapping) == "վօ"
    assert spell("/u/", mapping).upper() == "Ւ"
    assert not any("ո" in value for value in mapping.values())
    for ipa, expected in [("/ov/", "օվ"), ("/voɾ/", "վօր"), ("/oɾ/", "օր"),
                          ("/uɾ/", "ւր"), ("/uzum/", "ւզւմ"), ("/lɑv/", "լավ")]:
        assert spell(ipa, mapping) == expected, (variety, ipa)
    examples = {}
    for row in rows(".."):
        if row[0].startswith("["):
            word = row[0].split("]")[0][1:]
            written = spell(row[index], mapping)
            assert written == row[index + 1], (variety, word, written)
            examples[word] = written
    assert len(examples) >= 8
    comparison = [row for row in rows(".", "ALPHABET.md")
                  if len(row) == 5 and len(row[0]) == 1]
    assert len(comparison) == 36
    column = 2 if variety == "eastern" else 3
    assert [[r[0], r[1], r[column]] for r in comparison if r[column] != "—"] == alphabet

    dictionary = {}
    for row in rows(variety, "DICTIONARY.md"):
        if row[0].startswith("["):
            word = row[0].split("]")[0][1:]
            assert word not in dictionary
            assert spell(row[2], mapping) == row[3], (variety, word)
            dictionary[word] = row[3]
    assert examples.items() <= dictionary.items()
    examples = dictionary

    def rewrite(match):
        word = match.group().replace("՞", "")
        result = examples[word.lower()]
        if "՞" in match.group():
            result = re.sub(r"([աէըիօւ])", r"\1՞", result, count=1)
        if word.isupper():
            return result.upper()
        return result.capitalize() if word.istitle() else result

    original, expected = re.findall(r"^> (.+)$", guide(variety), re.M)
    assert re.sub(r"[Ա-Ֆա-ֆ]+", rewrite, original) == expected
    assert examples["տուն"].upper() == "ՏՒՆ"
    ai = (ROOT / "AI.md").read_text(encoding="utf-8")
    for line in ai.splitlines():
        if line.startswith("| ") and not line.startswith(("| Input", "| ---")):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            assert re.sub(r"[Ա-Ֆա-ֆ]+", rewrite, cells[0]) == cells[index // 2]
    def read(name):
        return (ROOT / variety / name).read_text(encoding="utf-8")

    def verify(source, expected):
        actual = re.sub(r"[Ա-Ֆա-ֆ՞]+", rewrite, source)
        assert actual == expected, (variety, source, actual, expected)

    tests = [row for row in rows(variety, "TESTS.md")
             if row[0] not in ("Input", "---")]
    for source, expected in tests:
        verify(source, expected)

    passages = re.findall(r"^> (.+)$", read("EXAMPLES.md"), re.M)
    assert len(passages) == 12
    for source, expected in zip(passages[::2], passages[1::2]):
        verify(source, expected)

    prompt = read("AI.md")
    assert dict(re.findall(r"([ա-ֆ])=/([^/]+)/", prompt)) == {
        letter: sound for sound, letter in mapping.items()
    }
    pairs = re.findall(r"^([Ա-Ֆա-ֆ ,։]+) → (.+)$", prompt, re.M)
    assert len(pairs) == 5 and len(tests) >= 10
    for source, expected in pairs:
        verify(source, expected)
    print(f"{variety}: {len(alphabet)} letter pairs, {len(examples)} words, "
          f"{len(tests)} test cases, {len(passages)//2} passages and {len(pairs)} prompt examples passed")
