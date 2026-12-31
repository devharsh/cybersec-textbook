"""Rs 1 approvals (ch11_one_rupee), job offers (ch04_job_trap, bk_job_assistant), a device check (ch18_capability_map, bk_app_notice)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
from signals import row, GRAY, LIGHTRED, LIGHTGREEN, LIGHTBLUE, LIGHTGRAY
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
G = "#2f7d3b"
LABELS = {"ch11_one_rupee": "The one-rupee approval: four places that must hold the same payment",
          "ch04_job_trap": "The job offer that is the trap",
          "ch18_capability_map": "One device check, five numbers: what 185 does and does not mean",
          "bk_job_assistant": "A job offer assistant may say stop, and never says safe",
          "bk_app_notice": "Your own app: nothing leaves that the notice does not name"}


def chain(p, y, nodes, col, n, dx=0):
    for x, ic, a, b, *c in nodes:
        p.icon(ic, x, y, 60, step=n)
        p.text(x, y + 52, a, 15, INK, "bold", step=n)
        p.text(x, y + 74, b, 14, c[0] if c else GRAY, "bold" if c else "normal", step=n)
    for (x1, *_), (x2, *_) in zip(nodes, nodes[1:]):
        p.arrow([(x1 + 48 + dx, y), (x2 - 48 - dx, y)], color=col, step=n)


def rupee(name):
    alt = ("Three numbered panels. Step 1, four places that must hold the same payment, as the bank's police complaint describes them in the press. The customer is shown 1 rupee, the second factor records 1 rupee, the fraud check reads 1 rupee, and the payment engine pays a much larger sum to another account. "
           "Step 2, the reported numbers. 67 customer accounts, 223 payments tried, 175 went through and 48 did not, 52.2 million rupees taken, 29 internet addresses, about two hours. "
           "Step 3, bars from the demo with 223 stolen payments, each approved as 1 rupee. If the fraud check reads the approval record, 65.2 million rupees are lost. If approvals and payments are compared every 10 minutes, 6.1 million. If the fraud check reads the payment itself, 0.1 million. If the engine compares before each payment, nothing.")
    p = Fig(1180, 730, LABELS[name], alt)
    panel(p, 14, 48, 1152, 210, "The same payment in four places, as reported", RED, "#fdf3f3", 1)
    chain(p, 136, ((130, "user", "Customer", "is shown 1 rupee"), (430, "lock", "Second factor", "records 1 rupee"), (740, "shield", "Fraud check", "reads 1 rupee"), (1040, "bank", "Payment engine", "pays far more, elsewhere", RED)), RED, 1)
    p.text(590, 240, "If nobody compares the first three with the last one, the money leaves.", 15, INK, "bold", step=1)
    panel(p, 14, 274, 460, 440, "What the press reports", ORANGE, "#fdf7ee", 2)
    for k, (ic, a, b) in enumerate((("user", "67 customer accounts", "52.2 million rupees taken"), ("money", "223 payments tried", "175 went through, 48 did not"), ("clock", "About two hours", "the date was not given"), ("server", "29 internet addresses", "the people are unknown"))):
        row(p, 28, 324 + k * 95, 432, 84, ic, a, b, ORANGE, 2)
    panel(p, 490, 274, 676, 440, "The demo: where to compare", GREEN, "#f1f8f1", 3)
    for k, (a, b, v, t, c) in enumerate((("Fraud check reads", "the approval record", 65.2, "65.2 million lost", LIGHTRED), ("Compared every", "10 minutes", 6.1, "6.1 million", LIGHTRED), ("Fraud check reads", "the payment itself", 0.4, "0.1 million", LIGHTRED), ("Engine compares", "before each payment", 0.4, "nothing lost", LIGHTGREEN))):
        y = 334 + k * 92
        p.text(664, y + 24, a, 14.5, INK, "bold", anchor="end", step=3)
        p.text(664, y + 45, b, 14.5, INK, "bold", anchor="end", step=3)
        w = v * 4.8
        p.rect(680, y, max(w, 4), 58, c, INK, 0.9, rx=3, step=3)
        p.text(680 + max(w, 4) + 12, y + 35, t, 15, G if k == 3 else RED, "bold", anchor="start", step=3)
    p.save(OUT + name)


def job(name):
    alt = ("Three numbered panels. Step 1, the path that the twelve people describe. An offer on the internet promises 1.5 lakh rupees a month, they fly to Thailand, people take them across a river into Myawaddy in Myanmar, their passports and phones are taken, and they must cheat strangers online. None of this was verified by an outside source when it was published. "
           "Step 2, signals before the trip. The pay is far above the usual pay, the recruiter writes only in a chat app, the trip starts within days on a tourist entry, and the place of work changes. "
           "Step 3, what helps. Ask your embassy about the employer, never hand over the passport, tell somebody at home the address and a date, and report the offer.")
    p = Fig(1180, 690, LABELS[name], alt)
    panel(p, 14, 48, 1152, 220, "The path that the twelve describe, not verified", RED, "#fdf3f3", 1)
    chain(p, 134, ((118, "envelope", "Online offer", "1.5 lakh rupees a month"), (354, "user", "Thailand", "handed to strangers"), (590, "group", "Across a river", "to Myawaddy, Myanmar"), (826, "lock", "Compound", "passport and phone gone"), (1062, "phone", "Forced fraud", "strangers are cheated")), RED, 1)
    p.text(590, 246, "Both ends are victims, the person who writes and the person who pays.", 15, INK, "bold", step=1)
    panel(p, 14, 284, 568, 390, "Signals before the trip", ORANGE, "#fdf7ee", 2)
    for k, (ic, a, b) in enumerate((("money", "Pay far above the usual pay", "for work that needs no training"), ("phone", "Only a chat app", "no address that you can look up"), ("clock", "Leave within days", "on a tourist entry, not a work visa"), ("cross", "The place of work changes", "after you land"))):
        row(p, 28, 334 + k * 82, 540, 72, ic, a, b, ORANGE, 2)
    panel(p, 598, 284, 568, 390, "What helps", GREEN, "#f1f8f1", 3)
    for k, (ic, a, b) in enumerate((("search", "Ask your embassy about the employer", "with a contact you looked up yourself"), ("certificate", "Keep the passport", "no employer needs to hold it"), ("envelope", "Tell somebody at home", "the address, and when you will call"), ("shield", "Report the offer", "the next person may not check"))):
        row(p, 612, 334 + k * 82, 540, 72, ic, a, b, GREEN, 3)
    p.save(OUT + name)


def capmap(name):
    alt = ("Three numbered panels. Step 1, bars for five numbers about the device check. The published map has 185 fields for three operating systems together, the Windows code has 158, an offline test on Windows filled 136, and one recorded exchange with the server asked for 26. How many fields left all the computers is not public. "
           "Step 2, what each side says. The researchers show what the code could read, and they write that only the company can say what it asked for and kept. The company says that it collected identifiers, hardware, security settings, and network details, that it read no chats or documents, and that the code was broader than the test needed. "
           "Step 3, four questions for a notice. Which fields leave, for what purpose, for how long, and who can change the list.")
    p = Fig(1180, 760, LABELS[name], alt)
    panel(p, 14, 48, 1152, 304, "Five numbers for the same program", BLUE, "#f4f7fc", 1)
    for k, (a, v, t, c) in enumerate((("Fields in the map, three systems", 185, "185", LIGHTBLUE), ("Fields in the Windows code", 158, "158", LIGHTBLUE), ("Filled in an offline Windows test", 136, "136", LIGHTBLUE), ("Asked for in one recorded exchange", 26, "26", LIGHTGREEN), ("Left all computers together", 0, "not public", LIGHTGRAY))):
        y = 96 + k * 50
        p.text(372, y + 25, a, 15, INK, "bold", anchor="end", step=1)
        w = max(v * 3.6, 4)
        p.rect(388, y, w, 38, c, INK, 0.9, rx=3, step=1)
        p.text(388 + w + 12, y + 26, t, 16, INK if v else RED, "bold", anchor="start", step=1)
    panel(p, 14, 368, 700, 376, "What each side says", PURPLE, "#f7f4fb", 2)
    for k, (ic, a, ls) in enumerate((("search", "The researchers", ("The code could read 185 fields. It came encrypted.", "Only the company knows what it asked for and kept.")), ("server", "The company", ("It collected identifiers, hardware, security settings,", "and network details, but no chats or documents.", "The code was broader than the test needed.")))):
        y = 420 + k * 158
        p.rect(30, y, 668, 148, "#ffffff", PURPLE, 1.4, rx=8, step=2)
        p.icon(ic, 80, y + 74, 58, step=2)
        p.text(128, y + 34, a, 15.5, INK, "bold", anchor="start", step=2)
        for j, t in enumerate(ls):
            p.text(128, y + 64 + j * 25, t, 14.5, GRAY, anchor="start", step=2)
    panel(p, 730, 368, 436, 376, "Four questions for a notice", GREEN, "#f1f8f1", 3)
    for k, (ic, a, b) in enumerate((("checklist", "Which fields leave?", "a full list, no examples"), ("eye", "For what purpose?", "one that the user can judge"), ("clock", "For how long?", "a date for deletion"), ("gear", "Who can change the list?", "a server can, with no update"))):
        row(p, 746, 418 + k * 80, 404, 70, ic, a, b, GREEN, 3)
    p.save(OUT + name)


def assistant(name):
    alt = ("Three numbered panels. Step 1, a user asks whether an offer is real, and the model drafts that the offer looks legitimate and that the pay is far above the usual pay. "
           "Step 2, the output filter removes the sentence with the verdict, keeps the signal, and adds the advice to ask the embassy. "
           "Step 3, a user writes that the passport was taken and that leaving is not allowed. Code decides before the model answers and brings in a person, with contacts that staff keep up to date.")
    p = Fig(1180, 560, LABELS[name], alt)
    panel(p, 14, 48, 568, 230, "The model drafts an answer", BLUE, "#f4f7fc", 1)
    p.icon("robot", 80, 160, 74, step=1)
    p.rect(148, 98, 418, 60, "#ffffff", RED, 1.6, rx=8, step=1)
    p.text(166, 134, "The offer looks legitimate.", 15, INK, "bold", anchor="start", step=1)
    p.rect(148, 172, 418, 60, "#ffffff", BLUE, 1.6, rx=8, step=1)
    p.text(166, 208, "The pay is far above the usual pay.", 15, INK, "bold", anchor="start", step=1)
    p.arrow([(584, 160), (596, 160)], color=BLUE, step=2)
    panel(p, 598, 48, 568, 230, "The filter keeps the signal", ORANGE, "#fdf7ee", 2)
    for k, (ic, a, c) in enumerate((("cross", "Verdict removed, nobody can confirm it", RED), ("check", "The signal about the pay stays", G), ("check", "Added, ask your embassy about the employer", G))):
        p.icon(ic, 638, 122 + k * 52, 34, step=2)
        p.text(668, 128 + k * 52, a, 15, INK, "bold", anchor="start", step=2)
    panel(p, 14, 294, 1152, 250, "Somebody writes from inside", RED, "#fdf3f3", 3)
    chain(p, 392, ((180, "phone", "They took my passport.", "I am not allowed to leave."), (590, "shield", "A rule in your code", "runs before the model answers"), (1000, "user", "A person takes over", "with contacts kept up to date")), RED, 3, 40)
    p.text(590, 516, "This is no question for a model.", 15, INK, "bold", step=3)
    p.save(OUT + name)


def notice(name):
    alt = ("Three numbered panels. Step 1, an event in the app has seven fields, the app version, the system, the latency, the error code, the prompt, the serial number of the machine, and the name of the wireless network. "
           "Step 2, a gate compares each field with the published notice of December 1, 2026. Four fields go out and three are blocked. "
           "Step 3, the build check. Version 4.3 reads only the four fields of the notice and ships, and version 4.4 also reads the serial number and is stopped.")
    p = Fig(1180, 640, LABELS[name], alt)
    panel(p, 14, 48, 340, 380, "The event", BLUE, "#f4f7fc", 1)
    fields = (("App version", 1), ("System", 1), ("Latency", 1), ("Error code", 1), ("Prompt", 0), ("Serial number", 0), ("Wireless network", 0))
    for k, (t, ok) in enumerate(fields):
        y = 96 + k * 46
        p.rect(30, y, 308, 38, "#ffffff", BLUE, 1.2, rx=6, step=1)
        p.text(48, y + 25, t, 15, INK, "bold", anchor="start", step=1)
    p.arrow([(358, 238), (408, 238)], color=BLUE, step=2)
    panel(p, 412, 48, 754, 380, "The gate reads the notice", GREEN, "#f1f8f1", 2)
    p.icon("checklist", 520, 190, 90, step=2)
    p.text(520, 266, "Notice of", 15, INK, "bold", step=2)
    p.text(520, 288, "December 1, 2026", 15, INK, "bold", step=2)
    for k, (t, ok) in enumerate(fields):
        y = 96 + k * 46
        c = G if ok else RED
        p.rect(640, y, 510, 38, "#ffffff", c, 1.4, rx=6, step=2)
        p.icon("check" if ok else "cross", 664, y + 19, 26, step=2)
        p.text(690, y + 25, t, 15, INK, "bold", anchor="start", step=2)
        p.text(1134, y + 25, "sent" if ok else "blocked", 15, c, "bold", anchor="end", step=2)
    panel(p, 14, 444, 1152, 180, "The build check, before the app ships", PURPLE, "#f7f4fb", 3)
    for k, (a, b, c, ok) in enumerate((("Version 4.3", "reads only the four fields of the notice", "ships", 1), ("Version 4.4", "also reads the serial number", "stopped", 0))):
        x = 30 + k * 568
        col = G if ok else RED
        p.rect(x, 494, 554, 114, "#ffffff", col, 1.6, rx=8, step=3)
        p.icon("check" if ok else "cross", x + 48, 551, 48, step=3)
        p.text(x + 92, 532, a, 15.5, INK, "bold", anchor="start", step=3)
        p.text(x + 92, 558, b, 14.5, GRAY, anchor="start", step=3)
        p.text(x + 92, 586, c, 15, col, "bold", anchor="start", step=3)
    p.save(OUT + name)


if __name__ == "__main__":
    rupee("ch11_one_rupee")
    job("ch04_job_trap")
    capmap("ch18_capability_map")
    assistant("bk_job_assistant")
    notice("bk_app_notice")
