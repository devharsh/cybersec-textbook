"""One attack, five tools: IPS, EDR, UEBA, SIEM, and SOAR, and what is lost without each (ch12); the same five roles around a Bedrock application (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
from fast_payments import bars
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
GRAY = "#5b6472"

LABELS = {"ch12_five_tools": "One attack, five tools: IPS, EDR, UEBA, SIEM, and SOAR",
          "bk_five_tools": "Five security roles around a Bedrock application, and a playbook that knows when to ask"}


def cards(p, rows, y, h, n, color):
    for k, (ic, a, b, c, d) in enumerate(rows):
        x = 26 + k * 228
        p.rect(x, y, 216, h, "#ffffff", color, 1.4, rx=10, step=n)
        p.icon(ic, x + 108, y + 40, 52, step=n)
        for j, (t, size, col, w) in enumerate(((a, 16, color, "bold"), (b, 13.5, INK, "normal"), (c, 13.5, INK, "normal"), (d, 13, GRAY, "normal"))):
            p.text(x + 108, y + 92 + j * 22, t, size, col, w, step=n)


def ch12(name):
    alt = ("Four numbered panels. Step 1, the five tools. The IPS watches packets on one link and drops known attacks. EDR watches programs on one device and can isolate it. UEBA watches accounts over time and gives a score. "
           "The SIEM collects the logs of all of them and joins alerts. SOAR runs a playbook through the other tools. "
           "Step 2, one attack on a time line in the model. At minute 3 a new payload passes the IPS, which has no signature for it. At minute 5 EDR reports that Word started PowerShell. At minute 29 UEBA reports the third server that is new for the account, and the SIEM joins the two alerts. "
           "At minute 30 SOAR isolates the laptop and ends the sessions. At minute 90 the data would have left. "
           "Step 3, bars of the minute of containment by day with one tool switched off. None off 30, IPS off 30, SOAR off 59, UEBA off 245, SIEM off 245, EDR off 269. Only the first three are before minute 90. "
           "Step 4, before a playbook acts alone, namely act on joined alerts, ask a person for servers and administrators, end sessions as well as resetting the password, and raise an alert when an agent goes silent.")
    p = Fig(1180, 906, LABELS[name], alt)
    panel(p, 14, 48, 1152, 232, "What each tool watches, and what it can do", BLUE, "#f4f7fc", 1)
    cards(p, (("firewall", "IPS", "packets on one link", "drops known attacks", "blind inside a device"), ("laptop", "EDR", "programs on one device", "stops them, isolates it", "blind without its agent"),
              ("user", "UEBA", "accounts over time", "scores what is unusual", "blind to a slow change"), ("logbook", "SIEM", "the logs of all of them", "joins alerts, keeps proof", "blind to what is not logged"),
              ("gear", "SOAR", "alerts of the others", "runs the playbook", "blind without an alert")), 92, 174, 1, BLUE)

    panel(p, 14, 296, 1152, 236, "One attack, minute by minute, in the model", RED, "#fdf3f3", 2)
    p.line(60, 400, 1120, 400, GRAY, 3, step=2) if hasattr(p, "line") else p.rect(60, 398, 1060, 4, GRAY, GRAY, 0, rx=2, step=2)
    for x, m, a, b, c, col in ((130, "3", "Payload arrives", "IPS: no signature", "for it yet", GRAY), (350, "5", "Word starts PowerShell", "EDR alert, one device,", "medium priority", BLUE),
                               (590, "29", "Third new server", "UEBA alert; the SIEM joins", "both to one incident", PURPLE), (830, "30", "Contained", "SOAR isolates the laptop", "and ends the sessions", GREEN), (1050, "90", "Data would leave", "too late without", "the steps before", RED)):
        p.rect(x - 27, 378, 54, 44, col, col, 1, rx=22, step=2)
        p.text(x, 407, m, 18, "#ffffff", "bold", step=2)
        p.text(x, 361, a, 14.5, INK, "bold", step=2)
        p.text(x, 450, b, 13.5, INK, step=2)
        p.text(x, 471, c, 13.5, INK, step=2)
    p.text(590, 512, "The numbers in the circles are minutes since the first event.", 13, GRAY, step=2)

    panel(p, 14, 548, 610, 344, "Switch one tool off: minute of containment, by day", ORANGE, "#fdf7ef", 3)
    bars(p, 32, 598, (("nothing off", 30, "30", "#bfe3c3"), ("IPS off", 30, "30", "#bfe3c3"), ("SOAR off", 59, "59, by a person", "#d6e6c0"), ("UEBA off", 245, "245", "#f0b7b7"),
                      ("SIEM off", 245, "245", "#f0b7b7"), ("EDR off", 269, "269", "#f0b7b7")), 3, 1.35, 40, 120)
    p.text(319, 858, "The data leaves at minute 90. At night a person needs longer,", 13.5, INK, step=3)
    p.text(319, 878, "and without SOAR the containment comes at minute 149.", 13.5, INK, step=3)

    panel(p, 640, 548, 526, 344, "Before a playbook acts alone", PURPLE, "#f7f4fb", 4)
    for k, (ic, a, b) in enumerate((("nodes", "Act on joined alerts", "2 wrong isolations in 30 days instead of 79"), ("server", "Ask for servers and administrators", "a wrong isolation there is an outage"),
                                    ("key", "End the sessions too", "a new password alone leaves some of them open"), ("warning", "Treat a silent agent as an alert", "ransomware crews switch EDR off first"))):
        y = 592 + k * 74
        p.rect(656, y, 494, 66, "#ffffff", PURPLE, 1.4, rx=8, step=4)
        p.icon(ic, 692, y + 33, 42, step=4)
        p.text(730, y + 28, a, 15, INK, "bold", anchor="start", step=4)
        p.text(730, y + 50, b, 13.5, INK, anchor="start", step=4)
    p.save(OUT + name)


def bk(name):
    alt = ("Three numbered panels. Step 1, five roles around a Bedrock application. IPS, AWS WAF and AWS Network Firewall look at requests and packets, and a guardrail looks at the meaning of text. EDR, GuardDuty Runtime Monitoring watches the containers and instances that you run, and there is no agent on the model. "
           "UEBA, GuardDuty AI Protection learns how each identity uses models. SIEM, GuardDuty joins signals into one attack sequence, and your own SIEM adds logs from outside AWS. SOAR, an EventBridge rule starts a Lambda function with the playbook. "
           "Step 2, the playbook picks the action by the kind of credential. A temporary session, deny every session issued before now. A long-term access key, set the key to inactive. A blocked prompt injection, open a ticket. "
           "Step 3, it runs alone or asks. High severity outside production runs alone, production asks a person first, and every action is logged and can be undone.")
    p = Fig(1180, 640, LABELS[name], alt)
    panel(p, 14, 48, 1152, 254, "Who plays which role on AWS", BLUE, "#f4f7fc", 1)
    cards(p, (("firewall", "IPS", "AWS WAF and", "Network Firewall", "text: a guardrail"), ("server", "EDR", "GuardDuty", "Runtime Monitoring", "no agent on the model"), ("user", "UEBA", "GuardDuty", "AI Protection", "one baseline per identity"),
              ("logbook", "SIEM", "GuardDuty attack", "sequences, your SIEM", "for logs outside AWS"), ("gear", "SOAR", "EventBridge rule", "starts a Lambda function", "the playbook is your code")), 98, 184, 1, BLUE)
    panel(p, 14, 318, 660, 308, "The playbook picks the action by the credential", ORANGE, "#fdf7ef", 2)
    for k, (ic, a, b) in enumerate((("hourglass", "Temporary session of a role", "deny every session issued before now"), ("key", "Long-term access key", "set the key to inactive"), ("shield", "Prompt injection that was blocked", "leave access alone, open a ticket"))):
        y = 364 + k * 84
        p.rect(30, y, 300, 74, "#ffffff", ORANGE, 1.4, rx=8, step=2)
        p.icon(ic, 62, y + 37, 42, step=2)
        p.text(92, y + 42, a, 13.5, INK, "bold", anchor="start", step=2)
        p.arrow([(330, y + 37), (372, y + 37)], color=ORANGE, step=2)
        p.rect(372, y, 286, 74, "#ffffff", ORANGE, 1.4, rx=8, step=2)
        p.text(515, y + 42, b, 13.5, INK, step=2)
    panel(p, 690, 318, 476, 308, "Run alone, or ask first?", GREEN, "#f1f8f1", 3)
    for k, (ic, a, b) in enumerate((("robot", "High severity, not production", "runs at once, without a person"), ("user", "Production", "asks a person, with the evidence attached"), ("logbook", "Always", "log the action, and be able to undo it"))):
        y = 364 + k * 84
        p.rect(706, y, 444, 74, "#ffffff", GREEN, 1.4, rx=8, step=3)
        p.icon(ic, 744, y + 37, 46, step=3)
        p.text(784, y + 32, a, 15, INK, "bold", anchor="start", step=3)
        p.text(784, y + 54, b, 13.5, INK, anchor="start", step=3)
    p.save(OUT + name)


if __name__ == "__main__":
    ch12("ch12_five_tools")
    bk("bk_five_tools")
