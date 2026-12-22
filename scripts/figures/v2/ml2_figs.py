import os
"""Machine Learning through Application, Module 2 (part 1): exploratory data analysis and feature engineering
(Bedrock book)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from ml1_figs import card, DY
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
W, XS = 370, [18, 405, 792]


def six(p, colors, icons, titles, bodies):
    pos = [(XS[0], 20), (XS[1], 20), (XS[2], 20), (XS[2], 300), (XS[1], 300), (XS[0], 300)]
    for i, (x, y) in enumerate(pos):
        card(p, x, y, W, 250, colors[i], icons[i], titles[i], bodies[i], i + 1)
    p.arrow([(XS[0] + W, 145 + DY), (XS[1], 145 + DY)], color=colors[1], step=2)
    p.arrow([(XS[1] + W, 145 + DY), (XS[2], 145 + DY)], color=colors[2], step=3)
    p.arrow([(XS[2] + W / 2, 270 + DY), (XS[2] + W / 2, 300 + DY)], color=colors[3], step=4)
    p.arrow([(XS[2], 425 + DY), (XS[1] + W, 425 + DY)], color=colors[4], step=5)
    p.arrow([(XS[1], 425 + DY), (XS[0] + W, 425 + DY)], color=colors[5], step=6)


def eda():
    p = Fig(1180, 610, "Exploratory data analysis, from a first look to findings for feature engineering",
            "Six numbered cards. Step 1, a first look: rows, columns, data types, summary statistics, and the share "
            "of missing values in each column. Step 2, one feature at a time: histograms and box plots for numbers, "
            "bar plots of counts for categories, and IQR fences at Q1 minus 1.5 IQR and Q3 plus 1.5 IQR to flag "
            "outliers to check. Step 3, two features at a time: scatterplots and correlation; in the chapter's data, "
            "five bad rows out of 1,000 drop the Pearson correlation from 0.91 to 0.13, while the Spearman "
            "correlation, computed on ranks, stays at 0.92. Step 4, class imbalance: when 91 percent of animals are "
            "not adopted, always guessing no scores 91 percent accuracy with 0 percent recall; resampling, SMOTE, and "
            "class weights help, applied to the training split only. Step 5, missing values: drop rows or columns, "
            "or impute with the median, the most frequent value, a constant, or a model, and add a missing indicator; "
            "fill with s.mode()[0], not s.mode(). Step 6, findings for the next step: columns to fix, drop, or "
            "encode, outliers to check at the source, imbalance to handle in training, and every fix fitted on "
            "training rows only.")
    six(p, [BLUE, BLUE, BLUE, RED, RED, GREEN], ["database", "search", "nodes", "warning", "cross", "checklist"],
        ["A first look", "One feature at a time", "Two features at a time", "Class imbalance", "Missing values",
         "Findings for the next step"],
        [["Rows, columns, and data types", "df.shape, df.info(), describe()", "Share of missing values",
          "in each column", "", "*Know the table first"],
         ["Numbers: histogram, box plot", "Categories: bar plot of counts", "IQR fences: Q1 - 1.5 IQR",
          "and Q3 + 1.5 IQR flag outliers", "", "*Check before you delete"],
         ["Scatterplot and correlation", "5 bad rows out of 1,000 drop", "Pearson from 0.91 to 0.13",
          "Spearman, on ranks, stays 0.92", "", "*Outliers bend Pearson"],
         ["91% not adopted: always", "guessing no scores 91%", "accuracy with 0% recall",
          "Fix: resample, SMOTE, weights,", "on the training split only", "*Accuracy hides the rare class"],
         ["Drop rows or columns, or impute:", "median, most frequent, constant,", "or a model; add an indicator",
          "Fill with s.mode()[0],", "not with s.mode()", "*Missing can be a signal"],
         ["Columns to fix, drop, or encode", "Outliers to check at the source", "Imbalance to handle in training",
          "Fit every fix on training rows", "", "*EDA feeds feature engineering"]])
    p.save(OUT + "bk_ml2_eda_checklist")


def features():
    p = Fig(1180, 610, "Feature engineering turns every column type into numbers",
            "Six numbered cards. Step 1, numerical columns: impute, then scale, with StandardScaler for mean 0 and "
            "standard deviation 1 or MinMaxScaler for the range 0 to 1, and construct new features such as ratios, "
            "squares, and date parts. Step 2, ordered categories such as small, medium, and large: OrdinalEncoder "
            "sorts the values by default, giving large 0, medium 1, and small 2, so pass the categories argument to "
            "keep the real order. Step 3, unordered categories: one-hot encoding makes one 0 or 1 column per "
            "category; min_frequency groups rare categories and handle_unknown keeps new ones from breaking "
            "predictions. Step 4, many categories: group them by a hierarchy or bins, such as 41,554 ZIP Codes into "
            "regions, or use target encoding; plain target means scored 0.82 on training data and 0.50 on test data "
            "for an ID with no signal, while cross fitting scored 0.52 and 0.48. Step 5, text cleaning: lowercase, "
            "strip punctuation, tokenize, and drop stop words; the Porter stemmer turns considers into consid and "
            "quite into quit, and dropping not can flip the meaning. Step 6, text to vectors: a bag of words has one "
            "column per vocabulary word, built with CountVectorizer, and one ColumnTransformer applies every path, "
            "fitted on training rows.")
    six(p, [BLUE, BLUE, BLUE, RED, PURPLE, GREEN], ["gear", "checklist", "nodes", "warning", "document", "code"],
        ["Numerical columns", "Ordered categories", "Unordered categories", "Many categories", "Text cleaning",
         "Text to vectors"],
        [["Impute, then scale:", "StandardScaler: mean 0, sd 1", "MinMaxScaler: range 0 to 1",
          "Construct: ratios, squares,", "dates split into parts", "*Same scale, new signals"],
         ["small, medium, large", "OrdinalEncoder sorts by default:", "large 0, medium 1, small 2",
          "Pass categories= to keep", "the real order", "*Set the order yourself"],
         ["One-hot: one 0 or 1 column", "per category", "min_frequency groups rare ones",
          "handle_unknown keeps new ones", "from breaking predictions", "*No false order"],
         ["Group by hierarchy or bins:", "41,554 ZIP Codes into regions", "Target encoding, ID with no signal:",
          "plain means 0.82 train, 0.50 test", "cross fitting 0.52 train, 0.48 test", "*Encode without the answer"],
         ["Lowercase, strip punctuation,", "tokenize, drop stop words", "Porter: considers to consid,",
          "quite to quit", "Dropping not can flip meaning", "*Clean for the task"],
         ["Bag of words: one column", "per vocabulary word", "CountVectorizer(binary=True)",
          "One ColumnTransformer applies", "each path, fit on training rows", "*Every column becomes numbers"]])
    p.save(OUT + "bk_ml2_feature_paths")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    eda(); features(); print("ok")
