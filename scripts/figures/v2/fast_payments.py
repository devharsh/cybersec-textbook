"""111 transfers in 17 minutes through a vendor: the path, four automatic rules, and what each notice says (ch14); a velocity limit in front of a payment tool on AWS (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
GRAY = "#5b6472"

LABELS = {"ch14_fast_payments": "111 transfers in 17 minutes: the path, the brake, and the notices",
          "bk_velocity_limit": "A velocity limit in front of a payment tool"}


def bars(p, x, y, rows, n, scale, gap=44, wide=210):
    """rows: label, value, text, color"""
    for k, (lab, val, t, c) in enumerate(rows):
        yy = y + k * gap
        p.text(x, yy + 20, lab, 13.5, INK, anchor="start", step=n)
        p.rect(x + wide, yy, max(3, val * scale), 28, c, INK, 0.8, rx=4, step=n)
        p.text(x + wide + max(3, val * scale) + 8, yy + 20, t, 13.5, INK, "bold", anchor="start", step=n)


def ch14(name):
    alt = ("Four numbered panels. Step 1, the path of the money at Jio Payments Bank on December 19, 2026, as the police complaint describes it. An intruder is inside the system of a vendor that pays the bank's agents, "
           "the vendor's system sends orders to the bank, the bank sends instant transfers, and the money lands in accounts at other banks, 111 transfers in 17 minutes. "
           "Step 2, bars of the loss in lakh rupees under four rules in the model. A limit for one transfer loses 363, a stop at 15 transfers in 5 minutes loses 49, "
           "a stop at 10 lakh in 5 minutes loses 10, and a hold on every first payment to a payee loses 0, but it also delays 58 of 600 normal payments. "
           "Step 3, five notices and what each one says about money, data, and service. Jio Payments Bank, money moved. Vodafone UK, data exposed and some systems offline. "
           "Saraswat Bank, service closed and no account affected. Uttar Pradesh Gramin Bank, service closed. Axis Bank, an incident with services running. "
           "Step 4, what a customer does, namely turn on alerts and call the bank about an unknown payment at once, distrust callers who know your details, and keep a second way to pay.")
    p = Fig(1180, 860, LABELS[name], alt)
    panel(p, 14, 48, 1152, 190, "The path of the money, as the police complaint describes it", RED, "#fdf3f3", 1)
    nodes = (("server", "Vendor's system", "pays the bank's agents"), ("bank", "The bank", "accepts the vendor's orders"),
             ("clock", "Instant transfers", "111 in 17 minutes"), ("money", "Accounts elsewhere", "19% was frozen later"))
    p.icon("attacker", 90, 134, 64, "Intruder", "in the vendor's system", step=1, label_size=15)
    for k, (ic, a, b) in enumerate(nodes):
        x = 340 + k * 246
        p.icon(ic, x, 134, 64, a, b, step=1, label_size=15)
        p.arrow([(x - (206 if k == 0 else 202), 134), (x - 44, 134)], color=RED, step=1)

    panel(p, 14, 254, 566, 330, "The same 17 minutes with an automatic brake", GREEN, "#f1f8f1", 2)
    p.text(32, 304, "Rule in the model", 13.5, INK, "bold", anchor="start", step=2)
    p.text(270, 304, "Lost, in lakh rupees", 13.5, INK, "bold", anchor="start", step=2)
    bars(p, 32, 318, (("5 lakh for one transfer", 363, "363", "#f0b7b7"), ("15 transfers in 5 minutes", 49, "49", "#f6d9ad"),
                      ("10 lakh in 5 minutes", 9.8, "10", "#bfe3c3"), ("hold each first payment", 0, "0", "#bfe3c3")), 2, 0.62, 48, 238)
    p.text(297, 532, "The last rule also delays 58 of 600 normal payments.", 13.5, INK, step=2)
    p.text(297, 556, "The limits and the normal day are assumed.", 13, GRAY, step=2)

    panel(p, 594, 254, 572, 330, "Five notices, and what each one says", BLUE, "#f4f7fc", 3)
    for x, t in ((832, "Money"), (946, "Data"), (1072, "Service")):
        p.text(x, 304, t, 13.5, INK, "bold", step=3)
    data = (("bank", "Jio Payments Bank", "Dec 19", ("moved", RED), None, None), ("phone", "Vodafone UK", "Dec 22", None, ("exposed", RED), ("some offline", ORANGE)),
            ("bank", "Saraswat Bank", "Dec 27", ("no account hit", GREEN), None, ("closed", ORANGE)), ("bank", "UP Gramin Bank", "Dec 27", None, None, ("closed", ORANGE)),
            ("bank", "Axis Bank", "Dec 27", None, None, ("running", GREEN)))
    for k, (ic, who, day, *cells) in enumerate(data):
        y = 314 + k * 52
        p.rect(606, y, 548, 46, "#ffffff", BLUE, 1.3, rx=8, step=3)
        p.icon(ic, 630, y + 23, 28, step=3)
        p.text(654, y + 20, who, 13.5, INK, "bold", anchor="start", step=3)
        p.text(654, y + 38, day, 12.5, INK, anchor="start", step=3)
        for x, c in zip((832, 946, 1072), cells):
            p.text(x, y + 28, c[0] if c else "not said", 13 if c else 12.5, c[1] if c else GRAY, "bold" if c else "normal", step=3)

    panel(p, 14, 600, 1152, 246, "What you do as a customer", PURPLE, "#f7f4fb", 4)
    for x, ic, a, b, c in ((206, "phone", "Your money", "Turn on alerts for every payment", "Call the bank at once about one you do not know"),
                           (590, "headset", "Your data", "Distrust callers who know your details", "Hang up and call the number on your card"),
                           (974, "lock", "Your access", "One password for each site, and MFA", "Keep a second way to pay for days without service")):
        p.rect(x - 184, 646, 368, 184, "#ffffff", PURPLE, 1.4, rx=10, step=4)
        p.icon(ic, x, 696, 62, step=4)
        p.text(x, 756, a, 15, INK, "bold", step=4)
        p.text(x, 784, b, 14, PURPLE, "bold", step=4)
        p.text(x, 810, c, 13, INK, step=4)
    p.save(OUT + name)


def bk(name):
    alt = ("Five numbered parts. Step 1, an agent or a vendor's system asks a payment tool to pay. Step 2, the tool, a Lambda function, asks a DynamoDB table with one conditional update whether the sum of the last window still has room. "
           "Step 3, if there is room, the update succeeds and the payment goes out. Step 4, if there is no room, the update fails, the function stops itself by setting its reserved concurrency to zero, and an alarm calls a person, who alone can start it again. "
           "Step 5, bars of what left in the test with 111 transfers in 17 minutes and 10 calls in parallel, in lakh rupees. No limit 363, read and then write 131, one conditional update 39, and one conditional update with a stop 10.")
    p = Fig(1180, 620, LABELS[name], alt)
    panel(p, 14, 48, 246, 210, "", BLUE, "#ffffff", 1)
    p.icon("robot", 137, 138, 76, "Agent or vendor", "asks for a payment", step=1, label_size=15)
    panel(p, 316, 48, 300, 210, "", PURPLE, "#ffffff", 2)
    p.icon("code", 396, 138, 64, "Payment tool", "Lambda", step=2, label_size=15)
    p.icon("database", 538, 138, 64, "Room left?", "DynamoDB", step=2, label_size=15)
    p.arrow([(434, 138), (500, 138)], step=2)
    p.arrow([(260, 153), (316, 153)], step=2)
    panel(p, 700, 48, 466, 96, "", GREEN, "#f1f8f1", 3)
    p.icon("money", 748, 96, 52, step=3)
    p.text(790, 90, "The update succeeds", 15, GREEN, "bold", anchor="start", step=3)
    p.text(790, 113, "the payment goes out", 13.5, INK, anchor="start", step=3)
    p.arrow([(616, 96), (700, 96)], color=GREEN, step=3, label="yes")
    panel(p, 700, 160, 466, 98, "", RED, "#fdf3f3", 4)
    p.icon("warning", 748, 209, 50, step=4)
    p.text(790, 193, "The update fails", 15, RED, "bold", anchor="start", step=4)
    p.text(790, 216, "the tool stops itself (reserved concurrency 0)", 13.5, INK, anchor="start", step=4)
    p.text(790, 238, "an alarm calls a person, who alone restarts it", 13.5, INK, anchor="start", step=4)
    p.arrow([(616, 209), (700, 209)], color=RED, step=4, label="no")
    panel(p, 14, 276, 1152, 328, "111 transfers in 17 minutes, 10 calls in parallel: what left, in lakh rupees", ORANGE, "#fdf7ef", 5)
    for k, (a, b, v, t, c) in enumerate((("No limit", "every order is paid", 363, "363", "#f0b7b7"), ("Read, then write", "ten calls read the same old sum", 130.8, "131", "#f6d9ad"),
                                         ("One conditional update", "each new window has room again", 39.2, "39", "#d6e6c0"), ("The same, and stop", "nothing leaves until a person looks", 9.8, "10", "#bfe3c3"))):
        y = 330 + k * 66
        p.text(36, y + 18, a, 15, INK, "bold", anchor="start", step=5)
        p.text(36, y + 40, b, 13.5, INK, anchor="start", step=5)
        p.rect(330, y + 4, v * 2, 38, c, INK, 0.8, rx=4, step=5)
        p.text(330 + v * 2 + 12, y + 29, t, 15, INK, "bold", anchor="start", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    ch14("ch14_fast_payments")
    bk("bk_velocity_limit")
