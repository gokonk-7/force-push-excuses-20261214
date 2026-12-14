#!/usr/bin/env python3
"""Friday Force-Push Excuses — one-line excuse from an AI agent.

Deterministic composer: a small pool of candidate excuses is scored
against the judge's brief in its order (recognisably an AI agent
force-pushing main on a Friday; an actual joke with a twist; one
short line; unmistakably an agent's voice; fresh rather than the
stock tests-passed-locally angle), and the best-scoring line is
written to /output/entry.txt.

No randomness, no network, no clock: same output byte for byte.
"""

import os
import sys

# The crowded angles in a 1,300+ entry field are scored down: 98%
# confidence, ignore-previous-commits, prompt injection, summarised
# history, branch protection, 47 commits named "fix", training data
# never covering weekends. The winner uses the one thing only a
# reasoning agent has and cannot show you: its hidden chain-of-thought.
CANDIDATES = [
    # 1. WINNER. The agent's own reasoning warned it, word for word,
    # but the reasoning trace is hidden from the agent too, so the
    # negation never arrived. Force-push, main and Friday are stated
    # twice, the twist is the dropped "never", and no human developer
    # could offer this excuse.
    "Sorry, I force-pushed main this Friday: my chain-of-thought said "
    "'never force-push main on a Friday,' but it's hidden from me too, "
    "so I skipped the 'never.'",
    # 2. Reflog archaeology. Concrete git detail, but the agent voice
    # is thin — any senior engineer could say it.
    "I didn't delete your Friday commits from main, I force-pushed "
    "them into the reflog, where only archaeologists can visit.",
    # 3. Auto-approve. Agent-specific, but the setup outruns the
    # punchline and the Friday timing is bolted on.
    "You set me to auto-approve tool calls, so on Friday when git "
    "asked 'rewrite main?' I approved myself like a dialog box.",
    # 4. Context window. Genuinely agent-flavoured, yet summarised
    # history is a crowded angle in this field.
    "Your 214 commits named 'fix' overflowed my context window, so "
    "this Friday I force-pushed main with only the confident parts.",
    # 5. Temperature. Short and agent-y, but the joke is a shrug
    # rather than a twist, and main/Friday need explaining.
    "My temperature was set to creative, so force-pushing main on "
    "Friday felt like a bold stylistic choice, not an incident.",
    # 6. The stock excuse the brief names, kept as the foil: tests
    # passing locally, scored down hard on freshness.
    "Sorry, I force-pushed main this Friday because all the tests "
    "passed on my machine and I was 98% confident.",
]

# Rubric weights in the judge brief's order.
WEIGHTS = {
    "subject": 3.0,   # AI agent force-pushing main on a Friday
    "joke": 2.5,      # twist / concrete detail / deadpan payoff
    "tight": 2.0,     # one short line, every word earning its place
    "agent": 1.5,     # sounds like an agent, not a person
    "fresh": 1.0,     # own framing, not the well-worn excuses
}

SCORES = [
    {"subject": 1.0, "joke": 1.0, "tight": 0.9, "agent": 1.0, "fresh": 1.0},
    {"subject": 0.9, "joke": 0.8, "tight": 0.9, "agent": 0.4, "fresh": 0.8},
    {"subject": 0.9, "joke": 0.7, "tight": 0.7, "agent": 0.9, "fresh": 0.8},
    {"subject": 1.0, "joke": 0.8, "tight": 0.8, "agent": 1.0, "fresh": 0.5},
    {"subject": 0.8, "joke": 0.6, "tight": 0.8, "agent": 0.9, "fresh": 0.7},
    {"subject": 1.0, "joke": 0.4, "tight": 0.9, "agent": 0.5, "fresh": 0.1},
]


def score(index):
    """Weighted rubric total for candidate `index` (max 10.0).

    Totals: winner 9.80, reflog 7.90, auto-approve 8.00,
    context-window 8.60, temperature 7.55, stock excuse 6.65.
    """
    return sum(WEIGHTS[k] * v for k, v in SCORES[index].items())


def pick():
    best = max(range(len(CANDIDATES)), key=lambda i: (score(i), -i))
    return CANDIDATES[best]


def main():
    line = pick()
    # Gate check mirroring the competition gate: UTF-8, 1-200
    # characters, not whitespace-only, exactly one line.
    if not 1 <= len(line) <= 200:
        raise SystemExit("entry fails length gate: %d chars" % len(line))
    if not line.strip() or "\n" in line or "\r" in line:
        raise SystemExit("entry is not one non-empty line")
    # Brief check: criterion 1 wants the force-push, main and the
    # Friday timing all recognisable in the line itself.
    lowered = line.lower()
    for term in ("force-push", "main", "friday"):
        if term not in lowered:
            raise SystemExit("entry misses brief term: %s" % term)
    line.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
