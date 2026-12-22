import os
"""The Diffie-Hellman family of problems, and what a raw Diffie-Hellman box in front of a KMS key gives away.
ch02 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import lines, panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch02_dh_family": "The Diffie-Hellman family: who is given what, and what each problem protects",
    "bk_dh_oracle": "A raw Diffie-Hellman tool in front of a KMS key, and three ways to fix it",
}


def ch02(name):
    alt = ("Six numbered panels. Step 1, two laptops exchange g^a and g^b and both compute g^ab while an eavesdropper "
           "sees the two public values. Step 2, three questions about them, find a, compute g^ab, and recognize g^ab, "
           "each easier to answer than the one before, so each needs a stronger assumption. Step 3, in the wrong group "
           "anyone recognizes g^ab 75 percent of the time, in a prime-order subgroup 50 percent. Step 4, squaring or "
           "inverting the exponent is as hard as CDH. Step 5, a pairing makes recognizing easy and computing stays "
           "hard, which gives BLS signatures and identity-based encryption. Step 6, extra powers and boxes that answer "
           "questions give the attacker more, and a box must return a hash.")
    p = Fig(1180, 660, LABELS[name], alt)
    panel(p, 14, 48, 376, 290, "The exchange", BLUE, "#f4f7fc", 1)
    p.icon("laptop", 66, 138, 66, "Alice", "secret a", step=1, label_size=14)
    p.icon("laptop", 338, 138, 66, "Bob", "secret b", step=1, label_size=14)
    p.arrow([(106, 116), (298, 116)], color=BLUE, step=1, label="g^a")
    p.arrow([(298, 158), (106, 158)], color=BLUE, step=1, label="g^b")
    p.icon("eye", 202, 224, 46, step=1)
    p.text(202, 266, "the eavesdropper has g, g^a, and g^b", 13, INK, step=1)
    p.text(202, 296, "Both sides compute g^ab", 13, INK, step=1)
    p.text(202, 318, "Can the eavesdropper?", 13, INK, "bold", step=1)
    panel(p, 402, 48, 376, 290, "Three questions", PURPLE, "#f6f2fb", 2)
    for i, (t, q, w) in enumerate((("DLP", "find a", 330), ("CDH", "compute g^ab", 250), ("DDH", "recognize g^ab", 170))):
        y = 98 + i * 56
        p.rect(420, y, w, 40, "#e6dcf3", PURPLE, 1.5, rx=6, step=2)
        p.text(434, y + 25, t, 14, PURPLE, "bold", anchor="start", step=2)
        p.text(480, y + 25, q, 13, INK, anchor="start", step=2)
    lines(p, 420, 284, ["Shorter bar: easier for the attacker", "*An easier problem to solve needs", "*a stronger assumption to rely on"], 2, gap=20)
    panel(p, 790, 48, 376, 290, "DDH fails in the wrong group", RED, "#fdf3f2", 3)
    lines(p, 808, 104, ["Is this g^ab or a random value?", "Right answers in 20,000 tries:"], 3, gap=21)
    for y, w, c, t in ((146, 258, RED, "all numbers: 75%"), (196, 172, GREEN, "prime subgroup: 50%")):
        p.rect(808, y, 340, 32, "#ffffff", "#b8c2cc", 1, rx=4, step=3)
        p.rect(808, y, w, 32, "#f3c9c5" if c == RED else "#cfe6cf", c, 1.5, rx=4, step=3)
        p.text(820, y + 21, t, 13, INK, "bold", anchor="start", step=3)
    lines(p, 808, 258, ["Squares give it away: g^ab is a square", "when g^a or g^b is one", "*CDH still looks hard in both groups"], 3, gap=21)
    panel(p, 14, 352, 376, 294, "Just as hard as CDH", GREEN, "#f1f8f1", 4)
    lines(p, 32, 408, ["Square: from g^a, compute g^(a*a)", "Inverse: from g^a, compute g^(1/a)", "",
                       "A box for either one computes g^ab,", "and a CDH box computes both", "",
                       "(a + b)^2 - a^2 - b^2 = 2ab", "", "*Three calls to the box are enough"], 4, gap=24)
    panel(p, 402, 352, 376, 294, "Pairings: a gap opens", ORANGE, "#fdf7ef", 5)
    lines(p, 420, 408, ["e(g^a, g^b) = e(g, g)^ab", "Recognizing g^ab becomes easy,", "computing it stays hard"], 5, gap=22)
    p.icon("certificate", 446, 508, 46, step=5)
    lines(p, 484, 496, ["Gap: BLS signatures", "anyone checks, only the key signs"], 5, gap=20)
    p.icon("envelope", 446, 578, 46, step=5)
    lines(p, 484, 566, ["Bilinear: identity-based encryption", "an email address is the public key"], 5, gap=20)
    p.text(420, 630, "Today's curves use two groups, G1 and G2", 13, INK, "bold", anchor="start", step=5)
    panel(p, 790, 352, 376, 294, "Extra help for the attacker", BLUE, "#f4f7fc", 6)
    p.icon("key", 834, 428, 44, step=6)
    lines(p, 872, 408, ["q-strong: many powers of the secret", "g^x, g^(x^2), and so on", "Costs some security margin"], 6, gap=21)
    p.icon("server", 834, 528, 48, step=6)
    lines(p, 872, 498, ["Oracle: a server answers questions", "Raw answers h^a: broken in one call",
                        "Hashed answers: this is the version", "that proofs for TLS build on"], 6, gap=21)
    lines(p, 808, 606, ["More help means a stronger assumption", "*and less evidence behind it"], 6, gap=21)
    p.save(OUT + name)


def bk(name):
    alt = ("Three panels and a request path. Step 1, an agent tool forwards a public key to KMS DeriveSharedSecret and "
           "returns the raw shared secret, with a block list that refuses the partner's key. Step 2, an attacker sends "
           "the partner's point plus the base point, which is not on the list, subtracts the public key from the answer, "
           "and holds the partner's shared secret. Step 3, three fixes, return only a derived key bound to its context, "
           "accept only known partners through an allow list, and give the permission to one role.")
    p = Fig(1180, 500, LABELS[name], alt)
    p.icon("robot", 80, 118, 64, "caller", "agent or user", step=1, label_size=14)
    p.icon("code", 420, 118, 62, "tool", "block list: partner key B", step=1, label_size=14)
    p.icon("key", 780, 118, 60, "KMS key", "private key a stays inside", step=1, label_size=14)
    p.arrow([(120, 104), (382, 104)], color=BLUE, step=1, label="a public key X")
    p.arrow([(382, 136), (120, 136)], color=RED, step=1, label="raw secret aX")
    p.arrow([(458, 118), (742, 118)], color=BLUE, step=1, label="DeriveSharedSecret")
    p.text(980, 104, "KMS returns the raw secret.", 14, INK, "bold", step=1)
    p.text(980, 126, "Deriving a key from it is your job.", 14, INK, step=1)
    panel(p, 14, 216, 376, 268, "The tool", BLUE, "#f4f7fc", 1)
    lines(p, 32, 274, ["Forwards any public key to KMS", "Returns the raw result to the caller", "Refuses only the partner's key B", "",
                       "The developer believes that the", "partner's secret aB is now safe", "", "*A block list of one value"], 1, gap=24)
    panel(p, 402, 216, 376, 268, "The bypass, in one question", RED, "#fdf3f2", 2)
    lines(p, 420, 274, ["Ask for B + G, which is not on the list", "The answer is a(B + G) = aB + aG",
                        "aG is the public key of the KMS key", "Subtract it and aB remains", "",
                        "KMS sends only the x coordinate,", "so there are two candidates to test", "*The partner's channel is open"], 2, gap=24)
    panel(p, 790, 216, 376, 268, "Three fixes", GREEN, "#f1f8f1", 3)
    lines(p, 808, 274, ["Return a derived key, never the raw secret:", "HKDF over the secret and both public keys", "",
                        "Accept an allow list of partner keys,", "checked before the call", "",
                        "Give kms:DeriveSharedSecret to one role", "*Its callers can read every channel"], 3, gap=24)
    p.save(OUT + name)


if __name__ == "__main__":
    ch02("ch02_dh_family"); bk("bk_dh_oracle"); print("ok")
