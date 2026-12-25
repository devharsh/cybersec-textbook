"""Checking a claim that AI attacked a bank (ch17), and an incident summary that a gate checks before it is sent (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import lines, panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {"ch17_was_it_ai": "Did AI attack the bank? Four checks before you repeat the claim",
          "bk_incident_claims": "An incident summary checked claim by claim before anyone reads it"}


def ch17(name):
    alt = ("Four numbered panels. Step 1, Crédit Mutuel Arkéa won a cybersecurity prize on October 6, transfers are reported "
           "from November 1 to 3 through a provider, the bank disclosed on November 4, and prosecutors gave a preliminary 220 "
           "million euros on December 20. Step 2, the Reserve Bank of India is the supervisor with no public report of a "
           "breach, while the Central Bank of India and Bank of India are commercial banks. Step 3, five grades of evidence. "
           "Step 4, four questions.")
    p = Fig(1180, 660, LABELS[name], alt)
    panel(p, 14, 48, 566, 246, "Crédit Mutuel Arkéa: the prize and the theft, 2026", BLUE, "#f4f7fc", 1)
    xs = (82, 226, 370, 512)
    for x, ic, a, b in zip(xs, ("certificate", "attacker", "bank", "money"), ("Oct 6", "Nov 1 to 3", "Nov 4", "Dec 20"),
                           ("security prize", "money moved", "bank discloses", "220 million euros")):
        p.icon(ic, x, 146, 66, a, b, step=1, label_size=14)
    for x0, x1 in zip(xs, xs[1:]):
        p.arrow([(x0 + 44, 142), (x1 - 44, 142)], color=INK, step=1)
    p.text(296, 254, "The way in was a provider's platform, which the prize did not cover", 13.5, INK, "bold", step=1)
    p.text(296, 276, "The December figure is preliminary", 13.5, INK, step=1)

    panel(p, 594, 48, 572, 246, "Similar names, different institutions", PURPLE, "#f6f2fb", 2)
    for x, col, a, b, c in ((690, GREEN, "Reserve Bank of India", "supervisor", "no breach reported"),
                            (880, RED, "Central Bank of India", "commercial bank", "13.97 crore, October"),
                            (1070, RED, "Bank of India", "commercial bank", "transfers paused, Dec 24")):
        p.icon("bank", x, 128, 62, step=2)
        p.text(x, 184, a, 14, INK, "bold", step=2)
        p.text(x, 204, b, 13, INK, step=2)
        p.text(x, 226, c, 13.5, col, "bold", step=2)
    p.text(880, 268, "RBI is also the short name of Raiffeisen Bank International, Vienna", 13.5, INK, step=2)

    panel(p, 14, 308, 566, 338, "How strong is the evidence that AI was used?", ORANGE, "#fdf7ef", 3)
    rows = (("1", "A hunch or a headline", 260, ""), ("2", "An inference from speed", 320, "Arkéa"), ("3", "A trace in the victim's logs", 380, ""),
            ("4", "Records from the attacker's side", 440, "Group-IB case"), ("5", "Records from both sides that match", 500, ""))
    for k, (n, a, w, tag) in enumerate(rows):
        yy = 356 + (4 - k) * 56
        p.rect(30, yy, w, 46, "#ffffff", ORANGE, 1 + 0.5 * k, rx=8, step=3)
        p.text(50, yy + 29, n, 16, ORANGE, "bold", step=3)
        p.text(72, yy + 29, a, 14, INK, "bold", anchor="start", step=3)
        if tag:
            p.text(30 + w - 14 if n == "4" else 30 + w + 12, yy + 29, tag, 13.5, BLUE, "bold", anchor="end" if n == "4" else "start", step=3)

    panel(p, 594, 308, 572, 338, "Four questions before you repeat it", GREEN, "#f1f8f1", 4)
    for k, (ic, a, b) in enumerate((("bank", "Who exactly?", "The full name of the institution, not its initials"),
                                    ("warning", "What happened?", "An attempt, a disruption, a breach, or a loss"),
                                    ("search", "What shows AI?", "Name the grade, and who holds the logs"),
                                    ("clock", "Who says so, and when?", "Write the source and the date beside every figure"))):
        yy = 356 + k * 70
        p.rect(608, yy, 544, 60, "#ffffff", GREEN, 1.4, rx=8, step=4)
        p.icon(ic, 640, yy + 30, 38, step=4)
        p.text(676, yy + 25, a, 14.5, INK, "bold", anchor="start", step=4)
        p.text(676, yy + 47, b, 13.5, INK, anchor="start", step=4)
    p.save(OUT + name)


def bk(name):
    alt = ("Five numbered steps. Step 1, reviewed source records give the full name, what happened, the grade of evidence for "
           "AI, and the date. Step 2, a Bedrock model drafts claims as JSON, each with a source id. Step 3, a gate in code "
           "compares every claim with its source on name, event, AI wording, and date. Step 4, a failed claim goes to a person. "
           "Step 5, the summary goes out with sources and dates.")
    p = Fig(1180, 520, LABELS[name], alt)
    panel(p, 14, 48, 330, 210, "Source records, reviewed", BLUE, "#f4f7fc", 1)
    p.icon("document", 84, 140, 66, "advisories", "news, logs", step=1, label_size=14)
    lines(p, 152, 104, ["*A person records", "full name", "what happened", "grade for AI", "date and publisher"], 1, gap=22)
    panel(p, 410, 48, 330, 210, "The model drafts claims", PURPLE, "#f6f2fb", 2)
    p.icon("robot", 482, 140, 68, "Bedrock model", "drafts only", step=2, label_size=14)
    lines(p, 556, 104, ["*JSON, one claim each", "name as written", "event", "wording about AI", "source id"], 2, gap=22)
    panel(p, 806, 48, 360, 210, "A person settles the rest", ORANGE, "#fdf7ef", 4)
    p.icon("user-laptop", 886, 140, 70, "analyst", "fixes or drops it", step=4, label_size=14)
    lines(p, 966, 110, ["*Which RBI is meant?", "Was it a breach or", "only an attempt?", "Is AI proved?"], 4, gap=22)
    p.arrow([(344, 150), (410, 150)], step=2)
    panel(p, 14, 314, 726, 192, "A gate in code compares each claim with its source", GREEN, "#f1f8f1", 3)
    p.icon("checklist", 84, 412, 66, step=3)
    for k, (a, b) in enumerate((("Name", "full, not initials"), ("Event", "no stronger than source"), ("AI wording", "no stronger than grade"),
                                ("Date", "present and shown"))):
        xx = 146 + (k % 2) * 292
        yy = 362 + (k // 2) * 66
        p.rect(xx, yy, 282, 56, "#ffffff", GREEN, 1.4, rx=8, step=3)
        p.icon("check", xx + 24, yy + 28, 26, step=3)
        p.text(xx + 48, yy + 23, a, 14, INK, "bold", anchor="start", step=3)
        p.text(xx + 48, yy + 43, b, 13, INK, anchor="start", step=3)
    p.arrow([(575, 258), (575, 314)], step=3)
    p.arrow([(740, 330), (838, 258)], color=ORANGE, step=4)
    p.text(806, 306, "fails", 13.5, ORANGE, "bold", anchor="start", step=4)
    panel(p, 846, 330, 320, 176, "The summary goes out", GREEN, "#f1f8f1", 5)
    p.icon("envelope", 916, 420, 62, step=5)
    lines(p, 966, 404, ["*Each line carries", "its source and date"], 5, gap=22)
    p.arrow([(740, 424), (846, 424)], label="passes", color=GREEN, step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    ch17("ch17_was_it_ai")
    bk("bk_incident_claims")
