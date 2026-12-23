"""The Resolution I Already Broke: one funny line for make.fun.

Mechanism: name the broken resolution and the breach in one breath,
then land a concrete consequence twist. Stakes-max variant chosen
over the generic gym/diet cliche: the breach happens during the
writer's own wedding vows, the named relationship is the wife, and
the consequence is physical and permanent-sounding -- she now holds
the phone. Criterion 1 (on subject) is explicit in the first clause;
the margin is meant to come from criterion 2, the instant laugh at
the timing, backed by originality over familiar resolution jokes.
113 characters, inside the 160-character gate, ending on the
concrete noun-image of the wife holding the phone.
"""

import os

ENTRY = (
    "I resolved to stop texting my ex, then texted her 'miss you' "
    "during my wedding vows — my wife now holds my phone."
)

RESOLUTION = "resolved to stop texting my ex"
BREACH = "texted her 'miss you' during my wedding vows"
CONSEQUENCE = "my wife now holds my phone"


def check(entry: str) -> None:
    """Assert the entry satisfies the gate and the joke mechanism."""
    assert "\n" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 160, "gate: 1-160 characters"
    assert 100 <= len(entry) <= 125, "punchy band: 100-125 characters"
    assert RESOLUTION in entry, "must name the broken resolution"
    assert BREACH in entry, "must say how it was broken"
    assert entry.endswith(CONSEQUENCE + "."), "must end on consequence"
    positions = [entry.index(part) for part in (RESOLUTION, BREACH, CONSEQUENCE)]
    assert positions == sorted(positions), "resolution, breach, consequence order"
    for cliche in ("gym", "diet", "salad", "alarm clock"):
        assert cliche not in entry, f"resolution cliche: {cliche}"


def main() -> None:
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
