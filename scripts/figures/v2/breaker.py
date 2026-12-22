import os
"""Circuit breakers against retry storms, and one safe state for breakers and kill switches.
One figure for the textbook, one for the Bedrock book. Results come from the demos."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from proxy_bias import card
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
DY = 36
LABELS = {"ch10_circuit_breaker": "Circuit breakers versus retries and bigger servers: stop calling a failing dependency",
          "bk_circuit_breaker": "A circuit breaker around a Bedrock agent's tool: fail fast, trial, close, one safe state"}
DESC = {
    "ch10_circuit_breaker": (
        "Six numbered cards. Step 1, a dependency slows, as its capacity falls from 100 to 20 calls a second from t=10 to "
        "t=30 while 80 new calls a second keep arriving. Step 2, retries add load, as three retries per failure send 24,240 "
        "calls, succeed on 800, and never recover within 60 seconds, a metastable failure. Step 3, bigger is not enough, "
        "as twice the capacity with the same retries still has not recovered after 60 seconds, and longer timeouts hold "
        "work open. Step 4, the circuit breaker opens when more than half of calls fail, fails fast, then half-opens with "
        "trial calls after a cool-down. Step 5, recovery, as the breaker sends 3,232 calls and is healthy again at t=33, "
        "and with a breaker the retries no longer amplify. Step 6, one safe state, as the breaker and the kill switch "
        "should land in the same tested fallback so responders know what to expect, tested in game days."),
    "bk_circuit_breaker": (
        "Six numbered cards. Step 1, an action group's tool, an inventory tool behind a Bedrock agent, is throttled from "
        "t=4 to t=24. Step 2, without a breaker every request waits on the failing tool and adds retries to its load. Step "
        "3, the breaker opens after 3 failures and fails fast with a fallback answer for 10 seconds. Step 4, the half-open "
        "trial at t=18 fails, so it opens again, and the trial at t=28 succeeds, so it closes. Step 5, fewer calls, as 12 "
        "of 20 requests reached the tool and the rest got the fallback at once. Step 6, the same safe state, as the "
        "breaker's fallback and the kill switch's fallback should be one tested answer."),
}
CARDS = {
    "ch10_circuit_breaker": [
        (BLUE, "server", "A dependency slows", ["Capacity falls from 100 to", "20 calls a second for 20 s;",
         "80 new calls a second keep", "arriving", "", "*t=10 to t=30"]),
        (RED, "warning", "Retries add load", ["3 retries per failure: 24,240", "calls sent, 800 succeeded,",
         "never healthy again in 60 s", "", "", "*A metastable failure"]),
        (RED, "clock", "Bigger is not enough", ["Twice the capacity, same", "retries: still not healthy",
         "after 60 s; longer timeouts", "hold work open", "", "*Load outgrows capacity"]),
        (BLUE, "eye", "Circuit breaker", ["Opens when over half of", "calls fail, fails fast, then",
         "half-opens with trial calls", "after a cool-down", "", "*Closed, open, half-open"]),
        (GREEN, "shield", "Recovery", ["3,232 calls sent, healthy", "again at t=33; with a",
         "breaker, retries no longer", "amplify", "", "*Stop calling, let it heal"]),
        (GREEN, "checklist", "One safe state", ["Breaker and kill switch", "should land in the same",
         "tested fallback so responders", "know what to expect", "", "*Test it in game days"]),
    ],
    "bk_circuit_breaker": [
        (BLUE, "server", "An action group's tool", ["An inventory tool behind a", "Bedrock agent is throttled",
         "from t=4 to t=24", "", "", "*ThrottlingException"]),
        (RED, "warning", "Without a breaker", ["Every request waits on the", "failing tool and adds",
         "retries to its load", "", "", "*Retries add load"]),
        (BLUE, "eye", "Breaker opens", ["After 3 failures it fails", "fast with a fallback answer",
         "for 10 seconds", "", "", "*Stop calling"]),
        (BLUE, "clock", "Half-open trial", ["t=18 trial fails, so it", "opens again; t=28 trial",
         "succeeds and it closes", "", "", "*Let it recover"]),
        (GREEN, "shield", "Fewer calls", ["12 of 20 requests reached", "the tool; the rest got the",
         "fallback at once", "", "", "*Fail fast, answer honestly"]),
        (GREEN, "checklist", "Same safe state", ["The breaker's fallback and", "the kill switch's fallback",
         "should be one tested", "answer", "", "*Responders know what to expect"]),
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
