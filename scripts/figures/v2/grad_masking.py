import os
"""Reading an accuracy-versus-budget curve: FGSM, gradient masking, and adaptive attacks.
One figure for the textbook, one for the Bedrock book. Curve values come from the Chapter 17 demo."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

EPS = ["0", ".1", ".25", ".5", "1", "2", "4"]
PLAIN = [0.933, 0.760, 0.482, 0.205, 0.060, 0.069, 0.149]
MASKED = [0.926] * 7
ADAPT = [0.926, 0.762, 0.467, 0.156, 0.008, 0.000, 0.000]

LABELS = {
    "ch17_grad_masking": "A flat accuracy curve under FGSM is a warning sign, not robustness",
    "bk_grad_masking": "A flat accuracy curve under FGSM is a warning sign, not robustness",
}
DESC = ("Six numbered cards. Step 1, the fast gradient sign method of Goodfellow, Shlens, and Szegedy takes one "
        "step, adding epsilon times the sign of the loss gradient to every feature and clipping to the valid range; "
        "where the gradient is zero its sign is zero and the input does not move. Step 2, a chart of accuracy "
        "against the budget epsilon from 0 to 4 on 5,000 synthetic test points: the plain network under FGSM "
        "falls from 0.933 to 0.060 at epsilon 1, the defended network under FGSM stays at 0.926 at every budget, "
        "and an adaptive attack takes the defended network from 0.926 to 0.000 by epsilon 2. Step 3, why the curve "
        "is flat: the defense saturates its output so the loss gradient is exactly zero, and it rounds its inputs, "
        "whose derivative is zero, so FGSM moved none of the 5,000 points. Step 4, what does not help: a smaller "
        "budget still gives 0.926, and a test set ten times larger gives 0.926 plus or minus 0.007 instead of 0.922 "
        "plus or minus 0.024, more precision on the same wrong number. Step 5, what does help: iterative attacks "
        "that beat single-step ones, an unbounded budget that reaches zero accuracy, and an adaptive attack with a "
        "margin loss on the logits and BPDA through the rounding, plus AutoAttack. ")
DESC6 = {
    "ch17_grad_masking": ("Step 6, where masks come from: single-step adversarial training can learn to mask "
                          "gradients, as Tramer and colleagues showed in 2018, and can overfit catastrophically, "
                          "as Wong, Rice, and Kolter showed in 2020, and input preprocessing and randomness can do "
                          "the same, so evaluate with the attack you fear."),
    "bk_grad_masking": ("Step 6, the same lesson for language models: a fixed list of known jailbreaks plays the "
                        "role of FGSM in guardrail testing, and adaptive attacks by Nasr, Carlini, and colleagues "
                        "in 2025 bypassed 12 published defenses, most with attack success above 90 percent."),
}
C1, C2, C3 = BLUE, RED, GREEN
DY = 36


def card(p, x, y, w, h, c, ic, title, lines, step, size=13):
    y += DY
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=step)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=step)
    p.icon(ic, x + 32, y + 44, 40, step=step)
    p.text(x + 60, y + 50, title, 15, c, "bold", anchor="start", step=step)
    yy = y + 88
    for t in lines:
        if t.startswith("*"):
            p.text(x + 14, yy, t[1:], size, INK, "bold", anchor="start", step=step)
        elif t:
            p.text(x + 14, yy, t, size, INK, anchor="start", step=step)
        yy += 19
    p.badge(step, x + w - 20, y + 24, step=step, color=c)


def chart(p, x0, y0, w, h, step):
    """Accuracy (0 to 1) against the budget, one point per epsilon."""
    y0 += DY
    sx = lambda i: x0 + 34 + i * (w - 44) / (len(EPS) - 1)
    sy = lambda a: y0 + h - 18 - a * (h - 30)
    axes = (f'<line x1="{x0+34}" y1="{sy(0)}" x2="{x0+w-10}" y2="{sy(0)}" stroke="{MUTED}" stroke-width="1.2"/>'
            f'<line x1="{x0+34}" y1="{sy(0)}" x2="{x0+34}" y2="{sy(1)}" stroke="{MUTED}" stroke-width="1.2"/>')
    p.raw(axes, step=step)
    for a in (0, 0.5, 1):
        p.text(x0 + 28, sy(a) + 4, f"{a:g}", 11, MUTED, anchor="end", step=step)
    for i, e in enumerate(EPS):
        p.text(sx(i), sy(0) + 14, e, 11, MUTED, step=step)
    p.text(x0 + 20, sy(0) + 28, "up: accuracy", 11, MUTED, anchor="start", step=step)
    p.text(x0 + w - 10, sy(0) + 28, "across: budget eps", 11, MUTED, anchor="end", step=step)
    for vals, col, dash in ((PLAIN, BLUE, ""), (MASKED, RED, ""), (ADAPT, GREEN, ' stroke-dasharray="6 4"')):
        pts = " ".join(f"{sx(i):.1f},{sy(v):.1f}" for i, v in enumerate(vals))
        p.raw(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.4"{dash}/>', step=step)
    p.text(x0 + w - 12, sy(0.926) - 7, "defended, FGSM", 11.5, RED, "bold", anchor="end", step=step)
    p.text(sx(1) + 6, sy(0.80), "plain, FGSM", 11.5, BLUE, "bold", anchor="start", step=step)
    p.text(sx(3) + 6, sy(0.30), "defended, adaptive", 11.5, GREEN, "bold", anchor="start", step=step)


def draw(name):
    p = Fig(1180, 610, LABELS[name], DESC + DESC6[name])
    w, xs = 370, [18, 405, 792]
    card(p, xs[0], 20, w, 250, C1, "code", "FGSM: one step",
         ["x' = clip(x + eps * sign(grad J))", "Goodfellow, Shlens, Szegedy (2014)", "One step of size eps in every",
          "feature (an L-infinity budget)", "sign(0) = 0: no gradient, no move", "*A cheap baseline, a weak attack"], 1)
    card(p, xs[1], 20, w, 250, C2, "warning", "A flat curve is a red flag", [], 2)
    chart(p, xs[1] + 8, 82, w - 16, 175, 2)
    p.arrow([(xs[0] + w, 130 + DY), (xs[1], 130 + DY)], color=C2, step=2)
    card(p, xs[2], 20, w, 250, C1, "search", "Why it stays flat",
         ["The output saturates: p = 1 exactly,", "so the loss gradient is 0", "Rounded inputs: derivative 0",
          "FGSM moved 0 of 5,000 points", "", "*Masked gradients, not robustness"], 3)
    p.arrow([(xs[1] + w, 130 + DY), (xs[2], 130 + DY)], color=C1, step=3)
    card(p, xs[2], 300, w, 250, C2, "cross", "What does not help",
         ["A smaller budget: still 0.926", "A test set ten times larger:", "0.926 ± 0.007, not 0.922 ± 0.024",
          "More precision on the same", "wrong number", "*Same weak attack, same answer"], 4)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=C2, step=4)
    card(p, xs[1], 300, w, 250, C3, "check", "What does help",
         ["Iterative attacks beat one step", "An unbounded budget reaches 0%", "Adaptive: margin loss on logits,",
          "BPDA through the rounding", "Defended model: 0.926 to 0.000", "*Adaptive attacks plus AutoAttack"], 5)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=C3, step=5)
    if name == "ch17_grad_masking":
        card(p, xs[0], 300, w, 250, C1, "gear", "Where masks come from",
             ["Single-step adversarial training", "can learn to mask (Tramer, 2018)", "and overfit catastrophically",
              "(Wong, Rice, and Kolter, 2020)", "Preprocessing and randomness too", "*Evaluate with the attack you fear"], 6)
    else:
        card(p, xs[0], 300, w, 250, C1, "robot", "The same lesson for LLMs",
             ["A fixed jailbreak list is the FGSM", "of guardrail testing", "Adaptive attacks beat 12 defenses,",
              "most above 90 percent success", "(Nasr, Carlini, and others, 2025)", "*Test with attackers who adapt"], 6)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=C1, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")
