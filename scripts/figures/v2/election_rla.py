import os
"""A ballot-polling risk-limiting audit (BRAVO): from the paper the voter checked to a confirmed outcome
or a full hand count, with the demo's sample sizes. ch17 variant only."""
import math
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_election_rla": "A risk-limiting audit, from the paper the voter checked to a confirmed outcome or a full hand count",
}
DESC = {
    "ch17_election_rla": (
        "Eight numbered panels. Step 1, voters mark paper ballots by hand or with a ballot-marking device and "
        "can read them before casting. Step 2, scanners count the ballots and report the winner at 55 percent "
        "and the loser at 45 percent. Step 3, a compliance audit checks the ballot manifest, ballot accounting, "
        "and chain of custody, to show the paper is still the voters' own. Step 4, officials set a 10 percent "
        "risk limit and draw ballots at random from the manifest, seeded by a public dice roll. Step 5, a test "
        "statistic starts at 1; each vote for the reported winner multiplies it by 1.1 and each vote for the "
        "loser by 0.9. Step 6, when it reaches 10, one over the risk limit, the outcome is confirmed; after "
        "6,000 ballots without confirmation, every ballot is counted by hand and the hand count replaces the "
        "reported result. Step 7, median ballots examined in the demo, on a log scale: 22 at a 70 percent "
        "share, 40 at 65, 84 at 60, 131 at 58, 332 at 55, and 1,975 at 52. Step 8, the contest size barely "
        "matters, 328 ballots for a contest of 20,000 and 340 for 2 million, and when the true count is a tie "
        "the audit confirms the wrong outcome in 9.2 percent of runs, within the 10 percent limit."),
}


def panel(p, x, y, w, h, title, color, fill, n, step):
    p.rect(x, y, w, h, fill, color, 2, rx=12, step=step)
    p.text(x + 18, y + 32, title, 16.5, color, "bold", anchor="start", step=step)
    p.badge(n, x + w - 26, y + 24, step=step, color=color)


def lines(p, x, y, items, step, size=13.5, gap=24, color=INK, weight="normal"):
    for i, t in enumerate(items):
        p.text(x, y + i * gap, t, size, color, weight, anchor="start", step=step)


def ch17(p):
    panel(p, 18, 52, 360, 250, "Paper the voter checked", BLUE, "#f4f7fc", 1, 1)
    p.icon("user", 92, 128, 54, step=1)
    p.icon("document", 176, 128, 54, step=1)
    lines(p, 40, 202, ["marked by hand or with a", "ballot-marking device, and", "readable before it is cast"], 1)

    panel(p, 410, 52, 360, 250, "Scanners report a result", PURPLE, "#f6f2fb", 2, 2)
    p.icon("desktop", 484, 128, 54, step=2)
    p.text(552, 120, "winner  55%", 15, INK, "bold", anchor="start", step=2)
    p.text(552, 146, "loser    45%", 15, INK, "bold", anchor="start", step=2)
    lines(p, 432, 214, ["the audit tests this claim", "against the paper"], 2)

    panel(p, 802, 52, 360, 250, "Compliance audit first", ORANGE, "#fbf6ef", 3, 3)
    for i, t in enumerate(["ballot manifest", "ballot accounting", "chain of custody"]):
        y = 112 + i * 36
        p.icon("check", 834, y - 5, 20, step=3)
        p.text(854, y, t, 13.5, INK, anchor="start", step=3)
    lines(p, 824, 238, ["Is the paper still", "the voters' own?"], 3, 13.5, 24, ORANGE, "bold")

    panel(p, 18, 320, 360, 250, "Risk limit, random draws", BLUE, "#f4f7fc", 4, 4)
    p.icon("search", 72, 396, 46, step=4)
    lines(p, 108, 390, ["risk limit 10%", "public dice roll seeds", "the draw from the manifest"], 4)
    lines(p, 40, 496, ["Each draw is one ballot,", "read by people, not machines."], 4, 13, 22)

    panel(p, 410, 320, 360, 250, "Weigh each ballot", PURPLE, "#f6f2fb", 5, 5)
    p.text(432, 384, "T starts at 1", 14.5, INK, "bold", anchor="start", step=5)
    p.text(432, 422, "winner vote:  T x 2(0.55) = T x 1.1", 13.5, GREEN, "bold", anchor="start", step=5)
    p.text(432, 452, "loser vote:    T x 2(0.45) = T x 0.9", 13.5, RED, "bold", anchor="start", step=5)
    lines(p, 432, 504, ["BRAVO, Wald's sequential test", "(Lindeman, Stark, and Yates, 2012)"], 5, 12.5, 22, MUTED)

    panel(p, 802, 320, 360, 250, "Stop or escalate", GREEN, "#f2faf3", 6, 6)
    p.icon("check", 840, 386, 28, step=6)
    lines(p, 864, 382, ["T reaches 1 / 0.10 = 10:", "outcome confirmed"], 6, 13.5, 22)
    p.icon("cross", 840, 474, 28, step=6)
    lines(p, 864, 470, ["6,000 ballots without it:", "full hand count, which", "replaces the reported result"], 6, 13.5, 22)

    panel(p, 18, 588, 720, 198, "Demo: median ballots by winner's share (log scale)", RED, "#fdf3f2", 7, 7)
    rows = [("70%", 22), ("65%", 40), ("60%", 84), ("58%", 131), ("55%", 332), ("52%", 1975)]
    x0, wmax, lo, hi = 110, 470, math.log10(10), math.log10(3000)
    for i, (lab, v) in enumerate(rows):
        y = 634 + i * 25
        p.text(92, y + 5, lab, 13, INK, "bold", anchor="end", step=7)
        w = (math.log10(v) - lo) / (hi - lo) * wmax
        p.rect(x0, y - 8, w, 17, RED, RED, 1, rx=3, step=7)
        p.text(x0 + w + 10, y + 5, f"{v:,}", 13, INK, "bold", anchor="start", step=7)

    panel(p, 756, 588, 406, 198, "Size barely matters", GREEN, "#f2faf3", 8, 8)
    lines(p, 776, 640, ["55% winner, without replacement:", "20,000 ballots: 328 examined",
                        "2,000,000 ballots: 340 examined"], 8, 13.5, 24)
    lines(p, 776, 726, ["True tie, reported 55%: confirmed", "9.2% of runs, within the 10% limit"], 8, 13, 22, RED, "bold")


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC[name])
    ch17(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")
