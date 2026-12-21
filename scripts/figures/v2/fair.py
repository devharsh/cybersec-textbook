import os
"""FAIR (Factor Analysis of Information Risk): the factors, forms of loss, and a simulation; FAIR-AIR for Bedrock.
One figure for the textbook, one for the Bedrock book. Facts come from the FAIR Standard v3.0 and the demos."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from proxy_bias import card
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"ch05_fair": "FAIR step by step: frequency, susceptibility, loss magnitude, and a simulated year",
          "bk_fair_air": "FAIR-AIR for a Bedrock application: one loss scenario, simulated, and controls compared"}
DESC = {
    "ch05_fair": (
        "Six numbered cards. Step 1, risk in FAIR, the probable frequency and probable magnitude of future loss, derived "
        "from loss event frequency and loss magnitude, per the FAIR Standard version 3.0 of 2025. Step 2, threat event "
        "frequency, derived from contact frequency and probability of action, how often a threat agent acts against the "
        "asset. Step 3, susceptibility, the probability that a threat event becomes a loss event, derived from threat "
        "capability against resistance strength, which Open FAIR calls vulnerability. Step 4, loss event frequency, "
        "derived from threat event frequency and susceptibility, with the demo drawing each from a range every simulated "
        "year. Step 5, loss magnitude, primary loss plus secondary loss from secondary loss event frequency and magnitude, "
        "across six forms of loss, productivity, response, replacement, fines and judgments, reputation, and competitive "
        "advantage. Step 6, simulate and decide, where the demo's mean annual loss is 362,495 dollars with a 95th "
        "percentile of 1.68 million, and a control lowers the mean by 215,119 dollars a year, more than its 150,000 dollar cost."),
    "bk_fair_air": (
        "Six numbered cards. Step 1, five generative AI vectors from the FAIR-AIR playbook, shadow generative AI, creating "
        "your own foundation model, hosting on LLMs, managed LLMs, and active cyber attack, where Bedrock is a managed "
        "LLM. Step 2, a loss scenario with an asset, a threat, and an effect, here injected pages that make a support "
        "assistant reveal other customers' orders. Step 3, how often, as threat events times susceptibility give loss "
        "event frequency, using ranges rather than single numbers. Step 4, how much, with primary loss from response cost "
        "and records and a 25 percent chance of secondary loss from regulators and lost customers. Step 5, simulate, where "
        "10,000 years per option give a mean of 518,350 dollars a year and a 95th percentile of 1.48 million with no "
        "extra control. Step 6, compare controls, where a Guardrails prompt attack filter lowers the mean to 226,527 "
        "dollars and adding a per-user data scope lowers it to 157,479 dollars."),
}
CARDS = {
    "ch05_fair": [
        (BLUE, "document", "Risk in FAIR", ["Probable frequency and", "probable magnitude of",
         "future loss, derived from", "LEF and LM", "", "*FAIR Standard v3.0, 2025"]),
        (RED, "attacker", "Threat event frequency", ["From contact frequency and", "probability of action: how",
         "often a threat agent acts", "against the asset", "", "*TEF"]),
        (RED, "warning", "Susceptibility", ["Probability a threat event", "becomes a loss event, from",
         "threat capability against", "resistance strength", "", "*Open FAIR: Vulnerability"]),
        (BLUE, "clock", "Loss event frequency", ["Derived from TEF and", "susceptibility; the demo",
         "draws each from a range", "every simulated year", "", "*LEF"]),
        (RED, "document", "Loss magnitude", ["Primary plus secondary loss", "(SLEF and SLM); six forms:",
         "productivity, response,", "replacement, fines, reputation,", "competitive advantage", "*LM"]),
        (GREEN, "checklist", "Simulate and decide", ["Demo: mean $362,495 a year,", "95th percentile $1.68M; a",
         "control saves $215,119 a", "year for a $150,000 cost", "", "*Read the tail too"]),
    ],
    "bk_fair_air": [
        (BLUE, "search", "Five GenAI vectors", ["FAIR-AIR: shadow GenAI, your", "own foundation model, hosting",
         "on LLMs, managed LLMs,", "active cyber attack", "", "*Bedrock: a managed LLM"]),
        (BLUE, "document", "A loss scenario", ["Asset, threat, effect:", "injected pages make the",
         "support assistant reveal", "other customers' orders", "", "*Start every analysis here"]),
        (RED, "attacker", "How often", ["Threat events times", "susceptibility give loss",
         "event frequency; use", "ranges, not single numbers", "", "*LEF"]),
        (RED, "warning", "How much", ["Primary: response cost and", "per-record cost; secondary:",
         "25% chance of regulators", "and lost customers", "", "*LM"]),
        (BLUE, "clock", "Simulate", ["10,000 years per option;", "no extra control: mean",
         "$518,350 a year, 95th", "percentile $1.48M", "", "*Ranges in, distribution out"]),
        (GREEN, "shield", "Compare controls", ["Guardrails filter: mean", "$226,527; plus a per-user",
         "data scope: $157,479", "", "", "*Fund what moves the loss"]),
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
