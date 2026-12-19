import os
"""Machine Learning through Application, Module 1: rules versus a learned model, and the ML lifecycle (Bedrock book)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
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


def rules():
    p = Fig(1180, 610, "From hand-written rules to a model that learns its rules from data",
            "Six numbered cards about suggesting a price for a book. Step 1, a hand-written rule such as 30 dollars above "
            "200 pages and 15 dollars otherwise prices a 1,000-page book at 30 dollars and ignores format and genre. "
            "Step 2, more rules for format and genre multiply quickly and still miss authors and subjects, so the rules "
            "do not scale. Step 3, data, past sales in a table where each row is a book, the columns are features such "
            "as pages, genre, and condition, and the label is the sale price. Step 4, an algorithm fits weights to the "
            "data, here a prediction made as a weighted combination of features. Step 5, the trained model takes a new "
            "book's features and returns a suggested price. Step 6, the same ideas cover image and text data, where "
            "pixels or words are the features.")
    w, xs = 370, [18, 405, 792]
    card(p, xs[0], 20, w, 250, RED, "document", "A hand-written rule",
         ["Over 200 pages: 30 dollars", "Otherwise: 15 dollars", "A 1,000-page book for 30 dollars?",
          "Hardcover or paperback? Genre?", "", "*Rules miss what matters"], 1)
    card(p, xs[1], 20, w, 250, RED, "checklist", "More rules",
         ["Pages by format by genre:", "8 prices for two page bands,", "and still no author or subject",
          "Every new case needs new rules", "", "*Rules do not scale"], 2)
    p.arrow([(xs[0] + w, 145 + DY), (xs[1], 145 + DY)], color=RED, step=2)
    card(p, xs[2], 20, w, 250, BLUE, "database", "Data: features and a label",
         ["Each row is one book sold", "Features: pages, genre, format,", "condition, month and year sold",
          "Label: the sale price", "", "*Past examples, not rules"], 3)
    p.arrow([(xs[1] + w, 145 + DY), (xs[2], 145 + DY)], color=BLUE, step=3)
    card(p, xs[2], 300, w, 250, BLUE, "gear", "An algorithm fits a model",
         ["prediction = w1 x pages", "+ w2 x fiction + ... + b", "Training picks the weights",
          "that make errors on the", "known prices small", "*The model learns the rules"], 4)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=BLUE, step=4)
    card(p, xs[1], 300, w, 250, GREEN, "check", "Predict for a new book",
         ["New data: a 150-page novel", "The model applies its weights", "and suggests a price",
          "Retrain when the market", "changes, instead of rewriting", "*Data in, answers out"], 5)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=GREEN, step=5)
    card(p, xs[0], 300, w, 250, BLUE, "camera", "Beyond tables",
         ["Images: pixels are the features,", "for example is this a raccoon?", "Text: words are the features,",
          "for example is a review positive?", "Multimodal: several kinds at once", "*Same ideas, other data"], 6)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=BLUE, step=6)
    p.save(OUT + "bk_ml_rules_vs_learning")


def lifecycle():
    p = Fig(1180, 610, "The machine learning lifecycle, and the steps AutoML automates",
            "Six numbered cards. Step 1, define the problem and translate the business objective into an ML task, for "
            "example predict the missing price of every product. Step 2, process the data: merge sources, clean "
            "missing values, convert values to numbers, and split into training, validation, and test sets. Step 3, "
            "train the model by comparing predictions with known labels. Step 4, evaluate on the validation set with a "
            "metric such as mean squared error for regression or accuracy for classification, and tune: an underfit "
            "model is poor on both sets, an overfit model is good on training data and poor on validation data, and "
            "hyperparameters, regularization, more data, or another model fix the fit. Step 5, test once on the "
            "held-out test set, then deploy and use the model for inference on new data. Step 6, AutoML tools such as "
            "AutoGluon automate preprocessing, splitting, model selection, tuning, and ensembling, so a few lines of "
            "code train a strong tabular model.")
    w, xs = 370, [18, 405, 792]
    card(p, xs[0], 20, w, 250, BLUE, "document", "Define the problem",
         ["Business objective: every", "product needs a price", "ML task: predict the missing",
          "price, a numerical value", "", "*Regression, classification, or?"], 1)
    card(p, xs[1], 20, w, 250, BLUE, "database", "Process the data",
         ["Merge, clean, and convert", "values to numbers", "Split: training to learn,",
          "validation to tune, test to", "confirm, once, at the end", "*The test set stays unseen"], 2)
    p.arrow([(xs[0] + w, 145 + DY), (xs[1], 145 + DY)], color=BLUE, step=2)
    card(p, xs[2], 20, w, 250, BLUE, "gear", "Train",
         ["Supervised: compare predictions", "with the labels and reduce", "the error",
          "Unsupervised: group similar", "examples without labels", "*Learning is error reduction"], 3)
    p.arrow([(xs[1] + w, 145 + DY), (xs[2], 145 + DY)], color=BLUE, step=3)
    card(p, xs[2], 300, w, 250, RED, "search", "Evaluate and tune",
         ["Underfit: poor on both sets", "Overfit: good on training data,", "poor on validation data",
          "Fix with hyperparameters, more", "data, regularization, a new model", "*Compare training and validation"], 4)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=RED, step=4)
    card(p, xs[1], 300, w, 250, GREEN, "server", "Test, deploy, infer",
         ["Test once on held-out data", "Deploy when the score is good", "enough for the business goal",
          "Inference: predictions on new", "data feed users or systems", "*Monitor and retrain"], 5)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=GREEN, step=5)
    card(p, xs[0], 300, w, 250, PURPLE, "robot", "AutoML: AutoGluon",
         ["Preprocesses each column type,", "splits the data, trains many", "models, and stacks an ensemble",
          "fit() and predict() in three", "lines of Python", "*Automates steps 2 to 4"], 6)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=PURPLE, step=6)
    p.save(OUT + "bk_ml_lifecycle")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    rules(); lifecycle(); print("ok")
