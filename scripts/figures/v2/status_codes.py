"""How a server decides between 401, 403, 404, and 200, and what defenders watch in the status codes.
Cybersecurity book, Chapter 10 (ch10)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")


def draw(name="ch10_status_codes"):
    p = Fig(1180, 540, "Reading a status code: who you are, what you may do, and whether it exists",
            "Step 1, a request arrives and the server checks authentication; without valid credentials it answers "
            "401 Unauthorized with a WWW-Authenticate challenge. Step 2, an authenticated request is checked against "
            "the access policy; a refusal is 403 Forbidden, or 404 Not Found when the server hides whether the "
            "resource exists. Step 3, an allowed request for a missing resource gets 404. Step 4, an allowed request "
            "for an existing resource gets 200 OK, whose content depends on the method and which shared caches may "
            "store unless told not to. Step 5 lists what defenders watch: bursts of 401 and 403 from one client, a "
            "403 that becomes a 200 for the same path, and 200 responses whose body is an error.")
    Y0 = 60
    # request
    p.icon("user-laptop", 70, Y0 + 52, 66, step=1)
    p.text(70, Y0 + 108, "GET /reports/q3", 13, INK, "bold", step=1)
    p.text(70, Y0 + 126, "Cookie: session=...", 12, MUTED, step=1)
    # decision boxes
    dec = [(170, "Valid credentials?", "authentication", BLUE, 1),
           (430, "Allowed by policy?", "authorization", PURPLE, 2),
           (690, "Resource exists?", "lookup", ORANGE, 3)]
    for x, q, sub, col, st in dec:
        p.rect(x, Y0 + 20, 220, 76, "#ffffff", col, 2, rx=12, step=st)
        p.badge(st, x + 200, Y0 + 20, step=st, color=col)
        p.text(x + 110, Y0 + 54, q, 14, INK, "bold", step=st)
        p.text(x + 110, Y0 + 76, sub, 12, MUTED, step=st)
    p.arrow([(112, Y0 + 58), (168, Y0 + 58)], color=INK, step=1, width=2.2)
    p.arrow([(392, Y0 + 58), (428, Y0 + 58)], color=GREEN, step=2, width=2.2)
    p.text(410, Y0 + 48, "yes", 11.5, GREEN, "bold", step=2)
    p.arrow([(652, Y0 + 58), (688, Y0 + 58)], color=GREEN, step=3, width=2.2)
    p.text(670, Y0 + 48, "yes", 11.5, GREEN, "bold", step=3)
    p.arrow([(912, Y0 + 58), (948, Y0 + 58)], color=GREEN, step=4, width=2.2)
    p.text(930, Y0 + 48, "yes", 11.5, GREEN, "bold", step=4)
    # 200 box
    p.rect(950, Y0 + 6, 212, 104, "#edf7ee", GREEN, 2, rx=12, step=4)
    p.badge(4, 1142, Y0 + 6, step=4, color=GREEN)
    p.text(1056, Y0 + 36, "200 OK", 18, GREEN, "bold", step=4)
    p.text(1056, Y0 + 60, "content depends on method", 12, INK, step=4)
    p.text(1056, Y0 + 78, "heuristically cacheable:", 12, INK, step=4)
    p.text(1056, Y0 + 96, "Cache-Control: no-store", 12, INK, "bold", step=4)
    # outcomes below
    outs = [(170, "401 Unauthorized", ["missing or bad credentials;", "server must send", "WWW-Authenticate"], BLUE, "lock", 1),
            (430, "403 Forbidden", ["understood, refused; do not", "resend the same credentials;", "or 404 to hide existence"], PURPLE, "cross", 2),
            (690, "404 Not Found", ["nothing there, or the", "server prefers not to say", "(GitHub private repos)"], ORANGE, "search", 3)]
    for x, head, lines, col, ic, st in outs:
        p.arrow([(x + 110, Y0 + 98), (x + 110, Y0 + 148)], color=RED, step=st, width=2.2)
        p.text(x + 120, Y0 + 128, "no", 11.5, RED, "bold", anchor="start", step=st)
        p.rect(x, Y0 + 150, 220, 128, "#f7f9fb", col, 1.6, rx=12, step=st)
        p.icon(ic, x + 28, Y0 + 180, 32, step=st)
        p.text(x + 52, Y0 + 184, head, 14, col, "bold", anchor="start", step=st)
        for j, t in enumerate(lines):
            p.text(x + 16, Y0 + 214 + j * 20, t, 12, INK, anchor="start", step=st)
    p.rect(950, Y0 + 150, 212, 128, "#fff7ef", ORANGE, 1.6, rx=12, step=4)
    p.icon("warning", 978, Y0 + 180, 32, step=4)
    p.text(1002, Y0 + 184, "Soft errors", 14, ORANGE, "bold", anchor="start", step=4)
    for j, t in enumerate(["a 200 whose body says", "error or not found fools", "monitors that count codes"]):
        p.text(966, Y0 + 214 + j * 20, t, 12, INK, anchor="start", step=4)
    p.arrow([(1056, Y0 + 112), (1056, Y0 + 148)], color=ORANGE, step=4, width=2)
    # 5 defenders
    zy = 370
    p.rect(18, zy, 1144, 150, "#eef5fc", BLUE, 2, rx=14, step=5)
    p.badge(5, 1142, zy + 20, step=5, color=BLUE)
    p.icon("eye", 56, zy + 44, 42, step=5)
    p.text(90, zy + 40, "What defenders chart from the access log", 15, BLUE, "bold", anchor="start", step=5)
    watch = [("A burst of 401s from one client", "credential guessing or stuffing"),
             ("Many 403s for variants of one path", "someone probing the access policy"),
             ("A 403, then a 200, same client and path", "a probe found a bypass: investigate first"),
             ("Mixed 403 and 404 for private items", "the policy leaks which resources exist")]
    for k, (a, b) in enumerate(watch):
        col_x = 56 + (k % 2) * 560
        y = zy + 78 + (k // 2) * 44
        p.text(col_x, y, a, 13, INK, "bold", anchor="start", step=5)
        p.text(col_x, y + 19, b, 12.5, MUTED, anchor="start", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    draw()
    print("ok")
