"""Offline fallbacks for 72 hours or longer (ch05), and public advice filtered by country, date, and source (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import lines, panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {"ch05_offline_fallback": "Working without systems: supplies, cash, paper, and the catch-up",
          "bk_country_filter": "One question, many right answers: filter by country, date, and source"}


def pill(p, x, y, w, t, color, n):
    p.rect(x, y, w, 30, color, color, 1, rx=15, step=n)
    p.text(x + w / 2, y + 20, t, 13.5, "#ffffff", "bold", step=n)


def ch05(name):
    alt = ("Four numbered panels. Step 1, the 72-hour advice is related to the late 2026 cyberattacks in part, the December cash "
           "advice directly, and the Xerox share jump as a bet. Step 2, days of supplies advised, 3 for the EU minimum, the UK, "
           "France, Canada, and the Netherlands, 7 for Sweden and Norway, 10 for Germany. Step 3, pages needed to print records. "
           "Step 4, 72 hours on paper and then 36 hours of catch-up for four clerks.")
    p = Fig(1180, 660, LABELS[name], alt)
    panel(p, 14, 48, 566, 246, "Related to the cyberattacks of late 2026?", BLUE, "#f4f7fc", 1)
    for k, (ic, a, b, c, col) in enumerate((("checklist", "72-hour supplies", "older advice, for every kind of crisis", "in part", ORANGE),
                                            ("money", "Cash at home", "December 2026 advice names cyberattacks", "directly", GREEN),
                                            ("printer", "Xerox share jump", "no new orders reported yet", "as a bet", PURPLE))):
        yy = 92 + k * 64
        p.rect(28, yy, 538, 56, "#ffffff", BLUE, 1.4, rx=8, step=1)
        p.icon(ic, 60, yy + 28, 38, step=1)
        p.text(96, yy + 24, a, 14.5, INK, "bold", anchor="start", step=1)
        p.text(96, yy + 44, b, 13.5, INK, anchor="start", step=1)
        pill(p, 456, yy + 13, 96, c, col, 1)

    panel(p, 594, 48, 572, 246, "Days of supplies that governments advise", PURPLE, "#f6f2fb", 2)
    for k, (a, d, note) in enumerate((("EU minimum, UK, France,", 3, "3 days"), ("Sweden, Norway", 7, "a week"), ("Germany", 10, "10 days, if possible"))):
        yy = 96 + k * 60
        p.text(790, yy + (16 if k == 0 else 25), a, 13.5, INK, "bold", anchor="end", step=2)
        if k == 0:
            p.text(790, yy + 34, "Canada, Netherlands", 13.5, INK, "bold", anchor="end", step=2)
        p.rect(804, yy, 21 * d, 40, PURPLE, PURPLE, 1, rx=5, step=2)
        p.text(814 + 21 * d, yy + 25, note, 13.5, INK, anchor="start", step=2)
    p.text(880, 282, "Each country decides; it is not a NATO rule", 13.5, INK, step=2)

    panel(p, 14, 308, 566, 338, "How many pages does a record need?", ORANGE, "#fdf7ef", 3)
    for k, (ic, a, b, c, good) in enumerate((("idcard", "Contact list", "7 pages", "seconds", 1), ("logbook", "Restore runbook", "67 pages", "1 minute", 1),
                                             ("group", "Customer list", "1,667 pages", "28 minutes", 0), ("database", "Database, 1 GB", "333,334 pages", "93 hours", 0),
                                             ("server", "File server, 1 TB", "333 million pages", "10.6 years", 0))):
        yy = 354 + k * 56
        col = GREEN if good else RED
        p.rect(28, yy, 538, 48, "#ffffff", col, 1.4, rx=8, step=3)
        p.icon(ic, 56, yy + 24, 32, step=3)
        p.text(86, yy + 30, a, 14, INK, "bold", anchor="start", step=3)
        p.text(236, yy + 30, b, 14, INK, anchor="start", step=3)
        p.text(382, yy + 30, c, 14, INK, anchor="start", step=3)
        p.text(552, yy + 30, "print" if good else "back up", 14, col, "bold", anchor="end", step=3)

    panel(p, 594, 308, 572, 338, "Three days on paper, then the catch-up", GREEN, "#f1f8f1", 4)
    p.icon("warning", 650, 408, 54, "outage", "hour 0", step=4, label_size=14)
    p.icon("document", 806, 408, 58, "paper and cash", "72 hours", step=4, label_size=14)
    p.icon("server", 962, 408, 56, "systems return", "hour 72", step=4, label_size=14)
    p.icon("user2", 1112, 408, 56, "books right", "hour 108", step=4, label_size=14)
    for a, b in ((688, 762), (850, 920), (1006, 1074)):
        p.arrow([(a, 404), (b, 404)], color=GREEN, step=4)
    for k, (a, b) in enumerate((("The plan lasts as long as its shortest item", "Change for 30 hours ends a 72-hour plan"),
                                ("2,880 paper orders still have to be typed in", "Four clerks need 36 hours, in shifts around the clock"))):
        yy = 506 + k * 66
        p.rect(608, yy, 544, 56, "#ffffff", GREEN, 1.4, rx=8, step=4)
        p.text(626, yy + 23, a, 14, INK, "bold", anchor="start", step=4)
        p.text(626, yy + 44, b, 13.5, INK, anchor="start", step=4)
    p.save(OUT + name)


def bk(name):
    alt = ("Five numbered steps. Step 1, a user asks how many days of supplies to keep. Step 2, code finds the country from the "
           "user, and asks when it is missing. Step 3, the search keeps only passages for that country, from an official issuer, "
           "that are still in force. Step 4, the model answers from what is left and shows issuer and date, or says that it has no "
           "official source. Step 5, a printed card with a date works when the network does not.")
    p = Fig(1180, 520, LABELS[name], alt)
    panel(p, 14, 48, 300, 204, "The question", BLUE, "#f4f7fc", 1)
    p.icon("user2-phone", 78, 140, 66, "user", "", step=1, label_size=14)
    lines(p, 134, 112, ["*How many days", "*of supplies", "*should I keep?", "3, 7, or 10 days?"], 1, gap=22)
    panel(p, 380, 48, 340, 204, "Code settles the country", ORANGE, "#fdf7ef", 2)
    p.icon("code", 446, 140, 62, step=2)
    lines(p, 500, 112, ["*From the profile,", "*or ask the user", "Never guess it from", "the language"], 2, gap=22)
    panel(p, 786, 48, 380, 204, "A dated card for the outage", PURPLE, "#f6f2fb", 5)
    p.icon("printer", 852, 140, 66, step=5)
    lines(p, 910, 112, ["*Print the answer", "*with its date", "The assistant is offline", "when you need it most"], 5, gap=22)
    panel(p, 14, 306, 706, 200, "The search keeps only passages that pass every filter", GREEN, "#f1f8f1", 3)
    p.icon("database", 78, 408, 62, step=3)
    for k, (a, b) in enumerate((("Country", "the user's own"), ("Issuer", "a government body"), ("In force", "not replaced"))):
        xx = 136 + k * 192
        p.rect(xx, 370, 180, 76, "#ffffff", GREEN, 1.4, rx=8, step=3)
        p.icon("check", xx + 24, 408, 26, step=3)
        p.text(xx + 48, 402, a, 14, INK, "bold", anchor="start", step=3)
        p.text(xx + 48, 424, b, 13.5, INK, anchor="start", step=3)
    p.text(424, 480, "Norway's old three days and a blogger's thirty are both left out", 13.5, INK, step=3)
    panel(p, 786, 306, 380, 200, "The model answers from those", BLUE, "#f4f7fc", 4)
    p.icon("robot", 852, 406, 66, step=4)
    lines(p, 910, 372, ["*With issuer and date", "Nothing left?", "Say so, and point to", "the national agency"], 4, gap=22)
    p.arrow([(314, 150), (380, 150)], step=2)
    p.arrow([(550, 252), (550, 306)], color=GREEN, step=3)
    p.arrow([(720, 406), (786, 406)], color=GREEN, step=4)
    p.arrow([(976, 306), (976, 252)], color=PURPLE, step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    ch05("ch05_offline_fallback")
    bk("bk_country_filter")
