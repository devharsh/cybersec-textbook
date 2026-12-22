import os
"""B62 figures for both books: data around the model (batch A). One six-card figure per book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from ml2_figs import six
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

NOT_DSPM = ["Red teaming tests behavior", "A WAF filters web requests", "SOAR automates response",
            "None of them finds and", "classifies stored data", "*Match the tool to the question"]


def data_around(name):
    cy = name.startswith("ch17")
    title = ("Data around the model: clean first, inferred traits, personalized prices, health data, and DSPM" if cy
             else "Data around a Bedrock application: clean first, inferences, prices, health data, and Macie")
    alt = ("Six numbered cards. Step 1, clean, then transform: remove duplicates, fix errors, and handle missing "
           "values before building features, and fit scalers on cleaned training rows; in the demo a scaler fitted "
           "on raw rows learns a mean age of 66.4 instead of 38.8. Step 2, inferred traits: a guess about a "
           "person's health is health data about that person under the GDPR, whether or not the guess is right. "
           "Step 3, personalized prices: a price set from postal code never sees the group, yet in the demo group "
           "B pays 8.6 percent more, so test by group, review the law, and monitor. Step 4, health data: PHI is "
           "identifiable health information held by covered entities and business associates; a consumer health "
           "app outside HIPAA may fall under the FTC Health Breach Notification Rule and state laws, and "
           "de-identified data is not PHI. ")
    if cy:
        alt += ("Step 5, data security posture management finds and classifies sensitive data in every store, "
                "including vector indexes and prompt logs, and ranks it by exposure. Step 6, red teaming tests "
                "behavior, a WAF filters web requests, and SOAR automates response, but none of them finds and "
                "classifies stored data.")
        five = ["Finds and classifies sensitive", "data in every store, incl.", "vector indexes, prompt logs",
                "Joins content with exposure:", "public bucket with SSNs first", "*Know where the data is"]
    else:
        alt += ("Step 5, Amazon Macie finds sensitive data in S3, such as knowledge base sources, exports, and "
                "prompt-log buckets; vector stores need their own checks, and public or widely shared findings "
                "come first. Step 6, red teaming tests behavior, a WAF filters web requests, and SOAR automates "
                "response, but none of them finds and classifies stored data.")
        five = ["Amazon Macie finds sensitive", "data in S3: KB sources,", "exports, prompt-log buckets",
                "Vector stores need own checks", "Fix public or wide first", "*Know where the data is"]
    p = Fig(1180, 610, title, alt)
    six(p, [BLUE, PURPLE, ORANGE, RED, GREEN, BLUE], ["database", "search", "money", "document", "shield",
                                                       "checklist"],
        ["Clean, then transform", "Inferred traits", "Personalized prices", "Health data and HIPAA",
         "DSPM" if cy else "Finding sensitive data", "What DSPM is not"],
        [["Remove duplicates, fix", "errors, handle missing values", "Then build features and fit",
          "scalers on clean training rows", "Raw fit: mean 66.4, not 38.8", "*Clean first, then transform"],
         ["A guess about health is", "health data about that person", "True or not, it is",
          "personal data (GDPR)", "Needs a lawful basis", "*Inferences are personal data"],
         ["Price set from postal code", "never sees the group, yet", "group B pays 8.6% more",
          "Test by group, legal review,", "monitor after launch", "*Proxies carry the group"],
         ["PHI: identifiable health info", "at covered entities and BAs", "Health app outside HIPAA:",
          "FTC rule, state laws may apply", "De-identified data: not PHI", "*Who holds it decides"],
         five, NOT_DSPM])
    p.save(OUT + name)


if __name__ == "__main__":
    for n in ("ch17_data_around", "bk_data_around"):
        data_around(n)
