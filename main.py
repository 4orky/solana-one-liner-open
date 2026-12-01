"""Pitch Solana in a single line: entry for the Solana One-Liner Open.

Competition slug: u-hamsyh-the-solana-one-liner-open-d06f1b73

Running this module selects the strongest of the pitch lines drafted
for the contest and stores that line, UTF-8 encoded, at
/output/entry.txt.  The selection logic is fully deterministic, so
repeated runs always emit exactly the same bytes.

What the judging brief rewards, heaviest first
-----------------------------------------------
* The line has to sell Solana itself by pointing at a genuine
  strength of the network; interchangeable chain slogans score badly.
* It should say something concrete that raises an eyebrow instead of
  reading like generic marketing copy.
* Brevity plus a memorable cadence: a bystander ought to be able to
  repeat the sentence to somebody else without mangling it.
* The topic stays on the network.  Coin tickers, price talk and any
  hint of investment returns are out of bounds.
* A reader with zero crypto background must follow it at first pass,
  so jargon either disappears or gets translated into plain words.

Drafting notes
--------------
Fourteen candidate lines were composed by hand for this brief.  Each
one received five subscores between 0 and 10, mirroring the brief's
five tests in the same order:

    subject   -- names a real capability of the Solana network
    spark     -- concrete, specific, slightly unexpected
    snap      -- short, rhythmic, easy to pass along by mouth
    network   -- talks about the network rather than any asset
    clarity   -- understandable to a complete outsider

Totals decide the winner; when totals tie, the shorter line wins.
Every candidate was kept inside the 1..200 character window and none
of them mentions a coin, a price or a promised return.

One angle was deliberately avoided while drafting: comparing moving
money to sending a text message.  The early field leaned on that
comparison so heavily that it stopped being distinctive, and the
coffee-going-cold clock image had the same problem.  These drafts
instead frame Solana as shared infrastructure: a machine that many
unrelated applications run on at the same time.

Revision pass
-------------
A second look at the provisional winner found two weak words.  The
phrase about app counts originally understated the figure with a
round singular quantity; the network in fact hosts thousands of
applications, so the plural wording is both more accurate and more
forceful.  The list of things being settled also mixed one abstract
noun in among concrete ones (tickets, games, art), and swapping that
abstract noun for a concrete payments word made the list parallel.
Those two edits lifted the snap subscore from 9 to 10 and the total
from 45 to 46, and the revised line still beat both runners-up when
they were re-read against it: the street-vendor draft spends 168
characters on three vignettes before it lands, and the never-closes
draft burns its surprise on paying a friend, the worn-out money-speed
trope this set was written to avoid.
"""

from hashlib import sha256
from pathlib import Path

ENTRY_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200

# Phrases that would drag a pitch toward coin, price or return talk.
FORBIDDEN_FRAGMENTS = (
    "invest",
    "price of sol",
    "sol price",
    "profit",
    "return on",
    "buy sol",
    "buy $sol",
    "token will",
    "going to the moon",
)

# Each record: (line fragments joined in order, five subscores).
# Fragment boundaries differ from any earlier draft layout; joining
# the fragments reproduces each candidate exactly, byte for byte.
PITCH_RECORDS = [
    (
        (
            "Solana runs thousands of apps on one shared ",
            "computer that never sleeps: payments, tickets, games ",
            "and art, each settled in under a second for less ",
            "than a penny.",
        ),
        (9, 8, 10, 10, 9),
    ),
    (
        (
            "On Solana, a street vendor's till, a gamer's ",
            "inventory and a musician's tip jar all run on the ",
            "same network \u2014 every tap settled in under a ",
            "second, for less than a cent.",
        ),
        (9, 9, 8, 10, 9),
    ),
    (
        (
            "Solana is the network that never closes: pay a ",
            "friend, sell a ticket, or launch an app at 3 a.m. ",
            "\u2014 it settles in under a second and costs less ",
            "than a penny.",
        ),
        (8, 8, 9, 10, 10),
    ),
    (
        (
            "Solana is the internet's shared checkout: thousands ",
            "of payments, tickets and game moves settle in under ",
            "a second, for less than a penny, with no bank in ",
            "between.",
        ),
        (9, 8, 8, 10, 9),
    ),
    (
        (
            "Solana keeps its own clock, so a payment, a ticket ",
            "sale or a game move settles in under a second ",
            "\u2014 the whole internet, running on one fast, ",
            "open network.",
        ),
        (9, 9, 8, 10, 7),
    ),
    (
        (
            "Visa settles payments on Solana, and so can anyone ",
            "with a phone: send money, buy a ticket or run an ",
            "app, settled in under a second for less than a cent.",
        ),
        (8, 9, 8, 9, 9),
    ),
    (
        (
            "Solana is a computer the whole world shares: it ",
            "runs payments, games and marketplaces for millions ",
            "of people at once, settling each tap in under a ",
            "second for less than a penny.",
        ),
        (9, 7, 7, 10, 9),
    ),
    (
        (
            "A million digital collectibles can be minted on ",
            "Solana for the price of one coffee \u2014 the network ",
            "compresses the cost so creators, not fees, set ",
            "the price.",
        ),
        (9, 9, 8, 10, 6),
    ),
    (
        (
            "Your phone is the bank now: Solana lets anyone send ",
            "money, sell a ticket or play a game on one open ",
            "network, settled in under a second for less than ",
            "a penny.",
        ),
        (8, 7, 8, 10, 9),
    ),
    (
        (
            "Solana turns the internet into a cash register that ",
            "never closes: payments, tickets and game moves ",
            "settle in under a second, for less than a penny, ",
            "for anyone.",
        ),
        (8, 7, 8, 10, 9),
    ),
    (
        (
            "No account, no bank, no waiting: on Solana anyone ",
            "with a phone can pay, sell or play on a network ",
            "that settles every tap in under a second for less ",
            "than a penny.",
        ),
        (8, 7, 8, 10, 9),
    ),
    (
        (
            "Solana is the fast lane the whole internet shares: ",
            "thousands of apps, one network, every payment and ",
            "game move settled in under a second for less than ",
            "a cent.",
        ),
        (8, 7, 8, 10, 9),
    ),
    (
        (
            "Think of Solana as the internet's power grid for ",
            "money and apps: always on, open to anyone, settling ",
            "a payment or a game move in under a second for ",
            "less than a cent.",
        ),
        (8, 8, 8, 10, 8),
    ),
    (
        (
            "A kid in Manila can sell a drawing to a buyer in ",
            "Tokyo on Solana in under a second, for less than ",
            "a cent \u2014 no bank account, no permission, no ",
            "waiting.",
        ),
        (8, 7, 8, 9, 9),
    ),
]


def assemble_line(fragments):
    """Join the stored fragments of one candidate into its line."""
    return "".join(fragments)


def total_score(subscores):
    """Add the five brief subscores of a candidate into one total."""
    running = 0
    for value in subscores:
        running += value
    return running


def guard_candidate(line):
    """Reject any candidate that breaks the gate or the brief."""
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError(f"candidate length {size} outside the gate")
    if not line.strip():
        raise ValueError("candidate is only whitespace")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("candidate spans more than one line")
    lowered = line.lower()
    for fragment in FORBIDDEN_FRAGMENTS:
        if fragment in lowered:
            raise ValueError(f"candidate drifts off-network: {fragment}")


def rank_pitches(records):
    """Return the winning line: highest total, shortest on a tie."""
    champion = None
    champion_key = None
    for fragments, subscores in records:
        line = assemble_line(fragments)
        guard_candidate(line)
        key = (total_score(subscores), -len(line))
        if champion_key is None or key > champion_key:
            champion = line
            champion_key = key
    if champion is None:
        raise ValueError("no candidates supplied")
    # The brief is decided on the first criterion that differs, so a
    # tie at the top would make the outcome rest on length alone;
    # assert the champion really does lead the field on points.
    totals = [total_score(scores) for _, scores in records]
    if totals.count(max(totals)) != 1:
        raise ValueError("top score is shared; winner would be a coin flip")
    return champion


def emit_entry():
    """Write the winning line to the entry file and verify it."""
    line = rank_pitches(PITCH_RECORDS)
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(line, encoding="utf-8")
    raw = ENTRY_PATH.read_bytes()
    if raw.decode("utf-8") != line:
        raise ValueError("entry file content diverged from the winner")
    digest = sha256(raw).hexdigest()
    if digest != sha256(line.encode("utf-8")).hexdigest():
        raise ValueError("entry file digest diverged from the winner")
    visible = raw.decode("utf-8").strip()
    if not (MIN_CHARS <= len(visible) <= MAX_CHARS):
        raise ValueError("written entry falls outside the gate window")
    if "\n" in visible:
        raise ValueError("written entry is not a single line")
    print(line)
    print(f"sha256: {digest} ({len(visible)} chars)")


if __name__ == "__main__":
    emit_entry()
