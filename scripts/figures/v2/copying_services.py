"""Copying services from Napster to the shadow libraries (ch18), Tor against BitTorrent (ch18), and lawful and unlawful
routes from a book to a model (bk)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import lines, panel
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {
    "ch18_copying_services": "Copying services: the designs, the test for liability, and the traffic",
    "ch18_tor_torrent": "Tor hides the sender, BitTorrent checks the pieces",
    "bk_book_routes": "Four routes from a book to a model, and what the record shows for each",
}


def services(name):
    alt = ("Four numbered panels. Step 1, a timeline from 1999 to 2026, services above and court decisions below. Step 2, three "
           "designs, a central index that fails with the index, a torrent site whose files stay with the peers, and one "
           "server that fails with the server. Step 3, a provider is liable when it induced the copying or when the service "
           "has no substantial lawful use, and knowledge alone is not enough. Step 4, visits to piracy sites in 2025.")
    p = Fig(1180, 770, LABELS[name], alt)
    panel(p, 14, 48, 1152, 214, "Services above the line, decisions below it", BLUE, "#f4f7fc", 1)
    x = lambda y: 70 + (y - 1999) * 39.2
    p.arrow([(40, 156), (1150, 156)], color=INK, step=1)
    for y, t, dy in ((1999, "Napster", 0), (2003, "The Pirate Bay", 0), (2004, "Google Books", 26), (2008, "Spotify, LibGen", 0),
                     (2011, "Sci-Hub", 26), (2022, "Anna's Archive", 0)):
        p.text(x(y), 112 + dy, f"{t}", 13.5, INK, "bold", step=1)
        p.rect(x(y) - 4, 152, 8, 8, BLUE, BLUE, 1, rx=4, step=1)
    for y, a, b, dy in ((2001, "2001 Napster", "liable", 0), (2005, "2005 Grokster", "inducement", 0), (2009, "2009 Pirate Bay", "convicted", 0),
                        (2015, "2015 Google Books", "fair use", 0), (2023.0, "2024 LibGen", "$30 million", 0), (2026, "2026 Cox", "intent needed", 0)):
        p.text(x(y) + (0 if y < 2026 else -22), 186, a, 13, RED if b != "fair use" else GREEN, "bold", step=1)
        p.text(x(y) + (0 if y < 2026 else -22), 206, b, 13, INK, step=1)
    p.text(590, 242, "Seven years passed between the Napster decision and the launch of Spotify, a licensed service", 13.5, INK, step=1)
    # 2 designs
    panel(p, 14, 276, 1152, 228, "Three designs, and the part each one cannot lose", PURPLE, "#f6f2fb", 2)
    for k, (t, kind, r1, r2, c) in enumerate((("Central index, files on users' PCs", "nap", "Turn off the index: 0% of files", "Napster ended this way", RED),
                                              ("Torrent site, files on peers", "tor", "Turn off the site: saved links still work", "Convictions did not end it", GREEN),
                                              ("One operator stores the files", "srv", "Lose the servers: 0% of files", "Anna's Archive, by its own account", RED))):
        x0 = 30 + k * 380
        p.rect(x0, 318, 360, 172, "#ffffff", PURPLE, 1.4, rx=8, step=2)
        p.text(x0 + 180, 340, t, 14, INK, "bold", step=2)
        if kind == "nap":
            p.icon("server", x0 + 180, 390, 50, step=2)
            for dx in (-120, 120): p.icon("laptop", x0 + 180 + dx, 390, 46, step=2)
            p.arrow([(x0 + 88, 390), (x0 + 152, 390)], color=INK, step=2); p.arrow([(x0 + 272, 390), (x0 + 208, 390)], color=INK, step=2)
        elif kind == "tor":
            p.icon("browser", x0 + 60, 390, 46, step=2)
            for dx in (160, 235, 310): p.icon("laptop", x0 + dx, 390, 44, step=2)
            for dx in (185, 260): p.rect(x0 + dx, 389, 25, 2.2, INK, INK, 0, rx=1, step=2)
            p.arrow([(x0 + 88, 390), (x0 + 132, 390)], color=INK, step=2)
        else:
            p.icon("laptop", x0 + 90, 390, 46, step=2); p.icon("server", x0 + 260, 390, 54, step=2)
            p.arrow([(x0 + 122, 390), (x0 + 230, 390)], color=INK, step=2)
        p.text(x0 + 180, 448, r1, 13.5, c, "bold", step=2)
        p.text(x0 + 180, 472, r2, 13.5, INK, step=2)
    # 3 test
    panel(p, 14, 518, 566, 238, "Is the provider liable for its users? Cox v. Sony, 2026", ORANGE, "#fdf7ef", 3)
    for k, (q, a, c) in enumerate((("Did it induce the copying?", "liable", RED), ("Does the service lack a substantial lawful use?", "liable", RED),
                                   ("Did it only know, and keep serving?", "not liable", GREEN), ("Did it copy the works itself?", "a different claim", INK))):
        y = 562 + k * 46
        p.rect(30, y, 366, 34, "#ffffff", ORANGE, 1.4, rx=6, step=3)
        p.text(42, y + 22, q, 13.5, INK, anchor="start", step=3)
        p.arrow([(400, y + 17), (432, y + 17)], color=INK, step=3)
        p.text(440, y + 22, a, 13.5, c, "bold", anchor="start", step=3)
    # 4 bars
    panel(p, 594, 518, 572, 238, "Visits to piracy sites in 2025, in billions (MUSO)", GREEN, "#f1f8f1", 4)
    for k, (t, v, d) in enumerate((("TV", 83.4, "down 14%"), ("Publishing", 65.8, "almost unchanged"), ("Film", 16.8, "down 31%"),
                                   ("Software", 11.2, "down 25%"), ("Music", 8.4, "down 40%"))):
        y = 560 + k * 32
        p.text(610, y + 16, t, 13.5, INK, "bold", anchor="start", step=4)
        L = 270 * v / 83.4
        p.rect(696, y, L, 22, GREEN if t != "Music" else BLUE, GREEN if t != "Music" else BLUE, 1, rx=3, step=4)
        p.text(704 + L, y + 16, f"{v}, {d}", 13.5, INK, anchor="start", step=4)
    p.text(610, 738, "Manga is 73% of publishing. Visits are not files, readers, or lost sales.", 13.5, INK, "bold", anchor="start", step=4)
    p.save(OUT + name)


def tor(name):
    alt = ("Four numbered panels. Step 1, a web request passes a guard, a middle relay, and an exit to a website, and no machine "
           "knows both who and what. Step 2, a laptop downloads checked pieces from three peers, and every peer sees its "
           "address. Step 3, a torrent client over Tor writes the real address inside its message, so the exit and the peers "
           "read it. Step 4, a comparison of the two.")
    p = Fig(1180, 700, LABELS[name], alt)

    def chain(y, step, labels, notes, c):
        xs = [80, 230, 380, 530, 690] if step == 1 else [80, 230, 380, 530, 690]
        ics = ["laptop", "router", "router", "router", labels[1]]
        for x, ic, lab in zip(xs, ics, ("You", "Guard", "Middle", "Exit", labels[0])):
            p.icon(ic, x, y, 50, label=lab, step=step)
        for a, b in zip(xs, xs[1:]):
            p.arrow([(a + 34, y - 2), (b - 34, y - 2)], color=c, step=step)
        for x, t in zip(xs[1:], notes):
            p.text(x, y + 70, t, 13, RED if "and" in t else INK, "bold" if "and" in t else "normal", step=step)

    panel(p, 14, 48, 760, 188, "Tor: a web page, and nobody on the path knows both", BLUE, "#f4f7fc", 1)
    chain(128, 1, ("Website", "server"), ("knows who", "knows neither", "knows what", "knows what"), BLUE)
    p.text(30, 226, "Three relays, three layers of encryption. The website sees the exit's address.", 13.5, INK, anchor="start", step=1)
    panel(p, 788, 48, 378, 418, "BitTorrent: pieces from peers", GREEN, "#f1f8f1", 2)
    p.icon("laptop", 977, 250, 60, label="You", step=2)
    for (x, y, lab, l2, ok) in ((850, 124, "Peer 1", "pieces 0, 1", True), (1104, 124, "Peer 2", "bad piece 2", False), (850, 372, "Peer 3", "pieces 2, 3", True)):
        p.icon("desktop", x, y, 46, label=lab, step=2)
        p.text(x, y + 62, l2, 13, INK if ok else RED, "bold", step=2)
    p.arrow([(884, 158), (944, 224)], color=GREEN, step=2)
    p.arrow([(1070, 158), (1010, 224)], color=RED, step=2)
    p.arrow([(884, 352), (944, 280)], color=GREEN, step=2)
    lines(p, 990, 352, ["*Each piece is hashed.", "A wrong hash is", "thrown away.", "*Every peer sees", "*your address."], 2, size=13.5, gap=22)
    panel(p, 14, 250, 760, 216, "The mistake: a torrent client over Tor", RED, "#fdf3f2", 3)
    chain(330, 3, ("Peers", "desktop"), ("knows who", "knows neither", "who and what", "who and what"), RED)
    p.rect(30, 420, 728, 32, "#ffffff", RED, 1.4, rx=6, step=3)
    p.text(394, 441, "The message says: wants = file, my address = 100.64.0.9. Tor delivers it unchanged.", 13.5, INK, "bold", step=3)
    panel(p, 14, 480, 1152, 206, "Side by side", PURPLE, "#f6f2fb", 4)
    cols = (40, 330, 760)
    for cx, t in zip(cols, ("Question", "Tor", "BitTorrent")):
        p.text(cx, 532, t, 14, PURPLE, "bold", anchor="start", step=4)
    for k, r in enumerate((("What is it for?", "Hiding who is asking", "Copying a large file from many computers"),
                           ("Who sees your address?", "The guard relay only", "The tracker and every peer"),
                           ("Is the content checked?", "No, use HTTPS on top", "Yes, each piece against its hash"),
                           ("Is it lawful?", "Yes; the act behind it may not be", "Yes; it depends on the file and the permission"))):
        y = 560 + k * 32
        for j, (cx, t) in enumerate(zip(cols, r)):
            p.text(cx, y, t, 13.5, INK, "bold" if j == 0 else "normal", anchor="start", step=4)
        if k < 3: p.rect(30, y + 11, 1120, 1, "#d9cfe9", "#d9cfe9", 0, rx=0, step=4)
    p.save(OUT + name)


def routes(name):
    alt = ("Five steps. Steps 1 to 4 are the routes from a book to a model. Step 1, a pirated copy: courts recorded downloads from "
           "shadow libraries by Anthropic, OpenAI, and Meta, and one court held that keeping such copies was not fair use. "
           "Step 2, buy and scan: one court held that scanning purchased print books was fair use. Step 3, a license from "
           "the rights holder: the contract states the use. Step 4, the public domain: 983,004 Harvard volumes scanned "
           "through the Google Books project, and works free by age. Step 5, the model cannot tell the routes apart, so "
           "the team records the route, the evidence, and the approver.")
    p = Fig(1180, 560, LABELS[name], alt)
    data = (("A pirated copy", RED, "#fdf3f2", "warning", ("*Recorded in court files:", "Anthropic, over 7 million copies", "OpenAI, LibGen books in 2018", "Meta, shadow library books", "*Status:", "keeping them was not fair use", "in Bartz; other cases are open"), "BLOCK", RED),
            ("Buy the book and scan it", ORANGE, "#fdf7ef", "document", ("*Recorded in court files:", "Anthropic bought print books", "by the million and scanned them", "*Status:", "fair use in Bartz, one trial court", "*Keep:", "the invoice and the scan log"), "ASK COUNSEL", ORANGE),
            ("A license", BLUE, "#f4f7fc", "certificate", ("*The rights holder agrees:", "the contract names the use,", "the term, and the model", "*Status:", "lawful within its terms", "*Keep:", "the signed contract"), "ALLOW", GREEN),
            ("The public domain", GREEN, "#f1f8f1", "logbook", ("*Free by age or by law:", "US texts published before 1931,", "and those of 1931 from January 1", "*Example:", "983,004 Harvard volumes scanned", "through Google Books", "*Keep: the date and the terms"), "ALLOW", GREEN))
    for k, (t, c, f, ic, rows, v, vc) in enumerate(data):
        x0 = 14 + k * 290
        panel(p, x0, 48, 280, 386, t, c, f, k + 1)
        p.icon(ic, x0 + 140, 128, 58, step=k + 1)
        lines(p, x0 + 18, 190, rows, k + 1, size=13.5, gap=24)
        p.rect(x0 + 40, 378, 200, 38, "#ffffff", vc, 2, rx=8, step=k + 1)
        p.text(x0 + 140, 402, v, 15, vc, "bold", step=k + 1)
        if v != "BLOCK":
            p.arrow([(x0 + 140, 438), (x0 + 140, 470)], color=c, step=k + 1)
    p.rect(14, 474, 1150, 72, "#ffffff", PURPLE, 1.8, rx=10, step=5)
    p.icon("chip", 60, 510, 44, step=5)
    p.text(100, 504, "The model cannot tell the routes apart. Your record can.", 15, PURPLE, "bold", anchor="start", step=5)
    p.text(100, 528, "Write down the route, the evidence, and the approver before the first token is read.", 13.5, INK, anchor="start", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    services("ch18_copying_services"); tor("ch18_tor_torrent"); routes("bk_book_routes"); print("ok")
