"""Check the Armenian drafts against the IPA samples in the language guide."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def guide(folder):
    return (ROOT / folder / "README.md").read_text(encoding="utf-8")


def rows(folder):
    for line in guide(folder).splitlines():
        if line.startswith("| "):
            yield [cell.strip() for cell in line.strip("|").split("|")]


def sound_map(variety):
    result = {}
    for row in rows("."):
        if row[0].startswith("/"):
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
    examples["ես"] = spell("/jes/", mapping)

    def rewrite(match):
        word = match.group()
        result = examples[word.lower()]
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
    print(f"{variety}: {len(examples)} words, vowel rules, sample line and AI examples passed")
