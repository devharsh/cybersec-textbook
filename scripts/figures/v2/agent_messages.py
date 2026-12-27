"""Messages between agents: a grid of controls against five attacks, the receiver's checks in order, and what a valid signature
leaves open (ch17); the same path on AWS with SQS and KMS, and what each control tells the receiver (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {"ch17_agent_messages": "Messages between agents: which control stops which attack",
          "bk_agent_messages": "A message between two agents on AWS, and what each control proves"}


def ch17(name):
    alt = ("Four numbered panels. Step 1, a planner agent puts an order in a queue and a payments agent reads it, while an attacker who can reach the queue can spoof, change, repeat, "
           "or misroute an order. Step 2, a grid of seven ways to run the queue against five attacks. An open queue, a queue with a log, and encryption without a tag stop nothing. "
           "Encryption with a tag and a key for each pair stops spoofed, changed, and misrouted orders. A signature stops spoofed and changed orders. A signature over recipient, id, and expiry "
           "also stops repeated and misrouted orders. Adding rights for each sender also stops an order from an agent that has no right to pay. Step 3, the receiver's five checks in order, "
           "which are signature, recipient, expiry, id, and rights. Step 4, what remains, an agent that is allowed to pay but was talked into a bad order, whose message is signed and valid, "
           "so a person confirms it through another channel.")
    p = Fig(1180, 800, LABELS[name], alt)
    panel(p, 14, 48, 1152, 196, "One queue, four ways to abuse it", BLUE, "#f4f7fc", 1)
    p.icon("robot", 104, 128, 72, "Planner agent", "writes: pay 100", step=1, label_size=14)
    p.icon("envelope", 470, 128, 72, "Queue", "holds the order", step=1, label_size=14)
    p.icon("robot", 836, 128, 72, "Payments agent", "reads and pays", step=1, label_size=14)
    p.arrow([(156, 128), (418, 128)], step=1)
    p.arrow([(522, 128), (784, 128)], step=1)
    p.icon("attacker", 1062, 100, 62, "Attacker", "can reach the queue", step=1, label_size=14)
    p.text(287, 104, "Spoof, or change the amount", 13.5, RED, "bold", step=1)
    p.text(653, 104, "Repeat, or misroute", 13.5, RED, "bold", step=1)

    panel(p, 14, 258, 1152, 350, "Does the payments agent refuse?", PURPLE, "#f7f4fb", 2)
    cols = (("Spoofed", "sender"), ("Changed", "amount"), ("Repeated", "order"), ("Misrouted", "order"), ("Sender has", "no right to pay"))
    xs = [500 + 140 * k for k in range(5)]
    for x, (a, b) in zip(xs, cols):
        p.text(x, 292, a, 13.5, INK, "bold", step=2)
        p.text(x, 309, b, 13.5, INK, "bold", step=2)
    rows = (("Open queue", "", "00000"), ("Open queue and a log", "", "00000"), ("Encrypted, no tag", "", "00000"),
            ("Encrypted with a tag, one key per pair", "", "11010"), ("Signed", "", "11000"),
            ("Signed, with recipient, id, and expiry", "", "11110"), ("All that, and rights for each sender", "", "11111"))
    for k, (a, _, marks) in enumerate(rows):
        y = 318 + k * 40
        p.rect(28, y, 1124, 35, "#ffffff", PURPLE, 1, rx=6, step=2)
        p.text(44, y + 23, a, 14, INK, "bold" if k in (3, 4, 5, 6) else "normal", anchor="start", step=2)
        for x, m in zip(xs, marks):
            p.icon("check" if m == "1" else "cross", x, y + 17.5, 24, step=2)

    panel(p, 14, 622, 700, 164, "The receiver checks in this order, then acts", GREEN, "#f1f8f1", 3)
    for k, (ic, a, b) in enumerate((("key", "Signature", "whose key?"), ("idcard", "Recipient", "is it for me?"), ("clock", "Expiry", "still current?"),
                                    ("logbook", "Id", "seen before?"), ("shield", "Rights", "may it ask?"))):
        x = 88 + k * 138
        p.icon(ic, x, 700, 50, a, b, step=3, label_size=14)
        if k:
            p.arrow([(x - 104, 700), (x - 36, 700)], step=3)
    panel(p, 728, 622, 438, 164, "What a valid signature leaves open", ORANGE, "#fdf6ec", 4)
    p.icon("warning", 772, 706, 50, step=4)
    for k, t in enumerate(("The planner may pay, but someone talked", "it into a bad order. The message is signed,", "addressed, new, and within its rights.",
                           "A person confirms it on another channel.")):
        p.text(812, 676 + k * 25, t, 14, INK, "bold" if k == 3 else "normal", anchor="start", step=4)
    p.save(OUT + name)


def bk(name):
    alt = ("Six numbered parts. Step 1, a planner agent that runs under its own role writes an order. Step 2, AWS KMS computes a message authentication code over the order with the planner's "
           "key. Step 3, an Amazon SQS queue whose policy names the roles that may send holds it. Step 4, the payments agent checks sender, code, recipient, expiry, and id. Step 5, only then does the payment tool run, "
           "within the planner's rights. Step 6, a table of what each control proves and what it leaves open. TLS and queue encryption keep outsiders from reading but do not say who wrote the message. "
           "The queue policy limits who can send but not which of them sent this one. SenderId, set by SQS, names the role that called SendMessage, which is the forwarder after a forwarding step. "
           "The code from KMS shows which agent's key covered the text. Recipient, id, and expiry show that it is for this agent, new, and current, but not whether the planner may ask for it.")
    p = Fig(1180, 640, LABELS[name], alt)
    steps = (("robot", "Planner agent", "runs under its own role", BLUE), ("key", "Code from KMS", "over the whole order", PURPLE),
             ("envelope", "SQS queue", "policy names the senders", ORANGE), ("checklist", "Payments agent", "checks, then acts", GREEN),
             ("money", "Payment tool", "within the sender's rights", RED))
    for k, (ic, a, b, c) in enumerate(steps):
        x = 14 + k * 234
        panel(p, x, 48, 216, 196, "", c, "#ffffff", k + 1)
        p.icon(ic, x + 108, 128, 72, a, b, step=k + 1, label_size=15)
        if k:
            p.arrow([(x - 17, 128), (x - 1, 128)], step=k + 1)
    panel(p, 14, 260, 1152, 366, "What each control tells the payments agent", BLUE, "#f4f7fc", 6)
    p.text(320, 306, "It proves", 14, INK, "bold", anchor="start", step=6)
    p.text(716, 306, "It leaves open", 14, INK, "bold", anchor="start", step=6)
    for k, (ic, law, a, b, c) in enumerate((
            ("lock", "TLS, queue encryption", "No outsider read the message", "Who wrote it", BLUE),
            ("firewall", "Queue policy", "One of the named roles sent it", "Which of them, and what it says", ORANGE),
            ("idcard", "SenderId, set by SQS", "The role that called SendMessage", "The author, if another service forwards it", GREEN),
            ("key", "Code from KMS", "The agent's key covered this exact text", "Repeats, and orders for another agent", PURPLE),
            ("clock", "Recipient, id, expiry", "It is for this agent, new, and current", "Whether the planner may ask for it", RED))):
        y = 316 + k * 60
        p.rect(28, y, 1124, 53, "#ffffff", c, 1.5, rx=8, step=6)
        p.icon(ic, 60, y + 26, 36, step=6)
        p.text(96, y + 32, law, 14.5, c, "bold", anchor="start", step=6)
        p.text(320, y + 32, a, 14, INK, anchor="start", step=6)
        p.text(716, y + 32, b, 14, INK, anchor="start", step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    ch17("ch17_agent_messages")
    bk("bk_agent_messages")
