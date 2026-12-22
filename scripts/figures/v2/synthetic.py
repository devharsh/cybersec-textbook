import os
"""Synthetic training data for a Bedrock fine-tuning job: memorized records, vanished rare cases, and model collapse."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from proxy_bias import card
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"bk_synthetic": "Synthetic data for a Bedrock fine-tuning job: check privacy and quality, and avoid collapse"}
DESC = {
    "bk_synthetic": (
        "Six numbered cards. Step 1, synthetic training data, as a generator trained on real records produces new ones for "
        "a Bedrock fine-tuning job, and the result is not anonymous by default. Step 2, memorized records, as in the "
        "snippet 141 rows, 2.8 percent, are exact copies of real customers, found by a privacy check. Step 3, rare cases "
        "vanish, as fraud reports are 1.9 percent of real rows and 0.1 percent of synthetic rows, found by a quality check. "
        "Step 4, model collapse, as training on its own output takes distinct topics from 29 to 21 in five generations and "
        "rare topics never return. Step 5, what does not help, a file format, a vendor certificate, or a bigger set, none "
        "of which checks either risk. Step 6, checks before tuning, removing exact and near copies, comparing category "
        "shares, keeping real data in the mix, and labeling synthetic rows."),
}
CARDS = {
    "bk_synthetic": [
        (BLUE, "document", "Synthetic training data", ["A generator trained on real", "records produces new ones",
         "for a Bedrock fine-tuning", "job", "", "*Not anonymous by default"]),
        (RED, "warning", "Memorized records", ["Snippet: 141 rows (2.8%)", "are exact copies of real",
         "customers", "", "", "*The privacy check"]),
        (RED, "bug", "Rare cases vanish", ["Fraud reports: 1.9% of real", "rows, 0.1% of synthetic",
         "", "", "", "*The quality check"]),
        (RED, "clock", "Model collapse", ["Training on its own output:", "29 -> 21 distinct topics",
         "in five generations", "", "", "*Rare topics never return"]),
        (BLUE, "eye", "What does not help", ["A file format, a vendor", "certificate, or a bigger",
         "set checks neither risk", "", "", "*Measure instead"]),
        (GREEN, "shield", "Checks before tuning", ["Remove exact and near copies,", "compare category shares,",
         "keep real data in the mix,", "label synthetic rows", "", "*Lawful when labeled"]),
    ],
}


def draw(name):
    p = Fig(1180, 610, LABELS[name], DESC[name])
    w, xs = 370, [18, 405, 792]
    pos = [(xs[0], 20), (xs[1], 20), (xs[2], 20), (xs[2], 300), (xs[1], 300), (xs[0], 300)]
    for k, ((x, y), (c, ic, title, lines)) in enumerate(zip(pos, CARDS[name]), start=1):
        card(p, x, y, w, 250, c, ic, title, lines, k)
    cs = [c[0] for c in CARDS[name]]
    p.arrow([(xs[0] + w, 145 + DY), (xs[1], 145 + DY)], color=cs[1], step=2)
    p.arrow([(xs[1] + w, 145 + DY), (xs[2], 145 + DY)], color=cs[2], step=3)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=cs[3], step=4)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=cs[4], step=5)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=cs[5], step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")
