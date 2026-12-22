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


def rnn():
    p = Fig(1180, 610, "Recurrent neural networks: one set of weights carried across time",
            "Six numbered cards. Step 1, a recurrent unit takes the current input X t and the previous hidden state H t "
            "minus 1 and produces the output O t and the new hidden state H t, with the same weights at every step. "
            "Step 2, order matters: dog bites man and man bites dog have the same bag of words but different final RNN "
            "states. Step 3, inputs and outputs combine as one to many, many to one, or many to many, as in captioning, "
            "sentiment, translation, and tagging. Step 4, training runs backpropagation through time, and long "
            "sequences make gradients vanish or explode and make training slow and sequential. Step 5, gated units "
            "help: the LSTM of 1997 has input and output gates and a separate cell state, with a forget gate "
            "added in 2000, and the later GRU of 2014 has reset and update gates and no separate cell state. Step 6, the course's sentiment model "
            "pads reviews to 50 tokens, looks up frozen 300-dimensional GloVe vectors, runs a two-layer RNN with "
            "88,064 weights, and classifies from the last time step.")
    six(p, [BLUE, BLUE, BLUE, RED, GREEN, PURPLE], ["nodes", "gear", "document", "warning", "lock", "chip"],
        ["A recurrent unit", "Order matters", "Input and output shapes", "Training troubles", "Gated units",
         "The course's model"],
        [["Inputs: X(t) and H(t-1)", "Outputs: O(t) and H(t)", "Same weights at every step",
          "Stack layers for depth", "", "*A memory of the sequence"],
         ["dog bites man and", "man bites dog: same bag", "of words, different final",
          "RNN states (distance 2.39)", "", "*Sequence, not a set"],
         ["One to many: captioning", "Many to one: sentiment", "Many to many: translation",
          "(encoder-decoder) and", "tagging each token", "*Pick the pattern"],
         ["Backpropagation through time", "Gradients vanish or explode", "over long sequences",
          "Steps run one after another,", "so training is slow", "*Early words fade"],
         ["LSTM (1997): input and output", "gates, cell state; forget", "gate added in 2000",
          "GRU (2014): reset and", "update gates, no cell state", "*Gates protect memory"],
         ["Pad reviews to 50 tokens", "Frozen 300-d GloVe vectors", "Two-layer RNN: 88,064",
          "weights, hidden size 128", "Classify the last step", "*Sentiment from reviews"]])
    p.save(OUT + "bk_dl2_rnn")


def transformer():
    p = Fig(1180, 610, "From encoder-decoder RNNs to attention and transformers",
            "Six numbered cards. Step 1, sequence to sequence models map an input sequence to an output sequence of "
            "another length, as in translation and summarization. Step 2, an RNN encoder squeezes the input into one "
            "fixed-length context vector, a bottleneck for long sentences. Step 3, attention, from Bahdanau, Cho, and "
            "Bengio in 2014, lets the decoder weigh every encoder state at each output step. Step 4, self-attention "
            "turns each token into a query, key, and value, scores every pair by the dot product divided by the square "
            "root of the key size, and mixes the values with softmax weights. Step 5, attention alone ignores order: "
            "shuffling the tokens only shuffles the outputs, so the 2017 transformer adds positional encodings to the "
            "embeddings, keeping the width, rather than concatenating them. Step 6, BERT is an encoder-only "
            "transformer pretrained by masking words, and Lab 5 fine-tunes DistilBERT, 40 percent smaller and 60 "
            "percent faster, training 592,130 classifier weights while the encoder stays frozen.")
    six(p, [BLUE, RED, BLUE, PURPLE, PURPLE, GREEN], ["document", "warning", "search", "nodes", "checklist", "cloud"],
        ["Sequence to sequence", "The bottleneck", "Attention", "Self-attention", "Positions", "BERT and Lab 5"],
        [["Input and output sequences", "of different lengths", "Translation, summaries,",
          "speech recognition", "", "*Encoder, then decoder"],
         ["An RNN encoder squeezes the", "whole input into one", "fixed-length context vector",
          "Long sentences lose detail", "", "*One vector is too small"],
         ["Bahdanau, Cho, Bengio, 2014", "The decoder weighs every", "encoder state at each step",
          "Weights show what it reads", "", "*Look back at the input"],
         ["Query, key, value per token", "Score = Q K / sqrt(d)", "Softmax, then mix the values",
          "Many heads in parallel", "", "*Every token sees all"],
         ["Shuffle tokens: outputs only", "shuffle; order is invisible", "Transformer (2017) adds",
          "positional encodings: width", "stays 8, concatenating gives 16", "*Add, not concatenate"],
         ["BERT: encoder-only, masked", "words; DistilBERT: 40% smaller,", "60% faster", "Lab 5 trains 592,130",
          "classifier weights only", "*Pretrain, then adapt"]])
    p.save(OUT + "bk_dl2_transformer")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    nlp(); processing(); embeddings(); rnn(); transformer(); print("ok")
