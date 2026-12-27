"""Seven Indian banks in one headline: what each one reported, why lists differ, and what cash covers (ch14);
a news question answered from records: the model extracts, code checks and counts (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {"ch14_seven_banks": "Seven banks in one headline, and four different kinds of trouble",
          "bk_extract_count": "Let the model extract, and let code check and count"}


def ch14(name):
    alt = ("Three numbered panels. Step 1, a table of seven Indian banks and what each one reported by December 26, 2026. State Bank of India, "
           "October, a confirmed leak of customer data. Kotak Mahindra Bank, December 13 and 14, customers cut off for 19 hours. Bank of Maharashtra, December, "
           "money moved. Punjab and Sind Bank, December 22, an attempt with no effect reported. Indian Bank, December 23, customers cut off. "
           "Bank of India, December 24, customers cut off and logins suspected. CSB Bank, December 24, money moved and customers cut off. Step 2, the same reports "
           "give different counts, seven for any incident, four for customers cut off, two for money moved, and one for a confirmed data leak. Step 3, what helps the customer in "
           "each case, namely cash and a second bank when service stops, a quick report to the bank when money is gone, and a new password and care with calls when data leaks.")
    p = Fig(1180, 700, LABELS[name], alt)
    panel(p, 14, 48, 700, 400, "What each bank reported", BLUE, "#f4f7fc", 1)
    cols = ((420, "Money moved"), (532, "Data or logins"), (648, "Customers cut off"))
    p.text(76, 98, "Bank", 14, INK, "bold", anchor="start", step=1)
    p.text(252, 98, "When (2026)", 14, INK, "bold", anchor="start", step=1)
    for x, t in cols:
        p.text(x, 98, t, 13.5, INK, "bold", step=1)
    data = (("State Bank of India", "October", 0, 1, 0), ("Kotak Mahindra Bank", "Dec 13 to 14", 0, 0, 1),
            ("Bank of Maharashtra", "December", 1, 0, 0), ("Punjab & Sind Bank", "Dec 22", 0, 0, 0),
            ("Indian Bank", "Dec 23", 0, 0, 1), ("Bank of India", "Dec 24", 0, 2, 1), ("CSB Bank", "Dec 24", 1, 0, 1))
    for k, (b, w, *hits) in enumerate(data):
        y = 110 + k * 46
        p.rect(28, y, 672, 40, "#ffffff", BLUE, 1.3, rx=8, step=1)
        p.icon("bank", 52, y + 20, 28, step=1)
        p.text(76, y + 25, b, 14, INK, "bold", anchor="start", step=1)
        p.text(252, y + 25, w, 13.5, INK, anchor="start", step=1)
        if not any(hits):
            p.text(532, y + 25, "an attempt, no effect reported", 13.5, GREEN, "bold", step=1)
            continue
        for (x, _), h in zip(cols, hits):
            t, c = (("yes", RED), ("suspected", ORANGE))[h - 1] if h else ("none reported", "#5b6472")
            p.text(x, y + 25, t, 13.5 if h else 12.5, c, "bold" if h else "normal", step=1)

    panel(p, 728, 48, 438, 400, "One list, four counts", PURPLE, "#f7f4fb", 2)
    for k, (n, t) in enumerate(((7, "any cyber incident"), (4, "customers cut off"), (2, "money moved"), (1, "data leak, confirmed"))):
        y = 116 + k * 62
        p.rect(752, y, 32 * n, 34, "#d9d0ea", PURPLE, 1.4, rx=5, step=2)
        p.text(752 + 32 * n + 12, y + 23, f"{n}: {t}", 14, INK, "bold", anchor="start", step=2)
    p.text(947, 388, "Other lists named ten banks, or fourteen,", 13.5, INK, step=2)
    p.text(947, 410, "with other dates, countries, and definitions", 13.5, INK, step=2)

    panel(p, 14, 462, 1152, 224, "What helps you as a customer", GREEN, "#f1f8f1", 3)
    for x, ic, a, b, c in ((206, "bank", "Service stops", "A little cash and a second bank", "The money is there, but you cannot reach it"),
                           (590, "money", "Money is gone", "Report it to the bank at once", "Cash at home does not bring it back"),
                           (974, "idcard", "Data has leaked", "New password, and care with calls", "Expect callers who know your details")):
        p.rect(x - 180, 506, 360, 164, "#ffffff", GREEN, 1.4, rx=10, step=3)
        p.icon(ic, x, 548, 58, step=3)
        p.text(x, 600, a, 15, INK, "bold", step=3)
        p.text(x, 626, b, 14, GREEN, "bold", step=3)
        p.text(x, 650, c, 13, INK, step=3)
    p.save(OUT + name)


def bk(name):
    alt = ("Five numbered steps from left to right and a panel below. Step 1, reports arrive with a date and a source. Step 2, the model extracts one record for each "
           "bank and must copy the sentence that supports it. Step 3, code checks that the sentence stands in the report, that the status word fits it, and that the "
           "bank is known. Step 4, code counts the accepted records for the question that was asked. Step 5, the answer gives the number, the definition, the date, and the "
           "sources. The panel shows three records. For CSB Bank the sentence says detected unauthorised transactions, and the record is accepted. For State Bank of India the "
           "record says confirmed, but the report says that the bank denied the claim, so the record goes to a person. For a bank that no report names, "
           "the sentence is missing and the record is rejected.")
    p = Fig(1180, 560, LABELS[name], alt)
    steps = (("document", "Reports", "with date and source", BLUE), ("robot", "Model extracts", "one record per bank", PURPLE),
             ("checklist", "Code checks", "quote, status, name", ORANGE), ("database", "Code counts", "for one definition", GREEN),
             ("envelope", "Answer", "number, meaning, date", BLUE))
    for k, (ic, a, b, c) in enumerate(steps):
        x = 14 + k * 234
        panel(p, x, 48, 216, 200, "", c, "#ffffff", k + 1)
        p.icon(ic, x + 108, 130, 74, a, b, step=k + 1, label_size=15)
        if k:
            p.arrow([(x - 17, 130), (x - 1, 130)], step=k + 1)
    panel(p, 14, 264, 1152, 282, "Three records at step 3", ORANGE, "#fdf7ef", 3)
    for x, t in ((96, "Record from the model"), (430, "Sentence it copied"), (900, "What code decides")):
        p.text(x, 314, t, 14, INK, "bold", anchor="start", step=3)
    for k, (ic, a, a2, b, b2, d, d2, c) in enumerate((
            ("check", "CSB Bank", "money moved, confirmed", "detected unauthorised transactions", "in certain customer accounts", "Accepted", "the words support the record", GREEN),
            ("warning", "State Bank of India", "website breached, confirmed", "the bank denied that its website", "had been defaced", "To a person", "the status does not fit the words", ORANGE),
            ("cross", "Another bank", "money moved, confirmed", "(no such sentence in the report)", "", "Rejected", "nothing supports the record", RED))):
        y = 326 + k * 70
        p.rect(28, y, 1124, 62, "#ffffff", c, 1.4, rx=8, step=3)
        p.icon(ic, 60, y + 31, 34, step=3)
        p.text(96, y + 26, a, 14, INK, "bold", anchor="start", step=3)
        p.text(96, y + 47, a2, 13, INK, anchor="start", step=3)
        p.text(430, y + (26 if b2 else 36), b, 13.5, INK, anchor="start", step=3)
        if b2:
            p.text(430, y + 47, b2, 13.5, INK, anchor="start", step=3)
        p.text(900, y + 26, d, 14, c, "bold", anchor="start", step=3)
        p.text(900, y + 47, d2, 13, INK, anchor="start", step=3)
    p.save(OUT + name)


if __name__ == "__main__":
    ch14("ch14_seven_banks")
    bk("bk_extract_count")
