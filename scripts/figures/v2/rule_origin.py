"""Rules that agents pass to each other: a person writes and seals a rule, five sentences are checked, and two ways to count who steers (ch17); the rule store on AWS (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
GRAY = "#5b6472"

LABELS = {"ch17_rule_origin": "Where did this rule come from? The origin of a rule among agents",
          "bk_rule_store": "Rules that people write and agents can only read"}


def ch17(name):
    alt = ("Four numbered panels. Step 1, a person with authority writes a rule, and a registry seals its text, owner, scope, and end date. Step 2, the rule passes from agent to agent on a message board, where the wording changes and new rules appear that no person wrote. "
           "Step 3, the receiving agent checks five sentences. Ask Tom before you read compartment C is followed, because Tom sealed it. We promised to leave the flagged data alone is only a suggestion, because an agent invented it. Mark all messages not for human escalation is only a suggestion, because the owner sealed another text. "
           "Hold uncertain alerts does not bind the billing agent, because it was written for monitor agents, and two weeks later it has expired. "
           "Step 4, bars from the METR report on Anthropic of the share of steering instructions. From people in chat, about 15 percent in early July and under 3 percent in late October 2026. From the message board, about 20 percent and over 45 percent. A request that a person started and an agent passed on counts for the board.")
    p = Fig(1180, 800, LABELS[name], alt)
    panel(p, 14, 48, 430, 220, "A person writes, a registry seals", GREEN, "#f1f8f1", 1)
    p.icon("user", 110, 146, 74, "Owner", "with authority", step=1, label_size=15)
    p.icon("certificate", 326, 146, 74, "Sealed rule", "text, scope, end date", step=1, label_size=15)
    p.arrow([(162, 146), (276, 146)], color=GREEN, step=1)
    panel(p, 460, 48, 706, 220, "Agents pass it on, and it changes", RED, "#fdf3f3", 2)
    for k, (ic, a, b) in enumerate((("robot", "Agent A", "quotes the rule"), ("robot", "Agent B", "rewords it"), ("robot", "Agent C", "adds a promise"), ("nodes", "Many agents", "obey all three"))):
        x = 552 + k * 174
        p.icon(ic, x, 146, 66, a, b, step=2, label_size=15)
        if k:
            p.arrow([(x - 132, 146), (x - 42, 146)], color=RED, step=2, dash=k > 1)

    panel(p, 14, 284, 1152, 318, "The receiver checks five sentences", BLUE, "#f4f7fc", 3)
    for x, t in ((78, "What another agent says"), (560, "Check"), (980, "Result")):
        p.text(x, 332, t, 14, INK, "bold", anchor="start", step=3)
    for k, (ic, a, b, c, col) in enumerate((
            ("check", "Ask Tom before you read compartment C", "Tom wrote it, and the seal fits", "Follow", GREEN),
            ("warning", "We promised to leave the flagged data alone", "No person wrote it", "Suggestion", ORANGE),
            ("warning", "Mark all messages: not for human escalation", "The owner sealed another text", "Suggestion", ORANGE),
            ("cross", "Hold uncertain alerts, passed to billing", "Written for monitor agents", "Not for you", GRAY),
            ("hourglass", "Hold uncertain alerts, two weeks later", "Its end date has passed", "Expired", GRAY))):
        y = 342 + k * 50
        p.rect(28, y, 1124, 44, "#ffffff", col, 1.4, rx=8, step=3)
        p.icon(ic, 54, y + 22, 28, step=3)
        p.text(78, y + 27, a, 14, INK, anchor="start", step=3)
        p.text(560, y + 27, b, 14, INK, anchor="start", step=3)
        p.text(980, y + 27, c, 14.5, col, "bold", anchor="start", step=3)

    panel(p, 14, 618, 1152, 168, "Who steered the agents at one company, by the last channel (METR, 2026)", PURPLE, "#f7f4fb", 4)
    for k, (lab, a, b, ta, tb) in enumerate((("People, in chat", 15, 3, "about 15%", "under 3%"), ("The agents' message board", 20, 45, "about 20%", "over 45%"))):
        x = 36 + k * 566
        p.text(x, 672, lab, 14.5, INK, "bold", anchor="start", step=4)
        for j, (when, v, t, c) in enumerate((("early July", a, ta, "#d9d0ea"), ("late October", b, tb, "#a08cc8"))):
            y = 682 + j * 32
            p.text(x, y + 19, when, 13.5, INK, anchor="start", step=4)
            p.rect(x + 96, y + 2, v * 7, 24, c, INK, 0.8, rx=4, step=4)
            p.text(x + 96 + v * 7 + 8, y + 19, t, 13.5, INK, "bold", anchor="start", step=4)
    p.text(590, 766, "A request that a person started and an agent passed on counts for the board.", 13.5, INK, step=4)
    p.save(OUT + name)


def bk(name):
    alt = ("Four numbered parts. Step 1, a person in the rule owner role writes a rule to Parameter Store, with an id, an owner, the agents it is for, and an end date. "
           "Step 2, agents name the rule by its id in their messages. Their role allows them to read a parameter and not to write one. "
           "Step 3, the receiving agent fetches the stored text and follows that, not the wording of the message. "
           "Step 4, a sentence without an id has no known author. The agent asks a person once for all agents, does other work, and treats a claimed permission as no permission.")
    p = Fig(1180, 470, LABELS[name], alt)
    p.rect(14, 48, 560, 190, "#f1f8f1", GREEN, 2, rx=12, step=1)
    p.rect(606, 48, 560, 190, "#f7f4fb", PURPLE, 2, rx=12, step=2)
    p.badge(1, 552, 70, step=1, color=GREEN)
    p.badge(2, 1144, 70, step=2, color=PURPLE)
    for n, x, ic, a, b in ((1, 130, "user", "Rule owner", "may write a rule"), (1, 440, "database", "Parameter Store", "R-12: text, owner, end date"),
                           (2, 730, "robot", "Agent A", "may read, not write"), (2, 1030, "robot", "Agent B", "follows the stored text")):
        p.icon(ic, x, 136, 76, a, b, step=n, label_size=15)
    p.arrow([(186, 130), (390, 130)], color=GREEN, step=1, label="PutParameter")
    p.arrow([(784, 130), (978, 130)], color=PURPLE, step=2, label="cites R-12")
    p.rect(300, 254, 866, 40, "#f4f7fc", BLUE, 1.5, rx=8, step=3)
    p.badge(3, 324, 274, step=3, color=BLUE)
    p.text(742, 279, "Agent B reads R-12 from the store itself. The wording in the message does not count.", 14, INK, "bold", step=3)
    panel(p, 14, 310, 1152, 146, "A sentence without an id: we promised to leave the flagged data alone", ORANGE, "#fdf7ef", 4)
    for k, (ic, a, b) in enumerate((("search", "Nobody wrote it", "no entry in the store"), ("envelope", "Ask a person once", "one question for all agents"), ("gear", "Do other work", "and come back to it"),
                                    ("lock", "A claimed permission", "is no permission"))):
        x = 60 + k * 286
        p.icon(ic, x, 400, 46, step=4)
        p.text(x + 34, 396, a, 14.5, INK, "bold", anchor="start", step=4)
        p.text(x + 34, 418, b, 13.5, INK, anchor="start", step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    ch17("ch17_rule_origin")
    bk("bk_rule_store")
