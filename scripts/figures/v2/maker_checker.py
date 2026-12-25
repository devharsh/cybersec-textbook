"""Maker-checker as designed, as attacked, and with the approval verified elsewhere (ch11); the same idea for a payment
agent on Amazon Bedrock with an AWS KMS message authentication code (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import lines, panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {"ch11_maker_checker": "Maker-checker: as designed, as attacked, and with the proof kept elsewhere",
          "bk_approval_proof": "An approval that a payment function can verify by itself"}


def ch11(name):
    alt = ("Four numbered panels. Step 1, a maker enters a payment, a different person approves it as checker, and the bank "
           "pays. Step 2, one way it fails: an intruder in the portal changes roles, approvals, and one-time code results, so "
           "the bank pays with no second person; in the 2026 case police allege tampering and the method is not public. Step 3, five places where a one-time code check "
           "breaks and the repair for each. Step 4, the checker's device signs payee and amount, a separate gateway verifies "
           "the signature, large payments to new payees wait, and then the bank pays.")
    p = Fig(1180, 660, LABELS[name], alt)
    panel(p, 14, 48, 566, 236, "As designed: two people, one payment", BLUE, "#f4f7fc", 1)
    p.icon("user-laptop", 100, 150, 78, "maker", "enters the payment", step=1, label_size=14)
    p.icon("user2-phone", 296, 150, 78, "checker", "a different person", step=1, label_size=14)
    p.icon("bank", 490, 150, 78, "bank pays", "after both agree", step=1, label_size=14)
    p.arrow([(150, 146), (244, 146)], step=1)
    p.arrow([(346, 146), (438, 146)], step=1, color=GREEN)
    p.text(296, 262, "The control works only if the record of who approved is true", 13.5, INK, step=1)

    panel(p, 594, 48, 572, 236, "One way it fails: the approval record is changed", RED, "#fdf4f3", 2)
    p.icon("attacker", 680, 150, 78, "intruder", "inside the portal", step=2, label_size=14)
    p.icon("database", 880, 150, 74, "portal records", "roles, approvals, OTP", step=2, label_size=14)
    p.icon("bank", 1080, 150, 78, "bank pays", "no second person", step=2, label_size=14)
    p.arrow([(730, 146), (830, 146)], label="changes", color=RED, step=2)
    p.arrow([(930, 146), (1028, 146)], color=RED, step=2)
    p.text(880, 250, "Bank of Maharashtra, December 2026: 1,113 transfers to 57 banks", 13.5, INK, "bold", step=2)
    p.text(880, 270, "Police allege tampering; the method is not public", 13.5, INK, step=2)

    panel(p, 14, 298, 566, 348, "Five places where a one-time code check breaks", ORANGE, "#fdf7ef", 3)
    rows = (("user", "User", "Code read out or relayed", "Passkey"), ("envelope", "Delivery", "SIM swap, stolen mailbox", "Code bound to a device"),
            ("hourglass", "Guessing", "No limit on attempts", "Limit per account"), ("server", "Server", "Trusts a passed flag", "Tie code to the payment"),
            ("database", "Behind it", "Result written by intruder", "Verify elsewhere"))
    p.text(180, 352, "What goes wrong", 13, INK, "bold", anchor="start", step=3)
    p.text(392, 352, "Repair", 13, GREEN, "bold", anchor="start", step=3)
    for k, (ic, a, b, c) in enumerate(rows):
        yy = 364 + k * 55
        p.rect(28, yy, 538, 47, "#ffffff", ORANGE, 1.4, rx=8, step=3)
        p.icon(ic, 54, yy + 23, 32, step=3)
        p.text(82, yy + 29, a, 14, INK, "bold", anchor="start", step=3)
        p.text(180, yy + 29, b, 13.5, INK, anchor="start", step=3)
        p.text(392, yy + 29, c, 13.5, GREEN, "bold", anchor="start", step=3)

    panel(p, 594, 298, 572, 348, "The proof of approval kept outside the portal", GREEN, "#f1f8f1", 4)
    p.icon("user2-phone", 672, 400, 76, "checker's device", "shows payee, amount", step=4, label_size=14)
    p.icon("firewall", 880, 400, 72, "payment gateway", "holds the public keys", step=4, label_size=14)
    p.icon("bank", 1086, 400, 76, "bank pays", "after every test", step=4, label_size=14)
    p.arrow([(722, 396), (834, 396)], label="signature", color=GREEN, step=4)
    p.arrow([(926, 396), (1034, 396)], color=GREEN, step=4)
    for k, (ic, a, b) in enumerate((("key", "Signature must match this payee and this amount", "A changed payee or a written flag fails"),
                                    ("clock", "Large first payment to a new payee waits", "Call the customer back before release"),
                                    ("checklist", "Roles compared daily with an outside roster", "An unexplained new checker is an incident"))):
        yy = 492 + k * 50
        p.rect(608, yy, 544, 44, "#ffffff", GREEN, 1.4, rx=8, step=4)
        p.icon(ic, 634, yy + 22, 30, step=4)
        p.text(662, yy + 18, a, 13.5, INK, "bold", anchor="start", step=4)
        p.text(662, yy + 36, b, 13, INK, anchor="start", step=4)
    p.save(OUT + name)


def bk(name):
    alt = ("Five numbered steps. Step 1, a payment agent on Bedrock proposes a payment and cannot approve it. Step 2, the "
           "proposal waits in a table of payments, where anyone with write access can set the status to approved or change the "
           "payee. Step 3, a person approves in a separate service, whose role alone may call GenerateMac on an AWS KMS key "
           "over the payment id, payee, and amount. Step 4, the payment function ignores the status column, calls VerifyMac, "
           "refuses a used id, and holds a large first payment. Step 5, only then the bank is paid, and CloudTrail records "
           "every use of the key.")
    p = Fig(1180, 560, LABELS[name], alt)
    panel(p, 14, 48, 340, 226, "The agent proposes", BLUE, "#f4f7fc", 1)
    p.icon("robot", 100, 150, 76, "payment agent", "propose only", step=1, label_size=14)
    lines(p, 184, 120, ["*It has no tool that", "*approves a payment", "It writes id, payee,", "and amount"], 1)
    panel(p, 420, 48, 340, 226, "A table is not a proof", RED, "#fdf4f3", 2)
    p.icon("database", 506, 150, 72, "payments table", "status: approved", step=2, label_size=14)
    p.icon("attacker", 690, 150, 66, "write access", "stolen role", step=2, label_size=14)
    p.arrow([(650, 146), (552, 146)], color=RED, step=2)
    p.text(590, 262, "Can set approved, or change the payee", 13.5, RED, "bold", step=2)
    panel(p, 826, 48, 340, 226, "A person approves elsewhere", GREEN, "#f1f8f1", 3)
    p.icon("user-laptop", 912, 150, 76, "approver", "own sign-in", step=3, label_size=14)
    p.icon("key", 1084, 150, 60, "AWS KMS key", "GenerateMac", step=3, label_size=14)
    p.arrow([(962, 146), (1046, 146)], color=GREEN, step=3)
    p.text(996, 262, "Tag covers id, payee, and amount", 13.5, GREEN, "bold", step=3)
    p.arrow([(354, 160), (420, 160)], step=2)
    panel(p, 14, 330, 866, 216, "The payment function tests the proof, not the status", PURPLE, "#f6f2fb", 4)
    p.icon("code", 100, 428, 70, "AWS Lambda", "VerifyMac only", step=4, label_size=14)
    for k, (a, b) in enumerate((("Tag verifies over this id, payee, and amount", "a changed payee fails"), ("Id was not paid before", "a replay fails"),
                                ("Payee is known, or the amount is small", "otherwise hold and call back"))):
        yy = 372 + k * 56
        p.rect(196, yy, 668, 46, "#ffffff", PURPLE, 1.4, rx=8, step=4)
        p.icon("check", 222, yy + 23, 26, step=4)
        p.text(248, yy + 29, a, 13.5, INK, "bold", anchor="start", step=4)
        p.text(852, yy + 29, b, 13, INK, anchor="end", step=4)
    p.arrow([(590, 274), (590, 330)], step=4)
    p.arrow([(853, 274), (853, 330)], color=GREEN, step=4)
    p.text(872, 307, "the tag travels with the payment", 13.5, GREEN, "bold", anchor="start", step=4)
    panel(p, 936, 330, 230, 216, "Paid, with a trail", GREEN, "#f1f8f1", 5)
    p.icon("bank", 994, 428, 66, "bank pays", "once", step=5, label_size=14)
    p.icon("logbook", 1106, 428, 58, "CloudTrail", "key use", step=5, label_size=14)
    p.arrow([(880, 432), (936, 432)], color=GREEN, step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    ch11("ch11_maker_checker")
    bk("bk_approval_proof")
