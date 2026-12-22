import os
"""Application of Deep Learning to Text and Image Data, Module 2: text, embeddings, RNNs, and transformers
(Bedrock book)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from ml2_figs import six
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")


def nlp():
    p = Fig(1180, 610, "Natural language processing: why text is hard, and what NLP does with it",
            "Six numbered cards. Step 1, text is unstructured and ambiguous: one sentence can have several meanings, "
            "idioms do not mean their words, and sarcasm says the opposite. Step 2, a word-list sentiment scorer gets "
            "one of six test sentences right, failing on negation, an idiom, sarcasm, slang, and the medical phrase "
            "tested positive. Step 3, other challenges are data volume, domain vocabulary, and noisy text, at every "
            "linguistic level from sounds and word forms to syntax, meaning, and context. Step 4, NLP covers "
            "understanding, NLU, and generation, NLG: sentiment analysis, named entity recognition, translation, "
            "classification, summarization, question answering, and information extraction. Step 5, approaches moved "
            "from hand-written rules to statistical machine learning to deep learning. Step 6, on AWS, Amazon "
            "Comprehend and Amazon Translate offer ready-made NLP, and Amazon Bedrock offers foundation models for "
            "the rest.")
    six(p, [RED, RED, RED, BLUE, BLUE, GREEN], ["document", "warning", "database", "nodes", "gear", "cloud"],
        ["Ambiguous text", "Word lists fail", "More challenges", "NLU and NLG", "Approaches", "On AWS"],
        [["One sentence, several meanings", "Idioms: break the ice", "Sarcasm: says the opposite",
          "Negation: not bad", "", "*Meaning is in context"],
         ["Counting good and bad words:", "1 of 6 sentences right", "Fails on negation, idiom,",
          "sarcasm, slang, and tested", "positive in a medical note", "*Words are not meaning"],
         ["Data volume", "Domain vocabulary", "Noisy, misspelled text",
          "Levels: sounds, word forms,", "syntax, meaning, context", "*Hard at every level"],
         ["Understanding (NLU) and", "generation (NLG): sentiment,", "entities, translation,",
          "classification, summaries,", "questions, extraction", "*Many tasks, one field"],
         ["Hand-written rules", "Statistical machine learning", "Deep learning: embeddings,",
          "recurrent networks,", "then transformers", "*Learn from data"],
         ["Amazon Comprehend: entities,", "sentiment, key phrases", "Amazon Translate",
          "Amazon Bedrock: foundation", "models for the rest", "*Build or call a service"]])
    p.save(OUT + "bk_dl2_nlp")


def processing():
    p = Fig(1180, 610, "Processing text into features: cleaning, counting, and weighting",
            "Six numbered cards. Step 1, clean and tokenize the text, lowercase, strip punctuation, and split into "
            "tokens. Step 2, reduce words to a base form: stemming cuts suffixes by rule, while lemmatization uses a "
            "dictionary and the part of speech, so it handles irregular forms. Step 3, bag of words counts each "
            "vocabulary word per document and ignores order. Step 4, term frequency divides a count by the "
            "document's length: the appears 2 times in 5 words, 0.4; scikit-learn's TfidfVectorizer with use_idf "
            "False instead scales counts to unit length, 0.756, and needs norm l1 to give 0.4. Step 5, inverse "
            "document frequency down-weights common words; scikit-learn computes the natural log of 1 plus n over 1 "
            "plus df, plus 1, so the scores 1.0 and goalie 1.693. Step 6, n-grams keep short phrases such as ice "
            "cream, but the vocabulary grows from 9 to 20 to 30 features on three sentences.")
    six(p, [BLUE, BLUE, BLUE, PURPLE, PURPLE, RED], ["document", "gear", "database", "search", "checklist", "warning"],
        ["Clean and tokenize", "Stem or lemmatize", "Bag of words", "Term frequency", "Inverse document freq.",
         "N-grams"],
        [["Lowercase, strip punctuation", "Split into tokens", "Stop words: remove with care",
          "", "", "*Shape the raw text"],
         ["Stemming: rules cut suffixes", "Lemmatization: dictionary and", "part of speech; handles",
          "irregular forms such as", "taught and brought", "*Base forms"],
         ["Count each vocabulary word", "per document", "Word order is lost",
          "A sparse row per document", "", "*Counts as features"],
         ["TF = count / words: 2/5 = 0.4", "use_idf=False gives 0.756:", "counts scaled to unit length",
          "norm='l1' gives the 0.4", "", "*Check the normalization"],
         ["Common words weigh less", "sklearn: ln((1+n)/(1+df)) + 1", "the: 1.0, goalie: 1.693",
          "TF-IDF = TF x IDF", "", "*Rare words stand out"],
         ["Keep phrases: ice cream,", "New York", "Features: 9 words, 20 with", "pairs, 30 with triples",
          "on three sentences", "*Watch the vocabulary grow"]])
    p.save(OUT + "bk_dl2_processing")


def embeddings():
    p = Fig(1180, 610, "Word embeddings: dense vectors that place similar words close together",
            "Six numbered cards. Step 1, WordNet, a hand-built English lexical database, links words by synonym and "
            "other relations but misses new words, phrases, and shades of meaning. Step 2, one-hot vectors give every "
            "pair of words a cosine similarity of 0, so king and queen look unrelated. Step 3, the distributional "
            "idea: words that appear in similar contexts have similar meanings; in a toy corpus, count-based vectors "
            "give king and queen a cosine of 0.98 and king and mouse 0.05. Step 4, word2vec, from Mikolov and "
            "colleagues in 2013, learns vectors by predicting: skip-gram predicts context words from a center word, "
            "CBOW predicts the center word from its context, and negative sampling contrasts true pairs with random "
            "ones. Step 5, GloVe, from Pennington, Socher, and Manning in 2014, fits a weighted least-squares model "
            "to global co-occurrence counts. Step 6, fastText, from Bojanowski and colleagues, builds a word from "
            "character n-grams, so an unseen word such as walked shares pieces with walks.")
    six(p, [RED, RED, BLUE, BLUE, BLUE, GREEN], ["document", "cross", "nodes", "gear", "database", "check"],
        ["WordNet", "One-hot vectors", "Meaning from context", "word2vec", "GloVe", "fastText"],
        [["Hand-built English lexicon:", "synonyms, hypernyms, parts", "Misses new words, phrases,",
          "and shades of meaning", "", "*Coverage by hand"],
         ["One 1 per word, all else 0", "Every pair has cosine 0", "king and queen look unrelated",
          "Vocabulary-sized and sparse", "", "*No similarity"],
         ["Similar contexts, similar", "meanings", "Toy corpus: king-queen 0.98,",
          "king-mouse 0.05", "", "*Dense vectors"],
         ["Mikolov and colleagues, 2013", "Skip-gram: center to context", "CBOW: context to center",
          "Negative sampling: contrast", "true and random pairs", "*Learn by predicting"],
         ["Pennington and colleagues,", "2014: weighted least squares", "on global co-occurrence",
          "counts, not a deep network", "", "*Learn from counts"],
         ["A word is a bag of character", "n-grams: walks and the unseen", "walked share wal, alk",
          "Handles rare and new words", "Bojanowski and colleagues, 2017", "*Subword pieces"]])
    p.save(OUT + "bk_dl2_embeddings")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    nlp(); processing(); embeddings(); print("ok")
