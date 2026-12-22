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


def trees():
    p = Fig(1180, 610, "Building a decision tree: questions, impurity, and information gain",
            "Six numbered cards. Step 1, a decision tree asks yes or no questions about features: the root node is "
            "the first question, split nodes ask more, and leaf nodes return a prediction. Step 2, impurity measures "
            "how mixed a node is: Gini impurity is 1 minus the sum of squared class shares, 0 for a pure node and 0.5 "
            "for a 50-50 split of two classes, and entropy reaches 1 bit at 50-50. Step 3, the course's 14 deliveries, "
            "9 on time and 5 late, have Gini impurity 0.46. Step 4, information gain is impurity before a split minus "
            "the weighted impurity after it: weather gains 0.12 by Gini and 0.25 by entropy, demand 0.09 and 0.15, "
            "and address 0.03 and 0.05, so weather becomes the root. Step 5, ID3, from 1986, uses entropy and one "
            "branch per category and builds a 5-leaf tree here, while CART, which scikit-learn implements, makes "
            "binary splits on numbers or category groups and builds 7 leaves. Step 6, stop before the tree memorizes "
            "the data with max_depth, min_samples_leaf, or cost-complexity pruning; scikit-learn 1.10 splits on up to "
            "255 categories natively for binary classification and single-output regression.")
    six(p, [BLUE, BLUE, BLUE, BLUE, PURPLE, GREEN], ["nodes", "search", "database", "gear", "checklist", "check"],
        ["Questions in a tree", "Impurity", "14 deliveries", "Information gain", "ID3 and CART", "Stop in time"],
        [["Root node: the first question", "Split nodes: more questions", "Leaf nodes: the prediction",
          "Each answer, yes or no, sends", "a row down one branch", "*Follow the path to a leaf"],
         ["Gini = 1 - sum of p squared", "Pure node: 0", "50-50, two classes: 0.5",
          "Entropy: 0 pure, 1 bit at 50-50", "", "*Lower means more separated"],
         ["9 on time, 5 late", "Gini before any split:", "1 - (9/14)^2 - (5/14)^2 = 0.46",
          "Features: weather, demand,", "address", "*Start from the whole table"],
         ["Gain = before - weighted after", "Weather: 0.12 Gini, 0.25 bits", "Demand: 0.09 Gini, 0.15 bits",
          "Address: 0.03 Gini, 0.05 bits", "", "*Weather becomes the root"],
         ["ID3 (1986): entropy, one branch", "per category: 5 leaves here", "CART: binary splits on numbers",
          "or category groups: 7 leaves", "scikit-learn implements CART", "*Same data, different trees"],
         ["Limit growth: max_depth,", "min_samples_leaf, ccp_alpha", "scikit-learn 1.10: native splits",
          "on up to 255 categories, binary", "classification and regression", "*A pure tree can overfit"]])
    p.save(OUT + "bk_ml2_decision_tree")


def descent():
    p = Fig(1180, 610, "Gradient descent: following the slope of the error down to a good model",
            "Six numbered cards. Step 1, training is optimization: the error depends on the weights w, and the best "
            "model has the lowest error, here f of w equals 0.6 w squared. Step 2, the gradient is the slope of the "
            "error: 1.2 w, so 2.4 at w equals 2, 4.8 at 4, minus 3.6 at minus 3, and 0 at the minimum. Step 3, each "
            "step moves against the gradient, w new equals w minus the learning rate times the gradient; with "
            "learning rate 0.8, w goes from 4 to 0.16 to 0.01. Step 4, the step size matters: 0.1 still leaves w at "
            "1.11 after 10 steps, 1.7 overshoots and grows to 5.92, and real error surfaces have local minima, so the "
            "learning rate is a hyperparameter tuned on validation data. Step 5, the same steps fit models: gradient "
            "descent on the mean squared error finds the least-squares line, 52.07 plus 149.02 x, and logistic "
            "regression uses the sigmoid and log loss. Step 6, regularization adds a penalty, alpha times the size of "
            "the weights: L2 in ridge shrinks them, L1 in the lasso zeroes some, and the elastic net mixes both; scale "
            "the features first, and in scikit-learn 1.10 logistic regression takes alpha, with C deprecated.")
    six(p, [BLUE, BLUE, BLUE, RED, GREEN, PURPLE], ["gear", "search", "nodes", "warning", "check", "shield"],
        ["Error as a function", "The gradient", "Step downhill", "Step size", "Fit real models", "Regularize"],
        [["Prediction vs target: an error", "The error depends on the", "weights w: f(w) = 0.6 w^2",
          "Best model: lowest error", "", "*Training is optimization"],
         ["Slope of f: 1.2 w", "w = 2: +2.4, w = 4: +4.8", "w = -3: -3.6, w = 0: 0",
          "The sign shows where the", "error rises", "*Go the other way"],
         ["w new = w - rate x gradient", "Rate 0.8, from w = 4:", "4, then 0.16, then 0.01",
          "Steps shrink as the slope", "flattens near the minimum", "*Gradient descent"],
         ["Rate 0.1: w = 1.11 after 10", "Rate 1.7: overshoots, 5.92", "Real surfaces have local",
          "minima and many dimensions", "Tune the rate on validation data", "*A hyperparameter"],
         ["Linear: minimize mean squared", "error; descent and least", "squares agree: 52.07 + 149.02 x",
          "Logistic: sigmoid output,", "minimize the log loss", "*Same steps, other losses"],
         ["Loss + alpha x penalty", "L2 (ridge): shrink all weights", "L1 (lasso): zero some weights",
          "Elastic net: both; scale first", "sklearn 1.10: alpha, C deprecated", "*Trade fit for simplicity"]])
    p.save(OUT + "bk_ml2_gradient_descent")


def tuning():
    p = Fig(1180, 610, "Hyperparameter tuning: choosing settings on validation data, testing once",
            "Six numbered cards. Step 1, parameters such as weights are learned in training, while hyperparameters "
            "such as max_depth, the learning rate, or alpha are set before training and change the model, its "
            "training time, and its cost. Step 2, split the data: a training set to fit, a validation set to choose "
            "hyperparameters, and a test set used once at the end, because the validation score is biased by the "
            "choice. Step 3, k-fold cross-validation with k equal to 5 trains five times, each time validating on a "
            "different fold, and averages the scores. Step 4, grid search tries every combination: 5 depths times 5 "
            "leaf sizes is 25 settings and 125 fits with 5 folds; the best scored 0.868 in cross-validation and 0.857 "
            "on the test set. Step 5, randomized search samples a fixed number of settings, here 7 draws and 35 fits, "
            "and scored 0.865 and 0.852; integer ranges use randint, and the slide's uniform(15, 35, 5) raises a "
            "TypeError. Step 6, Bayesian search uses past results to pick the next setting, balancing exploration and "
            "exploitation; SageMaker AI automatic model tuning offers Bayesian, Hyperband, random, and grid "
            "strategies, and the original scikit-optimize repository was archived in 2024.")
    six(p, [BLUE, BLUE, BLUE, BLUE, BLUE, PURPLE], ["gear", "database", "nodes", "checklist", "search", "cloud"],
        ["Settings, not weights", "Three splits", "k-fold validation", "Grid search", "Randomized search",
         "Bayesian search"],
        [["Parameters: learned weights", "Hyperparameters: set before", "training: max_depth, rate, alpha",
          "They change accuracy, time,", "and compute cost", "*Tune what you set"],
         ["Training: fit the model", "Validation: choose settings", "Test: once, at the end",
          "The validation score is biased", "by the choice it made", "*Keep the test set unseen"],
         ["Split training data in k = 5", "Train on 4 folds, validate on 1", "Repeat with each fold",
          "Average the 5 scores", "", "*Every row validates once"],
         ["Every combination: 5 depths", "x 5 leaf sizes = 25 settings", "x 5 folds = 125 fits",
          "Best: CV 0.868, test 0.857", "Cost grows with each dimension", "*Exhaustive, not smart"],
         ["7 random settings = 35 fits", "Best: CV 0.865, test 0.852", "Integers: randint(15, 36)",
          "uniform(15, 35, 5) raises", "a TypeError", "*Cheaper, nearly as good"],
         ["Learns from past results", "Explore new regions, exploit", "promising ones", "SageMaker AI: Bayesian,",
          "Hyperband, random, grid", "*Smarter, partly parallel"]])
    p.save(OUT + "bk_ml2_tuning")


def ensembles():
    p = Fig(1180, 610, "Ensembles: bagging, random forests, boosting, and stacking",
            "Six numbered cards. Step 1, an ensemble combines the predictions of many models; one deep decision tree "
            "scores 1.000 on its training data and 0.838 on the test set. Step 2, bootstrap sampling draws rows with "
            "replacement, so each sample repeats some rows and leaves out others, about 37 percent of them on "
            "average. Step 3, bagging trains one tree per bootstrap sample and takes a vote, which lowers variance: "
            "10 trees score 0.877 on the test set. Step 4, a random forest also picks a random subset of features at "
            "every split, the square root of the number of features for classification by default; 100 trees score "
            "0.890. Step 5, boosting adds shallow trees one at a time, each fitted to the errors left by the trees "
            "before it, which lowers bias: on a curve, the mean squared error falls from 0.281 after 1 tree to 0.044 "
            "after 5 and 0.006 after 50; gradient boosting scores 0.878 and histogram-based boosting 0.892. Step 6, "
            "stacking trains a final model on the cross-validated predictions of different base models, here a "
            "random forest and gradient boosting under a logistic regression, scoring 0.883; AutoGluon stacks "
            "several layers.")
    six(p, [BLUE, BLUE, GREEN, GREEN, PURPLE, RED], ["nodes", "database", "checklist", "gear", "check", "robot"],
        ["Many models, one answer", "Bootstrap samples", "Bagging", "Random forest", "Boosting", "Stacking"],
        [["Combine many predictions", "One deep tree: train 1.000,", "test 0.838: high variance",
          "Ensembles cost more compute", "and are harder to explain", "*Average out instability"],
         ["Draw rows with replacement", "Some rows repeat, about 37%", "are left out of each sample",
          "Each model sees different data", "", "*Diversity from resampling"],
         ["One tree per bootstrap sample", "Vote or average the answers", "Lowers variance, not bias",
          "10 trees: test 0.877", "", "*Parallel and independent"],
         ["Bagged trees, plus a random", "feature subset at every split", "Default: sqrt(features)",
          "for classification", "100 trees: test 0.890", "*Decorrelated trees"],
         ["Shallow trees, one at a time,", "each fits the remaining error", "Curve MSE: 0.281, 0.044, 0.006",
          "after 1, 5, and 50 trees", "Boosting 0.878, histogram 0.892", "*Lowers bias, sequential"],
         ["Different base models", "A final model learns from their", "cross-validated predictions",
          "Forest + boosting: test 0.883", "AutoGluon stacks layers", "*Combine different strengths"]])
    p.save(OUT + "bk_ml2_ensembles")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    eda(); features(); trees(); descent(); tuning(); ensembles(); print("ok")
