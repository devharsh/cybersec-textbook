import os
"""Application of Deep Learning to Text and Image Data, Module 1: neural networks, training, and architectures
(Bedrock book)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from ml2_figs import six
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")


def network():
    p = Fig(1180, 610, "A neural network: forward pass, loss, and backpropagation",
            "Six numbered cards. Step 1, a neuron multiplies its inputs by weights, adds a bias, and applies an "
            "activation; one neuron with a sigmoid is logistic regression. Step 2, hidden layers with nonlinear "
            "activations, sigmoid, tanh, or ReLU, let the network learn patterns no line can separate, such as XOR. "
            "Step 3, in the course's example, inputs 0.5 and 0.1 reach hidden neurons with weighted sums 0.1 and "
            "0.13, sigmoid outputs 0.525 and 0.532, and an output of 0.611, so the point is class 1. Step 4, the loss "
            "compares the output with the label; for the label 1 the cross-entropy is 0.493. Step 5, backpropagation "
            "applies the chain rule from the output back to every weight: the gradient for w5 is minus 0.207, matching "
            "a numerical check, and a step with learning rate 0.5 moves w5 from 0.45 to 0.554. Step 6, one pass of "
            "all training data forward and back is an epoch; after 5,000 epochs a network with four hidden neurons "
            "solves XOR.")
    six(p, [BLUE, BLUE, BLUE, RED, PURPLE, GREEN], ["gear", "nodes", "chip", "warning", "search", "check"],
        ["A neuron", "Hidden layers", "Forward pass", "Loss", "Backpropagation", "Epochs"],
        [["Weighted sum of inputs + bias", "then an activation", "One sigmoid neuron is",
          "logistic regression", "", "*The building block"],
         ["Nonlinear activations:", "sigmoid, tanh, ReLU", "Output: sigmoid, softmax,",
          "or linear for regression", "Learns XOR; no line can", "*Depth adds patterns"],
         ["Inputs 0.5, 0.1", "Hidden sums 0.1, 0.13", "Sigmoid outputs 0.525, 0.532",
          "Output 0.611: class 1", "", "*Input to output"],
         ["Compare output with label", "Label 1, output 0.611:", "cross-entropy 0.493",
          "The loss drives every", "weight change", "*How wrong is it?"],
         ["Chain rule from output back", "dL/dw5 = (o - y) x h2", "= -0.207; numerical check agrees",
          "Rate 0.5: w5 0.45 to 0.554", "", "*Output to input"],
         ["One pass of all data forward", "and back is one epoch", "XOR solved after 5,000",
          "epochs, 4 hidden neurons", "", "*Repeat until good enough"]])
    p.save(OUT + "bk_dl1_network")


def training():
    p = Fig(1180, 610, "Training a network: batch size, and three ways to stop overfitting",
            "Six numbered cards. Step 1, full-batch gradient descent uses every row for each update, one update per "
            "epoch, which is accurate but slow and memory-hungry. Step 2, stochastic gradient descent updates after "
            "every row, 100 updates per epoch on 100 rows, which is noisy but fast to start. Step 3, mini-batch "
            "gradient descent uses small batches, here 16 rows and 7 updates per epoch, the usual choice; the batch "
            "should fill the hardware without running out of memory. Step 4, early stopping watches validation loss and "
            "stops when it stops improving: 42 epochs instead of 2,882, with test accuracy 0.875 against 0.850 for the "
            "unregularized network that reached 1.000 on training data. Step 5, weight decay adds a penalty on large "
            "weights, alpha 0.1 here, giving test accuracy 0.881; with Adam, decoupled weight decay as in AdamW is not "
            "the same as an L2 penalty. Step 6, dropout zeroes each unit with probability p during training and scales "
            "the rest by 1 over 1 minus p, so evaluation uses the full network unchanged.")
    six(p, [BLUE, BLUE, BLUE, GREEN, GREEN, GREEN], ["database", "gear", "nodes", "clock", "shield", "cross"],
        ["Full batch", "Stochastic", "Mini-batch", "Early stopping", "Weight decay", "Dropout"],
        [["Every row for each update", "1 update per epoch", "Accurate gradient, but slow",
          "and memory-hungry", "", "*Smooth, costly steps"],
         ["Update after every row", "100 updates per epoch", "on 100 rows", "Noisy steps, fast start",
          "", "*Cheap, noisy steps"],
         ["Batches of, say, 16 rows", "7 updates per epoch", "Fill the hardware, not",
          "past its memory", "", "*The usual choice"],
         ["Stop when validation loss", "stops improving", "42 epochs, not 2,882",
          "Test 0.875 vs 0.850", "(train 1.000 when unchecked)", "*Before it memorizes"],
         ["Penalty on large weights", "alpha 0.1: test 0.881", "With Adam, use decoupled",
          "decay (AdamW), not only L2", "", "*Keep weights small"],
         ["Zero each unit with prob. p", "Scale survivors by 1/(1 - p)", "Evaluation: full network,",
          "no change needed", "PyTorch: nn.Dropout(p)", "*Train only"]])
    p.save(OUT + "bk_dl1_training")


def architecture():
    p = Fig(1180, 610, "Matching the architecture to the data: weight sharing for images and text",
            "Six numbered cards. Step 1, the architecture should match the structure of the data, as a building's "
            "plan matches its use. Step 2, tables have no order between columns, so dense layers fit them. Step 3, an "
            "image has a two-dimensional grid of pixels, and flattening it into a row throws the neighborhoods away; "
            "a dense layer from a 224 by 224 color image to 1,000 neurons has 150,529,000 weights. Step 4, text is a "
            "sequence whose order matters. Step 5, convolutional networks share one small filter across every "
            "position: 64 filters of 3 by 3 by 3 need 1,792 weights, and a filter finds a pattern wherever it "
            "appears; LeCun and colleagues trained such a network on ZIP Code digits in 1989. Step 6, recurrent "
            "networks share the same weights across every time step of a sequence; later modules cover both.")
    six(p, [BLUE, BLUE, RED, RED, GREEN, GREEN], ["document", "database", "camera", "envelope", "nodes", "clock"],
        ["Structure first", "Tables", "Images", "Text", "Convolution", "Recurrence"],
        [["Match the architecture to", "the structure of the data", "Like a floor plan to the",
          "building's use", "", "*Not one size for all"],
         ["Rows of features with no", "order between columns", "Dense layers fit them",
          "", "", "*Fully connected"],
         ["A 2D grid of pixels", "Dense layer, 224 x 224 x 3", "to 1,000 neurons:",
          "150,529,000 weights", "", "*Too many weights"],
         ["A sequence: order matters", "dog bites man is not", "man bites dog",
          "Lengths vary", "", "*Time steps"],
         ["One small filter shared", "across every position", "64 filters of 3x3x3: 1,792",
          "Finds a pattern anywhere", "LeCun and colleagues, 1989", "*Share weights in space"],
         ["The same weights at every", "time step of a sequence", "Order kept, length free",
          "Covered with text in", "the next module", "*Share weights in time"]])
    p.save(OUT + "bk_dl1_architecture")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    network(); training(); architecture(); print("ok")
