"""Two outages, one list of flagged papers, and a rumor: what the records say, how a random number match works, and how it fails (ch17); a review tool that returns a question (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
GRAY = "#5b6472"

LABELS = {"ch17_flag_not_fraud": "Flagged is not fraud: what the records say, and how a match works",
          "bk_flag_review": "A review tool that returns evidence and a question, not a verdict"}


def series(p, x, y, vals, c, n, w=20, scale=16):
    for k, v in enumerate(vals):
        h = 6 + v * scale
        p.rect(x + k * (w + 4), y - h, w, h, c, INK, 0.8, rx=2, step=n)


def ch17(name):
    alt = ("Four numbered panels. Step 1, three sentences from a rumor of December 27, 2026, beside the records. Harvard hid its journals, but the page of the Harvard Dataverse, a store of research data, says unavailable during the winter break and names no cause. "
           "Springer Nature went dark because of the list, but the company says that it found a security incident on December 24. The papers are fake, but the authors of the list say that a match does not show how the numbers got there. "
           "Step 2, how the match works. Take a column of a table, remove its mean and its spread, compare its shape with what 2,000 seeds of a generator produce, and find the seed with the same shape, here seed 42. "
           "Step 3, bars of false matches among 1,000 measured columns. With 4 values 995 match some seed by accident, with 5 values 357, with 6 values 31, and with 8 values none. "
           "Step 4, the way from a flag to a finding. A program flags, a person checks the match, the authors explain, for example with a forgotten placeholder or a labeled simulation, and the journal or the university decides.")
    p = Fig(1180, 800, LABELS[name], alt)
    panel(p, 14, 48, 1152, 256, "A rumor of December 27, 2026, beside the records", RED, "#fdf3f3", 1)
    p.text(96, 98, "What posts said", 14, INK, "bold", anchor="start", step=1)
    p.text(500, 98, "What the record says", 14, INK, "bold", anchor="start", step=1)
    for k, (ic, a, b, c) in enumerate((
            ("database", "Harvard hid its journals", "Dataverse stores research data, not journals. Its page says: closed during", "the winter break, back in the week of January 4. It names no cause."),
            ("cloud", "Springer Nature went dark over the list", "The company found a security incident on December 24, took systems", "offline itself, and saw no sign that research records were touched."),
            ("document", "The flagged papers are fake", "Numbers match a random number generator. The authors of the list say that", "this does not show how the numbers got there, or why."))):
        y = 110 + k * 62
        p.rect(28, y, 1124, 56, "#ffffff", RED, 1.3, rx=8, step=1)
        p.icon(ic, 60, y + 28, 34, step=1)
        p.text(96, y + 33, a, 14.5, RED, "bold", anchor="start", step=1)
        p.text(500, y + 23, b, 13.5, INK, anchor="start", step=1)
        p.text(500, y + 43, c, 13.5, INK, anchor="start", step=1)

    panel(p, 14, 320, 640, 262, "How the match works", BLUE, "#f4f7fc", 2)
    a = (2.6, 1.6, 3.0, 4.2, 1.4)
    series(p, 40, 456, a, "#cfe0f5", 2)
    p.text(98, 484, "A column in a paper", 13.5, INK, "bold", step=2)
    p.text(98, 504, "109.0, 103.9, 110.2 ...", 13, INK, step=2)
    p.arrow([(176, 424), (240, 424)], step=2)
    series(p, 260, 456, a, "#cfe0f5", 2)
    p.text(318, 484, "Its shape only", 13.5, INK, "bold", step=2)
    p.text(318, 504, "without mean and spread", 13, INK, step=2)
    p.arrow([(396, 424), (460, 424)], step=2, label="compare")
    for k, (lab, v, c) in enumerate((("seed 41", (1.0, 3.0, 2.0, 1.4, 3.4), "#e3e6ea"), ("seed 42", a, "#bfe3c3"), ("seed 43", (3.0, 1.2, 1.8, 2.6, 1.0), "#e3e6ea"))):
        yy = 398 + k * 58
        series(p, 480, yy, v, c, 2, 12, 9)
        p.text(572, yy - 8, lab, 13.5, GREEN if k == 1 else GRAY, "bold" if k == 1 else "normal", anchor="start", step=2)
    p.text(334, 562, "Sorting the column, or a generator that nobody tried, hides the match.", 13.5, INK, step=2)

    panel(p, 668, 320, 498, 262, "Too few values match by accident", ORANGE, "#fdf7ef", 3)
    p.text(690, 370, "Flagged among 1,000 columns that were really measured", 13.5, INK, "bold", anchor="start", step=3)
    for k, (n, v) in enumerate(((4, 995), (5, 357), (6, 31), (8, 0))):
        y = 384 + k * 46
        p.text(690, y + 22, f"{n} values", 14, INK, anchor="start", step=3)
        p.rect(772, y + 4, max(3, v * 0.31), 28, "#f0b7b7" if v > 100 else "#bfe3c3", INK, 0.8, rx=4, step=3)
        p.text(772 + max(3, v * 0.31) + 10, y + 24, str(v), 14, INK, "bold", anchor="start", step=3)

    panel(p, 14, 598, 1152, 188, "From a flag to a finding", GREEN, "#f1f8f1", 4)
    for k, (ic, t, b) in enumerate((("search", "A program flags", "the numbers match"), ("user", "A person checks", "2 of 40 were false alarms"),
                                    ("envelope", "The authors explain", "placeholder, simulation, error?"), ("checklist", "The journal decides", "correct, retract, or close"))):
        x = 150 + k * 292
        p.icon(ic, x, 686, 66, t, b, step=4, label_size=15)
        if k:
            p.arrow([(x - 246, 686), (x - 46, 686)], step=4)
    p.save(OUT + name)


def bk(name):
    alt = ("Three numbered parts. Step 1, a review agent reads a table and asks a tool about a column. Step 2, the tool compares the column with 1,000 seeds of a generator, works out how often so few values match by accident, and reads the origin that the table states. "
           "Step 3, the tool returns one of four answers. No match, which says nothing about other problems. Cannot say, for a column of four values, because 93 percent of such columns match some seed. Fine, because the table says that the data are simulated. "
           "Ask a person, because seed 42 gives these 25 values and no origin is stated. No answer contains the word fraud.")
    p = Fig(1180, 520, LABELS[name], alt)
    panel(p, 14, 48, 330, 200, "", BLUE, "#ffffff", 1)
    p.icon("robot", 96, 132, 66, "Review agent", "reads a report", step=1, label_size=15)
    p.icon("document", 262, 132, 62, "One column", "with its origin", step=1, label_size=15)
    p.arrow([(140, 132), (220, 132)], step=1)
    panel(p, 420, 48, 746, 200, "", PURPLE, "#ffffff", 2)
    p.arrow([(344, 148), (420, 148)], step=2, label="calls")
    for k, (ic, a, b) in enumerate((("search", "Same shape?", "1,000 seeds, mean removed"), ("clock", "By accident?", "test with random columns"), ("idcard", "Origin stated?", "measured or simulated"))):
        p.icon(ic, 546 + k * 246, 132, 62, a, b, step=2, label_size=15)
        if k:
            p.arrow([(546 + k * 246 - 200, 132), (546 + k * 246 - 44, 132)], step=2)
    panel(p, 14, 264, 1152, 240, "Four possible answers, and none of them says fraud", ORANGE, "#fdf7ef", 3)
    for k, (ic, a, b, c, col) in enumerate((("check", "No match", "says nothing about", "other problems", GREEN), ("hourglass", "Cannot say", "4 values: 93% of columns", "match by accident", ORANGE),
                                            ("document", "Fine", "the table says that the", "data are simulated", GREEN), ("user", "Ask a person", "seed 42 gives all 25 values", "and no origin is stated", RED))):
        x = 28 + k * 284
        p.rect(x, 308, 272, 180, "#ffffff", col, 1.5, rx=10, step=3)
        p.icon(ic, x + 136, 354, 56, step=3)
        p.text(x + 136, 412, a, 15.5, col, "bold", step=3)
        p.text(x + 136, 440, b, 13.5, INK, step=3)
        p.text(x + 136, 461, c, 13.5, INK, step=3)
    p.save(OUT + name)


if __name__ == "__main__":
    ch17("ch17_flag_not_fraud")
    bk("bk_flag_review")
