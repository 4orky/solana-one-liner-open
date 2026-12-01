# The Solana One-Liner Open — make.fun bounty
# u-hamsyh-the-solana-one-liner-open-d06f1b73
#
# The program writes one pitch line (1-200 characters) to
# /output/entry.txt: a single line of copy pitching Solana to someone
# who has never used the network.
#
# The judge's brief, in its own order of weight:
#   1. a one-line pitch for Solana that names something real the
#      network does well; a vague line that could sell any chain loses
#   2. something specific and a little surprising, not a slogan any
#      network could use
#   3. lands its point in few words, with a rhythm a reader could
#      repeat to a friend
#   4. refers to the network itself, not to a coin, a price or a
#      promised return
#   5. reads cleanly to someone outside crypto, jargon dropped or plain
#
# How the line was chosen (first draft):
# Fourteen original candidates were hand-written against that brief and
# scored 0-10 on the judge's five criteria, in the judge's own order:
# on-subject (names something real Solana does well) / surprising and
# specific / tight and repeatable / network, not coin / plain reading
# for outsiders. Selection is deterministic: highest total wins, ties
# go to the shorter text. The output is byte-identical on every run.
#
# Scores below are on-subject / surprising / tight / network / plain,
# then the total. Every candidate is 1-200 characters and pitches the
# network, never a coin, a price or a return.
#
# The field is flooded with one angle — "money moves like a text
# message" in a dozen wordings — so the candidates below deliberately
# avoid the text-message comparison and the coffee-cools clock, and
# pitch Solana as shared infrastructure instead: what it runs, who it
# runs it for, and what it settles.
#
# REVISION (second pass, after the first draft ran clean):
# The winning line's weak spots were two soft words. "A thousand apps"
# underclaims and reads arbitrary — Solana runs thousands of apps, so
# the line now says "thousands of apps", which is both truer and
# stronger. "Money" in the list was the one abstract noun among three
# concrete ones (tickets, games, art), so it became "payments": the
# list now names four concrete things the network settles. Tightness
# 9 -> 10, total 45 -> 46. Nothing else changed: the runners-up were
# re-read and neither beats the revised line — the street-vendor line
# pays for its three vignettes with 168 characters and a slower open,
# and the never-closes line spends its surprise on "pay a friend",
# the money-speed trope the field has already worn out.

CANDIDATES = [
    # 9 / 8 / 10 / 10 / 9 = 46 (revised: "a thousand apps" -> "thousands
    # of apps", "money" -> "payments", see note above)
    ("Solana runs thousands of apps on one shared computer that never "
     "sleeps: payments, tickets, games and art, each settled in under "
     "a second for less than a penny.",
     46),
    # 9 / 9 / 8 / 10 / 9 = 45
    ("On Solana, a street vendor's till, a gamer's inventory and a "
     "musician's tip jar all run on the same network \u2014 every tap "
     "settled in under a second, for less than a cent.",
     45),
    # 8 / 8 / 9 / 10 / 10 = 45
    ("Solana is the network that never closes: pay a friend, sell a "
     "ticket, or launch an app at 3 a.m. \u2014 it settles in under a "
     "second and costs less than a penny.",
     45),
    # 9 / 8 / 8 / 10 / 9 = 44
    ("Solana is the internet's shared checkout: thousands of payments, "
     "tickets and game moves settle in under a second, for less than a "
     "penny, with no bank in between.",
     44),
    # 9 / 9 / 8 / 10 / 7 = 43
    ("Solana keeps its own clock, so a payment, a ticket sale or a "
     "game move settles in under a second \u2014 the whole internet, "
     "running on one fast, open network.",
     43),
    # 8 / 9 / 8 / 9 / 9 = 43
    ("Visa settles payments on Solana, and so can anyone with a phone: "
     "send money, buy a ticket or run an app, settled in under a "
     "second for less than a cent.",
     43),
    # 9 / 7 / 7 / 10 / 9 = 42
    ("Solana is a computer the whole world shares: it runs payments, "
     "games and marketplaces for millions of people at once, settling "
     "each tap in under a second for less than a penny.",
     42),
    # 9 / 9 / 8 / 10 / 6 = 42
    ("A million digital collectibles can be minted on Solana for the "
     "price of one coffee \u2014 the network compresses the cost so "
     "creators, not fees, set the price.",
     42),
    # 8 / 7 / 8 / 10 / 9 = 42
    ("Your phone is the bank now: Solana lets anyone send money, sell "
     "a ticket or play a game on one open network, settled in under a "
     "second for less than a penny.",
     42),
    # 8 / 7 / 8 / 10 / 9 = 42
    ("Solana turns the internet into a cash register that never "
     "closes: payments, tickets and game moves settle in under a "
     "second, for less than a penny, for anyone.",
     42),
    # 8 / 7 / 8 / 10 / 9 = 42
    ("No account, no bank, no waiting: on Solana anyone with a phone "
     "can pay, sell or play on a network that settles every tap in "
     "under a second for less than a penny.",
     42),
    # 8 / 7 / 8 / 10 / 9 = 42
    ("Solana is the fast lane the whole internet shares: thousands of "
     "apps, one network, every payment and game move settled in under "
     "a second for less than a cent.",
     42),
    # 8 / 8 / 8 / 10 / 8 = 42
    ("Think of Solana as the internet's power grid for money and apps: "
     "always on, open to anyone, settling a payment or a game move in "
     "under a second for less than a cent.",
     42),
    # 8 / 7 / 8 / 9 / 9 = 41
    ("A kid in Manila can sell a drawing to a buyer in Tokyo on "
     "Solana in under a second, for less than a cent \u2014 no bank "
     "account, no permission, no waiting.",
     41),
]

# The gate requires 1-200 characters of non-whitespace UTF-8 text.
# Nothing here may pitch a coin, a price or a return.
BANNED_PHRASES = (
    "invest", "price of sol", "sol price", "profit", "return on",
    "buy sol", "buy $sol", "token will", "going to the moon",
)


def pick(candidates):
    best = None
    for text, score in candidates:
        assert 1 <= len(text) <= 200, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be one line"
        lowered = text.lower()
        assert not any(p in lowered for p in BANNED_PHRASES), \
            f"candidate pitches a coin/price/return: {text!r}"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import hashlib
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what was actually written: the gate reads this file, not stdout.
    # The digest pins the exact bytes so a silent truncation or rewrite
    # cannot slip through unnoticed.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    expected = hashlib.sha256(line.encode("utf-8")).hexdigest()
    assert digest == expected, "entry.txt bytes differ from the chosen line"
    assert written == line, "entry.txt differs from the chosen line"
    assert 1 <= len(written.strip()) <= 200, "entry.txt outside the gate"
    assert "\n" not in written.strip(), "entry.txt must be one line"
    print(line)
    print(f"sha256: {digest} ({len(written)} chars)")


if __name__ == "__main__":
    main()
