"""Data for an ML team (ch17_data_for_ml), S3 labels (bk_label_owner), cache after a rollback (ch17_cache_rollback, bk_cache_key)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from data_saas_tools import panel
from signals import row, GRAY, LIGHTRED, LIGHTGREEN, LIGHTBLUE, LIGHTGRAY
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
LABELS = {"ch17_data_for_ml": "Customer data for an ML team: what joins, who can undo it, who lowers the label",
          "bk_label_owner": "The label of a training file in Amazon S3: who may change it, who may read",
          "ch17_cache_rollback": "A rollback that forgets the cache: the old answers stay",
          "bk_cache_key": "What belongs in the key of a response cache on Bedrock"}


def table(p, x, y, cols, rows, col, n, h=52):
    w = cols[-1][0]
    for (cx, an), t in zip(cols[:-1], rows[0]):
        p.text(x + cx, y, t, 14.5, col, "bold", anchor=an, step=n)
    for k, r in enumerate(rows[1:]):
        yy = y + 14 + k * (h + 8)
        p.rect(x, yy, w, h, "#ffffff", col, 1.2, rx=7, step=n)
        p.icon(r[0], x + 26, yy + h / 2, 34, step=n)
        for j, ((cx, an), t) in enumerate(zip(cols[:-1], r[1:])):
            c = INK
            if isinstance(t, tuple):
                t, c = t
            p.text(x + cx, yy + h / 2 + 5, t, 14.5, c, "bold" if j == 0 or c != INK else "normal", anchor=an, step=n)


def data(name):
    alt = ("Three numbered panels. Step 1, five ways to replace a customer ID or card number, measured on 20,000 customers. A hash without a key joins 100 percent of the customers, and everybody can undo it. A random value for every row joins 0 percent, and nobody can undo it. A keyed hash joins 100 percent, and only the holder of the key can undo it, by trying all IDs. A vault token joins 100 percent, and only a caller of the vault can undo it. A masked card number joins 51 percent, because many cards look alike. "
           "Step 2, what the owner sees. With names removed, 158 notes still hold an email address and 99.6 percent of the rows are one of a kind. After the notes are cleaned and the birth date is cut to the decade, both numbers are zero. "
           "Step 3, who lowers the label from Confidential to Internal. The editor proposes, the scan and the count give evidence, and the data owner decides and signs a record. The source table stays Confidential.")
    p = Fig(1180, 800, LABELS[name], alt)
    panel(p, 14, 48, 1152, 372, "Five replacements, 20,000 customers", BLUE, "#f4f7fc", 1)
    G, R = "#2f7d3b", RED
    table(p, 28, 102, ((52, "start"), (360, "start"), (560, "start"), (1124, "")),
          (("Replacement", "Joins", "Who can turn it back into the ID?"),
           ("code", "Hash without a key", ("100%", G), ("Everybody who tries the million possible IDs", R)),
           ("hourglass", "Random value for every row", ("0%", R), "Nobody, and the tables no longer fit together"),
           ("lock", "Keyed hash (HMAC)", ("100%", G), "Only the holder of the key, by trying all IDs"),
           ("bank", "Token from a vault", ("100%", G), "Only a caller who may ask the vault"),
           ("money", "Card number, middle masked", ("51%", R), "Not fully, but ten digits stay visible")), BLUE, 1, 48)
    panel(p, 14, 436, 520, 348, "What the owner has to see", ORANGE, "#fdf7ee", 2)
    for k, (h1, a, b, c, col) in enumerate((("Names removed", "158", "99.6%", LIGHTRED, RED), ("Notes cleaned, birth decade only", "0", "0.0%", LIGHTGREEN, G))):
        y = 488 + k * 138
        p.rect(30, y, 488, 126, "#ffffff", ORANGE, 1.3, rx=8, step=2)
        p.text(46, y + 26, h1, 15, INK, "bold", anchor="start", step=2)
        p.rect(46, y + 40, 120, 72, c, INK, 0.8, rx=6, step=2)
        p.text(106, y + 84, a, 22, col, "bold", step=2)
        p.text(178, y + 82, "email", 14, INK, anchor="start", step=2)
        p.text(178, y + 101, "addresses", 14, INK, anchor="start", step=2)
        p.rect(268, y + 40, 120, 72, c, INK, 0.8, rx=6, step=2)
        p.text(328, y + 84, b, 22, col, "bold", step=2)
        p.text(400, y + 82, "of the rows are", 14, INK, anchor="start", step=2)
        p.text(400, y + 101, "one of a kind", 14, INK, anchor="start", step=2)
    panel(p, 550, 436, 616, 348, "Who lowers the label?", GREEN, "#f1f8f1", 3)
    row(p, 566, 488, 270, 72, "user-laptop", "The editor", "proposes, does not decide", GREEN, 3)
    row(p, 566, 574, 270, 72, "search", "The scan, the count", "are evidence", GREEN, 3)
    p.rect(896, 488, 254, 158, "#ffffff", GREEN, 2.2, rx=10, step=3)
    p.icon("user", 1023, 528, 56, step=3)
    p.text(1023, 582, "The data owner", 16, INK, "bold", step=3)
    p.text(1023, 605, "decides and signs a record", 14, GRAY, step=3)
    p.text(1023, 628, "with a date for the next look", 14, GRAY, step=3)
    p.arrow([(838, 524), (892, 524)], color=GREEN, step=3)
    p.arrow([(838, 610), (892, 610)], color=GREEN, step=3)
    p.rect(566, 664, 584, 104, "#ffffff", GREEN, 1.3, rx=8, step=3)
    p.icon("database", 604, 716, 44, step=3)
    p.text(642, 708, "Source table", 14.5, INK, "bold", anchor="start", step=3)
    p.text(642, 731, "stays Confidential", 14.5, RED, "bold", anchor="start", step=3)
    p.icon("document", 880, 716, 44, step=3)
    p.text(918, 708, "Training copy", 14.5, INK, "bold", anchor="start", step=3)
    p.text(918, 731, "Internal, once signed", 14.5, G, "bold", anchor="start", step=3)
    p.save(OUT + name)


def label(name):
    alt = ("Three numbered panels. Step 1, the evidence comes together. The editor cleans the file, Amazon Macie scans it, a count shows how many rows are one of a kind, and the record names what the file could be combined with. "
           "Step 2, two Deny statements in the bucket policy. Only the role of the data owner may set or remove tags, and the training role may read only objects with the tag classification equal to internal. "
           "Step 3, six requests in order. The training team reads the confidential file, denied. It sets the label itself, denied. The data owner sets the label to internal, allowed. The team reads the file, allowed. Another job uploads a new file under the same name, allowed, and the new file has no label. The team reads the new file, denied, because a missing label counts as confidential.")
    p = Fig(1180, 700, LABELS[name], alt)
    panel(p, 14, 48, 568, 290, "Evidence for the owner", ORANGE, "#fdf7ee", 1)
    for k, (ic, a, b) in enumerate((("user-laptop", "Cleaned file", "what was removed"), ("search", "Macie scan", "finds known patterns"), ("group", "Rows one of a kind", "count them yourself"), ("database", "Other data", "what could be joined"))):
        row(p, 28 + (k % 2) * 274, 98 + (k // 2) * 116, 266, 104, ic, a, b, ORANGE, 1, 14.5, 44)
    panel(p, 598, 48, 568, 290, "Two Deny statements in the bucket policy", BLUE, "#f4f7fc", 2)
    for k, (ic, a, b, c) in enumerate((("lock", "Tags", "s3:PutObjectTagging, s3:DeleteObjectTagging", "Deny for everybody except the data owner"), ("shield", "Reading", "s3:GetObject for the training role", "Deny unless classification = internal"))):
        y = 98 + k * 116
        p.rect(612, y, 540, 104, "#ffffff", BLUE, 1.4, rx=8, step=2)
        p.icon(ic, 652, y + 52, 48, step=2)
        p.text(692, y + 28, a, 15, INK, "bold", anchor="start", step=2)
        p.text(692, y + 54, b, 14.5, GRAY, anchor="start", step=2)
        p.text(692, y + 82, c, 14.5, BLUE, "bold", anchor="start", step=2)
    panel(p, 14, 354, 1152, 332, "Six requests in order", GREEN, "#f1f8f1", 3)
    items = (("robot", "Training team reads", "label Confidential", 0), ("robot", "Training team relabels", "not the owner", 0), ("user", "Data owner relabels", "label is now Internal", 1),
             ("robot", "Training team reads", "label Internal", 1), ("gear", "A job uploads anew", "same name, no label", 1), ("robot", "Training team reads", "label missing", 0))
    for k, (ic, a, b, ok) in enumerate(items):
        x, y = 28 + (k % 3) * 378, 406 + (k // 3) * 136
        c = "#2f7d3b" if ok else RED
        p.rect(x, y, 366, 122, "#ffffff", c, 1.6, rx=8, step=3)
        p.text(x + 18, y + 28, "abcdef"[k] + ")", 15, GRAY, "bold", anchor="start", step=3)
        p.icon(ic, x + 66, y + 62, 52, step=3)
        p.text(x + 106, y + 42, a, 14.5, INK, "bold", anchor="start", step=3)
        p.text(x + 106, y + 66, b, 14, GRAY, anchor="start", step=3)
        p.text(x + 106, y + 94, "allowed" if ok else "denied", 15, c, "bold", anchor="start", step=3)
        p.icon("check" if ok else "cross", x + 326, y + 62, 40, step=3)
    p.save(OUT + name)


def cache(name):
    alt = ("Three numbered panels. Step 1, the path of a question after a rollback. The question goes to the cache first. A stored answer goes straight back to the user, so the restored model is never asked. Only a new question reaches the model, which is why a tester with a new question sees nothing wrong. "
           "Step 2, bars for the share of answers that still come from the withdrawn version in the 48 hours after the rollback. Without an expiry it is 93 percent, with an expiry of 24 hours 36 percent, with the cache cleared 0 percent, and with the release in the key 0 percent. "
           "Step 3, the rollback list. Copy the cache as evidence, restore the model, the prompt, the guardrail settings, the tool permissions, and the index, clear the cache or change its key, and test with a popular question.")
    p = Fig(1180, 760, LABELS[name], alt)
    G = "#2f7d3b"
    panel(p, 14, 48, 1152, 262, "The path of a question after the rollback", BLUE, "#f4f7fc", 1)
    for x, ic, a, b in ((110, "user", "Customer", "asks a popular question"), (480, "database", "Cache", "still holds old answers"), (1040, "robot", "Restored model", "is right again")):
        p.icon(ic, x, 146, 66, step=1)
        p.text(x, 198, a, 15, INK, "bold", step=1)
        p.text(x, 219, b, 13.5, GRAY, step=1)
    p.arrow([(158, 128), (430, 128)], color=BLUE, step=1)
    p.arrow([(430, 164), (158, 164)], color=RED, step=1)
    p.text(294, 116, "question", 14, INK, step=1)
    p.text(294, 186, "answer of the withdrawn version", 14, RED, "bold", step=1)
    p.arrow([(530, 146), (990, 146)], color=G, step=1)
    p.text(760, 134, "only questions that are not stored", 14, INK, step=1)
    p.rect(30, 244, 1120, 52, "#ffffff", BLUE, 1.3, rx=8, step=1)
    p.icon("checklist", 58, 270, 34, step=1)
    p.text(86, 275, "A tester types a new question, the model answers it correctly, and the test passes. The customer still reads the old answer.", 14.5, INK, "bold", anchor="start", step=1)
    panel(p, 14, 326, 620, 420, "Answers of the withdrawn version, 48 hours", RED, "#fdf3f3", 2)
    for k, (t, v, c) in enumerate((("No expiry", 93, LIGHTRED), ("Expiry after 24 hours", 36, LIGHTRED), ("Cache cleared", 0, LIGHTGREEN), ("Release in the key", 0, LIGHTGREEN))):
        y = 388 + k * 76
        p.text(222, y + 30, t, 15, INK, "bold", anchor="end", step=2)
        p.rect(236, y, max(v * 3.2, 4), 48, c, INK, 0.9, rx=3, step=2)
        p.text(236 + max(v * 3.2, 4) + 12, y + 31, f"{v}%", 16, RED if v else G, "bold", anchor="start", step=2)
    p.text(324, 722, "57,600 questions in the demo", 14, GRAY, step=2)
    panel(p, 650, 326, 516, 420, "The rollback list", GREEN, "#f1f8f1", 3)
    for k, (ic, a, b) in enumerate((("logbook", "1. Copy the cache", "it shows who got a wrong answer"), ("gear", "2. Restore the bundle", "model, prompt, guardrail, tools, index"), ("cross", "3. Clear the cache, or change its key", "every copy, also the semantic one"), ("check", "4. Test with a popular question", "a new one never meets the cache"))):
        row(p, 666, 378 + k * 90, 484, 80, ic, a, b, GREEN, 3)
    p.save(OUT + name)


def key(name):
    alt = ("Three numbered panels. Step 1, the parts of a release, which are the model ID, the prompt version, the guardrail version, the version of the knowledge base, and the inference settings. All of them go into one hash together with the question. "
           "Step 2, three designs of the key after prompt 8 is rolled back to prompt 7. With the question only, the customer still gets the wrong answer from the cache. With the question and the model ID, the customer still gets it, because the model did not change. With the question and the whole release, the customer gets the right answer from the model. "
           "Step 3, two different caches. A response cache stores whole answers and has to follow the release. Bedrock prompt caching stores the processed beginning of a prompt, and the model still writes a new answer, so there is nothing to clear.")
    p = Fig(1180, 720, LABELS[name], alt)
    G = "#2f7d3b"
    panel(p, 14, 48, 1152, 226, "Everything that shapes the answer goes into the key", BLUE, "#f4f7fc", 1)
    for k, (ic, a, b) in enumerate((("robot", "Model ID", "model-a"), ("document", "Prompt", "version 7"), ("shield", "Guardrail", "version 4"), ("database", "Index", "2026-12-01"), ("gear", "Settings", "temperature 0"), ("user", "Question", "of the user"))):
        x = 28 + k * 128
        p.rect(x, 98, 120, 160, "#ffffff", BLUE, 1.3, rx=8, step=1)
        p.icon(ic, x + 60, 144, 50, step=1)
        p.text(x + 60, 200, a, 15, INK, "bold", step=1)
        p.text(x + 60, 224, b, 13.5, GRAY, step=1)
    p.arrow([(800, 178), (858, 178)], color=BLUE, step=1)
    p.rect(864, 110, 288, 136, "#ffffff", BLUE, 2.2, rx=10, step=1)
    p.icon("lock", 904, 178, 48, step=1)
    p.text(944, 164, "One hash", 16, INK, "bold", anchor="start", step=1)
    p.text(944, 188, "A new release makes a", 14, GRAY, anchor="start", step=1)
    p.text(944, 209, "new key by itself", 14, GRAY, anchor="start", step=1)
    panel(p, 14, 290, 700, 416, "Prompt 8 was wrong, prompt 7 is back", RED, "#fdf3f3", 2)
    for k, (a, b, c, ok) in enumerate((("Key from the question only", "The customer hears that no receipt is needed.", "from the cache, wrong", 0), ("Key from the question and the model ID", "Same wrong answer. The model never changed.", "from the cache, wrong", 0), ("Key from the question and the whole release", "The customer hears that a receipt is needed.", "from the model, right", 1))):
        y = 342 + k * 118
        col = G if ok else RED
        p.rect(30, y, 668, 106, "#ffffff", col, 1.6, rx=8, step=2)
        p.icon("check" if ok else "cross", 70, y + 53, 44, step=2)
        p.text(108, y + 30, a, 15, INK, "bold", anchor="start", step=2)
        p.text(108, y + 57, b, 14.5, GRAY, anchor="start", step=2)
        p.text(108, y + 84, c, 14.5, col, "bold", anchor="start", step=2)
    panel(p, 730, 290, 436, 416, "Two caches, two rules", PURPLE, "#f7f4fb", 3)
    for k, (ic, a, ls) in enumerate((("database", "Response cache", ("stores whole answers.", "It must follow the release,", "and it must be cleared.")), ("document", "Bedrock prompt caching", ("stores the processed start", "of a prompt. The model still", "writes a new answer.")))):
        y = 342 + k * 178
        p.rect(746, y, 404, 166, "#ffffff", PURPLE, 1.4, rx=8, step=3)
        p.icon(ic, 794, y + 83, 60, step=3)
        p.text(842, y + 42, a, 15.5, INK, "bold", anchor="start", step=3)
        for j, t in enumerate(ls):
            p.text(842, y + 72 + j * 24, t, 14.5, GRAY, anchor="start", step=3)
    p.save(OUT + name)


if __name__ == "__main__":
    data("ch17_data_for_ml")
    label("bk_label_owner")
    cache("ch17_cache_rollback")
    key("bk_cache_key")
