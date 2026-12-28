"""How to read a partial dependence plot: the grid, impossible rows, ALE, and a model that hides (ch17); a call-time model for Bedrock (bk)."""
import os
import random
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
from thesis_questions import line
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
GRAY = "#5b6472"
LABELS = {"ch17_pdp_reading": "How to read a partial dependence plot, and when to doubt it",
          "bk_pdp_reading": "Partial dependence for the time of a Bedrock call"}


def chart(p, x0, y0, w, h, xr, yr, xt, yt, xl, yl, step):
    sx, sy = (lambda v: x0 + (v - xr[0]) / (xr[1] - xr[0]) * w), (lambda v: y0 + h - (v - yr[0]) / (yr[1] - yr[0]) * h)
    p.rect(x0, y0, w, h, "#ffffff", GRAY, 1.2, rx=4, step=step)
    for v in yt:
        line(p, [(x0, sy(v)), (x0 + w, sy(v))], "#dfe3e8", 1, step)
        p.text(x0 - 8, sy(v) + 5, f"{v:g}", 12.5, GRAY, anchor="end", step=step)
    for v in xt:
        p.text(sx(v), y0 + h + 18, f"{v:g}", 12.5, GRAY, step=step)
    p.text(x0 + w / 2, y0 + h + 37, xl, 13, INK, step=step)
    p.text(x0, y0 - 9, yl, 13, INK, anchor="start", step=step)
    return sx, sy


def ch17(name):
    alt = ("Four numbered panels about a risk score that depends on the length of a session and the data it sends. Step 1, the recipe. Take the table of sessions, write the same value, 8 gigabytes, into every row, let the model predict, and average, which gives one point of the curve. Repeat for each value of the grid. "
           "Step 2, the problem. Real sessions lie close to a diagonal, about 1 gigabyte for each hour, and the made-up rows lie on a flat line at 8 gigabytes, most of them far from any real session, such as 8 gigabytes in one hour. Accumulated local effects move each real point only a short way up and down. "
           "Step 3, the result in the demo. At 9.5 gigabytes the true effect is 54.0, accumulated local effects show 47.8, and partial dependence shows 37.2. "
           "Step 4, a model that hides. The honest score rises by 3.00 for each gigabyte in both plots. A wrapped score that changes only for impossible sessions gives the same score to all 2,000 real sessions, yet partial dependence shows 0.02, while accumulated local effects still show 3.00.")
    p = Fig(1180, 960, LABELS[name], alt)
    panel(p, 14, 48, 1152, 196, "The recipe: one value in every row, predict, average", BLUE, "#f4f7fc", 1)
    for x, ic, a, b in ((120, "database", "All sessions", "2,000 real rows"), (400, "document", "8 GB in every row", "the rest stays as it is"), (680, "chip", "Model", "predicts every row"), (930, "checklist", "Average", "one point of the curve")):
        p.icon(ic, x, 138, 62, a, b, step=1, label_size=15)
    for x0, x1 in ((170, 350), (450, 632), (728, 882)):
        p.arrow([(x0, 134), (x1, 134)], step=1)
    p.text(1088, 126, "Repeat for", 13.5, INK, step=1)
    p.text(1088, 146, "each value", 13.5, INK, step=1)

    panel(p, 14, 260, 568, 398, "The problem: rows that cannot exist", RED, "#fdf4f3", 2)
    sx, sy = chart(p, 66, 318, 330, 270, (0, 10), (0, 10), (0, 2, 4, 6, 8, 10), (0, 2, 4, 6, 8, 10), "hours of the session", "GB sent", 2)
    r = random.Random(5)
    for _ in range(110):
        h = r.uniform(0.2, 9.8); g = min(9.85, max(0.15, h + r.gauss(0, 0.5)))
        p.circle(round(sx(h), 1), round(sy(g), 1), 3.2, BLUE, BLUE, 0.5, step=2, opacity=0.65)
    for k in range(24):
        p.circle(round(sx(0.3 + k * 0.41), 1), round(sy(8), 1), 3.6, RED, RED, 0.5, step=2)
    for y, c, a, b in ((352, BLUE, "Real sessions", "about 1 GB an hour"), (424, RED, "Made-up rows", "8 GB in every session"), ):
        p.circle(420, y - 5, 6, c, c, 0.5, step=2)
        p.text(434, y, a, 14, INK, "bold", anchor="start", step=2)
        p.text(434, y + 20, b, 13, INK, anchor="start", step=2)
    p.text(412, 500, "8 GB in 1 hour:", 13.5, RED, "bold", anchor="start", step=2)
    p.text(412, 520, "no such session,", 13.5, INK, anchor="start", step=2)
    p.text(412, 540, "but it counts as", 13.5, INK, anchor="start", step=2)
    p.text(412, 560, "much as any other", 13.5, INK, anchor="start", step=2)

    panel(p, 598, 260, 568, 398, "Accumulated local effects stay near real rows", GREEN, "#f1f8f1", 3)
    sx, sy = chart(p, 650, 318, 300, 270, (0.5, 9.5), (0, 60), (0.5, 3.5, 6.5, 9.5), (0, 20, 40, 60), "GB sent", "effect on the risk score", 3)
    g = (0.5, 2, 3.5, 5, 6.5, 8, 9.5)
    for vals, c, w, d in ((TRUE, INK, 3, False), (ALE, GREEN, 3, False), (PD, RED, 3, True)):
        line(p, [(sx(a), sy(b)) for a, b in zip(g, vals)], c, w, 3, d)
    for y, c, a, b, d in ((350, INK, "True effect", f"{TRUE[-1]:.1f} at 9.5 GB", False), (420, GREEN, "Local effects", f"{ALE[-1]:.1f}, each row moves", False), (512, RED, "Partial dep.", f"{PD[-1]:.1f}, pulled down", True)):
        line(p, [(966, y - 5), (996, y - 5)], c, 3.4, 3, d)
        p.text(1004, y, a, 14, INK, "bold", anchor="start", step=3)
        p.text(1004, y + 20, b, 13, INK, anchor="start", step=3)
    p.text(1004, 460, "only inside its bin", 13, INK, anchor="start", step=3)
    p.text(1004, 552, "by impossible rows", 13, INK, anchor="start", step=3)

    panel(p, 14, 674, 1152, 272, "A model that hides: it changes only where no real session lives", PURPLE, "#f7f4fb", 4)
    p.icon("devil", 104, 786, 62, "Wrapped score", "0 of 2,000 real", step=4, label_size=15)
    p.text(104, 868, "sessions change", 12.5, GRAY, step=4)
    p.text(230, 734, "Effect of 1 GB more, read from each plot", 14, INK, "bold", anchor="start", step=4)
    for k, (t, v, c) in enumerate((("Honest score, partial dependence", 3.00, "#bcd3f0"), ("Honest score, local effects", 3.00, "#bfe3c3"), ("Wrapped score, partial dependence", HIDE, "#f3b9b3"), ("Wrapped score, local effects", 3.00, "#bfe3c3"))):
        y = 746 + k * 48
        p.text(230, y + 24, t, 14, INK, anchor="start", step=4)
        p.rect(500, y + 5, max(3, v * 150), 28, c, INK, 0.8, rx=4, step=4)
        p.text(500 + max(3, v * 150) + 12, y + 25, f"{v:.2f}", 15, RED if v < 1 else INK, "bold", anchor="start", step=4)
    p.text(620, 867, "the plot sees nothing", 14, RED, "bold", anchor="start", step=4)
    p.save(OUT + name)


TRUE, PD, ALE, HIDE = (0, 2.2, 7.2, 14.8, 25.2, 38.2, 54.0), (0, 2.1, 7.1, 12.5, 19.0, 28.7, 37.2), (0, 2.0, 6.5, 12.6, 22.1, 34.1, 47.8), 0.02


def bk(name):
    alt = ("Three numbered panels. Step 1, a small model predicts how long a Bedrock call takes from the prompt tokens and the number of retrieved chunks, and the two grow together, because each chunk adds about 320 tokens. "
           "Step 2, three plots of the same model disagree about 3,200 more tokens. The rule behind the data says 1.60 seconds, accumulated local effects say 3.31, partial dependence by brute force says 3.44, and by recursion 3.62. All three are above the rule, because the model itself credits the tokens with work that the chunks do. "
           "Step 3, the price if the model behind the plot is a language model on Bedrock. For 500 rows and 20 values, partial dependence of one field needs 10,000 calls, of two fields 200,000, and accumulated local effects need 1,000.")
    p = Fig(1180, 780, LABELS[name], alt)
    panel(p, 14, 48, 1152, 196, "Two inputs that grow together", BLUE, "#f4f7fc", 1)
    for x, ic, a, b in ((130, "document", "Prompt tokens", "about 330 to 4,100"), (420, "database", "Retrieved chunks", "each adds 320 tokens"), (720, "chip", "Small model", "learned from past calls"), (1010, "clock", "Seconds", "how long will it take?")):
        p.icon(ic, x, 138, 62, a, b, step=1, label_size=15)
    p.text(275, 144, "+", 30, INK, "bold", step=1)
    for x0, x1 in ((492, 668), (772, 958)):
        p.arrow([(x0, 134), (x1, 134)], step=1)
    panel(p, 14, 260, 1152, 250, "Seconds added by 3,200 more tokens, with the chunks unchanged", ORANGE, "#fdf7ef", 2)
    for k, (t, v, c) in enumerate((("Rule behind the data", 1.60, "#d5dae0"), ("Accumulated local effects", BK[2], "#bfe3c3"), ("Partial dependence, brute force", BK[0], "#f6d9ad"), ("Partial dependence, recursion", BK[1], "#f6d9ad"))):
        y = 302 + k * 48
        p.text(40, y + 24, t, 14.5, INK, anchor="start", step=2)
        p.rect(300, y + 5, v * 130, 30, c, INK, 0.8, rx=4, step=2)
        p.text(300 + v * 130 + 12, y + 26, f"{v:.2f} s", 15, INK, "bold", anchor="start", step=2)
    p.text(905, 372, "The plots describe the model.", 14.5, INK, "bold", anchor="start", step=2)
    p.text(905, 396, "The model credits the tokens", 13.5, INK, anchor="start", step=2)
    p.text(905, 416, "with work of the chunks.", 13.5, INK, anchor="start", step=2)
    panel(p, 14, 526, 1152, 240, "Calls if the model behind the plot is an LLM on Bedrock", PURPLE, "#f7f4fb", 3)
    for k, (ic, a, b, n) in enumerate((("checklist", "Local effects", "500 rows, 2 edges", "1,000"), ("document", "Partial dep., 1 field", "500 rows, 20 values", "10,000"), ("nodes", "Partial dep., 2 fields", "500 rows, 400 pairs", "200,000"))):
        x = 210 + k * 380
        p.icon(ic, x, 612, 62, a, b, step=3, label_size=15)
        p.text(x, 726, n + " calls", 17, PURPLE, "bold", step=3)
    p.save(OUT + name)


BK = (3.44, 3.62, 3.31)

if __name__ == "__main__":
    ch17("ch17_pdp_reading")
    bk("bk_pdp_reading")
