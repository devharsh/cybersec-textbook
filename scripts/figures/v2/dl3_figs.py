import os
"""Application of Deep Learning to Text and Image Data, Module 3: images, convolution, CNNs, residual networks,
modern architectures, and transfer learning (Bedrock book)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from ml2_figs import six
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")


def images():
    p = Fig(1180, 610, "Images as data: tasks, pixels, channels, and tensors",
            "Six numbered cards. Step 1, computer vision tasks are image classification, which labels the whole "
            "image, object detection, which draws a box around each object, and semantic segmentation, which labels "
            "every pixel. Step 2, a grayscale image is a grid of 8-bit pixels where 0 is black and 255 is white, so "
            "198 is a light gray, 0.78 of white. Step 3, a pixel is addressed as image y, x, row first, with 0, 0 at "
            "the top left. Step 4, a color image has three channels, red, green, and blue, so one pixel such as 139, "
            "136, 128 is three numbers. Step 5, image files load as height by width by channels, while PyTorch wants "
            "channels first, and ToTensor also scales values from 0 to 255 into 0 to 1. Step 6, a 224 by 224 color "
            "image is 150,528 numbers, which is why images need architectures that share weights.")
    six(p, [BLUE, BLUE, BLUE, PURPLE, PURPLE, RED], ["camera", "desktop", "search", "chip", "gear", "warning"],
        ["Vision tasks", "Pixels", "Indexing", "Color channels", "Tensors", "Size"],
        [["Classification: one label", "Detection: a box per object", "Segmentation: a label per",
          "pixel", "", "*Pick the task"],
         ["8-bit grayscale: 0 to 255", "0 is black, 255 is white", "198 is light gray (0.78)",
          "Course notes: 198 near black,", "255 black: reversed", "*0 dark, 255 bright"],
         ["image[y, x]: row, then", "column", "[0, 0] is the top left", "[N-1, M-1] the bottom right",
          "", "*Rows first"],
         ["Red, green, blue channels", "One pixel: [139, 136, 128]", "An N x M x 3 array",
          "Each channel looks like a", "grayscale image", "*Three numbers per pixel"],
         ["Files load as (H, W, C)", "PyTorch wants (C, H, W)", "ToTensor scales 0-255 to", "0.0-1.0",
          "v2: ToImage + ToDtype", "*Channels first"],
         ["16 x 16 gray: 256 numbers", "224 x 224 color: 150,528", "A dense layer to 1,000",
          "units: 150 million weights", "", "*Share weights instead"]])
    p.save(OUT + "bk_dl3_images")


def convolution():
    p = Fig(1180, 610, "Convolution: one small kernel slid across the image",
            "Six numbered cards. Step 1, a kernel slides over the input and at each position multiplies and adds, so "
            "a 3 by 3 input and a 2 by 2 kernel give a 2 by 2 output of 19, 25, 37, and 43; deep learning libraries "
            "compute cross-correlation without flipping the kernel. Step 2, kernels detect structure, such as edges "
            "with a Laplace kernel or a 1, minus 1 pair, or sharpening and blurring. Step 3, the output size is n "
            "minus k plus 2p, divided by s, plus 1, with p the padding per side as PyTorch takes it. Step 4, without "
            "padding, each 5 by 5 layer removes 4 pixels, so shrinking 224 to 4 takes 55 layers, not the course's 44, "
            "and padding of 2 keeps 224. Step 5, stride skips positions: padding 2 and stride 2 halve 224 to 112. "
            "Step 6, a kernel spans all input channels and gives one output channel, so Conv2d 3 to 16 with 5 by 5 "
            "kernels has 1,216 weights, and a 1 by 1 convolution mixes channels without looking at neighbors.")
    six(p, [BLUE, BLUE, PURPLE, RED, PURPLE, GREEN], ["search", "eye", "checklist", "warning", "gear", "nodes"],
        ["Slide and sum", "What kernels find", "Output size", "Shrinking images", "Stride", "Channels"],
        [["Multiply and add at each", "position", "3x3 input, 2x2 kernel:", "19, 25, 37, 43",
          "(cross-correlation)", "*One kernel, every position"],
         ["Edges: Laplace kernel, or", "[1, -1] across a boundary", "Sharpening and blurring",
          "Learned kernels find their", "own patterns", "*Structure detectors"],
         ["(n - k + 2p) / s + 1", "p: padding per side, as", "PyTorch's padding=p",
          "5x5 on 224: 220 unpadded,", "224 with padding=2", "*Check every shape"],
         ["Each unpadded 5x5 layer", "removes 4 pixels", "224 to 4 takes 55 layers,", "not the course's 44",
          "Padding keeps the size", "*Too deep without stride"],
         ["Stride s skips positions", "padding=2, stride=2:", "224 becomes 112", "Fewer positions, less",
          "compute", "*Downsample on purpose"],
         ["A kernel spans all input", "channels: one output each", "Conv2d(3, 16, 5): 1,216",
          "weights", "1x1 conv: mixes channels", "*Channels in, channels out"]])
    p.save(OUT + "bk_dl3_convolution")


def cnn():
    p = Fig(1180, 610, "Convolutional neural networks: LeNet and the course's labs",
            "Six numbered cards. Step 1, a CNN stacks convolution, activation, and pooling blocks, then dense layers "
            "that classify. Step 2, pooling takes the maximum or average of each window, has no weights, and works "
            "on each channel separately, so 2 by 2 pooling halves height and width. Step 3, LeNet takes a 28 by 28 "
            "digit through 6 and then 16 channels of 5 by 5 convolutions with average pooling to 16 by 5 by 5, then "
            "dense layers of 120, 84, and 10, for 61,706 weights. Step 4, the labs' CIFAR-10 network turns a 32 by 32 "
            "image into 400 features after two convolution and max pooling blocks. Step 5, on 224 by 224 MINC "
            "material images the same blocks leave 44,944 features, so the first dense layer holds 1,438,240 weights "
            "against 7,632 in the convolutions. Step 6, the labs' Normalize with mean 0 and standard deviation 1 "
            "leaves every value unchanged.")
    six(p, [BLUE, BLUE, PURPLE, PURPLE, RED, RED], ["nodes", "gear", "chip", "camera", "warning", "checklist"],
        ["CNN layout", "Pooling", "LeNet", "CIFAR-10 lab", "MINC lab", "Normalization"],
        [["Convolution, activation,", "pooling, repeated", "Then flatten and dense",
          "layers that classify", "", "*Features, then a decision"],
         ["Max or average of each", "window; no weights", "Each channel separately",
          "2x2 halves height and", "width", "*Shrink, keep channels"],
         ["28x28 digit, 5x5 convs:", "6 then 16 channels", "Average pooling to 16x5x5",
          "Dense 120, 84, 10", "61,706 weights", "*The classic layout"],
         ["32x32 color images,", "10 classes", "Two conv and max pool", "blocks: 400 features",
          "", "*Small images, small net"],
         ["224x224 images, 6 classes", "Same blocks: 44,944", "features; dense layer",
          "1,438,240 weights vs", "7,632 in convolutions", "*Dense layers dominate"],
         ["Normalize(mean=0, std=1)", "changes nothing", "Pretrained models expect",
          "their own mean and std", "", "*Normalize on purpose"]])
    p.save(OUT + "bk_dl3_cnn")


def resnet():
    p = Fig(1180, 610, "Residual networks and batch normalization: making depth safe",
            "Six numbered cards. Step 1, adding layers to a plain network can raise even its training error, which "
            "He and colleagues called degradation and showed is not overfitting. Step 2, they also argued it is not "
            "vanishing gradients, since their plain networks used batch normalization and had healthy gradient "
            "norms; it is an optimization difficulty. Step 3, a residual block outputs x plus f of x, so with zero "
            "weights it is the identity and a deeper network can always match a shallower one. Step 4, through 50 "
            "tanh layers a plain chain passes a gradient of about 7 times 10 to the minus 15, while residual blocks "
            "pass about 1.4. Step 5, batch normalization standardizes each feature over the batch and then applies a "
            "learned scale and shift; PyTorch's momentum 0.1 weights the new batch by 0.1, the reverse of the slide's "
            "formula. Step 6, ResNet-18 has 17 convolutional layers and 1 fully connected layer.")
    six(p, [RED, RED, BLUE, BLUE, PURPLE, GREEN], ["warning", "search", "nodes", "gear", "checklist", "chip"],
        ["Degradation", "Not vanishing gradients", "Residual block", "Gradient flow", "Batch normalization",
         "ResNet-18"],
        [["Deeper plain networks get", "higher training error", "Not overfitting (He and",
          "colleagues, 2016)", "", "*Depth can hurt"],
         ["Their plain nets used batch", "norm; gradient norms were", "healthy", "An optimization difficulty,",
          "says the paper", "*Course notes: vanishing"],
         ["Output = x + f(x)", "Zero weights: the identity", "Deeper can always match",
          "shallower (nested classes)", "", "*Learn the change"],
         ["50 tanh layers:", "plain 7e-15", "residual 1.42", "The identity path carries",
          "the gradient", "*Gradients survive"],
         ["Standardize per batch, then", "learned scale and shift", "PyTorch momentum 0.1:",
          "new = 0.9 old + 0.1 batch", "(slide formula reversed)", "*Check the convention"],
         ["Stem 7x7 conv, then 4", "stages of 2 blocks of 2 convs", "17 convolutions + 1 dense",
          "= 18 weighted layers", "", "*Not 18 convolutions"]])
    p.save(OUT + "bk_dl3_resnet")


def modern():
    p = Fig(1180, 610, "From AlexNet to ConvNeXt: data, compute, and modernized convolutions",
            "Six numbered cards. Step 1, ImageNet, begun in 2009, now holds over 14 million images in 21,841 categories, and "
            "its ILSVRC-2012 subset has 1,000 classes with 1,281,167 training, 50,000 validation, and 100,000 test "
            "images. Step 2, AlexNet in 2012 had 60 million parameters, five convolutional and three fully connected "
            "layers, ReLU, dropout, and two GPUs, and won ILSVRC-2012 with 15.3 percent top-5 test error against "
            "26.2 percent. Step 3, ResNet in 2015 made networks of over 100 layers trainable. Step 4, ConvNeXt, first "
            "posted in January 2022, replaces ResNet's 7 by 7 stride 2 stem with a 4 by 4 stride 4 patchify layer. "
            "Step 5, its block is a 7 by 7 depthwise convolution, which mixes only within each channel, then "
            "LayerNorm and two 1 by 1 layers with a GELU between them, 79,296 weights per ConvNeXt-T block. Step 6, "
            "ConvNeXt-T has stages of 3, 3, 9, and 3 blocks and 28.6 million parameters, with 82.5 percent top-1 "
            "accuracy in torchvision.")
    six(p, [BLUE, BLUE, BLUE, PURPLE, PURPLE, GREEN], ["database", "chip", "nodes", "camera", "gear", "check"],
        ["ImageNet", "AlexNet (2012)", "ResNet (2015)", "ConvNeXt stem", "ConvNeXt block", "ConvNeXt-T"],
        [["Since 2009; now 14M+ images", "in 21,841 categories", "ILSVRC-2012: 1,000 classes,",
          "1,281,167 training images", "50,000 val, 100,000 test", "*Data at scale"],
         ["60M parameters; 5 conv and", "3 dense layers", "ReLU, dropout, two GPUs",
          "Top-5 test error 15.3%", "vs 26.2% for second place", "*Data plus GPUs"],
         ["Residual blocks", "Over 100 layers trained", "3.57% top-5 test error",
          "(ensemble, ILSVRC 2015)", "", "*Depth that works"],
         ["ResNet: 7x7 conv, stride 2,", "then max pool to 56x56", "ConvNeXt: 4x4 conv, stride 4",
          "Non-overlapping patches", "Posted January 2022", "*Patchify"],
         ["7x7 depthwise: spatial", "mixing within each channel", "LayerNorm, 1x1 up 4x, GELU,",
          "1x1 down; 79,296 weights", "per ConvNeXt-T block", "*Separate space and channels"],
         ["Stages 3, 3, 9, 3 blocks", "Channels 96 to 768", "28.6M parameters",
          "82.5% top-1 (torchvision)", "", "*A ConvNet for the 2020s"]])
    p.save(OUT + "bk_dl3_modern")


def transfer():
    p = Fig(1180, 610, "Transfer learning: reuse a pretrained network for a new task",
            "Six numbered cards. Step 1, a source dataset such as ImageNet trains the network, and a smaller target "
            "dataset, such as cat or not cat, defines the new problem; the course's slide calls the cat dataset a "
            "source dataset by mistake. Step 2, copy the pretrained weights into the target network. Step 3, replace "
            "the output layer with a new, randomly initialized one for the target classes, such as 768 to 6 in "
            "ConvNeXt-T, 4,614 weights. Step 4, train the new layer from scratch and fine-tune the rest with a small "
            "learning rate and few epochs, or freeze the body and train only the head. Step 5, preprocess as the "
            "pretrained weights expect: torchvision's ConvNeXt weights expect ImageNet mean and standard deviation, "
            "which Lab 6 omits. Step 6, transfer works when the source is broad: features learned on digits 0 to 4 "
            "gave 0.885 accuracy on digits 5 to 9 against 0.929 from raw pixels.")
    six(p, [BLUE, BLUE, PURPLE, PURPLE, RED, RED], ["database", "document", "gear", "chip", "warning", "search"],
        ["Source and target", "Copy the weights", "New output layer", "Train", "Preprocess to match",
         "Broad sources"],
        [["Source: large, general data", "(ImageNet)", "Target: the new task", "(cat or not cat)",
          "Slide swaps the two names", "*Two datasets"],
         ["Build the target network", "Copy the pretrained", "parameters", "Many are downloadable",
          "(torchvision, Hugging Face)", "*Start from learned features"],
         ["Replace the head with random", "weights for the target", "classes", "ConvNeXt-T: 768 to 6,",
          "4,614 weights", "*New classes, new head"],
         ["Head from scratch; body", "fine-tuned with a small", "learning rate, few epochs",
          "Or freeze the body: train", "only 4,614 of 27.8M", "*Cheap to expensive"],
         ["Pretrained weights expect", "ImageNet mean and std", "Lab 6 normalizes with",
          "mean 0, std 1: a mismatch", "", "*Use the weights' transforms"],
         ["Digits 0-4 features on 5-9:", "0.885 vs 0.929 from pixels", "Narrow sources transfer",
          "poorly", "", "*Diverse source data"]])
    p.save(OUT + "bk_dl3_transfer")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    images(); convolution(); cnn(); resnet(); modern(); transfer(); print("ok")
