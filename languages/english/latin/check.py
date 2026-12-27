"""Check all English profiles, including the original US regression suite."""
from itertools import product
from pathlib import Path
import re
import runpy

ROOT = Path(__file__).resolve().parent


def read(file):
    return (ROOT / file).read_text(encoding="utf-8")


def rows(file):
    for line in read(file).splitlines():
        if line.startswith("| ") and not line.startswith("| ---"):
            yield [s.strip() for s in line.strip("|").split("|")]


def table(file):
    return list(rows(file))[1:]


def inventory(index):
    result = {}
    for row in rows("ALPHABET.md"):
        if row[0] == "Symbols" or (len(row) == 4 and not row[2].startswith("/")):
            continue
        ipa = row[2].strip("/") if len(row) == 4 else row[2 + index]
        if ipa != "—":
            result[ipa] = tuple(row[:2])
    return result


def encode(units, alphabet, mode):
    valid = {v[mode] for v in alphabet.values()}
    prev = out = ""
    for ipa in units:
        token = alphabet[ipa][mode]
        if prev and prev + token[0] in valid:
            out += "-"
        out += token
        prev = token
    return out


def decode(text, alphabet, mode):
    lookup = {pair[mode]: ipa for ipa, pair in alphabet.items()}
    width = max(map(len, lookup))
    text = text.lower()
    while text:
        if text.startswith("-"):
            text = text[1:]
            continue
        token = text[:width]
        while token and token not in lookup:
            token = token[:-1]
        if not token:
            raise ValueError(f"Unknown spelling at {text}")
        yield lookup[token]
        text = text[len(token):]


def phrase(source, lexicon, link):
    """Check our controlled examples. The only linking context here is before 'is'."""
    def replace(match):
        word = match[0]
        value = lexicon[word]
        if link and word in {"car", "teacher"} and source[match.end():].startswith(" is "):
            value += "r"
        return value
    return re.sub("[a-z]+", replace, source.lower())


def check_profile(index, folder, code):
    alphabet = inventory(index)
    size = 43 if index else 40
    assert len(alphabet) == size
    for mode in (0, 1):
        assert len({v[mode] for v in alphabet.values()}) == size
        for pair in product(alphabet, repeat=2):
            text = encode(pair, alphabet, mode)
            assert tuple(decode(text, alphabet, mode)) == pair, (code, pair, text)
    lexicon = {r[0].lower(): r[1 + index].lower() for r in table("DICTIONARY.md")}
    for word, value in lexicon.items():
        units = list(decode(value, alphabet, 0))
        assert encode(units, alphabet, 0) == value, (code, word)
    examples = {r[0]: r[1 + index] for r in table("EXAMPLES.md")}
    for source, expected in examples.items():
        assert phrase(source, lexicon, index) == expected.lower(), (code, source)
    block = re.split(r"^.. — ", read("AI.md").split(code + " — ")[1], maxsplit=1, flags=re.M)[0]
    vowels = {s: alphabet[s] for s in list(alphabet)[24:]}
    assert dict(re.findall(r"(\w+)=/([^/]+)/", block)) == {v[0]: k for k, v in vowels.items()}
    assert dict(re.findall(r"(\w+)=([a-z]+)", block)) == {s: k for s, k in vowels.values() if s != k}
    prompts = re.findall(r"^(.+) -> (.+)$", block, re.M)
    assert len(prompts) == 4
    for source, value in prompts:
        assert examples[source] == value, (code, source)

    dictionary = table(folder + "/DICTIONARY.md" if index else "american/WORDS.md")
    assert len(dictionary) == len(lexicon)
    keyboard = {}
    for word, ipa, symbols, typed in dictionary:
        units = ipa.split()
        assert symbols.lower() == lexicon[word.lower()]
        for mode, value in enumerate((symbols, typed)):
            assert encode(units, alphabet, mode) == value.lower(), word
            assert list(decode(value, alphabet, mode)) == units, word
        keyboard[word.lower()] = typed.lower()
    assert keyboard.keys() == lexicon.keys()
    if index:
        assert (code + " — " + block.strip()) in read(folder + "/AI.md")
        assert {r[2].strip("/"): tuple(r[:2]) for r in table(folder + "/README.md")} == vowels
        for file in ("TESTS.md", "EXAMPLES.md"):
            for source, symbols, typed in table(folder + "/" + file):
                assert symbols == examples[source]
                assert typed.lower() == phrase(source, keyboard, True), (folder, source)
        passage, symbols, typed = re.findall(r"^> (.+)$", read(folder + "/EXAMPLES.md"), re.M)
        assert symbols.lower() == phrase(passage, lexicon, True)
        assert typed.lower() == phrase(passage, keyboard, True)
    else:
        for row in rows("american/README.md"):
            if len(row) == 4 and row[2].startswith("/"):
                assert alphabet[row[2].strip("/")] == tuple(row[:2])
    print(f"{code}: {size} units, {len(lexicon)} shared words, {len(examples)} sentences passed")
    return lexicon, alphabet


runpy.run_path(str(ROOT / "american/check.py"))
profiles = {}
for i, (name, code) in enumerate(zip(("american", "british", "australian"), ("US", "UK", "AU"))):
    profiles[code] = check_profile(i, name, code)

accent = "US"
for command, output in table("TESTS.md"):
    assert command in read("AI.md")
    choice = command.split()[-1]
    if choice in profiles or choice == "on":
        accent = "US" if choice == "on" else choice
    words, alphabet = profiles[accent]
    if choice == "keyboard":
        words = {k: encode(decode(v, alphabet, 0), alphabet, 1) for k, v in words.items()}
    source = "We play in the park."
    expected = source.lower() if choice == "off" else phrase(source, words, False)
    assert output.lower() == expected, (command, output)
print("Documented mode switches passed.")
