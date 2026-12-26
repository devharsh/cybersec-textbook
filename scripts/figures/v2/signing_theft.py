"""The Binance theft of October 29, 2026: the way in, the signing service, the delegation, and the repairs (ch11);
which stop action ends which authority of an agent application on AWS, and in what order (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {"ch11_signing_theft": "The Binance theft of October 29, 2026: four months in, minutes out",
          "bk_stop_authority": "Which stop ends which authority of an agent application"}


def ch11(name):
    alt = ("Four numbered panels. Step 1, the way in as Binance reported it on November 3: in June a tampered installer on an "
           "engineer's computer, found and replaced; in September a fake job interview whose test ran malware on another engineer's "
           "computer; on October 20 an internal AI tool gave control of two more computers and a deployment token; on October 29 a "
           "container of the intruder's own ran between 17:15 and 19:56 UTC. Step 2, that container used the wallet signing service "
           "without an approved request, and about 6.3 billion dollars left on ten blockchains; which checks the service made has "
           "not been published. Step 3, a delegation signed for one wallet at 20:20 stayed until it was cleared at 00:10, and the "
           "wallet was emptied seven times, although withdrawals were suspended. Step 4, six places where a defender can cut such a "
           "chain, namely the work computer, the internal AI tool, the deployment, the signing service, the hot wallet, and monitoring.")
    p = Fig(1180, 740, LABELS[name], alt)
    panel(p, 14, 48, 1152, 214, "The way in, as Binance reported it on November 3", BLUE, "#f4f7fc", 1)
    xs = (112, 330, 560, 800, 1048)
    for x, (ic, a, b, c) in zip(xs, (("laptop", "June", "tampered installer", "found and replaced"),
                                     ("videocall", "September", "fake job interview", "test ran malware"),
                                     ("robot", "October 20", "internal AI tool", "two more computers"),
                                     ("key", "October 20", "deployment token", "on engineer A's machine"),
                                     ("server", "October 29", "own container", "17:15 to 19:56 UTC"))):
        p.text(x, 100, a, 14, BLUE, "bold", step=1)
        p.icon(ic, x, 146, 66, b, c, step=1, label_size=14)
    for a, b in zip(xs[1:], xs[2:]):
        p.arrow([(a + 46, 142), (b - 46, 142)], step=1)

    panel(p, 14, 276, 566, 220, "The signing service took requests from outside the process", RED, "#fdf4f3", 2)
    p.icon("server", 90, 372, 66, "container", "no approved request", step=2, label_size=14)
    p.icon("key", 268, 372, 60, "signing service", "for the hot wallets", step=2, label_size=14)
    p.icon("nodes", 470, 372, 68, "10 blockchains", "about $6.3 billion", step=2, label_size=14)
    p.arrow([(134, 368), (226, 368)], color=RED, step=2)
    p.arrow([(310, 368), (424, 368)], color=RED, step=2)
    p.text(297, 480, "Which checks the service made has not been published", 13.5, INK, step=2)

    panel(p, 594, 276, 572, 220, "The delegation outlived the stop", ORANGE, "#fdf7ef", 3)
    x0, x1 = 622, 1138
    X = lambda m: x0 + (x1 - x0) * m / 245                       # minutes after 20:05 UTC
    p.arrow([(x0, 392), (x1 + 8, 392)], step=3)
    p.rect(X(15), 380, X(245) - X(15), 12, "#f3c892", ORANGE, 1.2, rx=2, step=3)
    for m in (18, 36, 54, 59, 99, 154, 231):
        p.circle(X(m), 392, 5, RED, "#ffffff", 1.2, step=3)
    p.text(X(15), 366, "20:20 delegated", 13, INK, "bold", anchor="start", step=3)
    p.text(X(245), 366, "00:10 cleared", 13, GREEN, "bold", anchor="end", step=3)
    p.text(x0, 418, "20:05", 13, INK, anchor="start", step=3)
    p.text(X(120), 418, "red dots: the wallet is emptied", 13, RED, "bold", step=3)
    p.text(880, 446, "Suspending withdrawals did not remove it", 13.5, INK, "bold", step=3)
    p.text(880, 468, "No single key could cancel it, so clearing took a special procedure", 13, INK, step=3)

    panel(p, 14, 510, 1152, 216, "Where a defender can cut such a chain", GREEN, "#f1f8f1", 4)
    rows = (("laptop", "Work computer", "Outside code runs only in a throwaway machine"),
            ("robot", "Internal AI tool", "Each user reaches only their own computer"),
            ("cloud", "Deployment", "Short-lived token, and a second person approves"),
            ("key", "Signing service", "Checks the approval, the message type, and a limit"),
            ("clock", "Hot wallet", "Holds little, and has a tested way to cancel"),
            ("camera", "Monitoring", "A new container next to the signer raises an alarm"))
    for k, (ic, a, b) in enumerate(rows):
        x, y = 28 + (k % 2) * 566, 552 + (k // 2) * 56
        p.rect(x, y, 558, 48, "#ffffff", GREEN, 1.4, rx=8, step=4)
        p.icon(ic, x + 28, y + 24, 32, step=4)
        p.text(x + 56, y + 30, a, 14, INK, "bold", anchor="start", step=4)
        p.text(x + 188, y + 30, b, 13.5, INK, anchor="start", step=4)
    p.save(OUT + name)


def bk(name):
    alt = ("Three numbered panels. Step 1, a table of four kinds of authority and four stop actions. A feature flag ends only the "
           "agent's own runs, a disabled sign-in ends only new role sessions, revoking sessions ends only the sessions already open, "
           "and revoking a KMS grant ends only that grant; in every other combination the authority still works. Step 2, the wrong "
           "order, in which sessions are revoked at minute 5 and the sign-in is disabled at minute 15, so a session opened at minute 6 is "
           "still valid at minute 30. Step 3, the right order, in which the sign-in is disabled at minute 5 and the sessions are revoked at "
           "minute 15, and nothing is left; then revoke the grants and check that calls fail.")
    p = Fig(1180, 640, LABELS[name], alt)
    panel(p, 14, 48, 1152, 316, "Four kinds of authority, and what ends each one", BLUE, "#f4f7fc", 1)
    cols = (("Feature flag off", 520), ("Sign-in disabled", 690), ("Sessions revoked", 858), ("KMS grant revoked", 1040))
    for t, x in cols:
        p.text(x, 100, t, 14, INK, "bold", step=1)
    rows = (("robot", "The agent's own runs", "checks the flag on each request", (1, 0, 0, 0)),
            ("user-laptop", "New role sessions", "opened by a stolen sign-in", (0, 1, 0, 0)),
            ("idcard", "Role sessions already open", "valid until they expire", (0, 0, 1, 0)),
            ("key", "KMS grant for another role", "no end date of its own", (0, 0, 0, 1)))
    for k, (ic, a, b, hit) in enumerate(rows):
        y = 114 + k * 60
        p.rect(28, y, 1124, 52, "#ffffff", BLUE, 1.3, rx=8, step=1)
        p.icon(ic, 58, y + 26, 36, step=1)
        p.text(90, y + 23, a, 14, INK, "bold", anchor="start", step=1)
        p.text(90, y + 42, b, 13, INK, anchor="start", step=1)
        for (t, x), h in zip(cols, hit):
            if h:
                p.icon("check", x, y + 26, 30, step=1)
            else:
                p.text(x, y + 31, "still works", 13.5, RED, step=1)

    def line(x, w, title, color, fill, n, marks, end, note):
        panel(p, x, 378, w, 248, title, color, fill, n)
        a, b = x + 40, x + w - 40
        T = lambda m: a + (b - a) * m / 30
        p.arrow([(a, 470), (b + 10, 470)], step=n)
        for m in (0, 10, 20, 30):
            p.text(T(m), 494, f"{m} min", 13, INK, step=n)
        for m, t, up in marks:
            p.circle(T(m), 470, 6, color, "#ffffff", 1.4, step=n)
            p.text(T(m), 452 if up else 440, t, 13.5, INK, "bold", anchor="start" if m < 3 else "middle", step=n)
        s, e = end
        p.rect(T(s), 510, T(e) - T(s), 26, "#fbd5cf" if e == 30 else "#d5ead6", color, 1.4, rx=6, step=n)
        p.text((T(s) + T(e)) / 2 if e == 30 else T(e) + 8, 528, note[0], 13.5, INK, "bold", anchor="middle" if e == 30 else "start", step=n)
        p.text(x + w / 2, 566, note[1], 13.5, INK, step=n)
        p.text(x + w / 2, 588, note[2], 13.5, color, "bold", step=n)

    line(14, 566, "Wrong order: revoke first, close the door later", RED, "#fdf4f3", 2,
         ((5, "sessions revoked", True), (15, "sign-in disabled", True)), (6, 30), ("a new session, opened at minute 6",
          "The deny rule covers only sessions opened before it", "The intruder is still inside"))
    line(600, 566, "Right order: close the door, then revoke", GREEN, "#f1f8f1", 3,
         ((5, "sign-in disabled", True), (15, "sessions revoked", True)), (0, 15), ("nothing left after minute 15",
          "No new session can open, and the old ones are denied", "Then revoke the grants and check that calls fail"))
    p.save(OUT + name)


if __name__ == "__main__":
    ch11("ch11_signing_theft")
    bk("bk_stop_authority")
