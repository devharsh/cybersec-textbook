"""Fourteen notices in fifteen days: is the cluster real, and what would show one attacker (ch14); link claims in a model's summary, checked in code (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
from fast_payments import bars
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
GRAY = "#5b6472"

LABELS = {"ch14_one_campaign": "Fourteen notices in fifteen days: one campaign or many?",
          "bk_link_claims": "A model proposes links between incidents, and code checks the clue"}

DAYS = (("Dec 14", (("Kotak Mahindra", "cloud"), ("Bank of Maharashtra", "approval step"))),
        ("Dec 19", (("Jio Payments", "vendor"), ("Indian Bank", "bot traffic"))),
        ("Dec 22", (("Punjab & Sind", None),)),
        ("Dec 24", (("Bank of India", "stolen logins"), ("CSB Bank", None), ("SBI Life", "a few addresses"))),
        ("Dec 26", (("Karur Vysya", "a few addresses"),)),
        ("Dec 27", (("Axis Bank", None), ("Saraswat Bank", None), ("UP Gramin", None))),
        ("Dec 28", (("Bandhan Bank", None), ("CreditAccess", None))))


def ch14(name):
    alt = ("Four numbered panels. Step 1, fourteen notices by day in December 2026 with what each one says about the way in. December 14, Kotak Mahindra Bank, cloud, and Bank of Maharashtra, approval step. "
           "December 19, Jio Payments Bank, vendor, and Indian Bank, bot traffic. December 22, Punjab and Sind Bank, not said. December 24, Bank of India, stolen logins, CSB Bank, not said, and SBI Life, a few addresses. "
           "December 26, Karur Vysya Bank, a few addresses. December 27, Axis Bank, Saraswat Bank, and Uttar Pradesh Gramin Bank, not said. December 28, Bandhan Bank and CreditAccess Grameen, not said. "
           "Step 2, two worlds give the same nine notices, 90 incidents of which 10 percent are reported, or 10 incidents of which 90 percent are reported. "
           "Step 3, bars of the chance that two incidents have the same attacker after one shared clue in the model. The same week 14 percent, the same busy proxy address 22 percent, the same vendor as the way in 77 percent, and the same account for the money 97 percent. Public reports up to December 29 name no clue of the last two kinds. "
           "Step 4, what to do before the answer is known, namely search your own logs for every shared clue, ask the vendors you have in common, share your own clues, and write that no link is known as of a date.")
    p = Fig(1180, 846, LABELS[name], alt)
    panel(p, 14, 48, 1152, 262, "What each notice says about the way in", BLUE, "#f4f7fc", 1)
    for k, (day, rows) in enumerate(DAYS):
        x = 26 + k * 162
        p.rect(x, 92, 156, 28, BLUE, BLUE, 1, rx=6, step=1)
        p.text(x + 78, 111, day, 14, "#ffffff", "bold", step=1)
        for j, (who, how) in enumerate(rows):
            y = 126 + j * 58
            p.rect(x, y, 156, 52, "#ffffff", BLUE if how else GRAY, 1.3, rx=8, step=1)
            p.text(x + 78, y + 22, who, 13.5, INK, "bold", step=1)
            p.text(x + 78, y + 41, how or "not said", 13, BLUE if how else GRAY, step=1)

    panel(p, 14, 326, 500, 254, "What rose, attacks or reports?", ORANGE, "#fdf7ef", 2)
    for k, (a, n, share) in enumerate((("More attacks", "90 incidents", "10% reported"), ("More reporting", "10 incidents", "90% reported"))):
        y = 374 + k * 76
        p.rect(30, y, 330, 66, "#ffffff", ORANGE, 1.4, rx=8, step=2)
        p.text(46, y + 27, a, 15, INK, "bold", anchor="start", step=2)
        p.text(46, y + 50, f"{n}, {share}", 13.5, INK, anchor="start", step=2)
        p.arrow([(360, y + 33), (398, y + 33)], color=ORANGE, step=2)
    p.rect(398, 374, 100, 142, "#ffffff", ORANGE, 1.8, rx=8, step=2)
    p.text(448, 444, "9", 34, INK, "bold", step=2)
    p.text(448, 470, "notices", 14, INK, step=2)
    p.text(264, 544, "The count alone cannot tell the two worlds apart.", 13.5, INK, step=2)
    p.text(264, 565, "The numbers are a model.", 13, GRAY, step=2)

    panel(p, 530, 326, 636, 254, "What would show one attacker?", GREEN, "#f1f8f1", 3)
    p.text(548, 382, "One clue that two incidents share", 13.5, INK, "bold", anchor="start", step=3)
    p.text(818, 382, "Chance of the same attacker, in the model", 13.5, INK, "bold", anchor="start", step=3)
    bars(p, 548, 394, (("the same week", 14, "14%", "#f0b7b7"), ("the same busy proxy address", 22, "22%", "#f0b7b7"),
                       ("the same vendor as the way in", 77, "77%", "#d6e6c0"), ("the same account for the money", 97, "97%", "#bfe3c3")), 3, 2.7, 38, 270)
    p.text(848, 562, "Public reports up to December 29 name no clue of the lower two kinds.", 13.5, INK, "bold", step=3)

    panel(p, 14, 596, 1152, 236, "What to do before the answer is known", PURPLE, "#f7f4fb", 4)
    for k, (ic, a, b, c) in enumerate((("search", "Search your logs", "for every clue that others", "have shared, back in time"), ("server", "Ask your vendors", "which other clients were hit", "through the same system"),
                                       ("group", "Share your clues", "with a sharing label, while", "they still help others"), ("document", "Write what you know", "No link is known", "as of this date"))):
        x = 156 + k * 289
        p.rect(x - 134, 642, 268, 174, "#ffffff", PURPLE, 1.4, rx=10, step=4)
        p.icon(ic, x, 688, 56, step=4)
        p.text(x, 746, a, 15, PURPLE, "bold", step=4)
        p.text(x, 772, b, 13.5, INK, step=4)
        p.text(x, 794, c, 13.5, INK, step=4)
    p.save(OUT + name)


def bk(name):
    alt = ("Four numbered steps from left to right and a panel below. Step 1, incident records arrive, each with the clues that it contains. Step 2, the model writes a draft and must name the shared clue for every link that it claims. "
           "Step 3, code checks that the clue stands in both records and how often unrelated logs contain it. Step 4, the answer names possible links with their clue and says for the rest that no link is known as of a date. "
           "The panel shows four proposed links. Bank A and Bank B, the same payee account, is a possible link. Bank B and Bank C, the same address, is weak because 31 percent of unrelated logs contain it. "
           "Bank A and Bank C, an address that only one record contains, is no link. Bank C and Bank D, the same week, is no link.")
    p = Fig(1180, 560, LABELS[name], alt)
    for k, (ic, a, b, c, col) in enumerate((("document", "Records", "one for each incident,", "with its clues", BLUE), ("robot", "Draft", "every link has to name", "the shared clue", PURPLE),
                                            ("code", "Check in code", "In both records?", "Rare in other logs?", ORANGE), ("user", "Answer", "possible links, and no link", "known as of a date", GREEN))):
        x = 14 + k * 292
        panel(p, x, 48, 260, 206, "", col, "#ffffff", k + 1)
        p.icon(ic, x + 130, 116, 68, step=k + 1)
        p.text(x + 130, 180, a, 16, col, "bold", step=k + 1)
        p.text(x + 130, 206, b, 13.5, INK, step=k + 1)
        p.text(x + 130, 228, c, 13.5, INK, step=k + 1)
        if k:
            p.arrow([(x - 32, 151), (x, 151)], step=k + 1)
    p.rect(14, 274, 1136, 272, "#f7f9fc", GRAY, 1.4, rx=10, step=3)
    for x, t in ((36, "Proposed link"), (300, "Clue that the model names"), (590, "What the check finds"), (960, "Verdict")):
        p.text(x, 306, t, 14, INK, "bold", anchor="start", step=3)
    for k, (a, b, c, v, col) in enumerate((("Bank A and Bank B", "the same payee account", "in both records, and rare", "possible link", GREEN), ("Bank B and Bank C", "the same address", "31% of unrelated logs have it too", "weak", ORANGE),
                                           ("Bank A and Bank C", "an address", "only one record contains it", "no link", RED), ("Bank C and Bank D", "the same week", "a date is not a clue in the records", "no link", RED))):
        y = 320 + k * 54
        p.rect(26, y, 1112, 46, "#ffffff", col, 1.3, rx=8, step=3)
        for x, t, w in ((36, a, "bold"), (300, b, "normal"), (590, c, "normal")):
            p.text(x, y + 29, t, 14, INK, w, anchor="start", step=3)
        p.text(960, y + 29, v, 14.5, col, "bold", anchor="start", step=3)
    p.save(OUT + name)


if __name__ == "__main__":
    ch14("ch14_one_campaign")
    bk("bk_link_claims")
