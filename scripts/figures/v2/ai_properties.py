"""Properties of trustworthy AI (ch17_ai_properties) and the first question about a wrong answer on Bedrock (bk_which_property)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
from fast_payments import bars
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
GRAY = "#5b6472"
LIGHTRED, LIGHTGREEN, LIGHTGRAY = "#f0b7b7", "#bfe3c3", "#d9dde3"

LABELS = {"ch17_ai_properties": "Properties of trustworthy AI: faithful is not true, three words for three causes, and what protection costs",
          "bk_which_property": "A wrong answer on Bedrock: ask which property failed before you pick a fix"}


def grid(p, x0, y0, w, h, cells, step):
    """A two by two table: the source supports the answer or not, across; the answer is true today or not, down."""
    lab = 104
    p.text(x0 + lab + w / 2, y0 + 16, "The source says so", 14, INK, "bold", step=step)
    p.text(x0 + lab + w + 10 + w / 2, y0 + 16, "It does not", 14, INK, "bold", step=step)
    for r, name in enumerate(("True today", "Not true")):
        p.text(x0, y0 + 30 + r * (h + 10) + h / 2 + 5, name, 14, INK, "bold", anchor="start", step=step)
        for c in range(2):
            a, b, d, col, fill = cells[r][c]
            x, y = x0 + lab + c * (w + 10), y0 + 30 + r * (h + 10)
            p.rect(x, y, w, h, fill, col, 1.6, rx=9, step=step)
            p.text(x + w / 2, y + h / 2 - 16, a, 15, INK, "bold", step=step)
            p.text(x + w / 2, y + h / 2 + 8, b, 13.5, INK, step=step)
            p.text(x + w / 2, y + h / 2 + 30, d, 14, col, "bold", step=step)


def cy(name):
    alt = ("Three numbered panels. Step 1, a two by two table about a return rule that changed from 30 to 14 days while the source still says 30. Shipping is free is supported by the source and true. Returns within 14 days is true and not supported. Returns within 30 days is supported and not true. Returns within 60 days is neither. "
           "Step 2, three words for three causes of the same harm. Security is about an attacker, robustness about changed conditions, and safety about harm to people whatever the cause. "
           "Step 3, results of one model after three kinds of training in the demo. Right on new cases, 75, 66, and 76 percent. Right for the small group, 68, 62, and 66 percent. Right under attack, 37, 26, and 52 percent. A member told from a stranger, 73, 63, and 67 percent, where 50 is guessing.")
    p = Fig(1180, 800, LABELS[name], alt)
    panel(p, 14, 48, 640, 356, "Faithful is not the same as true", BLUE, "#f4f7fc", 1)
    p.text(34, 100, "The rule is now 14 days. The document still says 30.", 14, INK, anchor="start", step=1)
    grid(p, 34, 112, 244, 118, ((("Shipping is free", "supported and true", "good answer", GREEN, "#ffffff"), ("Returns: 14 days", "true, without support", "cannot be traced", ORANGE, "#ffffff")),
                               (("Returns: 30 days", "faithful, and wrong", "fix the document", RED, "#ffffff"), ("Returns: 60 days", "neither", "invented", RED, "#ffffff"))), 1)
    panel(p, 670, 48, 496, 356, "Three words, three causes", PURPLE, "#f7f4fb", 2)
    for k, (ic, a, b, c) in enumerate((("attacker", "Security", "somebody attacks the system", "example, an instruction hidden in an email"), ("camera", "Robustness", "the conditions change", "example, snow on the lens of a camera"), ("warning", "Safety", "people come to harm, whatever the cause", "example, a wrong dose from a healthy system"))):
        y = 96 + k * 100
        p.rect(686, y, 464, 90, "#ffffff", PURPLE, 1.4, rx=8, step=2)
        p.icon(ic, 730, y + 45, 54, step=2)
        p.text(778, y + 30, a, 15.5, PURPLE, "bold", anchor="start", step=2)
        p.text(778, y + 52, b, 14, INK, anchor="start", step=2)
        p.text(778, y + 73, c, 13.5, GRAY, anchor="start", step=2)
    panel(p, 14, 420, 1152, 366, "One model, trained three ways (demo, average of 40 runs)", GREEN, "#f1f8f1", 3)
    ways = ("plain", "limits and noise", "moved inputs")
    for k, (t, vals, best, note) in enumerate((("Right on new cases", (75, 66, 76), 2, "the noise costs 9 points"), ("Right for the small group", (68, 62, 66), 0, "both protections cost this group"),
                                               ("Right under attack", (37, 26, 52), 2, "moved inputs gain 15 points"), ("Member told from stranger", (73, 63, 67), 1, "lower is better, 50 is guessing"))):
        x = 28 + (k % 2) * 568
        y = 466 + (k // 2) * 158
        p.rect(x, y, 556, 148, "#ffffff", GREEN, 1.2, rx=9, step=3)
        p.text(x + 16, y + 25, t, 15, INK, "bold", anchor="start", step=3)
        p.text(x + 540, y + 25, note, 13.5, GRAY, anchor="end", step=3)
        bars(p, x + 16, y + 38, tuple((w, v, f"{v} %", LIGHTGREEN if i == best else LIGHTGRAY) for i, (w, v) in enumerate(zip(ways, vals))), 3, 4, 34, 132)
    p.save(OUT + name)


def bk(name):
    alt = ("Two numbered panels. Step 1, a two by two table about a refund rule that changed from 30 to 14 days while the document in the knowledge base still says 30. Refund within 30 days passes the grounding check and is wrong, so repair the document and sync again. Refund within 14 days is true and unsupported, so the check blocks it, and you find out where the model got it. "
           "Refund to the same card is supported and true, and it passes. Refund within 60 days is invented and blocked. Step 2, five measurements and the property that each one covers. Contextual grounding check covers faithfulness. Golden answers with dates cover accuracy. Results per group cover fairness. Attack prompts, repeated, cover security. A named owner and a log cover accountability.")
    p = Fig(1180, 470, LABELS[name], alt)
    panel(p, 14, 48, 640, 408, "The rule is 14 days, the document says 30", BLUE, "#f4f7fc", 1)
    grid(p, 34, 100, 244, 140, ((("Refund to the same card", "supported, gate passes", "no fix needed", GREEN, "#ffffff"), ("Refund: 14 days", "true, gate blocks", "find where it came from", ORANGE, "#ffffff")),
                               (("Refund: 30 days", "wrong, gate passes", "repair the document", RED, "#ffffff"), ("Refund: 60 days", "invented, gate blocks", "keep the gate", ORANGE, "#ffffff"))), 1)
    panel(p, 670, 48, 496, 408, "What measures what", GREEN, "#f1f8f1", 2)
    for k, (ic, a, b) in enumerate((("search", "Contextual grounding check", "faithfulness to the source"), ("checklist", "Golden answers with a date", "accuracy today"), ("group", "Results per group", "fairness"), ("attacker", "Attack prompts, repeated", "security"), ("logbook", "A named owner and a log", "accountability"))):
        y = 94 + k * 70
        p.rect(686, y, 464, 62, "#ffffff", GREEN, 1.3, rx=8, step=2)
        p.icon(ic, 722, y + 31, 42, step=2)
        p.text(762, y + 27, a, 15, INK, "bold", anchor="start", step=2)
        p.text(762, y + 48, b, 14, GREEN, "bold", anchor="start", step=2)
    p.save(OUT + name)


if __name__ == "__main__":
    cy("ch17_ai_properties")
    bk("bk_which_property")
