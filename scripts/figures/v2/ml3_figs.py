import os
"""Machine Learning through Application, Module 3: responsible ML, data bias, fairness criteria, and mitigation
(Bedrock book)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from ml2_figs import six
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")


def lifecycle():
    p = Fig(1180, 610, "Fairness checks at every stage of the ML lifecycle",
            "Six numbered cards. Step 1, problem formulation: state the use case and its risks, ask whether an "
            "algorithm is an ethical solution, and include fairness, privacy, and legal experts. Step 2, data "
            "collection: check that each group is represented, look for biased labels and hidden proxies such as ZIP "
            "code, and confirm licensing and consent. Step 3, data processing: suppressing a sensitive feature leaves "
            "its proxies, so transform or reweigh with care, and keep sensitive attributes for auditing. Step 4, "
            "training and tuning: choose explainable algorithms where needed and apply fairness constraints or "
            "penalties. Step 5, testing: report metrics per group with confidence intervals, and per intersection, "
            "because married renters can get no approvals when married and single people, or owners and renters, "
            "are each approved half the time. Step 6, deployment and maintenance: monitor for drift and let users "
            "report problems.")
    six(p, [BLUE, BLUE, BLUE, BLUE, RED, GREEN], ["document", "database", "gear", "nodes", "search", "server"],
        ["Formulate the problem", "Collect data", "Process data", "Train and tune", "Test by group",
         "Deploy and monitor"],
        [["State the use case and risks", "Is an algorithm ethical here?", "Include fairness, privacy,",
          "and legal experts", "", "*Prevent harm at the start"],
         ["Is each group represented?", "Biased labels? Hidden proxies", "such as ZIP code?",
          "Licensing and consent", "", "*Bias in, bias out"],
         ["Dropping a sensitive feature", "leaves its proxies", "Transform or reweigh with care",
          "Keep the attribute to audit", "", "*Blindness is not fairness"],
         ["Explainable algorithms where", "decisions need reasons", "Fairness constraints or",
          "penalties in the loss", "", "*Shape how the model learns"],
         ["Metrics per group, with", "confidence intervals", "And per intersection: married",
          "renters 0 of 6 approved while", "each attribute alone shows 50%", "*Look at subgroups"],
         ["Monitor drift by group", "Let users report problems", "Retest after every change",
          "The world keeps changing", "", "*Fairness is not one check"]])
    p.save(OUT + "bk_ml3_lifecycle")


def data_bias():
    p = Fig(1180, 610, "Where bias enters the data, and how to measure it before training",
            "Six numbered cards. Step 1, sampling bias: selection bias from a different population, measurement bias "
            "from different instruments, and confirmation bias from discarding inconvenient outliers. Step 2, label "
            "and feature quality: historical labels record past decisions, not fair outcomes, and imprecise labels "
            "hide real differences. Step 3, data from the wild: word embeddings learned stereotypes, and ImageNet and "
            "Open Images show an Amerocentric and Eurocentric representation bias. Step 4, a datasheet records who "
            "collected the data, why, when, where, and how, with its statistics and limits. Step 5, class imbalance "
            "between groups: CI equals n A minus n B over n; 70 and 38 applicants give 0.296. Step 6, difference in "
            "proportions of labels: DPL equals q A minus q B; approval shares of 0.571 and 0.263 give 0.308, and group "
            "B holds 0.48 of the denials but 0.20 of the approvals.")
    six(p, [RED, RED, RED, BLUE, PURPLE, PURPLE], ["search", "checklist", "camera", "document", "database", "gear"],
        ["Biased sampling", "Labels and features", "Data from the wild", "Datasheets", "Class imbalance (CI)",
         "Label gap (DPL)"],
        [["Selection: another population", "Measurement: different tools", "Confirmation: discarding",
          "inconvenient outliers", "", "*Who is in the sample?"],
         ["Historical labels record past", "decisions, not fair outcomes", "Imprecise labels hide",
          "real differences", "Prefer direct measurements", "*Labels can carry bias"],
         ["Word embeddings learned", "stereotypes (Bolukbasi, 2016)", "ImageNet and Open Images:",
          "Amerocentric and Eurocentric", "(Shankar and colleagues, 2017)", "*Check representation"],
         ["Who collected it, and why?", "When, where, and how?", "Statistics, uses, and limits",
          "Gebru and colleagues, 2021", "", "*Document before training"],
         ["CI = (n_A - n_B) / n", "70 and 38 applicants:", "CI = 0.296", "0 means equal group sizes",
          "", "*Enough data per group?"],
         ["DPL = q_A - q_B", "Approval shares 0.571, 0.263:", "DPL = 0.308", "B: 0.48 of denials,",
          "but 0.20 of approvals", "*Baseline for demographic parity"]])
    p.save(OUT + "bk_ml3_data_bias")


def criteria():
    p = Fig(1180, 610, "Three fairness criteria, and why one model rarely meets all of them",
            "Six numbered cards. Step 1, independence: the prediction does not depend on the group, so selection "
            "rates match; it is measured as demographic parity difference or as the disparate impact ratio, where the "
            "four-fifths rule asks for at least 0.80. Step 2, separation: errors do not depend on the group given the "
            "true label, so true and false positive rates match, which is equalized odds; matching only true positive "
            "rates is equal opportunity. Step 3, sufficiency: the true label does not depend on the group given the "
            "prediction, so positive predictive values match. Step 4, in the chapter's data, two groups with base "
            "rates 0.568 and 0.401 share one calibrated score and threshold: disparate impact is 0.45, the true "
            "positive rate gap is minus 0.290, and the positive predictive value gap is only minus 0.014. Step 5, "
            "except in special cases such as equal base rates or perfect prediction, calibration and balanced error "
            "rates cannot all hold, as Kleinberg, Mullainathan, and Raghavan proved. Step 6, choose the criterion that "
            "fits the harm, record why, and check the law of the domain.")
    six(p, [BLUE, BLUE, BLUE, RED, RED, GREEN], ["nodes", "warning", "check", "database", "cross", "document"],
        ["Independence", "Separation", "Sufficiency", "One score, two groups", "Not all at once",
         "Choose and record"],
        [["Selection rates match", "Demographic parity difference", "Disparate impact ratio",
          "Four-fifths rule: at least 0.80", "", "*Equal outcomes"],
         ["Error rates match, given the", "true label: TPR and FPR", "Both: equalized odds",
          "TPR only: equal opportunity", "", "*Equal errors"],
         ["Precision matches: the share", "of positive predictions that", "are right (PPV) is equal",
          "for every group", "", "*Equal meaning of a yes"],
         ["Base rates 0.568 and 0.401", "One calibrated score, one", "threshold: DI 0.45, TPR gap",
          "-0.290, PPV gap only -0.014", "", "*Sufficiency holds, others fail"],
         ["Unless base rates are equal or", "prediction is perfect,", "calibration and balanced",
          "errors cannot all hold", "Kleinberg and colleagues, 2017", "*A proven trade-off"],
         ["Which error harms whom?", "Pick the criterion that fits", "Record the reasons",
          "Check the law of the domain", "", "*A choice, not a default"]])
    p.save(OUT + "bk_ml3_criteria")


def mitigation():
    p = Fig(1180, 610, "Mitigating bias before, during, and after training",
            "Six numbered cards. Step 1, suppression drops the sensitive feature, but proxies such as ZIP code "
            "carry it, as redlining maps did in the 1930s. Step 2, reweighing gives each row the weight P of group "
            "times P of label over P of group and label, which makes group and label independent; it fixes biased "
            "labels, and in the chapter's data, where labels are already fair, every weight is about 1 and nothing "
            "changes. Step 3, the disparate impact remover maps each group's values to a common median distribution "
            "while keeping ranks; repair level 0.5 raises disparate impact from 0.62 to 0.79, and full repair to "
            "1.03. Step 4, during training, a fairness penalty in the loss or an adversary that tries to predict the "
            "group from the model's output steers learning. Step 5, after training, group-specific thresholds set the "
            "true positive rate near 0.8 in both groups, giving disparate impact 1.05 and a gap of 0.057, but they "
            "need the group at prediction time. Step 6, every method trades some accuracy or information for fairness, "
            "so measure again after each one.")
    six(p, [RED, BLUE, BLUE, PURPLE, GREEN, RED], ["trash", "gear", "nodes", "shield", "check", "warning"],
        ["Suppression", "Reweighing", "Disparate impact remover", "During training", "After training",
         "Measure again"],
        [["Drop the sensitive feature", "Proxies such as ZIP code", "still carry it, as 1930s",
          "redlining maps showed", "", "*Blind is not fair"],
         ["w = P(g) P(y) / P(g, y)", "Makes group and label", "independent; fixes biased labels",
          "Here labels are fair: weights", "are about 1, no change", "*Fix what you measured"],
         ["Map each group's quantiles to", "a median distribution, keep ranks", "Repair 0.5: DI 0.62 to 0.79",
          "Full repair: DI 1.03", "Feldman and colleagues, 2015", "*Repair the feature"],
         ["Fairness penalty in the loss,", "weighted like regularization", "Or an adversary that tries",
          "to predict the group", "Zhang and colleagues, 2018", "*Shape the learning"],
         ["Per-group thresholds: TPR", "near 0.8 in both groups", "DI 1.05, TPR gap 0.057",
          "Needs the group at prediction", "Hardt and colleagues, 2016", "*Adjust the outputs"],
         ["Accuracy and information", "can be lost", "Removed data cannot come back",
          "Retest every metric by group", "", "*No free fairness"]])
    p.save(OUT + "bk_ml3_mitigation")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    lifecycle(); data_bias(); criteria(); mitigation(); print("ok")
