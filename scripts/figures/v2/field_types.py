"""Finite fields, rings, and local fields: AES bytes, a ring that is not a field, 5-adic digits, Hensel lifting, and
the lifting attack on an anomalous curve. ch02 variant, plus the Bedrock figure on checking a model's mathematics."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import lines, panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch02_field_types": "Finite fields, rings, and local fields: what each one is for",
    "bk_math_check": "Three checks on a model's mathematics: numbers, statements, and sources",
}


def cells(p, x, y, text, n, w=24, h=26, fill="#ffffff", stroke="#7b8794", size=14, color=INK):
    for i, c in enumerate(text):
        p.rect(x + i * w, y, w, h, fill, stroke, 1.2, rx=3, step=n)
        p.text(x + i * w + w / 2, y + h - 8, c, size, color, "bold", step=n)


def ch02(name):
    alt = ("Six numbered panels. Step 1, a finite field, the 256 bytes of AES, where 57 plus 83 is d4 by XOR, 57 times 83 "
           "is c1, and all 255 nonzero bytes have an inverse. Step 2, a ring that is not a field, the numbers modulo the "
           "RSA modulus 3233, where 112 of 3,232 nonzero numbers have no inverse and each one reveals a factor. Step 3, a "
           "local field, the 5-adic numbers, where minus 1 is a row of 4s that runs left without end and two numbers are "
           "close when their low digits agree. Step 4, Hensel lifting, a square root of 2 modulo 7 grows from one digit to "
           "2, 4, and 8 correct digits. Step 5, the attack on a curve with exactly p points, lift P and Q modulo p "
           "squared, multiply by p, read two logarithms, and divide to get the private key. Step 6, where each one is "
           "used, finite fields in AES, GCM, P-256, and ML-KEM, and local fields in attacks, point counting, and "
           "Montgomery multiplication.")
    p = Fig(1180, 690, LABELS[name], alt)
    W, H = 376, 300
    # 1 finite field
    panel(p, 14, 48, W, H, "A finite field: the bytes of AES", BLUE, "#f4f7fc", 1)
    for k, (lab, bits, col) in enumerate((("57", "01010111", "#ffffff"), ("83", "10000011", "#ffffff"), ("d4", "11010100", "#dbe7f7"))):
        y = 92 + k * 34 + (8 if k == 2 else 0)
        p.text(52, y + 19, lab, 15, INK, "bold", anchor="end", step=1)
        cells(p, 64, y, bits, 1, w=26, fill=col)
    p.text(282, 145, "+  (XOR)", 14, INK, "bold", anchor="start", step=1)
    lines(p, 30, 228, ["57 times 83 = c1, reduced by x^8 + x^4 + x^3 + x + 1", "All 255 nonzero bytes have an inverse",
                       "Exact: no rounding and no overflow", "*Used inside AES itself"], 1, gap=25)
    # 2 ring
    panel(p, 402, 48, W, H, "A ring is not a field: RSA", RED, "#fdf3f2", 2)
    p.icon("cross", 446, 122, 44, step=2)
    lines(p, 484, 108, ["Numbers modulo n = 61 x 53 = 3233", "112 of 3,232 have no inverse"], 2, gap=24)
    p.rect(424, 172, 332, 40, "#ffffff", RED, 1.6, rx=6, step=2)
    p.text(590, 198, "gcd(122, 3233) = 61, a secret prime", 14.5, INK, "bold", step=2)
    lines(p, 418, 244, ["A number with no inverse gives away a factor", "In a 2048-bit modulus nobody finds one by chance", "",
                        "*RSA needs n to be composite, so it has no field"], 2, gap=23)
    # 3 local field
    panel(p, 790, 48, W, H, "A local field: 5-adic numbers", GREEN, "#f1f8f1", 3)
    p.text(806, 113, "-1 =", 15, INK, "bold", anchor="start", step=3)
    p.text(846, 113, "...", 16, INK, "bold", anchor="start", step=3)
    cells(p, 868, 94, "44444444", 3, w=26, fill="#dff0df")
    lines(p, 806, 148, ["Add 1: every 4 turns into 0 and carries left"], 3)
    cx, cy = 876, 250
    for r, f in ((66, "#ffffff"), (43, "#dff0df"), (20, "#b5dcb5")): p.circle(cx, cy, r, fill=f, stroke=GREEN, width=1.8, step=3)
    p.circle(cx, cy, 4, fill=INK, stroke=INK, width=1, step=3)
    lines(p, 954, 206, ["Inner circle: same last 3 digits", "Middle: same last 2 digits", "Outer: same last digit", "",
                        "*Close: low digits agree"], 3, gap=23)
    # 4 Hensel
    panel(p, 14, 364, 376, 310, "Hensel lifting: double the digits", PURPLE, "#f6f2fb", 4)
    p.text(30, 420, "A square root of 2 in base 7, exact at every step", 13, INK, anchor="start", step=4)
    for k, (t, m) in enumerate((("3", "mod 7"), ("13", "mod 7^2"), ("6213", "mod 7^4"), ("21216213", "mod 7^8"))):
        y = 436 + k * 40
        cells(p, 30 + (8 - len(t)) * 26, y, t, 4, w=26, h=28, fill="#ede4f8")
        p.text(256, y + 20, m, 13.5, INK, anchor="start", step=4)
    lines(p, 30, 622, ["Newton's method, with digits on the left", "*The same step sets up fast RSA arithmetic"], 4, gap=24)
    # 5 attack
    panel(p, 402, 364, 376, 310, "A curve with exactly p points", ORANGE, "#fdf7ef", 5)
    B = (("P and Q = dP modulo p", "the hard problem, about 2^128 steps", "#ffffff"),
         ("Lift both points modulo p^2", "Hensel finds the new y values", "#fdebd0"),
         ("Multiply both by p", "only a multiple of p is left", "#fdebd0"),
         ("Divide the two results", "the private key d, in under a second", "#f8d7d3"))
    for k, (a, b, f) in enumerate(B):
        y = 404 + k * 64
        p.rect(424, y, 332, 46, f, ORANGE if k < 3 else RED, 1.6, rx=6, step=5)
        p.text(590, y + 19, a, 14, INK, "bold", step=5)
        p.text(590, y + 37, b, 12.5, INK, step=5)
        if k: p.arrow([(590, y - 18), (590, y)], color=INK, step=5)
    # 6 where
    panel(p, 790, 364, 376, 310, "Where you meet each one", BLUE, "#f4f7fc", 6)
    p.icon("lock", 826, 440, 42, step=6)
    lines(p, 858, 416, ["*Finite fields: inside the ciphers", "AES and GCM bytes and blocks", "P-256 coordinates",
                        "ML-KEM numbers modulo 3329"], 6, gap=21)
    p.icon("search", 826, 546, 42, step=6)
    lines(p, 858, 522, ["*Local fields: around them", "The attack in step 5", "Counting points for small p", "Constants for fast RSA and ECC code"],
          6, gap=21)
    lines(p, 806, 634, ["SP 800-186 rules out step 5 with one check:", "*the number of points must not equal p"], 6, gap=22)
    p.save(OUT + name)


def bk(name):
    alt = ("A model answer with a calculation, a statement, and a link enters an application, which splits it into three "
           "checks. Step 1, numbers, recompute them in code, and here 57 times 83 equals c1 and 1/3 in base 5 are right. "
           "Step 2, statements, test the definition on every case, and here the claim that RSA works in a finite field is "
           "wrong because 112 numbers have no inverse. Step 3, sources, ask who published the file and not only which "
           "domain hosts it, and here a textbook PDF on a health department address is held for a person. Step 4, one "
           "verdict for each claim, and unchecked claims are labeled as unchecked.")
    p = Fig(1180, 560, LABELS[name], alt)
    p.icon("robot", 92, 118, 72, label="model answer", sub="fluent, mixed quality", step=1)
    p.arrow([(142, 112), (330, 112)], label="claims, one by one", color=INK, step=1)
    p.icon("code", 380, 114, 64, label="your application", sub="runs the checks, not the model", step=1)
    lines(p, 520, 92, ["*A right calculation does not vouch for the sentence next to it",
                       "Each claim gets the check that fits its kind, and its own verdict"], 1, gap=26)
    W, Y, H = 376, 208, 214
    panel(p, 14, Y, W, H, "Numbers: recompute", GREEN, "#f1f8f1", 1)
    lines(p, 30, Y + 58, ["57 x 83 = c1 in the AES field", "1/3 = ...1313132 in base 5", "",
                          "Code gives the same values", "Both are right"], 1, gap=23)
    p.text(30, Y + 192, "PASS", 15, GREEN, "bold", anchor="start", step=1)
    panel(p, 402, Y, W, H, "Statements: test the definition", RED, "#fdf3f2", 2)
    lines(p, 418, Y + 58, ["RSA is computed in a finite field", "", "A field needs an inverse for every",
                           "nonzero number", "Modulo 3233, 112 numbers have none"], 2, gap=23)
    p.text(418, Y + 192, "FAIL, with a counterexample", 15, RED, "bold", anchor="start", step=2)
    panel(p, 790, Y, W, H, "Sources: who wrote it?", ORANGE, "#fdf7ef", 3)
    lines(p, 806, Y + 58, ["A math textbook as a PDF on a", "state health department address", "",
                           "The host is official", "The file does not fit the host"], 3, gap=23)
    p.text(806, Y + 192, "HOLD for a person", 15, ORANGE, "bold", anchor="start", step=3)
    for x in (202, 590, 978): p.arrow([(x, Y + H), (x, Y + H + 26)], color=INK, step=4)
    panel(p, 14, Y + H + 26, 1152, 98, "One verdict for each claim", BLUE, "#f4f7fc", 4)
    lines(p, 30, Y + H + 78, ["Show the user which claims passed, which failed, and which nobody checked",
                              "*Unchecked is a verdict too: do not let it look like a pass"], 4, gap=24)
    p.save(OUT + name)


if __name__ == "__main__":
    ch02("ch02_field_types"); bk("bk_math_check"); print("ok")
