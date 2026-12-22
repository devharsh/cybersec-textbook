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


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    images(); convolution(); cnn(); print("ok")
