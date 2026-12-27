"""Compare draft 0.1 vowel choices with a local copy of cmudict.dict."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import re
import sys

# Lowercase symbols are experimental spelling units, not IPA.
VOWELS = dict(zip("AA AE AH AO AW AY EH ER EY IH IY OW OY UH UW".split(),
                  "o a u aw au ai e ur ay i ee oh oi uu oo".split()))
CONSONANTS = dict(zip("B CH D DH F G HH JH K L M N NG P R S SH T TH V W Y Z ZH".split(),
                      "b ch d dh f g h j k l m n ng p r s sh t th v w y z zh".split()))
UNITS = set(VOWELS.values()) | set(CONSONANTS.values()) | {"uh"}


def sounds(phones):
    for phone in phones:
        if phone == "AH0":
            yield "uh"
        elif phone == "ER0":
            yield "uh"
            yield "r"
        elif phone[-1].isdigit():
            yield VOWELS[phone[:-1]]
        else:
            yield CONSONANTS[phone]


def corpus(path):
    for line in Path(path).read_text().splitlines():
        word, *phones = line.partition("#")[0].split()
        if re.fullmatch("[a-z]+", word):
            yield word, tuple(sounds(phones))


def pair_report(data):
    # A single differing vowel is sufficient evidence against a merger.
    index = {units: word for word, units in data}
    vowels = sorted(set(VOWELS.values()) | {"uh"})
    missing = set(combinations(vowels, 2))
    for units in index:
        for i, x in enumerate(units):
            if x not in vowels:
                continue
            for y in vowels:
                if (x, y) in missing and units[:i] + (y,) + units[i+1:] in index:
                    missing.remove((x, y))
    print("Vowel pairs without a single-position contrast:", sorted(missing))


# Keep the original study units stable for reproducing historical comparisons.
KEYBOARD = {"ay": "ei", "oh": "ou", "a": "ae", "o": "a", "aw": "o",
            "uu": "u", "u": "uh", "uh": "eh", "ur": "uhr"}
SYMBOLS = {**KEYBOARD, "a": "æ", "u": "ʌ", "uh": "ə", "uu": "u", "ee": "ī",
           "oo": "ū", "ur": "ɜr", "sh": "š", "zh": "ž", "ch": "č", "th": "þ",
           "dh": "ð", "ng": "ŋ"}


def read_form(field):
    current = {KEYBOARD.get(x, x): x for x in UNITS}
    width = max(map(len, current))
    tokens = []
    while field:
        token = field[:width]
        while len(token) > 1 and token not in current:
            token = token[:-1]
        tokens.append(current.get(token, token))
        field = field[len(token):]
    return tuple(tokens)


def project_forms():
    table = Path(__file__).resolve().parents[1] / "american" / "DICTIONARY.md"
    for line in table.read_text().splitlines():
        if line.startswith("| ") and not line.startswith(("| ---", "| Traditional", "| Word")):
            for field in line.split("|")[3].strip().lower().split(", "):
                yield read_form(field)


def collision_report(data, title, replacements, keep_before_r=False):
    groups = defaultdict(dict)
    for word, units in data:
        result = []
        for i, x in enumerate(units):
            replacement = replacements.get(x, (x,))
            if keep_before_r and units[i+1:i+2] == ("r",):
                replacement = (x,)
            result.extend(replacement)
        key = tuple(result)
        groups[key].setdefault(units, word)
    merged = [list(g.values()) for g in groups.values() if len(g) > 1]
    print(title, len(merged), "newly ambiguous groups", merged[:3])


def render(units, changes, reverse):
    out = []
    previous = ""
    for unit in units:
        symbol = changes.get(unit, unit)
        if previous and previous + symbol[0] in reverse:
            out.append("-")
        out.append(symbol)
        previous = symbol
    return "".join(out)


def spelling_report(data, title, changes):
    reverse = {changes.get(x, x): x for x in UNITS}
    assert len(reverse) == len(UNITS)
    longest = max(map(len, reverse))
    size = separators = changed = 0
    for word, units in data:
        typed = render(units, changes, reverse)
        size += len(typed)
        separators += typed.count("-")
        changed += any(unit in changes for unit in units)
        tokens = []
        i = 0
        while i < len(typed):
            if typed[i] == "-":
                i += 1
                continue
            symbol = typed[i:i+longest]
            while symbol and symbol not in reverse:
                symbol = symbol[:-1]
            tokens.append(reverse[symbol])
            i += len(symbol)
        assert tuple(tokens) == units, (word, typed)
    print(title, size, "characters", separators, "separators", changed, "affected entries")


if __name__ == "__main__":
    data = list(corpus(sys.argv[1]))
    print(len(data), "entries", len(set(u for _, u in data)), "distinct sequences")
    pair_report(data)
    forms = set(project_forms())
    print(len(forms), "project forms")
    for source, target in [("uh", "u"), ("aw", "o")]:
        groups = defaultdict(set)
        for form in forms:
            key = tuple(target if t == source else t for t in form)
            groups[key].add("".join(form))
        print(source, "project collisions", sorted(sorted(g) for g in groups.values() if len(g) > 1))
    collision_report(data, "ur -> uhr", {"ur": ("uh", "r")})
    collision_report(data, "uh -> u", {"uh": ("u",)})
    collision_report(data, "aw -> o", {"aw": ("o",)})
    collision_report(data, "aw -> o except before r", {"aw": ("o",)}, True)
    spelling_report(data, "baseline", {})
    spelling_report(data, "current keyboard", KEYBOARD)
    spelling_report(data, "current symbols", SYMBOLS)
    spelling_report(data, "diphthongs only", {"ay":"ei", "oh":"ou"})
    spelling_report(data, "one-key schwa", {"uh":"q"})
    spelling_report(data, "swap with stressed uhr", {"uh":"u", "u":"uh", "ur":"uhr"})
    spelling_report(data, "swap only", {"uh":"u", "u":"uh"})
    for token in ("uh", "u", "ur"):
        print(token, sum(units.count(token) for _, units in data))
