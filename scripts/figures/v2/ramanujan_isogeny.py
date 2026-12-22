import os
"""Ramanujan graphs in cryptography: a real supersingular isogeny graph, what the name promises, and what happened to
    the
systems built on such graphs. ch02 and bk variants. The graph is computed for p = 421 by the Chapter 2 demo code."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import lines, panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch02_ramanujan_isogeny": "Ramanujan graphs in cryptography: a good place to walk, and what was built on it",
    "bk_sike_lesson": "What the SIKE break teaches a Bedrock application",
}
POS = [[1.0, 0.658], [0.039, 0.382], [0.123, 0.45], [0.168, 0.123], [0.303, 0.222], [0.301, 0.128], [0.417, 0.29],
    [0.0, 0.551], [0.04, 0.65], [0.578, 0.565], [0.511, 0.45], [0.63, 0.357], [0.512, 0.22], [0.528, 0.91], [0.503,
    1.0], [0.25, 0.308], [0.235, 0.728], [0.216, 0.62], [0.214, 0.523], [0.325, 0.891], [0.128, 0.647], [0.645,
    0.086], [0.758, 0.06], [0.781, 0.343], [0.919, 0.269], [0.509, 0.036], [0.402, 0.0], [0.899, 0.541], [0.832,
    0.64], [0.678, 0.719], [0.665, 0.854], [0.714, 0.208], [0.819, 0.24], [0.478, 0.765], [0.456, 0.635]]
EDGES = [[0, 27], [0, 28], [1, 3], [1, 7], [1, 20], [2, 4], [2, 8], [2, 20], [3, 5], [3, 26], [4, 6], [4, 25], [5,
    12], [5, 15], [6, 11], [6, 15], [7, 8], [7, 17], [8, 16], [9, 10], [9, 11], [9, 33], [10, 12], [10, 34], [11, 32],
    [12, 31], [13, 14], [13, 19], [13, 29], [14, 19], [14, 30], [15, 18], [16, 18], [16, 33], [17, 18], [17, 34], [19,
    20], [21, 22], [21, 23], [21, 26], [22, 24], [22, 25], [23, 28], [23, 31], [24, 27], [24, 32], [25, 26], [27, 29],
    [28, 30], [29, 34], [30, 33], [31, 32]]
WALK = [0, 28, 23, 31, 32, 11, 9]


def graph(p, x, y, w, h, n):
    at = [(x + a * w, y + b * h) for a, b in POS]
    for i, j in EDGES:
        p.poly([at[i], at[j]], stroke="#b8c2cc", width=1.4, step=n)
    p.poly([at[i] for i in WALK], stroke=BLUE, width=4, step=n)
    for i, (a, b) in enumerate(at):
        on = i in WALK
        c = GREEN if i == WALK[0] else RED if i == WALK[-1] else BLUE if on else "#7b8794"
        p.circle(a, b, 8 if i in (WALK[0], WALK[-1]) else 5.5, fill=c, stroke="#ffffff", width=1.5, step=n)
    return at


def ch02(name):
    alt = ("Six numbered panels. Step 1, a real supersingular isogeny graph for p = 421, 35 curves with three neighbors "
           "each, and a highlighted walk of six steps from a start curve to an end curve. Step 2, Ramanujan means the "
           "best mixing a graph of this degree can have, 56 steps against 24,745 for a ring of the same size, and fast "
           "mixing is not hardness. Step 3, two hash functions from 2006, the one on LPS graphs broken in 2008 and the "
           "one on supersingular isogeny graphs with no efficient attack known. Step 4, SIDH and SIKE, broken in July "
           "2022 through the extra points they publish. Step 5, SQIsign, in the third NIST signature round, with larger "
           "parameters since September 2026. Step 6, what to use now, ML-KEM, ML-DSA, and SLH-DSA.")
    p = Fig(1180, 672, LABELS[name], alt)
    panel(p, 14, 48, 470, 342, "A walk on a real isogeny graph", BLUE, "#f7f9fc", 1)
    graph(p, 40, 92, 418, 222, 1)
    lines(p, 30, 342, ["35 supersingular curves for p = 421, three neighbors each",
                       "*Message bits pick the turns; the end point (red) is the hash"], 1, gap=22)
    panel(p, 498, 48, 326, 342, "What Ramanujan promises", GREEN, "#f1f8f1", 2)
    lines(p, 514, 104, ["The best mixing a graph with this", "many neighbors can have"], 2)
    p.text(514, 164, "Steps until a walk looks random, 280 nodes", 12.5, INK, anchor="start", step=2)
    p.rect(514, 176, 6, 24, GREEN, GREEN, 1, rx=2, step=2)
    p.text(530, 193, "isogeny graph: 56", 13, INK, "bold", anchor="start", step=2)
    p.rect(514, 212, 294, 24, "#c9ced4", "#7b8794", 1, rx=2, step=2)
    p.text(524, 229, "ring: 24,745", 13, INK, "bold", anchor="start", step=2)
    lines(p, 514, 276, ["Named for a conjecture of Ramanujan", "used in the proof; he did not", "study these graphs", "",
                        "*Fast mixing is not hardness"], 2, gap=21)
    panel(p, 838, 48, 328, 342, "Two hash functions, 2006", ORANGE, "#fdf7ef", 3)
    p.icon("cross", 876, 128, 44, step=3)
    lines(p, 910, 110, ["LPS graphs: Ramanujan too", "Collisions found in 2008,", "preimages the same year"], 3, gap=20)
    p.icon("lock", 876, 236, 46, step=3)
    lines(p, 910, 208, ["Supersingular isogeny graphs:", "no efficient attack known,", "but the hash was never", "standardized"], 3, gap=20)
    lines(p, 854, 330, ["Same mixing, different algebra", "*The algebra decides the security"], 3, gap=21)
    panel(p, 14, 404, 376, 254, "SIDH and SIKE, 2011 to 2022", RED, "#fdf3f2", 4)
    p.icon("cross", 56, 482, 48, step=4)
    lines(p, 94, 460, ["Two secret walks agree on a key", "Each side also published extra points", "to make the walks fit together"],
          4, gap=20)
    lines(p, 30, 546, ["July 2022: those points give the key away", "Ten minutes on one core, no quantum computer",
                       "SIKE had just reached NIST round 4", "*The path problem itself did not fall"], 4, gap=22)
    panel(p, 402, 404, 376, 254, "SQIsign, a signature candidate", PURPLE, "#f6f2fb", 5)
    p.icon("certificate", 444, 482, 50, step=5)
    lines(p, 484, 460, ["Built without the points that broke SIKE", "May 2026: NIST round 3, the only", "isogeny scheme left"],
          5, gap=20)
    lines(p, 418, 546, ["July 2026: a faster path attack,", "from about p^(1/2) to p^(1/3) steps",
                        "September 2026: signature 148 to 200 bytes", "*Still a candidate, not a standard"], 5, gap=22)
    panel(p, 790, 404, 376, 254, "What to use now", BLUE, "#f4f7fc", 6)
    p.icon("shield", 832, 482, 50, step=6)
    lines(p, 872, 460, ["Keys: ML-KEM", "Signatures: ML-DSA or SLH-DSA", "Pair a new key exchange with X25519"], 6, gap=20)
    lines(p, 806, 546, ["Do not deploy SIDH or SIKE", "Keep SQIsign for research and tests", "Be ready to swap algorithms",
                        "*A break in one family must not break all"], 6, gap=22)
    p.save(OUT + name)


def bk(name):
    alt = ("Five numbered panels around a timeline. Step 1, November 2019 and November 2020, AWS KMS offers TLS that "
           "combines elliptic-curve Diffie-Hellman with BIKE or SIKE, and later Kyber. Step 2, July 2022, SIKE is broken "
           "on one ordinary processor core. Step 3, a hybrid session key needs both secrets, so a recorded session "
           "stays closed when only the SIKE secret is known, until a quantum computer breaks the other half. Step 4, "
           "by January 2023 the AWS endpoints support only Kyber, which became ML-KEM. Step 5, for a Bedrock "
           "application today, use the hybrid X25519MLKEM768, keep clients current, and list every algorithm in use.")
    p = Fig(1180, 520, LABELS[name], alt)
    W = 372
    panel(p, 14, 48, W, 216, "AWS KMS tries it early, in hybrid form", BLUE, "#f4f7fc", 1)
    p.icon("cloud", 58, 142, 62, step=1)
    lines(p, 104, 104, ["November 2019: KMS endpoints offer", "elliptic-curve Diffie-Hellman", "plus BIKE or SIKE", "",
                        "November 2020: round 2 versions,", "and Kyber is added"], 1, gap=22)
    p.arrow([(386, 156), (404, 156)], color=INK, step=2)
    panel(p, 404, 48, W, 216, "SIKE falls", RED, "#fdf3f2", 2)
    p.icon("cross", 448, 142, 50, step=2)
    lines(p, 490, 104, ["July 30, 2022: a new attack recovers", "the secret key of the smallest set", "in ten minutes on one core", "",
                        "No quantum computer needed", "*Eleven years after the design"], 2, gap=22)
    p.arrow([(776, 156), (794, 156)], color=INK, step=3)
    panel(p, 794, 48, W, 216, "What the hybrid saved", GREEN, "#f1f8f1", 3)
    p.icon("key", 838, 142, 50, step=3)
    lines(p, 880, 104, ["The session key needs both secrets", "SIKE alone opens nothing", "",
                        "But the other half is the one a", "quantum computer breaks, so the", "*post-quantum protection is gone"], 3, gap=22)
    panel(p, 14, 280, 562, 224, "The endpoints move on", PURPLE, "#f6f2fb", 4)
    p.icon("server", 64, 378, 62, step=4)
    lines(p, 116, 340, ["July 2022: NIST picks Kyber, and the s2n-tls library", "drops SIKE to have fewer algorithms to maintain", "",
                        "By January 25, 2023: KMS, ACM, and Secrets Manager", "endpoints support only Kyber, now ML-KEM", "",
                        "*Old clients that asked for SIKE lost the hybrid"], 4, gap=21)
    panel(p, 592, 280, 574, 224, "Your Bedrock application today", BLUE, "#f4f7fc", 5)
    p.icon("checklist", 642, 378, 62, step=5)
    lines(p, 694, 340, ["Use the hybrid X25519MLKEM768 and check it in CloudTrail", "Update the SDK and TLS library on a schedule",
                        "List every algorithm your images and libraries name", "Treat SQIsign as a candidate: not in production", "",
                        "*Plan for the day one algorithm on the list falls"], 5, gap=23)
    p.save(OUT + name)


if __name__ == "__main__":
    ch02("ch02_ramanujan_isogeny"); bk("bk_sike_lesson"); print("ok")
