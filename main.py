"""Cat-knocking excuse one-liner: draft, score, ship the best single line.

Scoring follows the winner benchmark for paid one-liners: short and dense,
at least 3 concrete specifics (named object, exact time/place, a count or
measurement), and a sharp twist in the final clause, all in the voice of a
cat who is not sorry. Generic lines lose; dated, countable detail wins.
"""

import os
import re

MAX_CHARS = 280
TARGET_CHARS = 70

# (line, hand-scored contrast 0-5, reason for that contrast score)
CANDIDATES = [
    (
        "3:04 a.m.: mug hogged my 6-inch sunspot. I watched gravity evict it.",
        5,
        "Petty feline stakes (a sunspot) meet a legal-sounding eviction, and "
        "the cat casts itself as a mere witness to gravity's enforcement.",
    ),
    (
        "Your 2nd coffee mug at 6:12 a.m. leaned 1 inch too far. I confirmed gravity still works.",
        3,
        "Specific and smug, but 'gravity still works' is the brief's own "
        "stock framing, so the twist lands soft.",
    ),
    (
        "I tapped your phone twice at 11:47 p.m.; it chose the floor. Case closed.",
        3,
        "Blaming the phone's 'choice' is cute, but the courtroom closer is "
        "familiar and the stakes are thin.",
    ),
    (
        "The vase was 4 inches from my nap spot. I moved it 4 feet down. Efficient.",
        4,
        "The inch-to-feet escalation is a real contrast, though 'Efficient' "
        "is a flatter punchline than a blame-shift.",
    ),
    (
        "3 a.m., kitchen counter, one glass: I was testing if water feared heights. It did.",
        4,
        "The mock experiment is charming, but 'testing physics' echoes the "
        "brief's examples and the line runs long.",
    ),
    (
        "Your keys jingled at 2:15 a.m. on my table. I silenced them, floor-ward.",
        3,
        "Motivation is clear and feline, yet 'floor-ward' explains the joke "
        "instead of twisting it.",
    ),
    (
        "I pushed the remote 3 times at 9:40 p.m. It fell on the 3rd. Persistence lesson.",
        2,
        "The count is concrete, but framing the push as a lesson makes the "
        "cat sound like a teacher, not an unrepentant suspect.",
    ),
    (
        "That plant pot stole my 8-inch windowsill at noon. Gravity handled the relocation.",
        4,
        "'Relocation' is a nice euphemism, but noon lacks the 3 a.m. menace "
        "and the cat never quite appears in its own excuse.",
    ),
]

OBJECTS = (
    "mug", "phone", "vase", "glass", "keys", "remote", "plant pot", "cup",
    "bowl", "lamp", "book", "plate", "bottle",
)
PLACES = (
    "sunspot", "kitchen counter", "table", "windowsill", "nap spot",
    "counter", "shelf", "desk",
)


def find_specifics(line):
    """Return the concrete specifics a judge can check, one per category hit."""
    found = []
    low = line.lower()
    m = re.search(r"\b\d{1,2}:\d{2}\s*(?:a\.m\.|p\.m\.)?", low)
    if m:
        found.append("time:" + m.group(0).strip())
    for obj in OBJECTS:
        if re.search(r"\b" + re.escape(obj) + r"\b", low):
            found.append("object:" + obj)
            break
    m = re.search(r"\b\d+(?:st|nd|rd|th)?\s*(?:-|\s)?(?:inch|inches|feet|foot|ft|cm)\b", low)
    if m:
        found.append("measure:" + m.group(0).strip())
    m = re.search(r"\b(?:twice|\d+\s+times|\d+(?:st|nd|rd|th)\b|one|two|three)\b", low)
    if m:
        found.append("count:" + m.group(0).strip())
    for place in PLACES:
        if place in low:
            found.append("place:" + place)
            break
    return found


def score(line, contrast):
    specifics = find_specifics(line)
    # Density: specifics are the benchmark's core currency.
    points = 3.0 * len(specifics)
    # Hand-scored contrast: setup-vs-twist sharpness, 0-5.
    points += 2.0 * contrast
    # Economy: paid one-liner winners are short; reward lines at or under
    # the 70-character target and tax every character past it.
    if len(line) <= TARGET_CHARS:
        points += (TARGET_CHARS - len(line)) / 10.0
    else:
        points -= (len(line) - TARGET_CHARS) / 5.0
    # Hard gate mirroring the benchmark: fewer than 3 specifics cannot win.
    if len(specifics) < 3:
        points -= 100.0
    return points, specifics


def main():
    scored = []
    for line, contrast, reason in CANDIDATES:
        assert "\n" not in line, "candidate must be a single line"
        assert 1 <= len(line) <= MAX_CHARS, "candidate out of 1-280 range"
        points, specifics = score(line, contrast)
        scored.append((points, line, contrast, reason, specifics))
        print(f"{points:6.2f}  chars={len(line):3d}  specifics={len(specifics)}"
              f"  contrast={contrast}  {line}")
        print(f"        contrast reason: {reason}")

    scored.sort(key=lambda item: item[0], reverse=True)
    best_points, best, best_contrast, best_reason, best_specifics = scored[0]

    assert 1 <= len(best) <= MAX_CHARS
    assert "\n" not in best
    assert best.strip(), "winner must not be only whitespace"
    assert len(best_specifics) >= 3, "winner must carry at least 3 specifics"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(best + "\n")

    print()
    print(f"WINNER ({best_points:.2f} pts, contrast {best_contrast}/5): {best}")
    print(f"chars={len(best)}  specifics={len(best_specifics)} {best_specifics}")
    print(f"contrast reason: {best_reason}")


if __name__ == "__main__":
    main()
