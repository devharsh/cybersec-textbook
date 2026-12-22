"""Indian contributions to cryptography, from kuttaka to lattice cryptanalysis (ch02), and ranking the sources behind a
model's history answer (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import lines, panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch02_indian_ideas": "Fifteen centuries of Indian mathematics, and where each idea meets cryptography",
    "bk_source_rank": "Four questions for each source behind a model's answer",
}


def cells(p, x, y, items, n, w=26, h=26, fill="#ffffff", stroke="#7b8794", size=13.5, mark=()):
    for i, c in enumerate(items):
        p.rect(x + i * w, y, w, h, "#f8d7d3" if i in mark else fill, RED if i in mark else stroke, 1.2, rx=3, step=n)
        p.text(x + i * w + w / 2, y + h - 8, c, size, INK, "bold", step=n)


def ch02(name):
    alt = ("Six numbered panels in order of date. Step 1, year 499, the kuttaka method of Aryabhata solves 26y minus 7x "
           "equals 1, and the same steps give the RSA private exponent 2753 from 17d minus 3120k equals 1. Step 2, year "
           "628, Brahmagupta combines two solutions into a third, an idea that leads through Gauss to class groups. Step "
           "3, tenth to thirteenth century, a commentary on the Kama Sutra gives a cipher of fixed letter pairs, while "
           "the Kama Sutra itself only names the art. Step 4, years 1959 and 1960, BCH codes by Hocquenghem and by Bose "
           "and Ray-Chaudhuri repair wrong bits. Step 5, year 2002, Agrawal, Kayal, and Saxena prove that testing for a "
           "prime is in polynomial time, while key generation still uses Miller-Rabin. Step 6, since 1987, lattice "
           "attacks, curve safety, attribute-based encryption, homomorphic encryption, and lightweight ciphers.")
    p = Fig(1180, 676, LABELS[name], alt)
    W, H = 376, 296
    panel(p, 14, 48, W, H, "499: kuttaka, the pulverizer", BLUE, "#f4f7fc", 1)
    p.text(30, 104, "Aryabhata: whole numbers with", 13, INK, anchor="start", step=1)
    p.text(30, 130, "26y - 7x = 1", 16, BLUE, "bold", anchor="start", step=1)
    p.text(30, 162, "Divide, then work back up:", 13, INK, anchor="start", step=1)
    cells(p, 200, 144, ["3", "1", "2"], 1, w=30, fill="#dbe7f7")
    p.text(304, 162, "y = 3", 14, INK, "bold", anchor="start", step=1)
    p.arrow([(202, 182), (202, 206)], color=INK, step=1)
    p.rect(30, 208, 344, 58, "#ffffff", BLUE, 1.6, rx=6, step=1)
    p.text(202, 232, "17d - 3120k = 1 gives d = 2753", 15, INK, "bold", step=1)
    p.text(202, 253, "an RSA private exponent, by the same steps", 12.5, INK, step=1)
    lines(p, 30, 296, ["Direct link: every RSA key needs this inverse", "*The oldest known text of the method"], 1, gap=22)
    panel(p, 402, 48, W, H, "628: Brahmagupta's composition", PURPLE, "#f6f2fb", 2)
    lines(p, 418, 104, ["Two solutions of N x^2 + z = y^2", "combine into a third"], 2, gap=22)
    for k, (t, y) in enumerate((("83 x 1 - 2 = 9^2, used twice", 146), ("83 x 9^2 + 1 = 82^2", 208))):
        p.rect(424, y, 332, 38, "#ffffff" if k == 0 else "#ede4f8", PURPLE, 1.6, rx=6, step=2)
        p.text(590, y + 25, t, 15, INK, "bold", step=2)
    p.arrow([(590, 184), (590, 208)], color=INK, step=2)
    lines(p, 418, 274, ["Gauss found the general law in 1801,", "Bhargava found more in 2001",
                        "*Indirect link: class groups"], 2, gap=22)
    panel(p, 790, 48, W, H, "Before 1300: letter pairs", ORANGE, "#fdf7ef", 3)
    lines(p, 806, 104, ["The Kama Sutra lists secret writing as", "art 44 and gives no method"], 3, gap=22)
    for k, (a, b) in enumerate((("a", "k"), ("t", "p"), ("n", "m"), ("l", "s"))):
        x = 812 + k * 86
        cells(p, x, 150, [a, b], 3, w=30, fill="#fdebd0")
    lines(p, 806, 208, ["A commentary from the 10th to 13th century", "gives the pairs: a becomes k, k becomes a"], 3, gap=22)
    lines(p, 806, 270, ["Anyone who knows the pairs can read it", "*No key, so it hides a message only from", "*people who have not seen the table"], 3, gap=22)
    panel(p, 14, 360, W, H + 4, "1960: BCH codes", GREEN, "#f1f8f1", 4)
    cells(p, 30, 402, list("101111001010111"), 4, w=22.6, mark=(3, 10))
    p.arrow([(202, 430), (202, 454)], color=INK, step=4)
    cells(p, 30, 456, list("101011001000111"), 4, w=22.6, fill="#dff0df")
    lines(p, 30, 512, ["Two wrong bits in 15 are found and fixed", "Hocquenghem 1959; Bose and Ray-Chaudhuri 1960",
                       "Turns a noisy chip into a stable key", "Used in the first design of HQC", "*Direct link, and built on finite fields"], 4, gap=26)
    panel(p, 402, 360, W, H + 4, "2002: PRIMES is in P", RED, "#fdf3f2", 5)
    lines(p, 418, 416, ["Agrawal, Kayal, and Saxena, IIT Kanpur", "Godel Prize and Fulkerson Prize, 2006"], 5, gap=22)
    p.rect(424, 458, 332, 58, "#ffffff", RED, 1.6, rx=6, step=5)
    p.text(590, 482, "Always right, always polynomial time,", 14, INK, "bold", step=5)
    p.text(590, 503, "no unproven assumption", 14, INK, "bold", step=5)
    lines(p, 418, 546, ["RSA keys still use Miller-Rabin:", "for a 1024-bit prime, one AKS polynomial",
                        "takes about 134 MB", "*A landmark theorem, not the tool in use"], 5, gap=23)
    panel(p, 790, 360, W, H + 4, "Since 1987: modern cryptography", BLUE, "#f4f7fc", 6)
    for k, (yr, a, b) in enumerate((("1987", "Kannan", "lattice step used to size ML-KEM"),
                                    ("1998", "Balasubramanian, Koblitz", "why random curves resist pairings"),
                                    ("2005", "Sahai, Waters", "attribute-based encryption"),
                                    ("2011", "Brakerski, Vaikuntanathan", "homomorphic encryption"),
                                    ("2021", "Nandi and coauthors", "GIFT-COFB, a NIST finalist"))):
        y = 412 + k * 48
        p.rect(806, y - 12, 50, 26, BLUE, BLUE, 1, rx=5, step=6)
        p.text(831, y + 6, yr, 13.5, "#ffffff", "bold", step=6)
        p.text(868, y, a, 13.5, INK, "bold", anchor="start", step=6)
        p.text(868, y + 18, b, 12.5, INK, anchor="start", step=6)
    p.save(OUT + name)


def bk(name):
    alt = ("A claim and its link go through four questions. Step 1, does the page say it, where a claim that a biography "
           "profiles a whole group fails because the page covers one person. Step 2, who wrote it, where an official "
           "address can hold a file that a stranger uploaded. Step 3, how close is it to the event, ranked from the paper "
           "or original text, to a reviewed article, to an encyclopedia, to a social post. Step 4, decide, publish with "
           "the best source, find a better source, or remove the claim.")
    p = Fig(1180, 520, LABELS[name], alt)
    p.icon("robot", 84, 104, 66, label="answer with links", sub="each claim cites something", step=1)
    p.arrow([(132, 98), (300, 98)], color=INK, label="claim + link", step=1)
    lines(p, 320, 86, ["*A link is a promise that someone else can check the claim", "It keeps that promise only if all four questions have good answers"], 1, gap=25)
    W, Y, H, G = 278, 186, 318, 13.3
    X = [14 + k * (W + G) for k in range(4)]
    panel(p, X[0], Y, W, H, "Does the page say it?", BLUE, "#f4f7fc", 1)
    p.icon("document", X[0] + 44, Y + 84, 52, step=1)
    lines(p, X[0] + 84, Y + 70, ["Open it and read", "the passage"], 1, gap=22)
    lines(p, X[0] + 16, Y + 142, ["Claim: a biography profiles", "five cryptographers", "Page: it covers one person", "",
                                  "*Topic match is not support"], 1, gap=24)
    p.text(X[0] + 16, Y + 296, "FAIL", 15, RED, "bold", anchor="start", step=1)
    panel(p, X[1], Y, W, H, "Who wrote it?", ORANGE, "#fdf7ef", 2)
    p.icon("user", X[1] + 44, Y + 84, 52, step=2)
    lines(p, X[1] + 84, Y + 70, ["The host is not", "the author"], 2, gap=22)
    lines(p, X[1] + 16, Y + 142, ["Address: a state agency", "File: an uploaded PDF of a", "mathematics textbook", "",
                                  "*Official address, unknown file"], 2, gap=24)
    p.text(X[1] + 16, Y + 296, "HOLD", 15, ORANGE, "bold", anchor="start", step=2)
    panel(p, X[2], Y, W, H, "How close to the event?", GREEN, "#f1f8f1", 3)
    for k, (t, f) in enumerate((("1  the paper or the old text", "#b5dcb5"), ("2  a reviewed article", "#dff0df"),
                                ("3  an encyclopedia", "#fdebd0"), ("4  a post, a reel, a forum", "#f8d7d3"))):
        p.rect(X[2] + 16, Y + 50 + k * 46, W - 32, 36, f, "#7b8794", 1.2, rx=6, step=3)
        p.text(X[2] + 30, Y + 73 + k * 46, t, 13.5, INK, "bold", anchor="start", step=3)
    lines(p, X[2] + 16, Y + 258, ["Use 3 and 4 to find 1 and 2,", "*not to prove the claim"], 3, gap=24)
    panel(p, X[3], Y, W, H, "Decide", PURPLE, "#f6f2fb", 4)
    p.icon("checklist", X[3] + 44, Y + 84, 52, step=4)
    lines(p, X[3] + 84, Y + 70, ["One decision", "for each claim"], 4, gap=22)
    lines(p, X[3] + 16, Y + 142, ["*Publish: level 1 or 2 says it", "", "*Improve: right, but only", "level 3 or 4 so far", "",
                                  "*Remove: no page says it"], 4, gap=24)
    p.save(OUT + name)


if __name__ == "__main__":
    ch02("ch02_indian_ideas"); bk("bk_source_rank"); print("ok")
