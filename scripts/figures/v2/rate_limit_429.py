"""How a rate limiter answers with HTTP 429, what the client does next, and why the key the limiter counts decides
whom it stops. Cybersecurity book, Chapter 10 (ch10)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")


def draw(name="ch10_rate_limit"):
    p = Fig(1180, 540, "Rate limiting: a token bucket, a 429 with Retry-After, and the choice of what to count",
            "Step 1, a client sends a request with API key A. Step 2, a rate limiter at the gateway keeps a token bucket "
            "for that key that holds up to 10 tokens and refills 10 a minute; each request takes one token. Step 3, if a "
            "token is left the request reaches the API server and the response reports the quota that remains; if the "
            "bucket is empty the gateway answers 429 Too Many Requests with Retry-After: 30. Step 4, the client waits "
            "at least the Retry-After time, otherwise a random time up to a cap that doubles after each failure, and "
            "stops after a few tries. Step 5, counting by IP address misses 600 guesses spread over 200 proxy addresses "
            "and blocks most requests from 40 coworkers who share one NAT address, while counting by account or API key "
            "does the reverse.")
    Y0 = 54
    # 1 client
    p.rect(18, Y0, 230, 210, "#eef5fc", BLUE, 2, rx=14, step=1)
    p.icon("user-laptop", 133, Y0 + 72, 78, step=1)
    p.text(133, Y0 + 142, "Client, API key A", 14.5, INK, "bold", step=1)
    p.text(133, Y0 + 166, "GET /api/orders", 13, MUTED, step=1)
    p.text(133, Y0 + 186, "many times a minute", 12.5, MUTED, step=1)
    p.badge(1, 228, Y0 + 20, step=1, color=BLUE)
    p.arrow([(250, Y0 + 105), (282, Y0 + 105)], color=INK, step=2, width=2.2)
    # 2 token bucket
    p.rect(284, Y0, 330, 210, "#ffffff", ORANGE, 2, rx=14, step=2)
    p.text(449, Y0 + 30, "Rate limiter at the gateway", 14.5, INK, "bold", step=2)
    p.text(449, Y0 + 50, "one token bucket per API key", 12.5, MUTED, step=2)
    bx, by = 322, Y0 + 70
    p.raw(f'<path d="M{bx} {by} L{bx + 14} {by + 118} L{bx + 106} {by + 118} L{bx + 120} {by}" fill="#fff4e8" '
          f'stroke="{ORANGE}" stroke-width="2.4" stroke-linejoin="round"/>', step=2)
    for k in range(7):
        cx = bx + 30 + (k % 4) * 21 + (10 if k >= 4 else 0)
        cy = by + 100 - (k // 4) * 22
        p.circle(cx, cy, 9, fill="#f2b366", stroke=ORANGE, width=1.5, step=2)
    p.text(470, by + 22, "refill: 10 a minute", 12.5, ORANGE, "bold", anchor="start", step=2)
    p.text(470, by + 46, "holds up to 10 tokens", 12.5, INK, anchor="start", step=2)
    p.text(470, by + 70, "each request takes 1", 12.5, INK, anchor="start", step=2)
    p.text(470, by + 94, "empty bucket: refuse", 12.5, RED, "bold", anchor="start", step=2)
    p.badge(2, 594, Y0 + 20, step=2, color=ORANGE)
    # 3 outcomes
    p.rect(648, Y0, 514, 210, "#f7f9fb", PURPLE, 2, rx=14, step=3)
    p.badge(3, 1142, Y0 + 20, step=3, color=PURPLE)
    p.arrow([(616, Y0 + 80), (648, Y0 + 58)], color=GREEN, step=3, width=2.2)
    p.arrow([(616, Y0 + 130), (648, Y0 + 152)], color=RED, step=3, width=2.2)
    p.icon("server", 694, Y0 + 58, 44, step=3)
    p.text(724, Y0 + 46, "Token left: 200 OK", 14, GREEN, "bold", anchor="start", step=3)
    p.text(724, Y0 + 68, "RateLimit: default;a=6;w=24", 12.5, MUTED, anchor="start", step=3)
    p.text(724, Y0 + 88, "a = available, w = window in seconds (draft field)", 12, MUTED, anchor="start", step=3)
    p.icon("hourglass", 694, Y0 + 152, 44, step=3)
    p.text(724, Y0 + 140, "Bucket empty: 429 Too Many Requests", 14, RED, "bold", anchor="start", step=3)
    p.text(724, Y0 + 162, "Retry-After: 30", 12.5, MUTED, anchor="start", step=3)
    p.text(724, Y0 + 182, "RFC 6585; the server pays for every refusal too", 12, MUTED, anchor="start", step=3)
    # 4 client backoff
    zy = 290
    p.rect(18, zy, 560, 228, "#eef5fc", BLUE, 2, rx=14, step=4)
    p.badge(4, 558, zy + 20, step=4, color=BLUE)
    p.icon("clock", 58, zy + 42, 40, step=4)
    p.text(88, zy + 38, "The client waits, then retries", 14.5, INK, "bold", anchor="start", step=4)
    p.text(88, zy + 58, "Retry-After first; else full jitter, a random wait up to a cap", 12.5, MUTED, anchor="start", step=4)
    caps = [1, 2, 4, 8, 16]
    waits = [0.6, 1.3, 2.9, 3.4, 11.7]
    x0, base = 56, zy + 196
    for n, (c, w_) in enumerate(zip(caps, waits)):
        x = x0 + n * 80
        h = c * 7.2
        p.rect(x, base - h, 50, h, "#dbe7f5", BLUE, 1.2, rx=3, step=4)
        p.circle(x + 25, base - w_ * 7.2, 6, fill=ORANGE, stroke="#fff", width=1.5, step=4)
        p.text(x + 25, base + 18, f"cap {c} s", 12, INK, anchor="middle", step=4)
    p.text(560, zy + 100, "dot = the random", 12, ORANGE, "bold", anchor="end", step=4)
    p.text(560, zy + 116, "wait actually used", 12, ORANGE, "bold", anchor="end", step=4)
    p.text(560, zy + 146, "give up after", 12, INK, anchor="end", step=4)
    p.text(560, zy + 162, "a few tries", 12, INK, anchor="end", step=4)
    # 5 what to count
    p.rect(596, zy, 566, 228, "#ffffff", RED, 2, rx=14, step=5)
    p.badge(5, 1142, zy + 20, step=5, color=RED)
    p.text(620, zy + 32, "What the limiter counts decides whom it stops", 14.5, INK, "bold", anchor="start", step=5)
    rows = [("warning", "Count per IP address", RED,
             ["misses all 600 guesses at one account, sent", "from 200 proxy addresses, 3 each, and blocks",
              "most requests from 40 coworkers on one NAT"]),
            ("shield", "Count per account or API key", GREEN,
             ["stops 581 of the 600 guesses at one account;", "the coworkers never notice; keep a high",
              "per-IP ceiling as coarse flood control"])]
    for k, (ic, head, col, lines) in enumerate(rows):
        y = zy + 62 + k * 82
        p.icon(ic, 640, y + 20, 40, step=5)
        p.text(672, y + 8, head, 14, col, "bold", anchor="start", step=5)
        for j, t in enumerate(lines):
            p.text(672, y + 28 + j * 17, t, 12.5, MUTED, anchor="start", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    draw()
    print("ok")
