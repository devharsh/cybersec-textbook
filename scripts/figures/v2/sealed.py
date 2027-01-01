"""What a chat app can log without reading a message (ch18_sealed_message), and logs without prompt text (bk_log_without_text)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
from signals import row, GRAY, LIGHTRED, LIGHTGREEN, LIGHTBLUE, LIGHTGRAY
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
G = "#2f7d3b"
LABELS = {"ch18_sealed_message": "The message is sealed, the relationship is not",
          "bk_log_without_text": "A usage log without one word of a prompt"}


def sealed(name):
    alt = ("Three numbered panels. Step 1, a message travels sealed from Alice's computer through the server to Bob's phone, and the server cannot read it. The app on Alice's computer sees what she does, such as typing, opening a profile, and letting a message expire. "
           "Step 2, the researchers' test with two invented chats. Both have 12 messages received and 5 sent. In chat B the person was added to the contacts later, the profile was opened 3 times, and 2 messages expired unread, and the record shows each difference. "
           "Step 3, what is known. The code for 198 fields is in the app, yes. The record is switched on by default, no. For whom it is on, not known. It was seen leaving the computer, not shown. The encryption was broken, no.")
    p = Fig(1180, 740, LABELS[name], alt)
    panel(p, 14, 48, 1152, 236, "The path of a message", BLUE, "#f4f7fc", 1)
    for x, ic, a, b in ((170, "user-laptop", "Alice's app", "sees what she does"), (590, "server", "The service", "cannot read the message"), (1010, "phone", "Bob's app", "opens the message")):
        p.icon(ic, x, 134, 66, step=1)
        p.text(x, 190, a, 15, INK, "bold", step=1)
        p.text(x, 212, b, 14, GRAY, step=1)
    for a, b in ((220, 540), (640, 960)):
        p.arrow([(a, 134), (b, 134)], color=BLUE, step=1)
        p.icon("lock", (a + b) / 2, 106, 32, step=1)
    p.rect(30, 228, 1120, 44, "#ffffff", ORANGE, 1.4, rx=8, step=1)
    p.text(590, 256, "Typing, clearing a draft, opening a profile, and letting a message expire all happen in the app, outside the seal.", 14.5, INK, "bold", step=1)
    panel(p, 14, 300, 620, 426, "Two chats with the same number of messages", ORANGE, "#fdf7ee", 2)
    p.text(372, 366, "Chat A", 15.5, INK, "bold", step=2)
    p.text(534, 366, "Chat B", 15.5, INK, "bold", step=2)
    for k, (t, a, b) in enumerate((("Received and sent", "12 and 5", "12 and 5"), ("In the contacts at the start", "yes", "no"), ("Profile opened", "0 times", "3 times"), ("Expired unread", "0", "2"))):
        y = 382 + k * 82
        p.rect(30, y, 588, 70, "#ffffff", ORANGE, 1.2, rx=7, step=2)
        p.text(46, y + 41, t, 15, INK, "bold", anchor="start", step=2)
        p.rect(300, y + 12, 144, 46, LIGHTGRAY, INK, 0.7, rx=5, step=2)
        p.rect(462, y + 12, 144, 46, LIGHTRED if k else LIGHTGRAY, INK, 0.7, rx=5, step=2)
        p.text(372, y + 41, a, 15, INK, step=2)
        p.text(534, y + 41, b, 15, RED if k else INK, "bold" if k else "normal", step=2)
    panel(p, 650, 300, 516, 426, "What is known about the record", PURPLE, "#f7f4fb", 3)
    for k, (ic, a, b, c) in enumerate((("check", "Code for 198 fields is in the app", "yes", INK), ("cross", "Switched on by default", "no", INK), ("search", "For whom it is switched on", "not known", RED), ("search", "Seen leaving the computer", "not shown", RED), ("cross", "The encryption was broken", "no", INK))):
        y = 350 + k * 74
        p.rect(666, y, 484, 64, "#ffffff", PURPLE, 1.3, rx=8, step=3)
        p.icon(ic, 698, y + 32, 34, step=3)
        p.text(728, y + 38, a, 15, INK, "bold", anchor="start", step=3)
        p.text(1134, y + 38, b, 15, c, "bold", anchor="end", step=3)
    p.save(OUT + name)


def log(name):
    alt = ("Three numbered panels. Step 1, the raw usage log of one person, with no prompt text. Four calls to the knowledge base on resignation rules and one on medical leave, all late in the evening. "
           "Step 2, two reports with a purpose. The product team sees 15 calls to the travel knowledge base, and three knowledge bases with fewer than 10 people are hidden. The security team sees one user with a guardrail stop, without the knowledge base and the hours. "
           "Step 3, four settings, which are a purpose for each field, a short storage time, an ID that changes, and access for few people.")
    p = Fig(1180, 640, LABELS[name], alt)
    panel(p, 14, 48, 568, 330, "One person in the raw log", RED, "#fdf3f3", 1)
    p.icon("user", 66, 128, 56, step=1)
    p.text(106, 124, "User 42, no prompt text stored", 15.5, INK, "bold", anchor="start", step=1)
    p.text(106, 148, "5 of 5 calls in the late evening", 14.5, GRAY, anchor="start", step=1)
    for k, (t, n) in enumerate((("Resignation rules", 4), ("Medical leave", 1))):
        y = 176 + k * 62
        p.text(198, y + 30, t, 15, INK, "bold", anchor="end", step=1)
        for j in range(n):
            p.rect(212 + j * 58, y, 50, 46, LIGHTRED, INK, 0.9, rx=4, step=1)
        p.text(212 + n * 58 + 6, y + 30, f"{n} call" + ("s" if n > 1 else ""), 15, INK, anchor="start", step=1)
    p.text(298, 346, "What would a manager conclude, right or wrong?", 15.5, RED, "bold", step=1)
    panel(p, 598, 48, 568, 330, "Two reports, each for one purpose", GREEN, "#f1f8f1", 2)
    for k, (ic, a, b, c) in enumerate((("group", "Product team", "Travel, 15 calls", "3 knowledge bases hidden, fewer than 10 people"), ("shield", "Security team", "User 88, 1 stop by the guardrail", "no knowledge base and no hours"))):
        y = 98 + k * 138
        p.rect(612, y, 540, 126, "#ffffff", GREEN, 1.5, rx=8, step=2)
        p.icon(ic, 662, y + 63, 60, step=2)
        p.text(712, y + 36, a, 15.5, INK, "bold", anchor="start", step=2)
        p.text(712, y + 66, b, 15, INK, anchor="start", step=2)
        p.text(712, y + 96, c, 14.5, GRAY, anchor="start", step=2)
    panel(p, 14, 394, 1152, 230, "Four settings for every log", BLUE, "#f4f7fc", 3)
    for k, (ic, a, b) in enumerate((("checklist", "A purpose for each field", "no purpose, no field"), ("clock", "A short storage time", "set it, the default is forever"), ("gear", "An ID that changes", "a new one each month"), ("lock", "Access for few people", "and a record of each look"))):
        row(p, 28 + (k % 2) * 566, 444 + (k // 2) * 88, 558, 78, ic, a, b, BLUE, 3)
    p.save(OUT + name)


if __name__ == "__main__":
    sealed("ch18_sealed_message")
    log("bk_log_without_text")
