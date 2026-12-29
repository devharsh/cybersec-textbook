"""Match the effort to the risk (ch17_effort_risk), where the check has to sit (ch17_check_place), and a filter by group (bk_filter_groups)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
from fast_payments import bars
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
GRAY = "#5b6472"
LIGHTRED, LIGHTGREEN, LIGHTGRAY = "#f0b7b7", "#bfe3c3", "#d9dde3"

LABELS = {"ch17_effort_risk": "Match the effort to the risk: the attacker, the stage, and the request",
          "ch17_check_place": "Where the check has to sit: three places and what is missed elsewhere",
          "bk_filter_groups": "One filter strength, three groups of users: harmless text that is blocked"}


def effort(name):
    alt = ("Three numbered panels. Step 1, five kinds of attackers on model weights after the RAND report, each with the security level that is meant to stop it. Amateurs, level 1. Professional criminals who take what is easy, level 2. Crime groups and insiders, level 3. Standard operations of leading state services, level 4. Top operations of the strongest states, level 5. "
           "Step 2, the four stages of the joint guidelines of November 2023, secure design, secure development, secure deployment, and secure operation and maintenance, with one question for each stage. "
           "Step 3, three lanes for requests to use AI. Low risk, a short form, an answer in a day, and spot checks. Medium risk, a review by one specialist. High risk, a full assessment and a decision by a committee.")
    p = Fig(1180, 760, LABELS[name], alt)
    panel(p, 14, 48, 560, 440, "Who wants the model weights?", RED, "#fdf3f3", 1)
    for k, (ic, a, b) in enumerate((("user", "Amateurs", "with public tools"), ("laptop", "Professional criminals", "who take what is easy"), ("group", "Crime groups and insiders", "with time and access"), ("server", "Leading state services", "in a standard operation"), ("bank", "The strongest states", "with top priority"))):
        y = 94 + k * 77
        w = 360 + k * 36
        p.rect(30, y, w, 69, "#ffffff", RED, 1.4, rx=8, step=1)
        p.icon(ic, 66, y + 34, 42, step=1)
        p.text(102, y + 30, a, 15, INK, "bold", anchor="start", step=1)
        p.text(102, y + 52, b, 13.5, GRAY, anchor="start", step=1)
        p.text(30 + w - 16, y + 41, f"level {k + 1}", 15, RED, "bold", anchor="end", step=1)
    panel(p, 590, 48, 576, 440, "Four stages, one question each", BLUE, "#f4f7fc", 2)
    for k, (ic, a, b) in enumerate((("document", "Secure design", "What can go wrong, and do we need AI here?"), ("code", "Secure development", "Where do the data, model, and code come from?"), ("cloud", "Secure deployment", "Who can reach the model and its weights?"), ("search", "Secure operation and maintenance", "Would we notice a change, an attack, or a leak?"))):
        y = 94 + k * 97
        p.rect(606, y, 544, 68, "#ffffff", BLUE, 1.4, rx=8, step=2)
        p.icon(ic, 652, y + 34, 44, step=2)
        p.text(700, y + 29, a, 15.5, BLUE, "bold", anchor="start", step=2)
        p.text(700, y + 52, b, 14, INK, anchor="start", step=2)
        if k:
            p.arrow([(652, y - 28), (652, y - 1)], color=BLUE, step=2)
    panel(p, 14, 504, 1152, 242, "Three lanes for a request to use AI", GREEN, "#f1f8f1", 3)
    for k, (t, a, b, c, col) in enumerate((("Low risk", "drafts from public data", "short form, answer in a day", "spot checks by the second line", GREEN), ("Medium risk", "internal data, a person decides", "review by one specialist", "a check after three months", ORANGE), ("High risk", "decides about people or money", "full assessment", "decision by a committee", RED))):
        x = 28 + k * 378
        p.rect(x, 552, 366, 136, "#ffffff", col, 1.8, rx=10, step=3)
        p.text(x + 183, 580, t, 16, col, "bold", step=3)
        for j, z in enumerate((a, b, c)):
            p.text(x + 183, 608 + j * 27, z, 14, INK, step=3)
    p.text(590, 722, "One heavy process for everybody teaches teams to go around it.", 14.5, INK, "bold", step=3)
    p.save(OUT + name)


def place(name):
    alt = ("Three numbered panels with results of the demo. Step 1, planted attacks that end up with a wrong label when one of five labelers cheats. One label each, 23.8 percent. Two of three agree, 6.2 percent. Three of five agree, 1.3 percent. With two cheaters, two of three agree fails in 35.5 percent. "
           "Step 2, a word filter flags 1 of 4 harmless sentences of group A, 3 of 4 of group B, and only 1 of 3 abusive ones. "
           "Step 3, after a platform patch all three functional tests pass, and the model evaluation finds 31 of 2,000 changed decisions.")
    p = Fig(1180, 470, LABELS[name], alt)
    panel(p, 14, 48, 480, 408, "Before the label is final", BLUE, "#f4f7fc", 1)
    p.text(34, 104, "Wrong labels, one of five people cheats", 14, INK, "bold", anchor="start", step=1)
    bars(p, 34, 116, (("one label each", 23.8, "23.8 %", LIGHTRED), ("two of three", 6.2, "6.2 %", LIGHTGREEN), ("three of five", 1.3, "1.3 %", LIGHTGREEN)), 1, 6.0, 42, 130)
    p.text(34, 272, "Wrong labels, two of five cheat together", 14, INK, "bold", anchor="start", step=1)
    bars(p, 34, 284, (("one label each", 42.9, "42.9 %", LIGHTRED), ("two of three", 35.5, "35.5 %", LIGHTRED), ("three of five", 14.1, "14.1 %", LIGHTRED)), 1, 6.0, 42, 130)
    p.text(254, 436, "Agreement stops one person, not a team.", 14, INK, "bold", step=1)
    panel(p, 510, 48, 320, 408, "Per group, not on average", PURPLE, "#f7f4fb", 2)
    for k, (ic, a, b, col) in enumerate((("user", "Group A, harmless", "1 of 4 flagged", ORANGE), ("user2", "Group B, harmless", "3 of 4 flagged", RED), ("attacker", "Abuse", "1 of 3 flagged", RED))):
        y = 96 + k * 108
        p.rect(526, y, 288, 96, "#ffffff", PURPLE, 1.3, rx=8, step=2)
        p.icon(ic, 572, y + 48, 54, step=2)
        p.text(614, y + 42, a, 14.5, INK, "bold", anchor="start", step=2)
        p.text(614, y + 68, b, 15, col, "bold", anchor="start", step=2)
    p.text(670, 440, "It knows words, not meaning.", 14, INK, "bold", step=2)
    panel(p, 846, 48, 320, 408, "After every patch", GREEN, "#f1f8f1", 3)
    for k, (ic, a, b, col) in enumerate((("checklist", "3 functional tests", "all pass", GREEN), ("search", "Model evaluation", "31 decisions changed", RED))):
        y = 96 + k * 150
        p.rect(862, y, 288, 136, "#ffffff", GREEN, 1.3, rx=8, step=3)
        p.icon(ic, 912, y + 68, 64, step=3)
        p.text(958, y + 60, a, 14.5, INK, "bold", anchor="start", step=3)
        p.text(958, y + 88, b, 15, col, "bold", anchor="start", step=3)
    p.text(1006, 414, "The service works.", 14, INK, "bold", step=3)
    p.text(1006, 440, "Its answers moved.", 14, INK, "bold", step=3)
    p.save(OUT + name)


def bk(name):
    alt = ("Two numbered panels. Step 1, harmless messages that are blocked at filter strength HIGH in the example, 6 percent for standard English, 10 percent for second-language English, and 21 percent for a regional dialect, while the average over all is 12 percent. "
           "Step 2, what to do. Collect harmless text from each group of real users, read the confidence for each group, change the strength or add a second check for the group that suffers, and give people a way to appeal.")
    p = Fig(1180, 370, LABELS[name], alt)
    panel(p, 14, 48, 600, 308, "Harmless text that is blocked at strength HIGH", RED, "#fdf3f3", 1)
    bars(p, 34, 104, (("standard English", 6, "6 %", LIGHTGREEN), ("second-language English", 10, "10 %", LIGHTGRAY), ("regional dialect", 21, "21 %", LIGHTRED), ("average", 12, "12 %, and it hides the 21", LIGHTGRAY)), 1, 9.4, 50, 176)
    p.text(314, 336, "The average looks fine to everybody who is not in the third row.", 14, INK, "bold", step=1)
    panel(p, 630, 48, 536, 308, "What to do", GREEN, "#f1f8f1", 2)
    for k, (ic, a) in enumerate((("group", "Collect harmless text from each group of users"), ("search", "Read the confidence for each group"), ("gear", "Change the strength, or add a second check"), ("phone", "Give people a way to appeal"))):
        y = 92 + k * 64
        p.rect(646, y, 504, 56, "#ffffff", GREEN, 1.3, rx=8, step=2)
        p.icon(ic, 682, y + 28, 40, step=2)
        p.text(722, y + 34, a, 14.5, INK, "bold", anchor="start", step=2)
    p.save(OUT + name)


if __name__ == "__main__":
    effort("ch17_effort_risk")
    place("ch17_check_place")
    bk("bk_filter_groups")
