# Deep Learning - Topic-Wise Questions

> Source PDF: `Deep_Learning_Topic_Wise_Questions.pdf`  
> Pages: 445

Image placements are marked inline as `![image qNNNN #k](../images/qNNNN/<file>.png)` — the path is relative to this Markdown file inside `extracted/`.

---

<!-- page 1 -->

Deep Learning

Topic-Wise Question Bank (1054 unique questions from 38 papers)

Topics Overview

• 1. Perceptrons, MLPs & Activation Functions — 61 questions

• 2. Backpropagation & Gradient Descent — 37 questions

• 3. Loss Functions & Optimization — 25 questions

• 4. Regularization, Generalization & Normalization — 42 questions

• 5. Convolutional Neural Networks (CNNs) — 30 questions

• 6. Recurrent Neural Networks (RNN, LSTM, GRU) — 39 questions

• 7. Attention & Transformers — 129 questions

• 9. Initialization, Hyperparameters & Evaluation — 8 questions

• General / Other Deep Learning Concepts — 683 questions

<!-- page 2 -->

1. Perceptrons, MLPs & Activation Functions (61 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#1 (ID: 6406532266894)

Question 1 : 6406532266894
Total Mark : 2.00 | Type : SA
A neuron takes an input vector
, weight vector
, and bias
. The neuron uses Parametric ReLU
activation function parameterized by
:
Calculate the exact activation output
for this neuron. Enter the answer correct to one decimal place.
Answer (Numeric):
Answer
Accepted Answer : -0.1

[2] Source: 01_BUNDLE 54_paper_1.pdf | Q#8 (ID: 6406532266900)

Question 8 : 6406532266900
Total Mark : 2.00 | Type : MSQ
Consider a feedforward neural network with
hidden layers. The pre-activation at layer is
and the activation is
, where is the activation function. Suppose every hidden-layer activation is the identity function
, and the output
activation is linear. Which of the following statements are correct?
OPTIONS :
The entire network computes a function of the form
for some single matrix
and vector , regardless of the number of hidden
layers.
Adding more hidden layers with identity activations increases the representational capacity beyond that of a
single-layer linear model.
Replacing the identity activation with a nonlinear function such as sigmoid enables the network to learn nonlinear
decision boundaries.
With identity activations, the network can still learn arbitrary decision boundaries provided enough hidden neurons are
used.

<!-- page 3 -->

![image q0002 #1](../images/q0002/q0002_p003_01.png)

[3] Source: 01_BUNDLE 54_paper_2.pdf | Q#2 (ID: 6406532280157)

Question 2 : 6406532280157
Total Mark : 3.00 | Type : MSQ
Consider backpropagation in a feedforward neural network with sigmoid activations
and cross-entropy loss. Which of the
following statements are correct?
OPTIONS :
The gradient at each layer depends on the gradient propagated from the layer above it.
Since
, repeated multiplication of these factors across many layers can cause gradients to shrink toward zero.
A very large gradient can cause excessively large weight updates, potentially making training unstable.
Small gradients always cause the loss to decrease during training.

[4] Source: 01_BUNDLE 54_paper_2.pdf | Q#4 (ID: 6406532280159)

Question 4 : 6406532280159
Total Mark : 2.00 | Type : SA
Compute the network output
under Scenario A (ReLU).
Answer (Numeric):
Answer
Accepted Answer : 1

<!-- page 4 -->

![image q0004 #1](../images/q0004/q0004_p004_01.png)

[5] Source: 01_BUNDLE 54_paper_2.pdf | Q#7 (ID: 6406532280162)

Question 7 : 6406532280162
Total Mark : 2.00 | Type : MCQ
In Scenario B, the Maxout neuron receives the same pre-activations as ReLU. Will this unit's weights receive a
non-zero gradient
during backpropagation?
OPTIONS :
Yes
No

[6] Source: 02_BUNDLE 44_paper_1.pdf | Q#4 (ID: 6406532135780)

Question 4 : 6406532135780
Total Mark : 3.00 | Type : MCQ
Consider a XOR function for input
, where the points
belong to one class and
belong to another
class. It is not possible to separate these two classes by using a linear decision boundary. We consider a neural
network with: •
Input
• One hidden layer with 2 neurons and ReLU activation • Output layer: one neuron with linear activation
The network is defined as:
Consider the weight matrices:
Can this network correctly classify XOR using a threshold at
?
OPTIONS :
Yes
No

<!-- page 5 -->

![image q0006 #1](../images/q0006/q0006_p005_01.png)

[7] Source: 02_BUNDLE 44_paper_1.pdf | Q#6 (ID: 6406532135772)

Question 6 : 6406532135772
Total Mark : 0.00 | Type : COMPREHENSION
Consider a neural network with the following architecture: • Input:
, Output:
. •
hidden layers with sigmoid(logistic) as
the activation function, where each hidden layer has neurons. One neuron in the output layer with sigmoid as the
activation
function. • All the weights are initialized as zero. Ignore the biases. Based on the above data, answer the given
subquestions.

![image q0007 #1](../images/q0007/q0007_p005_01.png)

[8] Source: 02_BUNDLE 44_paper_1.pdf | Q#8 (ID: 6406532135774)

Question 8 : 6406532135774
Total Mark : 2.00 | Type : SA
What will be the output if we change the activation function in the outer layer to linear?
Answer (Numeric):
Answer
Accepted Answer : 0

<!-- page 6 -->

![image q0008 #1](../images/q0008/q0008_p006_01.png)

[9] Source: 03_BUNDLE 45_paper_1.pdf | Q#7 (ID: 6406531862733)

Question 7 : 6406531862733
Total Mark : 3.00 | Type : MSQ
Why is the sigmoid activation function often preferred over the step activation
function in neural networks?
OPTIONS :
The sigmoid is differentiable, allowing gradient-based optimization methods like
backpropagation.
The step function is non-differentiable and does not support learning through gradient
descent.
The sigmoid function completely avoids vanishing gradient problems.
The step function outputs values in the range (0,1), whereas the sigmoid outputs only
discrete values {0,1}.

[10] Source: 03_BUNDLE 45_paper_1.pdf | Q#8 (ID: 6406531862734)

Question 8 : 6406531862734
Total Mark : 3.00 | Type : MSQ
Consider the sigmoid activation function defined as:
Assume that the weight
is a positive quantity (
). Select all the correct
statements regarding the parameters
and :
OPTIONS :
Increasing the value of shifts the sigmoid function to the left (towards negative
infinity).
Increasing the value of shifts the sigmoid function to the right (towards positive
infinity).
Increasing the value of
increases the slope of the sigmoid function.
Increasing the value of
decreases the slope of the sigmoid function.

[11] Source: 03_BUNDLE 45_paper_1.pdf | Q#23 (ID: 6406531859437)

Question 23 : 6406531859437
Total Mark : 2.00 | Type : MSQ

Which of the following statements are true for the saturated neurons problem?
Select all that apply.
OPTIONS :
ReLU activation function is preferred over tanh, as it is less likely to saturate.
Tanh is preferred over sigmoid as it solves the problem of neuron saturation.
Leaky ReLU mitigates the problem of neuron saturation compared to ReLU.

<!-- page 7 -->

If a neuron saturates in a network, the weights do not get updated further.

[12] Source: 03_BUNDLE 45_paper_1.pdf | Q#24 (ID: 6406531859438)

Question 24 : 6406531859438
Total Mark : 3.00 | Type : MSQ
You are training a deep feedforward neural network (100 layers) for binary
classification with a sigmoid output with tanh activation in some hidden layers
and ReLU activations in some hidden layers. You notice that gradients in some
layers vanish early, preventing those weights from updating, even though the
network hasn’t converged. Which of the following fixes could help?
OPTIONS :
Increase the size of your training set
Replace ReLU activations with leaky ReLUs
Use appropriate weight initialization

[13] Source: 04_BUNDLE 32_paper_1.pdf | Q#3 (ID: 6406531433695)

Question 3 : 6406531433695
Total Mark : 2.00 | Type : MCQ
How does unsupervised layerwise pretraining help in alleviating the vanishing gradient problem?
OPTIONS :
It allows the network to learn a better representation of the data in each layer, which leads to better-initialized weights
for subsequent
supervised training.
It adds skip connections to the network, which are then removed before the supervised training.
It replaces the sigmoid functions with ReLU functions during the pretraining phase.
It regularizes the network’s weights, making them smaller and less likely to cause the gradients to explode.

![image q0013 #1](../images/q0013/q0013_p007_01.png)

[14] Source: 04_BUNDLE 32_paper_2.pdf | Q#3 (ID: 6406531433268)

Question 3 : 6406531433268
Total Mark : 2.00 | Type : MCQ
How does unsupervised layerwise pretraining help in alleviating the vanishing
gradient problem?
OPTIONS :

It allows the network to learn a better representation of the data in each layer, which
leads to better-initialized weights for subsequent supervised training.
It adds skip connections to the network, which are then removed before the
supervised training.

<!-- page 8 -->

It replaces the sigmoid functions with ReLU functions during the pretraining phase.
It regularizes the network’s weights, making them smaller and less likely to cause the
gradients to explode.

[15] Source: 04_BUNDLE 32_paper_3.pdf | Q#3 (ID: 6406531415122)

Question 3 : 6406531415122
Total Mark : 2.00 | Type : MCQ
How does unsupervised layerwise pretraining help in alleviating the vanishing gradient problem?
OPTIONS :
It allows the network to learn a better representation of the data in each layer, which leads to better-initialized weights
for subsequent
supervised training.
It adds skip connections to the network, which are then removed before the supervised training.
It replaces the sigmoid functions with ReLU functions during the pretraining phase.
It regularizes the network’s weights, making them smaller and less likely to cause the gradients to explode.

![image q0015 #1](../images/q0015/q0015_p008_01.png)

[16] Source: 04_BUNDLE 32_paper_4.pdf | Q#3 (ID: 6406531415541)

Question 3 : 6406531415541
Total Mark : 2.00 | Type : MCQ
How does unsupervised layerwise pretraining help in alleviating the vanishing gradient problem?
OPTIONS :
It allows the network to learn a better representation of the data in each layer, which leads to better-initialized weights
for subsequent
supervised training.
It adds skip connections to the network, which are then removed before the supervised training.
It replaces the sigmoid functions with ReLU functions during the pretraining phase.
It regularizes the network’s weights, making them smaller and less likely to cause the gradients to explode.

<!-- page 9 -->

![image q0016 #1](../images/q0016/q0016_p009_01.png)

[17] Source: 04_BUNDLE 32_paper_5.pdf | Q#3 (ID: 6406531424262)

Question 3 : 6406531424262
Total Mark : 2.00 | Type : MCQ
How does unsupervised layerwise pretraining help in alleviating the vanishing gradient problem?
OPTIONS :
It allows the network to learn a better representation of the data in each layer, which leads to better-initialized weights
for subsequent
supervised training.
It adds skip connections to the network, which are then removed before the supervised training.
It replaces the sigmoid functions with ReLU functions during the pretraining phase.
It regularizes the network’s weights, making them smaller and less likely to cause the gradients to explode.

![image q0017 #1](../images/q0017/q0017_p009_01.png)

[18] Source: 04_BUNDLE 32_paper_6.pdf | Q#3 (ID: 6406531423399)

Question 3 : 6406531423399
Total Mark : 2.00 | Type : MCQ
How does unsupervised layerwise pretraining help in alleviating the vanishing gradient problem?
OPTIONS :
It allows the network to learn a better representation of the data in each layer, which leads to better-initialized weights
for subsequent
supervised training.
It adds skip connections to the network, which are then removed before the supervised training.
It replaces the sigmoid functions with ReLU functions during the pretraining phase.

<!-- page 10 -->

It regularizes the network’s weights, making them smaller and less likely to cause the gradients to explode.

![image q0018 #1](../images/q0018/q0018_p010_01.png)


<!-- figure: image #9, PDF page 10, match=page-order 0.045 -->
<details open>
<summary><b>OCR of the figure image (image #9, PDF page 10)</b></summary>

A dataset is given by

$$X = \begin{bmatrix} 1 & 2 & 0 & 5 & 0 \\ 1 & 0 & 3 & 0 & 0 \\ 1 & 1 & 0 & 1 & 1 \\ 1 & -1 & 0 & 0 & 0 \end{bmatrix}, \quad y = \begin{bmatrix} 10 \\ 6 \\ 5 \\ 2 \end{bmatrix}$$

The rows of $X$ represent samples and the columns represent features, with the first column corresponds the bias term. We use a linear regression neuron where the prediction $\hat{y}_i$ for a sample $x_i$ is given by the linear combination $\hat{y}_i = z_i = \sum_{j=0}^{4} w_j x_{ij}$.

The weights are updated using Stochastic Gradient Descent (SGD) for one epoch (i.e., once for each of the 4 samples). The loss function is the Mean Squared Error, $L = (\hat{y} - y)^2$. If all weights are initialized to $w_j = 0.5$, which of the following weights is updated the *fewest* number of times?

</details>

<!-- duplicate/continuation: image #52 (PDF page 174) -> image #9 -->
> _Image #52 (PDF page 174): Exact duplicate of Page 9. — same figure as image #9 above._

[19] Source: 04_BUNDLE 32_paper_7.pdf | Q#3 (ID: 6406531428199)

Question 3 : 6406531428199
Total Mark : 2.00 | Type : MCQ
How does unsupervised layerwise pretraining help in alleviating the vanishing gradient problem?
OPTIONS :
It allows the network to learn a better representation of the data in each layer, which leads to better-initialized weights
for subsequent
supervised training.
It adds skip connections to the network, which are then removed before the supervised training.
It replaces the sigmoid functions with ReLU functions during the pretraining phase.
It regularizes the network’s weights, making them smaller and less likely to cause the gradients to explode.

![image q0019 #1](../images/q0019/q0019_p010_01.png)

[20] Source: 04_BUNDLE 32_paper_8.pdf | Q#3 (ID: 6406531425037)

Question 3 : 6406531425037
Total Mark : 2.00 | Type : MCQ
How does unsupervised layerwise pretraining help in alleviating the vanishing gradient problem?
OPTIONS :
It allows the network to learn a better representation of the data in each layer, which leads to better-initialized weights
for subsequent
supervised training.

<!-- page 11 -->

It adds skip connections to the network, which are then removed before the supervised training.
It replaces the sigmoid functions with ReLU functions during the pretraining phase.
It regularizes the network’s weights, making them smaller and less likely to cause the gradients to explode.

![image q0020 #1](../images/q0020/q0020_p011_01.png)

[21] Source: 05_BUNDLE 27_paper_1.pdf | Q#2 (ID: 6406531249879)

Question 2 : 6406531249879
Total Mark : 1.00 | Type : MCQ
OPTIONS :
Linear (or identity function)
ReLU
Tanh
Sigmoid
Either Tanh or Sigmoid

[22] Source: 05_BUNDLE 27_paper_1.pdf | Q#32 (ID: 6406531249909)

Question 32 : 6406531249909
Total Mark : 1.00 | Type : MCQ
Which of the following corresponds to V4, the activation volume output by the layer “MaxPooling-2”?
OPTIONS :
8 × 8 × 12
16 × 16 × 12
8 × 8 × 8

32 × 32 × 12

<!-- page 12 -->

![image q0022 #1](../images/q0022/q0022_p012_01.png)


<!-- figure: image #17, PDF page 12, match=page-order 0.128 -->
<details open>
<summary><b>OCR of the figure image (image #17, PDF page 12)</b></summary>

For a multi-class classification problem with three classes, consider the following CNN architecture:

| Layer | Specs | Volume |
| :--- | :--- | :--- |
| Input | NA | $32 \times 32 \times 3$ |
| Convolution-1 | $F = 3, S = 1, P = 1, K = 6$ | $V_1$ |
| MaxPooling-1 | $F = 2, S = 2, P = 0$ | $V_2$ |
| Convolution-2 | $F = 3, S = 1, P = 1, K = 12$ | $V_3$ |
| MaxPooling-2 | $F = 2, S = 2, P = 0$ | $V_4$ |
| Convolution-3 | $F = 1, S = 1, P = 0, K = 8$ | $V_5$ |
| FC-1 | $10$ | NA |
| Output | $3$ | NA |

- The first column is the type of layer.
- The second column is the layer specification. If it is an FC layer, it is the number of neurons. If it is a convolution or pooling layer, it is the information pertaining to kernels. NA refers to "Not Applicable" wherever this information is not needed. In a convolutional/pooling layer, $K$ is the number of filters, $F$ is the spatial dimension of the filter, $P$ is the padding and $S$ is the stride.
- The third column corresponds to the activation volumes output by the non-FC layers. For example, the input layer passes on a volume of size $32 \times 32 \times 3$ to "Convolution-1", which outputs a volume of size $V_1$. Each volume is of the type $W \times H \times D$.

Note that $V_5$ is flattened before it is passed on to "FC-1". Output layer is also considered as an FC layer with a softmax activation function.

</details>

[23] Source: 05_BUNDLE 27_paper_2.pdf | Q#2 (ID: 6406531249405)

Question 2 : 6406531249405
Total Mark : 1.00 | Type : MCQ
OPTIONS :
Linear (or identity function)
ReLU
Tanh
Sigmoid
Either Tanh or Sigmoid

[24] Source: 05_BUNDLE 27_paper_2.pdf | Q#32 (ID: 6406531249435)

Question 32 :
6406531249435
Total Mark : 1.00 | Type : MCQ
Which of the following corresponds to V4, the activation volume output by the
layer “MaxPooling-2”?
OPTIONS :
8 × 8 × 12
16 × 16 × 12
8 × 8 × 8
32 × 32 × 12

[25] Source: 05_BUNDLE 27_paper_3.pdf | Q#2 (ID: 6406531246554)

Question 2 : 6406531246554
Total Mark : 1.00 | Type : MCQ
A neural network is being trained for a regression problem in which the target is in
the interval (−1, 1). Which of the following is NOT a good choice for the activation
function at the output layer?
OPTIONS :
ReLU
Linear (identity)
Tanh

[26] Source: 05_BUNDLE 27_paper_3.pdf | Q#32 (ID: 6406531246584)

<!-- page 13 -->

Question 32 :
6406531246584
Total Mark : 1.00 | Type : MCQ
Which of the following corresponds to V4, the activation volume output by the
layer “MaxPooling-2”?
OPTIONS :
16 × 16 × 12
8 × 8 × 12
32 × 32 × 8
16 × 16 × 6

[27] Source: 05_BUNDLE 27_paper_4.pdf | Q#2 (ID: 6406531246079)

Question 2 : 6406531246079
Total Mark : 1.00 | Type : MCQ
A neural network is being trained for a regression problem in which the target is in
the interval (−1, 1). Which of the following is NOT a good choice for the activation
function at the output layer?
OPTIONS :
ReLU
Linear (identity)
Tanh

[28] Source: 05_BUNDLE 27_paper_4.pdf | Q#32 (ID: 6406531246109)

Question 32 :
6406531246109
Total Mark : 1.00 | Type : MCQ
Which of the following corresponds to V4, the activation volume output by the
layer “MaxPooling-2”?
OPTIONS :
16 × 16 × 12
8 × 8 × 12
32 × 32 × 8
16 × 16 × 6

[29] Source: 05_BUNDLE 27_paper_5.pdf | Q#2 (ID: 6406531252650)

Question 2 : 6406531252650
Total Mark : 1.00 | Type : MCQ
A neural network is being trained for a regression problem in which the target is in
the interval (−1, 1). Which of the following is NOT a good choice for the activation
function at the output layer?
OPTIONS :
ReLU
Linear (identity)
Tanh

[30] Source: 05_BUNDLE 27_paper_5.pdf | Q#32 (ID: 6406531252680)

Question 32 :
6406531252680
Total Mark : 1.00 | Type : MCQ
Which of the following corresponds to V4, the activation volume output by the
layer “MaxPooling-2”?
OPTIONS :
16 × 16 × 12
8 × 8 × 12
32 × 32 × 8

<!-- page 14 -->

16 × 16 × 6

[31] Source: 05_BUNDLE 27_paper_6.pdf | Q#2 (ID: 6406531252163)

Question 2 : 6406531252163
Total Mark : 1.00 | Type : MCQ
A neural network is being trained for a regression problem in which the target is in
the interval (−1, 1). Which of the following is NOT a good choice for the activation
function at the output layer?
OPTIONS :
ReLU
Linear (identity)
Tanh

[32] Source: 05_BUNDLE 27_paper_6.pdf | Q#32 (ID: 6406531252193)

Question 32 :
6406531252193
Total Mark : 1.00 | Type : MCQ
Which of the following corresponds to V4, the activation volume output by the
layer “MaxPooling-2”?
OPTIONS :
16 × 16 × 12
8 × 8 × 12
32 × 32 × 8
16 × 16 × 6

[33] Source: 05_BUNDLE 27_paper_7.pdf | Q#2 (ID: 6406531251625)

Question 2 : 6406531251625
Total Mark : 1.00 | Type : MCQ
A neural network is being trained for a regression problem in which the target is in
the interval (−1, 1). Which of the following is NOT a good choice for the activation
function at the output layer?
OPTIONS :
ReLU
Linear (identity)
Tanh

[34] Source: 05_BUNDLE 27_paper_7.pdf | Q#32 (ID: 6406531251655)

Question 32 :
6406531251655
Total Mark : 1.00 | Type : MCQ
Which of the following corresponds to V4, the activation volume output by the
layer “MaxPooling-2”?
OPTIONS :
16 × 16 × 12
8 × 8 × 12
32 × 32 × 8
16 × 16 × 6

[35] Source: 05_BUNDLE 27_paper_8.pdf | Q#2 (ID: 6406531251168)

Question 2 : 6406531251168
Total Mark : 1.00 | Type : MCQ
A neural network is being trained for a regression problem in which the target is in
the interval (−1, 1). Which of the following is NOT a good choice for the activation
function at the output layer?

<!-- page 15 -->

OPTIONS :
ReLU
Linear (identity)
Tanh

[36] Source: 05_BUNDLE 27_paper_8.pdf | Q#32 (ID: 6406531251198)

Question 32 :
6406531251198
Total Mark : 1.00 | Type : MCQ
Which of the following corresponds to V4, the activation volume output by the
layer “MaxPooling-2”?
OPTIONS :
16 × 16 × 12
8 × 8 × 12
32 × 32 × 8
16 × 16 × 6

[37] Source: 06_BUNDLE 21_paper_1.pdf | Q#8 (ID: 6406531046953)

Question 8 : 6406531046953
Total Mark : 3.00 | Type : MCQ
Consider a feed-forward neural network containing three inputs and one output. It
consists of 50 hidden layers, each with two neurons. The activation function used
in all the hidden layers is ReLU, the output layer uses the Sigmoid activation
function for binary classification. The network is trained with a binary cross-
entropy loss function. The network architecture is as follows:
- Input layer: 3 nodes - Hidden layer: 2 nodes each - Output layer: 1 node
Assume all weights are initialized to 1 and all biases to 0. For an input of [-10, 5,
-20], what will be the output of the neural network?
OPTIONS :
0
1
0.5
0.25
-25
Insufficient information

[38] Source: 06_BUNDLE 21_paper_2.pdf | Q#8 (ID: 6406531045940)

Question 8 : 6406531045940
Total Mark : 3.00 | Type : MCQ
Consider a feed-forward neural network containing three inputs and one output. It
consists of 50 hidden layers, each with two neurons. The activation function used
in all the hidden layers is ReLU, the output layer uses the Sigmoid activation
function for binary classification. The network is trained with a binary cross-
entropy loss function. The network architecture is as follows:
- Input layer: 3 nodes - Hidden layer: 2 nodes each - Output layer: 1 node
Assume all weights are initialized to 1 and all biases to 0. For an input of [-10, 5,
-20], what will be the output of the neural network?
OPTIONS :
0
1
0.5
0.25
-25
Insufficient information

<!-- page 16 -->

[39] Source: 06_BUNDLE 21_paper_3.pdf | Q#8 (ID: 6406531045510)

<!-- figure: image #47, PDF page 16, match=page-order 0.171 -->
<details open>
<summary><b>OCR of the figure image (image #47, PDF page 16)</b></summary>

Given an input array $X$ and a kernel/filter $K$ as follows:

$$X = \begin{bmatrix} -1 & -1 & 0 & 2 \\ -2 & 1 & 0 & 0 \\ 1 & -1 & -1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

$$K = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{bmatrix}$$

- Convolve the kernel $K$ over the input $X$ with a stride $s = 1$ and no padding to obtain matrix $A$.
- Apply average pooling on $A$ to produce matrix $B$.
- Pass $B$ through the sigmoid (logistic) function to get the final output $\hat{y}$.

Given that $\frac{\partial L}{\partial \hat{y}} = -1$, determine the value of $\frac{\partial L}{\partial K_{00}}$, where $K_{00}$ is the element of $K$ at index $(0, 0)$.

</details>

<!-- duplicate/continuation: image #56 (PDF page 17) -> image #47 -->
> _Image #56 (PDF page 17): Exact duplicate of Page 47. — same figure as image #47 above._


Question 8 : 6406531045510
Total Mark : 3.00 | Type : MCQ
Consider a feed-forward neural network containing three inputs and one output. It
consists of 50 hidden layers, each with two neurons. The activation function used
in all the hidden layers is ReLU, the output layer uses the Sigmoid activation
function for binary classification. The network is trained with a binary cross-
entropy loss function. The network architecture is as follows:
- Input layer: 3 nodes - Hidden layer: 2 nodes each - Output layer: 1 node
Assume all weights are initialized to 1 and all biases to 0. For an input of [-10, 5,
-20], what will be the output of the neural network?
OPTIONS :
0
1
0.5
0.25
-25
Insufficient information

[40] Source: 07_BUNDLE 24_paper_1.pdf | Q#5 (ID: 640653902871)

Question 5 : 640653902871
Total Mark : 2.00 | Type : SA
If you use hierarchical softmax with a binary tree where each leaf node
represents a word in the vocabulary, and the vocabulary size (V ) is 16000, how
many binary classifiers are needed?
Answer (Numeric):
Answer
Accepted Answer : 15998 to 16001

[41] Source: 07_BUNDLE 24_paper_1.pdf | Q#12 (ID: 640653902869)

Question 12 : 640653902869
Total Mark : 1.00 | Type : SA
What is the derivative of the ReLU activation function at x = 10?
Answer (Numeric):
Answer
Accepted Answer : 1

![image q0041 #1](../images/q0041/q0041_p016_01.png)

<!-- page 17 -->

[42] Source: 07_BUNDLE 24_paper_1.pdf | Q#17 (ID: 640653902868)

Question 17 : 640653902868
Total Mark : 2.00 | Type : MCQ
What are the maximum values of the derivatives of sigmoid and tanh?
OPTIONS :

1, 1
0.5, 0.5
0, 0.5
0.5, 0
0.25, 1
0.25, 0.5

[43] Source: 07_BUNDLE 24_paper_2.pdf | Q#5 (ID: 640653904149)

Question 5 : 640653904149
Total Mark : 2.00 | Type : SA
If you use hierarchical softmax with a binary tree where each leaf node
represents a word in the vocabulary, and the vocabulary size (V ) is 16000, how
many binary classifiers are needed?
Answer (Numeric):
Answer
Accepted Answer : 15998 to 16001

[44] Source: 07_BUNDLE 24_paper_2.pdf | Q#12 (ID: 640653904147)

Question 12 : 640653904147
Total Mark : 1.00 | Type : SA
What is the derivative of the ReLU activation function at x = 10?
Answer (Numeric):
Answer
Accepted Answer : 1

![image q0044 #1](../images/q0044/q0044_p017_01.png)

[45] Source: 07_BUNDLE 24_paper_2.pdf | Q#17 (ID: 640653904146)

Question 17 : 640653904146
Total Mark : 2.00 | Type : MCQ
What are the maximum values of the derivatives of sigmoid and tanh?

<!-- page 18 -->

OPTIONS :

1, 1
0.5, 0.5
0, 0.5
0.5, 0
0.25, 1
0.25, 0.5

[46] Source: 07_BUNDLE 24_paper_3.pdf | Q#5 (ID: 640653906038)

Question 5 : 640653906038
Total Mark : 2.00 | Type : SA
If you use hierarchical softmax with a binary tree where each leaf node
represents a word in the vocabulary, and the vocabulary size (V ) is 16000, how
many binary classifiers are needed?
Answer (Numeric):
Answer
Accepted Answer : 15998 to 16001

[47] Source: 07_BUNDLE 24_paper_3.pdf | Q#12 (ID: 640653906036)

Question 12 : 640653906036
Total Mark : 1.00 | Type : SA
What is the derivative of the ReLU activation function at x = 10?
Answer (Numeric):
Answer
Accepted Answer : 1

![image q0047 #1](../images/q0047/q0047_p018_01.png)

[48] Source: 07_BUNDLE 24_paper_3.pdf | Q#17 (ID: 640653906035)

Question 17 : 640653906035
Total Mark : 2.00 | Type : MCQ
What are the maximum values of the derivatives of sigmoid and tanh?
OPTIONS :

1, 1
0.5, 0.5

<!-- page 19 -->

0, 0.5
0.5, 0
0.25, 1
0.25, 0.5

[49] Source: 07_BUNDLE 24_paper_4.pdf | Q#5 (ID: 640653907807)

Question 5 : 640653907807
Total Mark : 2.00 | Type : SA
If you use hierarchical softmax with a binary tree where each leaf node
represents a word in the vocabulary, and the vocabulary size (V ) is 16000, how
many binary classifiers are needed?
Answer (Numeric):
Answer
Accepted Answer : 15998 to 16001

[50] Source: 07_BUNDLE 24_paper_4.pdf | Q#12 (ID: 640653907805)

Question 12 : 640653907805
Total Mark : 1.00 | Type : SA
What is the derivative of the ReLU activation function at x = 10?
Answer (Numeric):
Answer
Accepted Answer : 1

![image q0050 #1](../images/q0050/q0050_p019_01.png)

[51] Source: 07_BUNDLE 24_paper_4.pdf | Q#17 (ID: 640653907804)

Question 17 : 640653907804
Total Mark : 2.00 | Type : MCQ
What are the maximum values of the derivatives of sigmoid and tanh?
OPTIONS :

1, 1
0.5, 0.5
0, 0.5
0.5, 0
0.25, 1
0.25, 0.5

<!-- page 20 -->

[52] Source: 08_BUNDLE 19_paper_1.pdf | Q#2 (ID: 640653821166)

Question 2 : 640653821166
Total Mark : 3.00 | Type : MCQ
Consider a scenario where you have a dataset with overlapping classes (that is
instances from different classes share similar or identical feature values), and you
decide to train a perceptron model for classification. Assertion (A): The
perceptron model may struggle to classify instances accurately when classes
overlap in the feature space. Reason (R): The perceptron learning algorithm aims
to find a linear decision boundary that separates the classes, and in the presence
of overlapping classes, it may not be able to capture the underlying patterns
effectively. Select the correct option:
OPTIONS :
Both A and R are true, and R is the correct explanation of A.
Both A and R are true, but R is not the correct explanation of A.
A is true, but R is false.
A is false, but R is true.

[53] Source: 08_BUNDLE 19_paper_1.pdf | Q#6 (ID: 640653821167)

Question 6 : 640653821167
Total Mark : 2.00 | Type : MCQ
State True or False. Sigmoid activation function helps mitigating vanishing
gradient problem better than ReLU activation function.
OPTIONS :
FALSE

TRUE

[54] Source: 08_BUNDLE 19_paper_2.pdf | Q#2 (ID: 640653820785)

Question 2 : 640653820785
Total Mark : 3.00 | Type : MCQ
Consider a scenario where you have a dataset with overlapping classes (that is
instances from different classes share similar or identical feature values), and you
decide to train a perceptron model for classification. Assertion (A): The
perceptron model may struggle to classify instances accurately when classes
overlap in the feature space. Reason (R): The perceptron learning algorithm aims
to find a linear decision boundary that separates the classes, and in the presence
of overlapping classes, it may not be able to capture the underlying patterns
effectively. Select the correct option:
OPTIONS :
Both A and R are true, and R is the correct explanation of A.
Both A and R are true, but R is not the correct explanation of A.
A is true, but R is false.
A is false, but R is true.

[55] Source: 08_BUNDLE 19_paper_2.pdf | Q#6 (ID: 640653820786)

Question 6 : 640653820786
Total Mark : 2.00 | Type : MCQ
State True or False. Sigmoid activation function helps mitigating vanishing
gradient problem better than ReLU activation function.
OPTIONS :
FALSE

TRUE

[56] Source: 08_BUNDLE 19_paper_3.pdf | Q#2 (ID: 640653822306)

<!-- page 21 -->

Question 2 : 640653822306
Total Mark : 3.00 | Type : MSQ
Consider the MP neuron model and its applicability to representing boolean
functions. Select the correct statements:
OPTIONS :
The MP neuron model can represent a wide range of boolean functions (notall) by
appropriately adjusting its weights and thresholds.
The MP neuron model can approximate arbitrary boolean functions, includingnon-
linear ones.
The MP neuron model can accurately represent the XOR function by adjustingits
weights and thresholds.
The representation power of the MP neuron model increases when multipleneurons
are combined in a network architecture.

[57] Source: 08_BUNDLE 19_paper_3.pdf | Q#3 (ID: 640653822307)

Question 3 : 640653822307
Total Mark : 2.00 | Type : SA
How many sigmoid neurons do we require to construct a tower function using
single hidden layer to approximate a 2 dimensional continuous function ?
Answer (Numeric):

Answer
Accepted Answer : 4

[58] Source: 08_BUNDLE 19_paper_4.pdf | Q#2 (ID: 640653821468)

Question 2 : 640653821468
Total Mark : 3.00 | Type : MSQ
Consider the MP neuron model and its applicability to representing boolean functions. Select the correct statements:
OPTIONS :
The MP neuron model can represent a wide range of boolean functions (notall) by appropriately adjusting its weights
and thresholds.
The MP neuron model can approximate arbitrary boolean functions, includingnon-linear ones.
The MP neuron model can accurately represent the XOR function by adjustingits weights and thresholds.
The representation power of the MP neuron model increases when multipleneurons are combined in a network
architecture.

[59] Source: 08_BUNDLE 19_paper_4.pdf | Q#3 (ID: 640653821469)

Question 3 : 640653821469
Total Mark : 2.00 | Type : SA
How many sigmoid neurons do we require to construct a tower function using single hidden layer to approximate a 2
dimensional
continuous function ?
Answer (Numeric):
Answer
Accepted Answer : 4

<!-- page 22 -->

![image q0059 #1](../images/q0059/q0059_p022_01.png)

[60] Source: 10_BUNDLE 11_paper_1.pdf | Q#13 (ID: 640653614428)

Question 13 : 640653614428
Total Mark : 1.00 | Type : MCQ
For the given neural network configuration, we can replace the output layer with softmax activation by logistic sigmoid
and still
use cross entropy loss. The statement is
OPTIONS :
True
False

![image q0060 #1](../images/q0060/q0060_p022_01.png)

[61] Source: 10_BUNDLE 11_paper_2.pdf | Q#13 (ID: 640653614058)

Question 13 : 640653614058
Total Mark : 1.00 | Type : MCQ
For the given neural network configuration, we can replace the output layer with softmax activation by logistic sigmoid
and still
use cross entropy loss. The statement is
OPTIONS :
True
False

![image q0061 #1](../images/q0061/q0061_p022_01.png)


<!-- figure: image #59, PDF page 22, match=text 0.256 -->
<details open>
<summary><b>OCR of the figure image (image #59, PDF page 22)</b></summary>

Consider a feedforward neural network with one hidden layer trained using backpropagation for a binary classification task. The network has the following architecture:

- Input layer with 15 neurons
- Hidden layer with 25 neurons
- Output layer with 1 neuron

During the backpropagation process, the derivative of the sigmoid activation function $\sigma(z)$ with respect to its argument $z$ is given by:

$$\sigma'(z) = \sigma(z) \cdot (1 - \sigma(z))$$

If the loss function used for binary classification is the binary cross-entropy loss, and the activation fuction [sic] at hidden layer and output layer is sigmoid. The output of the neural network is denoted as $\hat{y}$, and the true label is denoted as $y$, what is the expression for $\frac{\partial L}{\partial w_j}$, where $w_j$ represents the weights connecting the $j$th neuron of hidden layer to the output layer? Assume that the output of $j$th neuron of hidden layer is $h_j$ and no biases in the network.

</details>

<!-- figure: image #60, PDF page 22, match=page-order 0.198 -->
<details open>
<summary><b>OCR of the figure image (image #60, PDF page 22)</b></summary>

Consider a fully connected feed forward neural network with 3 hidden layers. The weight matrix $W_1$ connecting the input layer to the first hidden layer is of shape $20 \times 150$, similarly the shape of other weight matrices are as follows $W_2: 150 \times 100$, $W_3: 100 \times 10$, and the weight $W_4$ connecting the final hidden layer and the output layer is of shape $10 \times 3$. The network solves the multi-class classification problem by using the cross entropy loss function. Moreover, the labels are one hot encoded.

</details>

<!-- duplicate/continuation: image #61 (PDF page 22) -> image #60 -->
> _Image #61 (PDF page 22): Exact duplicate of Page 60. — same figure as image #60 above._

<!-- duplicate/continuation: image #84 (PDF page 29) -> image #59 -->
> _Image #84 (PDF page 29): Exact duplicate of Page 59. — same figure as image #59 above._

<!-- duplicate/continuation: image #133 (PDF page 413) -> image #60 -->
> _Image #133 (PDF page 413): Exact duplicate of Page 60. — same figure as image #60 above._

<!-- page 23 -->

2. Backpropagation & Gradient Descent (37 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#4 (ID: 6406532266896)

Question 4 : 6406532266896
Total Mark : 3.00 | Type : SA
Using vanilla gradient descent with
, compute the iterate
after one update, and enter your answer as
. Enter the
answer correct to one decimal place.
Answer (Numeric):
Answer
Accepted Answer : -0.62 to -0.58

[2] Source: 01_BUNDLE 54_paper_1.pdf | Q#5 (ID: 6406532266897)

Question 5 : 6406532266897
Total Mark : 2.00 | Type : MCQ
Along which coordinate does gradient descent with
fail to converge?
OPTIONS :
-coordinate
-coordinate
Both coordinates diverge equally.
Neither; both converge at the same rate.

[3] Source: 01_BUNDLE 54_paper_1.pdf | Q#7 (ID: 6406532266899)

Question 7 : 6406532266899
Total Mark : 2.00 | Type : MCQ
How does AdaGrad address the behavior observed with vanilla gradient descent?
OPTIONS :
The learning rate is reduced 25 times from the initial learning rate 0.1 along the -direction.
The learning rate is reduced 25 times from the initial learning rate 0.1 along the -direction.
The learning rate is reduced 5 times from the initial learning rate 0.1 along the -direction.
The learning rate is reduced
times from the initial learning rate
along both the and directions.

<!-- page 24 -->

![image q0003 #1](../images/q0003/q0003_p024_01.png)


<!-- figure: image #62, PDF page 24, match=text 0.441 -->
<details open>
<summary><b>OCR of the figure image (image #62, PDF page 24)</b></summary>

To adapt the learning rate separately for each coordinate, AdaGrad maintains

$$v_x^{(t)} = v_x^{(t-1)} + \left(\frac{\partial f}{\partial x}(x_t, y_t)\right)^2,$$
$$v_y^{(t)} = v_y^{(t-1)} + \left(\frac{\partial f}{\partial y}(x_t, y_t)\right)^2,$$

with $v_x^{(0)} = v_y^{(0)} = 0$. The effective learning rates are

$$\eta_x^{(t)} = \frac{\eta}{\sqrt{v_x^{(t)} + \epsilon}}, \qquad \eta_y^{(t)} = \frac{\eta}{\sqrt{v_y^{(t)} + \epsilon}}.$$

For $\eta = 0.1$ and $\epsilon = 10^{-8}$, compute $\eta_x^{(1)} + \eta_y^{(1)}$.
Enter the answer correct to three decimal places.

</details>

[4] Source: 01_BUNDLE 54_paper_1.pdf | Q#19 (ID: 6406532266912)

Question 19 : 6406532266912
Total Mark : 0.00 | Type : COMPREHENSION
Consider a Skip-gram model with negative sampling. For a positive word-context pair
, suppose the loss for one training
example is
where is a logistic function. Suppose the initial vectors are
The word vector w is updated using the gradient descent algorithm using a learning rate of
Based on the above data,
answer the given subquestions.

[5] Source: 01_BUNDLE 54_paper_1.pdf | Q#21 (ID: 6406532266914)

Question 21 : 6406532266914
Total Mark : 3.00 | Type : SA
The word vector w is updated using the gradient descent algorithm. Using gradient descent, obtain the updated word
vector
,
and calculate the cosine similarity between
and . Enter the answer correct to three decimal places.
Answer (Numeric):
Answer
Accepted Answer : 0.780 to 0.790

[6] Source: 01_BUNDLE 54_paper_1.pdf | Q#25 (ID: 6406532266918)

Question 25 : 6406532266918
Total Mark : 3.00 | Type : MCQ
A neural network is trained using mini-batch gradient descent. Suppose the mini-batch size is increased from
to
, while the
learning rate and training dataset remain unchanged. Which of the following statements is correct?
OPTIONS :
Each update uses a gradient estimate with higher variance, while the number of updates per epoch decreases.
Each update uses a gradient estimate with lower variance, while the number of updates per epoch decreases.
The number of parameter updates per epoch increases by a factor of four, leading to faster convergence.
The larger batch size guarantees convergence to a better local minimum.

<!-- page 25 -->

[7] Source: 01_BUNDLE 54_paper_2.pdf | Q#6 (ID: 6406532280161)

Question 6 : 6406532280161
Total Mark : 2.00 | Type : SA
During backpropagation, what is
for scenario ?
Answer (Numeric):
Answer
Accepted Answer : 0

[8] Source: 01_BUNDLE 54_paper_2.pdf | Q#18 (ID: 6406532280173)

Question 18 : 6406532280173
Total Mark : 2.00 | Type : MCQ
Which statements correctly describes the two networks given in the previous two subquestions?
OPTIONS :
Both networks suffer from vanishing gradients, since
in both cases.
The first network exhibits exploding gradients while the second exhibits vanishing gradients.
The first network exhibits vanishing gradients while the second exhibits exploding gradients.
Both networks suffer from exploding gradients, since
in both cases.

[9] Source: 02_BUNDLE 44_paper_1.pdf | Q#9 (ID: 6406532135775)

Question 9 : 6406532135775
Total Mark : 3.00 | Type : MSQ
Suppose you perform the backpropagation using the original configuration of the network and update the parameters
of the
network using stochastic gradient descent. Let
be the weight associated with the first hidden layer to input. Then, which
among the following will be true for
?
OPTIONS :
It remains the same after the first update using stochastic gradient descent.
Different neurons in the first hidden layer will receive different gradient updates.
All the elements in
will be zero after the first update.
Entries in
is either all positive or all negative.

![image q0009 #1](../images/q0009/q0009_p025_01.png)

[10] Source: 03_BUNDLE 45_paper_1.pdf | Q#6 (ID: 6406531862732)

Question 6 : 6406531862732
Total Mark : 3.00 | Type : MCQ
You are training a neural network with an initial learning rate ( ) of 0.1. The
training setup involves a batch size of 64, resulting in 100 mini-batch updates per
epoch. You utilize a "Step Decay" schedule where the learning rate is halved
(multiplied by 0.5) after every 150 mini-batch updates. What will be the learning
rate at the completion of the second epoch?
OPTIONS :

<!-- page 26 -->

0.1
0.05
0.025
0.0125

[11] Source: 03_BUNDLE 45_paper_1.pdf | Q#22 (ID: 6406531859436)

Question 22 : 6406531859436
Total Mark : 2.00 | Type : MSQ
Which of the following optimizers use momentum (or momentum-like
mechanisms) in updating gradients?
OPTIONS :
NAG
AdaGrad
RMSProp
AdaDelta
ADAM

[12] Source: 07_BUNDLE 24_paper_1.pdf | Q#13 (ID: 640653902864)

Question 13 : 640653902864
Total Mark : 1.00 | Type : MCQ

In terms of convergence speed, which gradient descent method can show the
most rapid progress initially but may suffer from high variance in updates?
OPTIONS :
Batch Gradient Descent
Stochastic Gradient Descent
Mini-batch Gradient Descent
None of these

![image q0012 #1](../images/q0012/q0012_p026_01.png)

[13] Source: 07_BUNDLE 24_paper_2.pdf | Q#13 (ID: 640653904142)

Question 13 : 640653904142
Total Mark : 1.00 | Type : MCQ

In terms of convergence speed, which gradient descent method can show the
most rapid progress initially but may suffer from high variance in updates?

<!-- page 27 -->

OPTIONS :
Batch Gradient Descent
Stochastic Gradient Descent
Mini-batch Gradient Descent
None of these

![image q0013 #2](../images/q0013/q0013_p027_02.png)

[14] Source: 07_BUNDLE 24_paper_3.pdf | Q#13 (ID: 640653906031)

Question 13 : 640653906031
Total Mark : 1.00 | Type : MCQ

In terms of convergence speed, which gradient descent method can show the
most rapid progress initially but may suffer from high variance in updates?
OPTIONS :
Batch Gradient Descent
Stochastic Gradient Descent
Mini-batch Gradient Descent
None of these

<!-- page 28 -->

![image q0014 #1](../images/q0014/q0014_p028_01.png)

[15] Source: 07_BUNDLE 24_paper_4.pdf | Q#13 (ID: 640653907800)

Question 13 : 640653907800
Total Mark : 1.00 | Type : MCQ

In terms of convergence speed, which gradient descent method can show the
most rapid progress initially but may suffer from high variance in updates?
OPTIONS :
Batch Gradient Descent
Stochastic Gradient Descent
Mini-batch Gradient Descent
None of these

![image q0015 #2](../images/q0015/q0015_p028_02.png)

[16] Source: 08_BUNDLE 19_paper_1.pdf | Q#4 (ID: 640653821169)

Question 4 : 640653821169
Total Mark : 3.00 | Type : MCQ
In the context of mini-batch gradient descent, if doubling the size of the mini-

<!-- page 29 -->

batch makes your model take twice as many epochs to reach convergence, how
does this affect the total number of parameter updates compared to using the
original mini-batch size? Assume everything else remains constant.

OPTIONS :
The number of updates required is doubled.
The number of updates required is four times.
The number of updates required is halved.
The number of updates remains the same.

![image q0016 #2](../images/q0016/q0016_p029_02.png)

[17] Source: 08_BUNDLE 19_paper_1.pdf | Q#5 (ID: 640653821170)

Question 5 : 640653821170
Total Mark : 3.00 | Type : MCQ
Suppose you are working with a sparse dataset and using Momentum-based
Gradient Descent (GD) and AdaGrad algorithms for optimization. Which of the
following statements accurately describes the behavior of weight and bias term
updates?
OPTIONS :
Bias vector will update frequently only in the case of the AdaGrad algorithm.
Weight vector will have very few updates in the case of Momentum-based GD.
Weight vector will have frequent updates in both cases.
Bias vector will have very few updates in the case of Momentum-based GD.

[18] Source: 08_BUNDLE 19_paper_1.pdf | Q#20 (ID: 640653821182)

Question 20 : 640653821182
Total Mark : 3.00 | Type : MSQ
Select the correct statement regarding the vanishing and exploding gradient
problem in RNN.
OPTIONS :

The vanishing gradient problem in RNNs occurs when the gradient approacheszero
during backpropagation, hindering the training of long sequences.
The
exploding
gradient

<!-- page 30 -->

problem
in
RNNs
occurs
when
the
gradient
growsuncontrollably during backpropagation, leading to numerical instability and
difficulty in training.
The vanishing gradient problem in RNNs can be mitigated by using theRectified Linear
Unit (ReLU) activation function
The vanishing gradient problem in RNNs can be mitigated by using gradientclipping,
where gradients are capped to a maximum value during training.
Both vanishing and exploding gradient problems in RNNs can occur due to thenature
of the recurrent connections and the repeated multiplication of weight matrices.

![image q0018 #2](../images/q0018/q0018_p030_02.png)


<!-- figure: image #90, PDF page 30, match=page-order 0.128 -->
<details open>
<summary><b>OCR of the figure image (image #90, PDF page 30)</b></summary>

If all the parameters (including bias) in the network are initialized to zero, what will be the predicted $\hat{y}_2$ at time step 2 (assume that indices start with 1) for the input $[0, 0, 1, 0, 0]^T$?

</details>

[19] Source: 08_BUNDLE 19_paper_2.pdf | Q#4 (ID: 640653820788)

Question 4 : 640653820788
Total Mark : 3.00 | Type : MCQ
In the context of mini-batch gradient descent, if doubling the size of the mini-
batch makes your model take twice as many epochs to reach convergence, how
does this affect the total number of parameter updates compared to using the
original mini-batch size? Assume everything else remains constant.

OPTIONS :
The number of updates required is doubled.
The number of updates required is four times.
The number of updates required is halved.
The number of updates remains the same.

![image q0019 #2](../images/q0019/q0019_p030_02.png)

[20] Source: 08_BUNDLE 19_paper_2.pdf | Q#5 (ID: 640653820789)

<!-- page 31 -->

Question 5 : 640653820789
Total Mark : 3.00 | Type : MCQ
Suppose you are working with a sparse dataset and using Momentum-based
Gradient Descent (GD) and AdaGrad algorithms for optimization. Which of the
following statements accurately describes the behavior of weight and bias term
updates?
OPTIONS :
Bias vector will update frequently only in the case of the AdaGrad algorithm.
Weight vector will have very few updates in the case of Momentum-based GD.
Weight vector will have frequent updates in both cases.
Bias vector will have very few updates in the case of Momentum-based GD.

[21] Source: 08_BUNDLE 19_paper_2.pdf | Q#20 (ID: 640653820801)

Question 20 : 640653820801
Total Mark : 3.00 | Type : MSQ
Select the correct statement regarding the vanishing and exploding gradient
problem in RNN.
OPTIONS :

The vanishing gradient problem in RNNs occurs when the gradient approacheszero
during backpropagation, hindering the training of long sequences.
The
exploding
gradient
problem
in
RNNs
occurs
when
the
gradient
growsuncontrollably during backpropagation, leading to numerical instability and
difficulty in training.
The vanishing gradient problem in RNNs can be mitigated by using theRectified Linear
Unit (ReLU) activation function
The vanishing gradient problem in RNNs can be mitigated by using gradientclipping,
where gradients are capped to a maximum value during training.
Both vanishing and exploding gradient problems in RNNs can occur due to thenature
of the recurrent connections and the repeated multiplication of weight matrices.

![image q0021 #1](../images/q0021/q0021_p031_01.png)

[22] Source: 08_BUNDLE 19_paper_3.pdf | Q#5 (ID: 640653822309)

Question 5 : 640653822309
Total Mark : 3.00 | Type : MCQ
In the context of mini-batch gradient descent, if reducing the size of the minibatch
to half makes your model take thrice as many epochs to reach convergence, how
does this affect the total number of parameter updates compared to using the
original mini-batch size? Assume everything else remains constant.
OPTIONS :
The number of updates required increases by 2/3 times.
The number of updates required increases by six times.
The number of updates required increases by 3/2 times.
The number of updates required decreases by 2/3 times.

<!-- page 32 -->

The number of updates required decreases by six times.
The number of updates required decreases by 3/2 times.

[23] Source: 08_BUNDLE 19_paper_3.pdf | Q#6 (ID: 640653822310)

Question 6 : 640653822310
Total Mark : 3.00 | Type : MCQ
Which of the following statements about AdaMax optimisation algorithm are
True?
OPTIONS :
It updates the learning rate using the average of past gradients.
It updates learning rates adaptively based on past gradients.
It uses the maximum of past gradients instead of the root mean square of
pastgradients.
It does not involve any adaptive learning rate mechanism.

[24] Source: 08_BUNDLE 19_paper_3.pdf | Q#7 (ID: 640653822311)

Question 7 : 640653822311
Total Mark : 2.00 | Type : MSQ
Choose all the correct options from below.
OPTIONS :
In Triangular Cyclic Learning rate scheme,learning rate changes abruptly aftercertain
number of iteration.
In Cosine Annealing learning rate changes abruptly after certain number ofiterations.
In Step Decay learning rate scheme we halve the learning rate after an epoch ifthe
validation error is less than what it was for previous epoch.
In Warm Start method we start with high initial learning rate and then decay it.

[25] Source: 08_BUNDLE 19_paper_4.pdf | Q#5 (ID: 640653821471)

Question 5 : 640653821471
Total Mark : 3.00 | Type : MCQ
In the context of mini-batch gradient descent, if reducing the size of the minibatch to half makes your model take
thrice as many
epochs to reach convergence, how does this affect the total number of parameter updates compared to using the
original mini-
batch size? Assume everything else remains constant.
OPTIONS :
The number of updates required increases by 2/3 times.
The number of updates required increases by six times.
The number of updates required increases by 3/2 times.
The number of updates required decreases by 2/3 times.
The number of updates required decreases by six times.
The number of updates required decreases by 3/2 times.

[26] Source: 08_BUNDLE 19_paper_4.pdf | Q#6 (ID: 640653821472)

Question 6 : 640653821472
Total Mark : 3.00 | Type : MCQ
Which of the following statements about AdaMax optimisation algorithm are True?
OPTIONS :
It updates the learning rate using the average of past gradients.
It updates learning rates adaptively based on past gradients.
It uses the maximum of past gradients instead of the root mean square of pastgradients.
It does not involve any adaptive learning rate mechanism.

[27] Source: 08_BUNDLE 19_paper_4.pdf | Q#7 (ID: 640653821473)

<!-- page 33 -->

Question 7 : 640653821473
Total Mark : 2.00 | Type : MSQ
Choose all the correct options from below.
OPTIONS :
In Triangular Cyclic Learning rate scheme,learning rate changes abruptly aftercertain number of iteration.
In Cosine Annealing learning rate changes abruptly after certain number ofiterations.
In Step Decay learning rate scheme we halve the learning rate after an epoch ifthe validation error is less than what it
was for previous epoch.
In Warm Start method we start with high initial learning rate and then decay it.

[28] Source: 09_BUNDLE 10_paper_1.pdf | Q#8 (ID: 640653698896)

Question 8 : 640653698896
Total Mark : 3.00 | Type : MSQ
Suppose that a neural network has millions of parameters (weights and biases). A
team decides to use an optimization algorithm with a learning rate scheme that is
local to each parameter in the network. Moreover, the learning rate changes in
each iteration such that it should decrease on the steep surface and increase on
the gentle surface. Which of the following optimization algorithms satisfy the
team’s requirements?
OPTIONS :
GD with an exponentially decaying learning rate scheduler
AdaGrad
AdaM
NADAM
RMSProp
SGD with line search

[29] Source: 09_BUNDLE 10_paper_1.pdf | Q#9 (ID: 640653698910)

Question 9 : 640653698910
Total Mark : 3.00 | Type : MSQ
Suppose we divide the available training samples into mini batches of size 32 to
train a model with mini-batch gradient descent. Assume that we have 33 different
machines to train the model. One out of 33 machines acts as a master machine.
The actual weight update happens in the master machine. The master machine
can send one sample for the rest of the machines along with a copy of the model
in its current state to compute the gradients. We call this entire set-up
parallelization. Which of the following deep learning architectures can be trained
in parallel then?
OPTIONS :

Fully connected Feed forword neural network
Convolutional Neural network
Reccurent Neural Network
Transformers

[30] Source: 09_BUNDLE 10_paper_2.pdf | Q#8 (ID: 640653698503)

Question 8 : 640653698503
Total Mark : 3.00 | Type : MSQ
Suppose that a neural network has millions of parameters (weights and biases). A team decides to use an
optimization algorithm
with a learning rate scheme that is local to each parameter in the network. Moreover, the learning rate changes in
each iteration
such that it should decrease on the steep surface and increase on the gentle surface. Which of the following
optimization
algorithms satisfy the team’s requirements?
OPTIONS :

<!-- page 34 -->

GD with an exponentially decaying learning rate scheduler
AdaGrad
AdaM
NADAM
RMSProp
SGD with line search

![image q0030 #1](../images/q0030/q0030_p034_01.png)

[31] Source: 09_BUNDLE 10_paper_2.pdf | Q#9 (ID: 640653698517)

Question 9 : 640653698517
Total Mark : 3.00 | Type : MSQ

Suppose we divide the available training samples into mini batches of size 32 to train a model with mini-batch
gradient descent.
Assume that we have 33 different machines to train the model. One out of 33 machines acts as a master machine.
The actual
weight update happens in the master machine. The master machine can send one sample for the rest of the
machines along with a
copy of the model in its current state to compute the gradients. We call this entire set-up parallelization. Which of the
following
deep learning architectures can be trained in parallel then?
OPTIONS :
Fully connected Feed forword neural network
Convolutional Neural network
Reccurent Neural Network
Transformers

<!-- page 35 -->

![image q0031 #1](../images/q0031/q0031_p035_01.png)

[32] Source: 09_BUNDLE 10_paper_3.pdf | Q#5 (ID: 640653699705)

Question 5 : 640653699705
Total Mark : 3.00 | Type : MSQ
Suppose that a neural network has millions of parameters (weights and biases). A team decides to use an
optimization algorithm
with a learning rate scheme that is local to each parameter in the network. Moreover, the learning rate changes in
each iteration
such that it should decrease on the steep surface and increase on the gentle surface. Which of the following
optimization
algorithms satisfy the team’s requirements?
OPTIONS :
GD with an exponentially decaying learning rate scheduler
AdaGrad
AdaM
NADAM
RMSProp
SGD with line search

![image q0032 #1](../images/q0032/q0032_p035_01.png)

[33] Source: 09_BUNDLE 10_paper_3.pdf | Q#6 (ID: 640653699718)

Question 6 : 640653699718
Total Mark : 3.00 | Type : MSQ
Suppose we divide the available training samples into mini batches of size 32 to train a model with mini-batch
gradient descent.
Assume that we have 33 different machines to train the model. One out of 33 machines acts as a master machine.
The actual
weight update happens in the master machine. The master machine can send one sample for the rest of the

<!-- page 36 -->

machines along with a
copy of the model in its current state to compute the gradients. We call this entire set-up parallelization. Which of the
following
deep learning architectures can be trained in parallel then?
OPTIONS :
Fully connected Feed forword neural network
Convolutional Neural network
Reccurent Neural Network

Transformers

![image q0033 #1](../images/q0033/q0033_p036_01.png)

[34] Source: 09_BUNDLE 10_paper_4.pdf | Q#5 (ID: 640653699292)

Question 5 : 640653699292
Total Mark : 3.00 | Type : MSQ
Suppose that a neural network has millions of parameters (weights and biases). A team decides to use an
optimization algorithm
with a learning rate scheme that is local to each parameter in the network. Moreover, the learning rate changes in
each iteration
such that it should decrease on the steep surface and increase on the gentle surface. Which of the following
optimization
algorithms satisfy the team’s requirements?
OPTIONS :
GD with an exponentially decaying learning rate scheduler
AdaGrad
AdaM
NADAM
RMSProp
SGD with line search

![image q0034 #1](../images/q0034/q0034_p036_01.png)

[35] Source: 09_BUNDLE 10_paper_4.pdf | Q#6 (ID: 640653699305)

Question 6 : 640653699305
Total Mark : 3.00 | Type : MSQ
Suppose we divide the available training samples into mini batches of size 32 to train a model with mini-batch
gradient descent.
Assume that we have 33 different machines to train the model. One out of 33 machines acts as a master machine.
The actual
weight update happens in the master machine. The master machine can send one sample for the rest of the

<!-- page 37 -->

machines along with a
copy of the model in its current state to compute the gradients. We call this entire set-up parallelization. Which of the
following
deep learning architectures can be trained in parallel then?
OPTIONS :
Fully connected Feed forword neural network
Convolutional Neural network
Reccurent Neural Network

Transformers

![image q0035 #1](../images/q0035/q0035_p037_01.png)


<!-- figure: image #111, PDF page 37, match=page-order 0.08 -->
<details open>
<summary><b>OCR of the figure image (image #111, PDF page 37)</b></summary>

*(Contour plot over $[-2, 2] \times [-2, 2]$ showing parallel diagonal contour lines sloping upward-right, labeled from $-0.8, -0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6, 0.8$.)*

### Animated Graph: Linear Level Contours

<div id="anim-p111" style="border:1px solid #ccc; padding:10px; border-radius:8px; max-width:460px; background:#fff;">
  <canvas id="canvas-p111" width="380" height="360" style="width:100%; height:auto;"></canvas>
  <div style="margin-top:6px; font-family:sans-serif; font-size:13px;">
    <button onclick="resetP111()">Replay Contour Sweep</button>
    <span id="info-p111" style="margin-left:10px;"></span>
  </div>
</div>
<script>
(function(){
  const canvas = document.getElementById('canvas-p111');
  const ctx = canvas.getContext('2d');
  const info = document.getElementById('info-p111');
  let level = -1.0;
  window.resetP111 = function(){ level = -1.0; };

  function toX(x){ return 190 + x * 80; }
  function toY(y){ return 180 - y * 80; }

  function draw(){
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    // Axes
    ctx.strokeStyle = '#222'; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(20, 180); ctx.lineTo(360, 180); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(190, 15); ctx.lineTo(190, 345); ctx.stroke();

    // Contours: 0.4*(y - x) = c -> y = x + c/0.4
    for(let c = -0.8; c <= 0.85; c += 0.2){
      if(c <= level + 0.01){
        ctx.strokeStyle = Math.abs(c) < 0.05 ? '#b22222' : '#e06666';
        ctx.lineWidth = Math.abs(c) < 0.05 ? 2 : 1.2;
        const shift = -c / 0.4;
        ctx.beginPath();
        ctx.moveTo(toX(-2), toY(-2 + shift));
        ctx.lineTo(toX(2), toY(2 + shift));
        ctx.stroke();
        ctx.fillStyle = '#333'; ctx.font = '10px sans-serif';
        ctx.fillText(c.toFixed(1), toX(-1 + shift*0.2), toY(-1 + shift*0.8));
      }
    }
    info.textContent = `Revealing contour c = ${Math.min(0.8, level).toFixed(1)}`;
    if(level < 0.85) level += 0.02;
    requestAnimationFrame(draw);
  }
  requestAnimationFrame(draw);
})();
</script>

</details>

<!-- duplicate/continuation: image #166 (PDF page 62) -> image #111 -->
> _Image #166 (PDF page 62): Exact duplicate of Page 111. — same figure as image #111 above._

[36] Source: 11_BUNDLE 22_paper_1.pdf | Q#10 (ID: 640653565067)

Question 10 : 640653565067
Total Mark : 3.00 | Type : MCQ
Assume that we use backpropagation to compute the gradient of the loss w.r.t. all the parameters. Then the
statement that the
gradients w.r.t. all the parameters are zero is
OPTIONS :
TRUE
FALSE
Need more information to validate the statement

![image q0036 #1](../images/q0036/q0036_p037_01.png)

[37] Source: 11_BUNDLE 22_paper_1.pdf | Q#13 (ID: 640653565080)

Question 13 : 640653565080
Total Mark : 3.00 | Type : MSQ
Suppose we divide the available training samples into mini batches of size 32 to train a model with mini-batch

<!-- page 38 -->

gradient descent.
Assume that we have 33 different machines to train the model. One out of 33 machines acts as a master machine.
The actual
weight update happens in the master machine. The master machine can send one sample for the rest of the
machines along with a
copy of the model in its current state to compute the gradients. We call this entire set-up parallelization. Which of the
following
deep learning architectures can be trained in parallel then?
OPTIONS :
Fully connected Feed forword neural network
Convolutional Neural network
Reccurent Neural Network
Transformers

<!-- page 39 -->

3. Loss Functions & Optimization (25 Questions)

[1] Source: 02_BUNDLE 44_paper_1.pdf | Q#23 (ID: 6406532135792)

Question 23 : 6406532135792
Total Mark : 2.00 | Type : SA
Assume that your CBOW model outputs a probability distribution over a vocabulary of 20,000 words for a given
context. If the
correct target word is word number 150, and the model's predicted probability for this word is 0.2, calculate the
cross-entropy loss
for this prediction. Enter the answer correct to two decimal places. (use natural log)
Answer (Numeric):
Answer
Accepted Answer : 1.57 to 1.63

[2] Source: 03_BUNDLE 45_paper_1.pdf | Q#13 (ID: 6406531862739)

Question 13 :
6406531862739
Total Mark : 2.00 | Type : SA
In this setup, during backpropagation with cross-entropy loss, how many total
weights (combining both
and
) are updated in a single iteration?
Assume that any one word from the vocabulary can be the correct output.
Answer (Numeric):
Answer
Accepted Answer : 24

[3] Source: 03_BUNDLE 45_paper_1.pdf | Q#17 (ID: 6406531862743)

Question 17 :
6406531862743
Total Mark : 1.00 | Type : SA
Assume this network is used for email spam detection. Compute the cross
entropy loss
at the final time step (
). Provide the answer correct
to two decimal places.
Answer (Numeric):
Answer
Accepted Answer : 1.65 to 1.76

[4] Source: 04_BUNDLE 32_paper_1.pdf | Q#17 (ID: 6406531433709)

Question 17 : 6406531433709
Total Mark : 3.00 | Type : MCQ
Now consider updating the word embeddings using the sample “good good”. The first “good” in the string is used as
context and
the second “good” as the true label. Use cross entropy as the loss function and run one iteration of gradient descent
with η = 1
starting with the existing values for the embeddings.Find the updated word embedding for “good” and choose the
most
appropriate option from below. Note that you have to compute the updated word embedding for “good” and not its
context
embedding.
OPTIONS :
(1.76, -0.24)

<!-- page 40 -->

(1.24, -0.76)
(1.76, 1.76)
(1.76, -1.76)
(1.24, -1.24)

![image q0004 #2](../images/q0004/q0004_p040_02.png)

[5] Source: 04_BUNDLE 32_paper_2.pdf | Q#17 (ID: 6406531433282)

Question 17 :
6406531433282
Total Mark : 3.00 | Type : MCQ
Now consider updating the word embeddings using the sample “good good”. The
first “good” in the string is used as context and the second “good” as the true
label. Use cross entropy as the loss function and run one iteration of gradient
descent with η = 1 starting with the existing values for the embeddings.Find the
updated word embedding for “good” and choose the most appropriate option from
below. Note that you have to compute the updated word embedding for “good”
and not its context embedding.
OPTIONS :
(1.76, -0.24)
(1.24, -0.76)
(1.76, 1.76)
(1.76, -1.76)
(1.24, -1.24)

[6] Source: 04_BUNDLE 32_paper_3.pdf | Q#17 (ID: 6406531415136)

Question 17 : 6406531415136
Total Mark : 3.00 | Type : MCQ
Now consider updating the word embeddings using the sample “good good”. The first “good” in the string is used as
context and
the second “good” as the true label. Use cross entropy as the loss function and run one iteration of gradient descent
with η = 1
starting with the existing values for the embeddings.Find the updated word embedding for “good” and choose the
most
appropriate option from below. Note that you have to compute the updated word embedding for “good” and not its
context
embedding.

<!-- page 41 -->

OPTIONS :
(1.76, -0.24)
(1.24, -0.76)
(1.76, 1.76)
(1.76, -1.76)
(1.24, -1.24)

![image q0006 #2](../images/q0006/q0006_p041_02.png)

[7] Source: 04_BUNDLE 32_paper_4.pdf | Q#17 (ID: 6406531415555)

Question 17 : 6406531415555
Total Mark : 3.00 | Type : MCQ
Now consider updating the word embeddings using the sample “good good”. The first “good” in the string is used as
context and
the second “good” as the true label. Use cross entropy as the loss function and run one iteration of gradient descent
with η = 1
starting with the existing values for the embeddings.Find the updated word embedding for “good” and choose the
most
appropriate option from below. Note that you have to compute the updated word embedding for “good” and not its
context
embedding.
OPTIONS :
(1.76, -0.24)
(1.24, -0.76)
(1.76, 1.76)
(1.76, -1.76)
(1.24, -1.24)

<!-- page 42 -->

![image q0007 #2](../images/q0007/q0007_p042_02.png)

[8] Source: 04_BUNDLE 32_paper_5.pdf | Q#17 (ID: 6406531424276)

Question 17 : 6406531424276
Total Mark : 3.00 | Type : MCQ
Now consider updating the word embeddings using the sample “good good”. The first “good” in the string is used as
context and
the second “good” as the true label. Use cross entropy as the loss function and run one iteration of gradient descent
with η = 1
starting with the existing values for the embeddings.Find the updated word embedding for “good” and choose the
most
appropriate option from below. Note that you have to compute the updated word embedding for “good” and not its
context
embedding.
OPTIONS :
(1.76, -0.24)
(1.24, -0.76)
(1.76, 1.76)
(1.76, -1.76)
(1.24, -1.24)

<!-- page 43 -->

![image q0008 #2](../images/q0008/q0008_p043_02.png)

[9] Source: 04_BUNDLE 32_paper_6.pdf | Q#17 (ID: 6406531423413)

Question 17 : 6406531423413
Total Mark : 3.00 | Type : MCQ
Now consider updating the word embeddings using the sample “good good”. The first “good” in the string is used as
context and
the second “good” as the true label. Use cross entropy as the loss function and run one iteration of gradient descent
with η = 1
starting with the existing values for the embeddings.Find the updated word embedding for “good” and choose the
most
appropriate option from below. Note that you have to compute the updated word embedding for “good” and not its
context
embedding.
OPTIONS :
(1.76, -0.24)
(1.24, -0.76)
(1.76, 1.76)
(1.76, -1.76)
(1.24, -1.24)

<!-- page 44 -->

![image q0009 #2](../images/q0009/q0009_p044_02.png)

[10] Source: 04_BUNDLE 32_paper_7.pdf | Q#17 (ID: 6406531428213)

Question 17 : 6406531428213
Total Mark : 3.00 | Type : MCQ
Now consider updating the word embeddings using the sample “good good”. The first “good” in the string is used as
context and
the second “good” as the true label. Use cross entropy as the loss function and run one iteration of gradient descent
with η = 1
starting with the existing values for the embeddings.Find the updated word embedding for “good” and choose the
most
appropriate option from below. Note that you have to compute the updated word embedding for “good” and not its
context
embedding.
OPTIONS :
(1.76, -0.24)
(1.24, -0.76)
(1.76, 1.76)
(1.76, -1.76)
(1.24, -1.24)

<!-- page 45 -->

![image q0010 #1](../images/q0010/q0010_p045_01.png)

[11] Source: 04_BUNDLE 32_paper_8.pdf | Q#17 (ID: 6406531425051)

Question 17 : 6406531425051
Total Mark : 3.00 | Type : MCQ
Now consider updating the word embeddings using the sample “good good”. The first “good” in the string is used as
context and
the second “good” as the true label. Use cross entropy as the loss function and run one iteration of gradient descent
with η = 1
starting with the existing values for the embeddings.Find the updated word embedding for “good” and choose the
most
appropriate option from below. Note that you have to compute the updated word embedding for “good” and not its
context
embedding.
OPTIONS :
(1.76, -0.24)
(1.24, -0.76)
(1.76, 1.76)
(1.76, -1.76)
(1.24, -1.24)

<!-- page 46 -->

![image q0011 #1](../images/q0011/q0011_p046_01.png)

[12] Source: 06_BUNDLE 21_paper_1.pdf | Q#6 (ID: 6406531046946)

Question 6 : 6406531046946
Total Mark : 3.00 | Type : MCQ
As per gradient descent, we should move towards 180 degrees with respect to
gradient direction. What will happen if we move between 90 and 180 degrees?
Consider the loss function to be convex.
OPTIONS :
The loss function will increase.
The loss function will decrease, although not to the maximum possible extent.
The loss function will remain the same.
Can’t say. It depends on other parameters of the convex function.

[13] Source: 06_BUNDLE 21_paper_1.pdf | Q#17 (ID: 6406531046956)

Question 17 : 6406531046956
Total Mark : 3.00 | Type : SA
Assume that your CBOW model outputs a probability distribution over a
vocabulary of 20,000 words for a given context. If the correct target word is word
number 150, and the model’s predicted probability for this word is 0.2, calculate
the cross-entropy loss for this prediction. (use natural log)
Answer (Numeric):
Answer
Accepted Answer : 1.57 to 1.63

[14] Source: 06_BUNDLE 21_paper_2.pdf | Q#6 (ID: 6406531045933)

Question 6 : 6406531045933
Total Mark : 3.00 | Type : MCQ
As per gradient descent, we should move towards 180 degrees with respect to
gradient direction. What will happen if we move between 90 and 180 degrees?
Consider the loss function to be convex.
OPTIONS :
The loss function will increase.
The loss function will decrease, although not to the maximum possible extent.
The loss function will remain the same.
Can’t say. It depends on other parameters of the convex function.

<!-- page 47 -->

[15] Source: 06_BUNDLE 21_paper_2.pdf | Q#17 (ID: 6406531045943)

Question 17 : 6406531045943
Total Mark : 3.00 | Type : SA
Assume that your CBOW model outputs a probability distribution over a
vocabulary of 20,000 words for a given context. If the correct target word is word
number 150, and the model’s predicted probability for this word is 0.2, calculate
the cross-entropy loss for this prediction. (use natural log)
Answer (Numeric):
Answer
Accepted Answer : 1.57 to 1.63

[16] Source: 06_BUNDLE 21_paper_3.pdf | Q#6 (ID: 6406531045503)

Question 6 : 6406531045503
Total Mark : 3.00 | Type : MCQ
As per gradient descent, we should move towards 180 degrees with respect to
gradient direction. What will happen if we move between 90 and 180 degrees?
Consider the loss function to be convex.
OPTIONS :
The loss function will increase.
The loss function will decrease, although not to the maximum possible extent.
The loss function will remain the same.
Can’t say. It depends on other parameters of the convex function.

[17] Source: 06_BUNDLE 21_paper_3.pdf | Q#17 (ID: 6406531045513)

Question 17 : 6406531045513
Total Mark : 3.00 | Type : SA
Assume that your CBOW model outputs a probability distribution over a
vocabulary of 20,000 words for a given context. If the correct target word is word
number 150, and the model’s predicted probability for this word is 0.2, calculate
the cross-entropy loss for this prediction. (use natural log)
Answer (Numeric):
Answer
Accepted Answer : 1.57 to 1.63

[18] Source: 08_BUNDLE 19_paper_1.pdf | Q#13 (ID: 640653821175)

Question 13 : 640653821175
Total Mark : 3.00 | Type : SA

Assume that your CBOW model outputs a probability distribution over a
vocabulary of 20,000 words for a given context. If the correct target word is word
number 150, and the model’s predicted probability for this word is 0.02, calculate
the cross-entropy loss for this prediction.
Answer (Numeric):
Answer
Accepted Answer : 3.9 to 4.0

[19] Source: 08_BUNDLE 19_paper_1.pdf | Q#19 (ID: 640653821181)

Question 19 :
640653821181
Total Mark : 3.00 | Type : SA
If all the parameters (including bias) in the network are initialized to zero, what will
be the total loss after 10 time steps (assume that indices start with 1) for the input
[0, 0, 1, 0, 0]T ? assume the loss to be cross-entropy at each time step. Write your
answer correct to two decimal places.
Answer (Numeric):

<!-- page 48 -->

Answer
Accepted Answer : 16 to 16.2

![image q0019 #3](../images/q0019/q0019_p048_03.png)

[20] Source: 08_BUNDLE 19_paper_2.pdf | Q#13 (ID: 640653820794)

Question 13 : 640653820794
Total Mark : 3.00 | Type : SA

Assume that your CBOW model outputs a probability distribution over a
vocabulary of 20,000 words for a given context. If the correct target word is word
number 150, and the model’s predicted probability for this word is 0.02, calculate
the cross-entropy loss for this prediction.
Answer (Numeric):
Answer
Accepted Answer : 3.9 to 4.0

[21] Source: 08_BUNDLE 19_paper_2.pdf | Q#19 (ID: 640653820800)

Question 19 :
640653820800
Total Mark : 3.00 | Type : SA
If all the parameters (including bias) in the network are initialized to zero, what will
be the total loss after 10 time steps (assume that indices start with 1) for the input
[0, 0, 1, 0, 0]T ? assume the loss to be cross-entropy at each time step. Write your
answer correct to two decimal places.
Answer (Numeric):
Answer
Accepted Answer : 16 to 16.2

![image q0021 #2](../images/q0021/q0021_p048_02.png)

[22] Source: 08_BUNDLE 19_paper_3.pdf | Q#12 (ID: 640653822316)

Question 12 : 640653822316
Total Mark : 3.00 | Type : SA
Assume that your CBOW model outputs a probability distribution over a
vocabulary of 10,000 words for a given context. If the correct target word is word
number 200, and the model’s predicted probability for this word is 0.3, calculate
the cross-entropy loss for this prediction.
Answer (Numeric):
Answer
Accepted Answer : 1.1 to 1.3

[23] Source: 08_BUNDLE 19_paper_3.pdf | Q#18 (ID: 640653822322)

Question 18 :
640653822322
Total Mark : 3.00 | Type : SA
If all the parameters (including bias) in the network are initialized to zero, what will
be the total loss after 20 time steps (assume that indices start with 1) for the
input [0, 0, 0, 1, 0, 0, 0, 0]T ? assume the loss to be cross-entropy at each time
step. Write your answer correct to two decimal places.

<!-- page 49 -->

Answer (Numeric):
Answer
Accepted Answer : 41.5 to 41.66

[24] Source: 08_BUNDLE 19_paper_4.pdf | Q#12 (ID: 640653821478)

Question 12 : 640653821478
Total Mark : 3.00 | Type : SA
Assume that your CBOW model outputs a probability distribution over a vocabulary of 10,000 words for a given
context. If the
correct target word is word number 200, and the model’s predicted probability for this word is 0.3, calculate the
cross-entropy
loss for this prediction.
Answer (Numeric):
Answer
Accepted Answer : 1.1 to 1.3

![image q0024 #1](../images/q0024/q0024_p049_01.png)

[25] Source: 08_BUNDLE 19_paper_4.pdf | Q#18 (ID: 640653821484)

Question 18 : 640653821484
Total Mark : 3.00 | Type : SA
If all the parameters (including bias) in the network are initialized to zero, what will be the total loss after 20 time steps
(assume
that indices start with 1) for the input [0, 0, 0, 1, 0, 0, 0, 0]T ? assume the loss to be cross-entropy at each time step.
Write your
answer correct to two decimal places.
Answer (Numeric):
Answer
Accepted Answer : 41.5 to 41.66

![image q0025 #1](../images/q0025/q0025_p049_01.png)

<!-- page 50 -->

4. Regularization, Generalization & Normalization (42 Questions)

[1] Source: 01_BUNDLE 54_paper_2.pdf | Q#25 (ID: 6406532280180)

Question 25 : 6406532280180
Total Mark : 3.00 | Type : SA
A model uses
regularization with the following objective function:
where
is the unregularized loss. At iteration (t), the current weight is
, the gradient of the unregularized loss is
the regularization parameter
, and the learning rate
. Using gradient descent on the regularized objective function
, calculate the updated weight
. Enter the answer correct to three decimal places.
Answer (Numeric):
Answer
Accepted Answer : 2.782 to 2.788

[2] Source: 02_BUNDLE 44_paper_1.pdf | Q#13 (ID: 6406532135779)

Question 13 : 6406532135779
Total Mark : 2.00 | Type : MSQ
After training a neural network, the training error is observed to be 10%. It gives the test error to be 56%. Which of the
following
methods can be used to reduce the test error?
OPTIONS :
Adam
ReLu activation
Injecting noise at input
Maxout
L2 regularization

[3] Source: 04_BUNDLE 32_paper_1.pdf | Q#2 (ID: 6406531433694)

Question 2 : 6406531433694
Total Mark : 2.00 | Type : MCQ
Consider the following two statements regarding model performance:Statement 1: A model achieving zero training
loss is
guaranteed to perform well on unseen data.Statement 2: Incorporating a regularization term in the loss function may
lead to
higher training loss but lower generalization error.Which of the following options is correct?
OPTIONS :
Both Statement 1 and Statement 2 are true.
Statement 1 is true, but Statement 2 is false.
None of these.
Statement 1 is false, but Statement 2 is true.

[4] Source: 04_BUNDLE 32_paper_2.pdf | Q#2 (ID: 6406531433267)

Question 2 : 6406531433267
Total Mark : 2.00 | Type : MCQ
Consider the following two statements regarding model performance:Statement
1: A model achieving zero training loss is guaranteed to perform well on unseen
data.Statement 2: Incorporating a regularization term in the loss function may
lead to higher training loss but lower generalization error.Which of the following
options is correct?

<!-- page 51 -->

OPTIONS :
Both Statement 1 and Statement 2 are true.
Statement 1 is true, but Statement 2 is false.
None of these.
Statement 1 is false, but Statement 2 is true.

[5] Source: 04_BUNDLE 32_paper_3.pdf | Q#2 (ID: 6406531415121)

Question 2 : 6406531415121
Total Mark : 2.00 | Type : MCQ
Consider the following two statements regarding model performance:Statement 1: A model achieving zero training
loss is
guaranteed to perform well on unseen data.Statement 2: Incorporating a regularization term in the loss function may
lead to
higher training loss but lower generalization error.Which of the following options is correct?
OPTIONS :
Both Statement 1 and Statement 2 are true.
Statement 1 is true, but Statement 2 is false.
None of these.
Statement 1 is false, but Statement 2 is true.

[6] Source: 04_BUNDLE 32_paper_4.pdf | Q#2 (ID: 6406531415540)

Question 2 : 6406531415540
Total Mark : 2.00 | Type : MCQ
Consider the following two statements regarding model performance:Statement 1: A model achieving zero training
loss is
guaranteed to perform well on unseen data.Statement 2: Incorporating a regularization term in the loss function may
lead to
higher training loss but lower generalization error.Which of the following options is correct?
OPTIONS :
Both Statement 1 and Statement 2 are true.
Statement 1 is true, but Statement 2 is false.
None of these.
Statement 1 is false, but Statement 2 is true.

[7] Source: 04_BUNDLE 32_paper_5.pdf | Q#2 (ID: 6406531424261)

Question 2 : 6406531424261
Total Mark : 2.00 | Type : MCQ
Consider the following two statements regarding model performance:Statement 1: A model achieving zero training
loss is
guaranteed to perform well on unseen data.Statement 2: Incorporating a regularization term in the loss function may
lead to
higher training loss but lower generalization error.Which of the following options is correct?
OPTIONS :
Both Statement 1 and Statement 2 are true.
Statement 1 is true, but Statement 2 is false.
None of these.
Statement 1 is false, but Statement 2 is true.

[8] Source: 04_BUNDLE 32_paper_6.pdf | Q#2 (ID: 6406531423398)

Question 2 : 6406531423398
Total Mark : 2.00 | Type : MCQ
Consider the following two statements regarding model performance:Statement 1: A model achieving zero training
loss is
guaranteed to perform well on unseen data.Statement 2: Incorporating a regularization term in the loss function may

<!-- page 52 -->

lead to
higher training loss but lower generalization error.Which of the following options is correct?
OPTIONS :
Both Statement 1 and Statement 2 are true.
Statement 1 is true, but Statement 2 is false.
None of these.
Statement 1 is false, but Statement 2 is true.

[9] Source: 04_BUNDLE 32_paper_7.pdf | Q#2 (ID: 6406531428198)

Question 2 : 6406531428198
Total Mark : 2.00 | Type : MCQ
Consider the following two statements regarding model performance:Statement 1: A model achieving zero training
loss is
guaranteed to perform well on unseen data.Statement 2: Incorporating a regularization term in the loss function may
lead to
higher training loss but lower generalization error.Which of the following options is correct?
OPTIONS :
Both Statement 1 and Statement 2 are true.
Statement 1 is true, but Statement 2 is false.
None of these.
Statement 1 is false, but Statement 2 is true.

[10] Source: 04_BUNDLE 32_paper_8.pdf | Q#2 (ID: 6406531425036)

Question 2 : 6406531425036
Total Mark : 2.00 | Type : MCQ
Consider the following two statements regarding model performance:Statement 1: A model achieving zero training
loss is
guaranteed to perform well on unseen data.Statement 2: Incorporating a regularization term in the loss function may
lead to
higher training loss but lower generalization error.Which of the following options is correct?
OPTIONS :
Both Statement 1 and Statement 2 are true.
Statement 1 is true, but Statement 2 is false.
None of these.
Statement 1 is false, but Statement 2 is true.

[11] Source: 05_BUNDLE 27_paper_1.pdf | Q#4 (ID: 6406531249881)

Question 4 : 6406531249881
Total Mark : 2.00 | Type : MSQ
Consider applying dropout to a hidden layer with p = 0.5. Which of the following are true?
OPTIONS :
During training, a randomly chosen set of neurons in the layer are droppedout. The neurons to be dropped are
determined dynamically during
each iteration.
During inference (testing), no neurons are dropped out. Instead, the activationof each neuron in the layer is scaled by
0.5.
During training, a fixed set of neurons in the layer are dropped out. This setremains the same in every iteration and
the neurons to be dropped
are determined before the training begins.
During inference (testing), a randomly chosen set of neurons in the layer aredropped out.

[12] Source: 05_BUNDLE 27_paper_2.pdf | Q#4 (ID: 6406531249407)

Question 4 : 6406531249407
Total Mark : 2.00 | Type : MSQ
Consider applying dropout to a hidden layer with p = 0.5. Which of the following

<!-- page 53 -->

are true?
OPTIONS :
During training, a randomly chosen set of neurons in the layer are droppedout. The
neurons to be dropped are determined dynamically during each iteration.
During inference (testing), no neurons are dropped out. Instead, the activationof each
neuron in the layer is scaled by 0.5.
During training, a fixed set of neurons in the layer are dropped out. This setremains the
same in every iteration and the neurons to be dropped are determined before the
training begins.
During inference (testing), a randomly chosen set of neurons in the layer aredropped
out.

[13] Source: 05_BUNDLE 27_paper_3.pdf | Q#4 (ID: 6406531246556)

Question 4 : 6406531246556
Total Mark : 2.00 | Type : MSQ
Consider applying dropout to a hidden layer with p = 0.5. Which of the following
are true?
OPTIONS :
During training, a randomly chosen set of neurons in the layer are droppedout. The
neurons to be dropped are determined dynamically during each iteration.
During inference (testing), no neurons are dropped out. Instead, the activationof each
neuron in the layer is scaled by 0.5.
During training, a fixed set of neurons in the layer are dropped out. This setremains the
same in every iteration and the neurons to be dropped are determined before the
training begins.
During inference (testing), a randomly chosen set of neurons in the layer aredropped
out.

[14] Source: 05_BUNDLE 27_paper_4.pdf | Q#4 (ID: 6406531246081)

Question 4 : 6406531246081
Total Mark : 2.00 | Type : MSQ
Consider applying dropout to a hidden layer with p = 0.5. Which of the following
are true?
OPTIONS :
During training, a randomly chosen set of neurons in the layer are droppedout. The
neurons to be dropped are determined dynamically during each iteration.
During inference (testing), no neurons are dropped out. Instead, the activationof each
neuron in the layer is scaled by 0.5.
During training, a fixed set of neurons in the layer are dropped out. This setremains the
same in every iteration and the neurons to be dropped are determined before the
training begins.
During inference (testing), a randomly chosen set of neurons in the layer aredropped
out.

[15] Source: 05_BUNDLE 27_paper_5.pdf | Q#4 (ID: 6406531252652)

Question 4 : 6406531252652
Total Mark : 2.00 | Type : MSQ
Consider applying dropout to a hidden layer with p = 0.5. Which of the following
are true?
OPTIONS :
During training, a randomly chosen set of neurons in the layer are droppedout. The
neurons to be dropped are determined dynamically during each iteration.
During inference (testing), no neurons are dropped out. Instead, the activationof each
neuron in the layer is scaled by 0.5.
During training, a fixed set of neurons in the layer are dropped out. This setremains the

<!-- page 54 -->

same in every iteration and the neurons to be dropped are determined before the
training begins.
During inference (testing), a randomly chosen set of neurons in the layer aredropped
out.

[16] Source: 05_BUNDLE 27_paper_6.pdf | Q#4 (ID: 6406531252165)

Question 4 : 6406531252165
Total Mark : 2.00 | Type : MSQ
Consider applying dropout to a hidden layer with p = 0.5. Which of the following
are true?
OPTIONS :
During training, a randomly chosen set of neurons in the layer are droppedout. The
neurons to be dropped are determined dynamically during each iteration.
During inference (testing), no neurons are dropped out. Instead, the activationof each
neuron in the layer is scaled by 0.5.
During training, a fixed set of neurons in the layer are dropped out. This setremains the
same in every iteration and the neurons to be dropped are determined before the
training begins.
During inference (testing), a randomly chosen set of neurons in the layer aredropped
out.

[17] Source: 05_BUNDLE 27_paper_7.pdf | Q#4 (ID: 6406531251627)

Question 4 : 6406531251627
Total Mark : 2.00 | Type : MSQ
Consider applying dropout to a hidden layer with p = 0.5. Which of the following
are true?
OPTIONS :
During training, a randomly chosen set of neurons in the layer are droppedout. The
neurons to be dropped are determined dynamically during each iteration.
During inference (testing), no neurons are dropped out. Instead, the activationof each
neuron in the layer is scaled by 0.5.
During training, a fixed set of neurons in the layer are dropped out. This setremains the
same in every iteration and the neurons to be dropped are determined before the
training begins.
During inference (testing), a randomly chosen set of neurons in the layer aredropped
out.

[18] Source: 05_BUNDLE 27_paper_8.pdf | Q#4 (ID: 6406531251170)

Question 4 : 6406531251170
Total Mark : 2.00 | Type : MSQ
Consider applying dropout to a hidden layer with p = 0.5. Which of the following
are true?
OPTIONS :
During training, a randomly chosen set of neurons in the layer are droppedout. The
neurons to be dropped are determined dynamically during each iteration.
During inference (testing), no neurons are dropped out. Instead, the activationof each
neuron in the layer is scaled by 0.5.
During training, a fixed set of neurons in the layer are dropped out. This setremains the
same in every iteration and the neurons to be dropped are determined before the
training begins.
During inference (testing), a randomly chosen set of neurons in the layer aredropped
out.

[19] Source: 06_BUNDLE 21_paper_1.pdf | Q#15 (ID: 6406531046952)

<!-- page 55 -->

Question 15 : 6406531046952
Total Mark : 1.00 | Type : MCQ
Which of the following techniques does NOT help prevent a model from
overfitting?
OPTIONS :
Data augmentation
Dropout
Early stopping
None of these

![image q0019 #4](../images/q0019/q0019_p055_04.png)

[20] Source: 06_BUNDLE 21_paper_2.pdf | Q#15 (ID: 6406531045939)

Question 15 : 6406531045939
Total Mark : 1.00 | Type : MCQ
Which of the following techniques does NOT help prevent a model from
overfitting?
OPTIONS :
Data augmentation
Dropout
Early stopping
None of these

![image q0020 #2](../images/q0020/q0020_p055_02.png)

[21] Source: 06_BUNDLE 21_paper_3.pdf | Q#15 (ID: 6406531045509)

Question 15 : 6406531045509
Total Mark : 1.00 | Type : MCQ
Which of the following techniques does NOT help prevent a model from
overfitting?
OPTIONS :
Data augmentation
Dropout
Early stopping
None of these

<!-- page 56 -->

![image q0021 #3](../images/q0021/q0021_p056_03.png)

[22] Source: 07_BUNDLE 24_paper_1.pdf | Q#14 (ID: 640653902865)

Question 14 : 640653902865
Total Mark : 1.00 | Type : MCQ
How does the use of early stopping in training a neural network affect the model’s
performance on unseen data?
OPTIONS :
It usually leads to better performance on unseen data by preventingoverfitting
It generally worsens the performance on unseen data by halting training tooearly
It does not affect the performance on unseen data
It increases the risk of overfitting by allowing more epochs of training

[23] Source: 07_BUNDLE 24_paper_1.pdf | Q#15 (ID: 640653902866)

Question 15 : 640653902866
Total Mark : 2.00 | Type : MCQ
Which of the following statements is/are not true with respect to a dropout rate of
0.2?
OPTIONS :
The exact number of neurons dropped in each iteration will always be exactly20%.

The exact number of neurons dropped and retained can vary slightly from oneiteration
to another due to the probabilistic nature of dropout.
Each neuron has a 20% chance of being dropped during any given trainingiteration.
Over many training iterations, the average percentage of retained neuronswill
approximate 80%.

[24] Source: 07_BUNDLE 24_paper_1.pdf | Q#16 (ID: 640653902867)

Question 16 : 640653902867
Total Mark : 2.00 | Type : MCQ
In the context of unsupervised pretraining of artificial neural networks, which of
the following statements accurately describes the role and benefits of using
unsupervised pretraining techniques for initializing a neural network?
OPTIONS :
Unsupervised pretraining methods help in identifying patterns in unlabeleddata, which
can be used to initialize weights and reduce the risk of overfitting in the subsequent
supervised training phase.
The primary purpose of unsupervised pretraining is to generate synthetic datathat can
be used to expand the training dataset for the neural network, leading to more robust
performance.
Unsupervised pretraining enables the network to learn a hierarchicalrepresentation of
data, which can be fine-tuned with supervised learning, enhancing the model’s
generalization capabilities.
Using unsupervised pretraining techniques ensures that the neural networkcan skip
the initial training phase, directly achieving high accuracy on test data without further

<!-- page 57 -->

training.

[25] Source: 07_BUNDLE 24_paper_2.pdf | Q#14 (ID: 640653904143)

Question 14 : 640653904143
Total Mark : 1.00 | Type : MCQ
How does the use of early stopping in training a neural network affect the model’s
performance on unseen data?
OPTIONS :
It usually leads to better performance on unseen data by preventingoverfitting
It generally worsens the performance on unseen data by halting training tooearly
It does not affect the performance on unseen data
It increases the risk of overfitting by allowing more epochs of training

[26] Source: 07_BUNDLE 24_paper_2.pdf | Q#15 (ID: 640653904144)

Question 15 : 640653904144
Total Mark : 2.00 | Type : MCQ
Which of the following statements is/are not true with respect to a dropout rate of
0.2?
OPTIONS :
The exact number of neurons dropped in each iteration will always be exactly20%.

The exact number of neurons dropped and retained can vary slightly from oneiteration
to another due to the probabilistic nature of dropout.
Each neuron has a 20% chance of being dropped during any given trainingiteration.
Over many training iterations, the average percentage of retained neuronswill
approximate 80%.

[27] Source: 07_BUNDLE 24_paper_2.pdf | Q#16 (ID: 640653904145)

Question 16 : 640653904145
Total Mark : 2.00 | Type : MCQ
In the context of unsupervised pretraining of artificial neural networks, which of
the following statements accurately describes the role and benefits of using
unsupervised pretraining techniques for initializing a neural network?
OPTIONS :
Unsupervised pretraining methods help in identifying patterns in unlabeleddata, which
can be used to initialize weights and reduce the risk of overfitting in the subsequent
supervised training phase.
The primary purpose of unsupervised pretraining is to generate synthetic datathat can
be used to expand the training dataset for the neural network, leading to more robust
performance.
Unsupervised pretraining enables the network to learn a hierarchicalrepresentation of
data, which can be fine-tuned with supervised learning, enhancing the model’s
generalization capabilities.
Using unsupervised pretraining techniques ensures that the neural networkcan skip
the initial training phase, directly achieving high accuracy on test data without further
training.

[28] Source: 07_BUNDLE 24_paper_3.pdf | Q#14 (ID: 640653906032)

Question 14 : 640653906032
Total Mark : 1.00 | Type : MCQ
How does the use of early stopping in training a neural network affect the model’s
performance on unseen data?
OPTIONS :
It usually leads to better performance on unseen data by preventingoverfitting

<!-- page 58 -->

It generally worsens the performance on unseen data by halting training tooearly
It does not affect the performance on unseen data
It increases the risk of overfitting by allowing more epochs of training

[29] Source: 07_BUNDLE 24_paper_3.pdf | Q#15 (ID: 640653906033)

Question 15 : 640653906033
Total Mark : 2.00 | Type : MCQ
Which of the following statements is/are not true with respect to a dropout rate of
0.2?
OPTIONS :
The exact number of neurons dropped in each iteration will always be exactly20%.

The exact number of neurons dropped and retained can vary slightly from oneiteration
to another due to the probabilistic nature of dropout.
Each neuron has a 20% chance of being dropped during any given trainingiteration.
Over many training iterations, the average percentage of retained neuronswill
approximate 80%.

[30] Source: 07_BUNDLE 24_paper_3.pdf | Q#16 (ID: 640653906034)

Question 16 : 640653906034
Total Mark : 2.00 | Type : MCQ
In the context of unsupervised pretraining of artificial neural networks, which of
the following statements accurately describes the role and benefits of using
unsupervised pretraining techniques for initializing a neural network?
OPTIONS :
Unsupervised pretraining methods help in identifying patterns in unlabeleddata, which
can be used to initialize weights and reduce the risk of overfitting in the subsequent
supervised training phase.
The primary purpose of unsupervised pretraining is to generate synthetic datathat can
be used to expand the training dataset for the neural network, leading to more robust
performance.
Unsupervised pretraining enables the network to learn a hierarchicalrepresentation of
data, which can be fine-tuned with supervised learning, enhancing the model’s
generalization capabilities.
Using unsupervised pretraining techniques ensures that the neural networkcan skip
the initial training phase, directly achieving high accuracy on test data without further
training.

[31] Source: 07_BUNDLE 24_paper_4.pdf | Q#14 (ID: 640653907801)

Question 14 : 640653907801
Total Mark : 1.00 | Type : MCQ
How does the use of early stopping in training a neural network affect the model’s
performance on unseen data?
OPTIONS :
It usually leads to better performance on unseen data by preventingoverfitting
It generally worsens the performance on unseen data by halting training tooearly
It does not affect the performance on unseen data
It increases the risk of overfitting by allowing more epochs of training

[32] Source: 07_BUNDLE 24_paper_4.pdf | Q#15 (ID: 640653907802)

Question 15 : 640653907802
Total Mark : 2.00 | Type : MCQ
Which of the following statements is/are not true with respect to a dropout rate of
0.2?

<!-- page 59 -->

OPTIONS :
The exact number of neurons dropped in each iteration will always be exactly20%.

The exact number of neurons dropped and retained can vary slightly from oneiteration
to another due to the probabilistic nature of dropout.
Each neuron has a 20% chance of being dropped during any given trainingiteration.
Over many training iterations, the average percentage of retained neuronswill
approximate 80%.

[33] Source: 07_BUNDLE 24_paper_4.pdf | Q#16 (ID: 640653907803)

Question 16 : 640653907803
Total Mark : 2.00 | Type : MCQ
In the context of unsupervised pretraining of artificial neural networks, which of
the following statements accurately describes the role and benefits of using
unsupervised pretraining techniques for initializing a neural network?
OPTIONS :
Unsupervised pretraining methods help in identifying patterns in unlabeleddata, which
can be used to initialize weights and reduce the risk of overfitting in the subsequent
supervised training phase.
The primary purpose of unsupervised pretraining is to generate synthetic datathat can
be used to expand the training dataset for the neural network, leading to more robust
performance.
Unsupervised pretraining enables the network to learn a hierarchicalrepresentation of
data, which can be fine-tuned with supervised learning, enhancing the model’s
generalization capabilities.
Using unsupervised pretraining techniques ensures that the neural networkcan skip
the initial training phase, directly achieving high accuracy on test data without further
training.

[34] Source: 09_BUNDLE 10_paper_3.pdf | Q#8 (ID: 640653699707)

Question 8 : 640653699707
Total Mark : 2.00 | Type : MSQ
OPTIONS :
Dropout reduces (removes) 25 percent of weights from the model duringtraining and inference
For each iteration, 75% of neurons are dropped randomly from the model
For each iteration, 25% of neurons are dropped randomly from the model
Each weight gets multiplied by a factor p during inference.
Each weight gets multiplied by a factor 1 − p during inference.

![image q0034 #2](../images/q0034/q0034_p059_02.png)

[35] Source: 09_BUNDLE 10_paper_3.pdf | Q#13 (ID: 640653699703)

Question 13 : 640653699703
Total Mark : 2.00 | Type : SA
How many parameters (including bias) does the network have to learn? Assume dropout regularization is applied.
Answer (Numeric):
Answer
Accepted Answer : 19293

<!-- page 60 -->

![image q0035 #2](../images/q0035/q0035_p060_02.png)

[36] Source: 09_BUNDLE 10_paper_4.pdf | Q#8 (ID: 640653699294)

Question 8 : 640653699294
Total Mark : 2.00 | Type : MSQ
OPTIONS :
Dropout reduces (removes) 25 percent of weights from the model duringtraining and inference
For each iteration, 75% of neurons are dropped randomly from the model
For each iteration, 25% of neurons are dropped randomly from the model
Each weight gets multiplied by a factor p during inference.
Each weight gets multiplied by a factor 1 − p during inference.

![image q0036 #2](../images/q0036/q0036_p060_02.png)

[37] Source: 09_BUNDLE 10_paper_4.pdf | Q#13 (ID: 640653699290)

Question 13 : 640653699290
Total Mark : 2.00 | Type : SA
How many parameters (including bias) does the network have to learn? Assume dropout regularization is applied.
Answer (Numeric):
Answer
Accepted Answer : 19293

![image q0037 #1](../images/q0037/q0037_p060_01.png)

[38] Source: 10_BUNDLE 11_paper_1.pdf | Q#5 (ID: 640653614432)

Question 5 : 640653614432
Total Mark : 3.00 | Type : MSQ
Suppose that we have a deep Feed Forward Fully Connected Neural Network. The network is observed to have a
high variance.
Then, which of the following techniques regularize the parameter of the network to reduce the high variance ?

OPTIONS :
Adding L2 norm of weights to the loss function
Adding a noise to the input samples
Adding a noise to the output prediction
Adding more samples to the dataset by augmenting existing samples usingsome augmentation techniques
Dropping hidden layers in a neural network randomly during training

<!-- page 61 -->

![image q0038 #1](../images/q0038/q0038_p061_01.png)

[39] Source: 10_BUNDLE 11_paper_1.pdf | Q#12 (ID: 640653614427)

Question 12 : 640653614427
Total Mark : 2.00 | Type : SA
How many learnable parameters (including bias) does the network have? Assume dropout regularization is applied.
Answer (Numeric):
Answer
Accepted Answer : 19293

![image q0039 #1](../images/q0039/q0039_p061_01.png)

[40] Source: 10_BUNDLE 11_paper_2.pdf | Q#5 (ID: 640653614062)

Question 5 : 640653614062
Total Mark : 3.00 | Type : MSQ
Suppose that we have a deep Feed Forward Fully Connected Neural Network. The network is observed to have a
high variance.
Then, which of the following techniques regularize the parameter of the network to reduce the high variance ?

OPTIONS :
Adding L2 norm of weights to the loss function
Adding a noise to the input samples
Adding a noise to the output prediction
Adding more samples to the dataset by augmenting existing samples usingsome augmentation techniques
Dropping hidden layers in a neural network randomly during training

![image q0040 #1](../images/q0040/q0040_p061_01.png)

[41] Source: 10_BUNDLE 11_paper_2.pdf | Q#12 (ID: 640653614057)

Question 12 : 640653614057
Total Mark : 2.00 | Type : SA

<!-- page 62 -->

How many learnable parameters (including bias) does the network have? Assume dropout regularization is applied.
Answer (Numeric):
Answer
Accepted Answer : 19293

![image q0041 #2](../images/q0041/q0041_p062_02.png)

[42] Source: 11_BUNDLE 22_paper_1.pdf | Q#12 (ID: 640653565069)

Question 12 : 640653565069
Total Mark : 3.00 | Type : MSQ

Suppose that a model produces zero training error without using any regularization technique. What happens if we
use L2
regularization and retrain the model, in general?
OPTIONS :
This might increase training error
This might decrease test error
Reduce the complexity of the model by driving less important weights to close to zero
This might decrease training error

![image q0042 #1](../images/q0042/q0042_p062_01.png)

<!-- page 63 -->

5. Convolutional Neural Networks (CNNs) (30 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#2 (ID: 6406532266901)

Question 2 : 6406532266901
Total Mark : 2.00 | Type : SA
A satellite image of size
is given as input to a convolutional layer. Suppose the layer uses
kernels, each of size
, and produces an output of size
. Assume zero padding (
). What is the value of the stride ?
Answer (Numeric):
Answer
Accepted Answer : 3

[2] Source: 01_BUNDLE 54_paper_2.pdf | Q#1 (ID: 6406532280156)

Question 1 : 6406532280156
Total Mark : 4.00 | Type : SA
Consider
a
CNN
architecture
that
takes
an
RGB
image
of
size

as
input.
The
architecture
is
The layers have the following specifications: •
: 16
filters of size
, stride 1, padding 0, with one bias term per filter. •
:
pooling with stride . •
: 32 filters of size
, stride , padding , with one bias term per filter. •
:
pooling with stride . •
: 64 neurons, with one
bias term per neuron. •
: 10 neurons, with one bias term per neuron. Calculate the total number of trainable parameters
in the CNN.
Answer (Numeric):
Answer
Accepted Answer : 79530

[3] Source: 01_BUNDLE 54_paper_2.pdf | Q#8 (ID: 6406532280163)

<!-- page 64 -->

Question 8 : 6406532280163
Total Mark : 0.00 | Type : COMPREHENSION
An attention-based image-captioning model replaces the single global fc7 vector with the output of the last
convolutional block of
a ResNet-50, a feature map of size
. Each spatial location of this feature map is treated as one encoder state
(analogous to one word's hidden state in text attention), so that the decoder can attend to different image regions at
each output
step. Based on the above data, answer the given subquestions.

[4] Source: 02_BUNDLE 44_paper_1.pdf | Q#1 (ID: 6406532135770)

Question 1 : 6406532135770
Total Mark : 2.00 | Type : MCQ
Consider a two-dimensional image of size
and a square filter of size
. How much padding would you need on each side
to keep the output height and width equal to the input height and width? Assume a stride of 1.
OPTIONS :

[5] Source: 02_BUNDLE 44_paper_1.pdf | Q#10 (ID: 6406532135776)

Question 10 : 6406532135776
Total Mark : 0.00 | Type : COMPREHENSION
For a binary classification task, consider an image
of size
passed through a toy convolutional network that has the
following architecture: • ConvLayer: filter size =
, and number of filter/channels = 1, with stride 1 and no padding. • Convolved
output is passed through a ReLU activation function. • Max-Pool Layer: filter size =
, with stride 2 and padding not applied. •
Output of Max-pool layer is taken as . • Ignore the bias. Following are the image and the kernel matrix
:
Based on the above data, answer the given subquestions.

![image q0005 #1](../images/q0005/q0005_p064_01.png)

[6] Source: 03_BUNDLE 45_paper_1.pdf | Q#4 (ID: 6406531862730)

Question 4 : 6406531862730
Total Mark : 3.00 | Type : MCQ
Consider an input of
grayscale images. Two neural network architectures
are proposed: • Model A: The input is flattened into a 64-dimensional vector,
followed by a fully-connected layer with 10 neurons with bias. • Model B: A
sequence of convolution layers without bias: – Conv1: 8 filters of size 3×3, stride =
1, no padding. – Conv2: 10 filters of size 3×3, stride = 2, padding = 1. The output is
passed through a 3×3 average pooling layer. Let
and
denote the total
number of learnable parameters in Model A and Model B respectively. Which of
the following relationships is correct?

<!-- page 65 -->

OPTIONS :
Cannot be determined

[7] Source: 03_BUNDLE 45_paper_1.pdf | Q#27 (ID: 6406531859441)

Question 27 : 6406531859441
Total Mark : 3.00 | Type : SA
Given the input matrix
and kernel
:

• Perform convolution of
over
with stride
and no padding to obtain
matrix
. • Apply average pooling over
of size
with stride
and no
padding to obtain
. • Apply the ReLU activation on
to obtain the final output
. Given that
compute
where
is the center element of the
kernel. Submit your answer correct to two decimal places.
Answer (Numeric):
Answer
Accepted Answer : -1.53 to -1.47

![image q0007 #3](../images/q0007/q0007_p065_03.png)

[8] Source: 05_BUNDLE 27_paper_1.pdf | Q#7 (ID: 6406531249884)

Question 7 : 6406531249884
Total Mark : 3.00 | Type : SA
The input volume to a convolutional layer is 30 × 30 × 5. If ten kernels, each of size 7 × 7, with unit stride are applied

<!-- page 66 -->

over this
volume, what should be the padding so that the output volume has dimensions 30 × 30 × 10? Note that you should
enter the value
of P as per the convention we have been following.
Answer (Numeric):
Answer
Accepted Answer : 3

[9] Source: 05_BUNDLE 27_paper_1.pdf | Q#31 (ID: 6406531249908)

Question 31 : 6406531249908
Total Mark : 1.00 | Type : SA
Find the number of parameters associated with the layer “Convolution-2” that are required to transform V2 to V3.
Ignore biases.
Answer (Numeric):
Answer
Accepted Answer : 648

![image q0009 #3](../images/q0009/q0009_p066_03.png)

[10] Source: 05_BUNDLE 27_paper_2.pdf | Q#7 (ID: 6406531249410)

Question 7 : 6406531249410
Total Mark : 3.00 | Type : SA
The input volume to a convolutional layer is 30 × 30 × 5. If ten kernels, each of size
7 × 7, with unit stride are applied over this volume, what should be the padding so

that the output volume has dimensions 30 × 30 × 10? Note that you should enter
the value of P as per the convention we have been following.
Answer (Numeric):
Answer
Accepted Answer : 3

[11] Source: 05_BUNDLE 27_paper_2.pdf | Q#31 (ID: 6406531249434)

Question 31 :
6406531249434
Total Mark : 1.00 | Type : SA

Find the number of parameters associated with the layer “Convolution-2” that are
required to transform V2 to V3. Ignore biases.

<!-- page 67 -->

Answer (Numeric):
Answer
Accepted Answer : 648

![image q0011 #2](../images/q0011/q0011_p067_02.png)

[12] Source: 05_BUNDLE 27_paper_3.pdf | Q#7 (ID: 6406531246559)

Question 7 : 6406531246559
Total Mark : 3.00 | Type : SA
The input volume to a convolutional layer is 100×100×5. If ten kernels, each of size
9 × 9, with unit stride are applied over this volume, what should be the padding so
that the output volume has dimensions 100 × 100 × 10? Note that you should enter
the value of P as per the convention we have been following.
Answer (Numeric):
Answer
Accepted Answer : 4

[13] Source: 05_BUNDLE 27_paper_3.pdf | Q#31 (ID: 6406531246583)

Question 31 :
6406531246583
Total Mark : 1.00 | Type : SA
Find the number of parameters associated with the layer “Convolution-2” that are
required to transform V2 to V3. Ignore biases.
Answer (Numeric):
Answer
Accepted Answer : 648

[14] Source: 05_BUNDLE 27_paper_4.pdf | Q#7 (ID: 6406531246084)

Question 7 : 6406531246084
Total Mark : 3.00 | Type : SA
The input volume to a convolutional layer is 100×100×5. If ten kernels, each of size
9 × 9, with unit stride are applied over this volume, what should be the padding so
that the output volume has dimensions 100 × 100 × 10? Note that you should enter
the value of P as per the convention we have been following.
Answer (Numeric):
Answer
Accepted Answer : 4

<!-- page 68 -->

[15] Source: 05_BUNDLE 27_paper_4.pdf | Q#31 (ID: 6406531246108)

Question 31 :
6406531246108
Total Mark : 1.00 | Type : SA
Find the number of parameters associated with the layer “Convolution-2” that are
required to transform V2 to V3. Ignore biases.
Answer (Numeric):
Answer
Accepted Answer : 648

[16] Source: 05_BUNDLE 27_paper_5.pdf | Q#7 (ID: 6406531252655)

Question 7 : 6406531252655
Total Mark : 3.00 | Type : SA
The input volume to a convolutional layer is 100×100×5. If ten kernels, each of size
9 × 9, with unit stride are applied over this volume, what should be the padding so
that the output volume has dimensions 100 × 100 × 10? Note that you should enter
the value of P as per the convention we have been following.
Answer (Numeric):
Answer
Accepted Answer : 4

[17] Source: 05_BUNDLE 27_paper_5.pdf | Q#31 (ID: 6406531252679)

Question 31 :
6406531252679
Total Mark : 1.00 | Type : SA
Find the number of parameters associated with the layer “Convolution-2” that are
required to transform V2 to V3. Ignore biases.
Answer (Numeric):
Answer
Accepted Answer : 648

[18] Source: 05_BUNDLE 27_paper_6.pdf | Q#7 (ID: 6406531252168)

Question 7 : 6406531252168
Total Mark : 3.00 | Type : SA
The input volume to a convolutional layer is 100×100×5. If ten kernels, each of size
9 × 9, with unit stride are applied over this volume, what should be the padding so
that the output volume has dimensions 100 × 100 × 10? Note that you should enter
the value of P as per the convention we have been following.
Answer (Numeric):
Answer
Accepted Answer : 4

[19] Source: 05_BUNDLE 27_paper_6.pdf | Q#31 (ID: 6406531252192)

Question 31 :
6406531252192
Total Mark : 1.00 | Type : SA
Find the number of parameters associated with the layer “Convolution-2” that are
required to transform V2 to V3. Ignore biases.
Answer (Numeric):
Answer
Accepted Answer : 648

[20] Source: 05_BUNDLE 27_paper_7.pdf | Q#7 (ID: 6406531251630)

<!-- page 69 -->

Question 7 : 6406531251630
Total Mark : 3.00 | Type : SA
The input volume to a convolutional layer is 100×100×5. If ten kernels, each of size
9 × 9, with unit stride are applied over this volume, what should be the padding so
that the output volume has dimensions 100 × 100 × 10? Note that you should enter
the value of P as per the convention we have been following.
Answer (Numeric):
Answer
Accepted Answer : 4

[21] Source: 05_BUNDLE 27_paper_7.pdf | Q#31 (ID: 6406531251654)

Question 31 :
6406531251654
Total Mark : 1.00 | Type : SA
Find the number of parameters associated with the layer “Convolution-2” that are
required to transform V2 to V3. Ignore biases.
Answer (Numeric):
Answer
Accepted Answer : 648

[22] Source: 05_BUNDLE 27_paper_8.pdf | Q#7 (ID: 6406531251173)

Question 7 : 6406531251173
Total Mark : 3.00 | Type : SA
The input volume to a convolutional layer is 100×100×5. If ten kernels, each of size
9 × 9, with unit stride are applied over this volume, what should be the padding so
that the output volume has dimensions 100 × 100 × 10? Note that you should enter
the value of P as per the convention we have been following.
Answer (Numeric):
Answer
Accepted Answer : 4

[23] Source: 05_BUNDLE 27_paper_8.pdf | Q#31 (ID: 6406531251197)

Question 31 :
6406531251197
Total Mark : 1.00 | Type : SA
Find the number of parameters associated with the layer “Convolution-2” that are
required to transform V2 to V3. Ignore biases.
Answer (Numeric):
Answer
Accepted Answer : 648

[24] Source: 06_BUNDLE 21_paper_1.pdf | Q#5 (ID: 6406531046962)

Question 5 : 6406531046962
Total Mark : 2.00 | Type : MCQ
In the context of RNNs, what structural feature of LSTMs helps reduce the impact
of vanishing gradients?
OPTIONS :
Skip connections

Gated mechanisms like forget and input gates
Weight sharing across layers
Use of dropout

<!-- page 70 -->

![image q0024 #2](../images/q0024/q0024_p070_02.png)

[25] Source: 06_BUNDLE 21_paper_2.pdf | Q#5 (ID: 6406531045949)

Question 5 : 6406531045949
Total Mark : 2.00 | Type : MCQ
In the context of RNNs, what structural feature of LSTMs helps reduce the impact
of vanishing gradients?
OPTIONS :
Skip connections

Gated mechanisms like forget and input gates
Weight sharing across layers
Use of dropout

![image q0025 #2](../images/q0025/q0025_p070_02.png)

[26] Source: 06_BUNDLE 21_paper_3.pdf | Q#5 (ID: 6406531045519)

Question 5 : 6406531045519
Total Mark : 2.00 | Type : MCQ
In the context of RNNs, what structural feature of LSTMs helps reduce the impact
of vanishing gradients?
OPTIONS :
Skip connections

Gated mechanisms like forget and input gates
Weight sharing across layers
Use of dropout

<!-- page 71 -->

![image q0026 #1](../images/q0026/q0026_p071_01.png)

[27] Source: 08_BUNDLE 19_paper_1.pdf | Q#11 (ID: 640653821173)

Question 11 : 640653821173
Total Mark : 3.00 | Type : SA
Consider a Convolutional Neural Network (CNN) architecture for image
classification with the following layers: 1. Convolutional layer with 32 filters of
size 3 × 3, with a stride of 1 and no padding. 2. Max pooling layer with a pool size
of 2 × 2 and a stride of 2. 3. Convolutional layer with 64 filters of size 4 × 4, with a
stride of 1 and no padding. 4. Max pooling layer with a pool size of 2 × 2 and a
stride of 2. 5. Fully connected layer with 128 neurons. 6. Output layer with 10
neurons (for 10 classes) using softmax activation. If the input image size is 64 ×
64 × 3, and the network has no bias term, how many parameters are there in the
CNN?
Answer (Numeric):
Answer
Accepted Answer : 28256

[28] Source: 08_BUNDLE 19_paper_2.pdf | Q#11 (ID: 640653820792)

Question 11 : 640653820792
Total Mark : 3.00 | Type : SA
Consider a Convolutional Neural Network (CNN) architecture for image
classification with the following layers: 1. Convolutional layer with 32 filters of
size 3 × 3, with a stride of 1 and no padding. 2. Max pooling layer with a pool size
of 2 × 2 and a stride of 2. 3. Convolutional layer with 64 filters of size 4 × 4, with a
stride of 1 and no padding. 4. Max pooling layer with a pool size of 2 × 2 and a
stride of 2. 5. Fully connected layer with 128 neurons. 6. Output layer with 10
neurons (for 10 classes) using softmax activation. If the input image size is 64 ×
64 × 3, and the network has no bias term, how many parameters are there in the
CNN?
Answer (Numeric):
Answer
Accepted Answer : 28256

[29] Source: 08_BUNDLE 19_paper_3.pdf | Q#10 (ID: 640653822314)

Question 10 : 640653822314
Total Mark : 3.00 | Type : SA
Consider a Convolutional Neural Network (CNN) architecture for image
classification with the following layers: 1. Convolutional layer with 24 filters of
size 3 × 3, with a stride of 1 and no padding. 2. Max pooling layer with a pool size
of 2 × 2 and a stride of 2. 3. Convolutional layer with 56 filters of size 4 × 4, with a
stride of 1 and no padding. 4. Max pooling layer with a pool size of 2 × 2 and a
stride of 2. 5. Fully connected layer with 108 neurons. 6. Output layer with 10
neurons (for 10 classes) using softmax activation. If the input image size is 84 ×
84 × 3, and the network has no bias term, how many parameters are there in the

<!-- page 72 -->

CNN?
Answer (Numeric):
Answer
Accepted Answer : 41612

[30] Source: 08_BUNDLE 19_paper_4.pdf | Q#10 (ID: 640653821476)

Question 10 : 640653821476
Total Mark : 3.00 | Type : SA
Consider a Convolutional Neural Network (CNN) architecture for image classification with the following layers: 1.
Convolutional
layer with 24 filters of size 3 × 3, with a stride of 1 and no padding. 2. Max pooling layer with a pool size of 2 × 2 and a
stride of 2. 3.
Convolutional layer with 56 filters of size 4 × 4, with a stride of 1 and no padding. 4. Max pooling layer with a pool size
of 2 × 2 and
a stride of 2. 5. Fully connected layer with 108 neurons. 6. Output layer with 10 neurons (for 10 classes) using
softmax activation. If
the input image size is 84 × 84 × 3, and the network has no bias term, how many parameters are there in the CNN?
Answer (Numeric):
Answer
Accepted Answer : 41612

<!-- page 73 -->

6. Recurrent Neural Networks (RNN, LSTM, GRU) (39 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#18 (ID: 6406532266911)

Question 18 : 6406532266911
Total Mark : 3.00 | Type : MSQ
In a vanilla (non-attention) encoder-decoder model, the encoder compresses the entire input sequence into a single
fixed-
dimensional vector
, such as
, where
is the final hidden state of an RNN encoder. The decoder uses this same vector to
generate every output token. In practice, the translation quality of such a model tends to degrade as the length of the
source
sentence increases. Which of the following best explains this degradation? Select all that apply
OPTIONS :
The decoder's softmax layer has a fixed vocabulary size and therefore cannot generate longer sentences.
The fixed-dimensional vector becomes an information bottleneck as the source sentence length increases.
Teacher forcing is valid only for source sentences shorter than the maximum training length.
Longer source sentences necessarily require a higher-dimensional one-hot representation, which increases the input
noise.

![image q0001 #1](../images/q0001/q0001_p073_01.png)

[2] Source: 02_BUNDLE 44_paper_1.pdf | Q#2 (ID: 6406532135787)

Question 2 : 6406532135787
Total Mark : 2.00 | Type : MCQ
Consider a vanilla Recurrent Neural Network (RNN) and an LSTM network with the same input dimension, hidden
dimension, and
output dimension. Statement 1: The number of trainable parameters in a vanilla RNN is higher than that in an LSTM
network.
Statement 2: An LSTM has a higher number of parameters because it contains multiple gates (input gate, forget gate,
output gate,
and candidate state), each having separate weight matrices and biases. Choose the correct option from the following.
OPTIONS :
Statement 1 is true, and Statement 2 is the correct reason.
Statement 1 is true, but Statement 2 is false.
Statement 1 is false, but Statement 2 is true.
Statement 1 is false, and Statement 2 is false.

[3] Source: 03_BUNDLE 45_paper_1.pdf | Q#5 (ID: 6406531862731)

Question 5 : 6406531862731
Total Mark : 3.00 | Type : MCQ
Regarding the specific gating mechanisms used to control information flow and
gradients in LSTMs and GRUs, which statement is correct?

<!-- page 74 -->

OPTIONS :
GRUs use a three-gate architecture (Input, Forget, Output) similar to LSTMs but
remove the cell state
LSTMs couple the input and forget gates into a single 'update' gate, whereas GRUs
keep them separate.
GRUs simplify the architecture by combining the forget and input gates into a single
'update' gate and merging the cell state and hidden state.
Both LSTMs and GRUs require a separate 'reset' gate to handle the exploding gradient
problem explicitly.

[4] Source: 03_BUNDLE 45_paper_1.pdf | Q#9 (ID: 6406531862735)

Question 9 : 6406531862735
Total Mark : 4.00 | Type : SA
Consider a simplified Image Captioning model with the following architecture: 1.
Encoder (CNN): • Input: A grayscale image (1 channel). • Convolution Layer: 2
filters, kernel size
, stride
, padding
(ignore bias). • Pooling: Global
Average Pooling (output is a vector of size equal to the number of filters). 2.
Decoder (RNN): • Initial hidden state: The output vector from the Encoder is fed
directly into the RNN as initial hidden state
. • Input: Assume input
vector
dimension as
. • RNN Layer: A standard Vanilla RNN cell. The recurrence
formula is:
• Output Layer: A fully connected softmax
layer mapping the final hidden state to a vocabulary of size
(bias enabled).
Calculate the total number of trainable parameters in this entire architecture.
(Note: Exclude bias parameters for the CNN Encoder, but include them for the
RNN and Output layers.)
Answer (Numeric):
Answer
Accepted Answer : 41

[5] Source: 03_BUNDLE 45_paper_1.pdf | Q#14 (ID: 6406531862740)

Question 14 : 6406531862740
Total Mark : 0.00 | Type : COMPREHENSION
Given the following simple Recurrent Neural Network (RNN), which is unrolled for
two timesteps. The network's forward propagation is defined by the following
equations:
Where the hidden activation is the sigmoid function, and the output activation
is a softmax function. The network's parameters (
) are shared across
all timesteps.
The initial hidden state
, the input sequence (
), the network parameters,
and the target sequence (
) are given in the table below. Note that for this
simple network, all variables are scalars.
Based on the above data, answer the given subquestions.

<!-- page 75 -->

![image q0005 #2](../images/q0005/q0005_p075_02.png)

![image q0005 #3](../images/q0005/q0005_p075_03.png)


<!-- figure: image #168, PDF page 75, match=text 0.582 -->
<details open>
<summary><b>OCR of the figure image (image #168, PDF page 75)</b></summary>

```mermaid
flowchart LR
    S0["s₀"] -->|W| S1["s₁"]
    X1["x₁"] -->|U| S1
    S1 -->|V| O1["o₁"]
    S1 -->|W| S2["s₂"]
    X2["x₂"] -->|U| S2
    S2 -->|V| O2["o₂"]
```

| Variable | $x_1$ | $x_2$ | $s_0$ | $U$ | $W$ | $V$ | $y_1$ | $y_2$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Value** | $1.0$ | $2.0$ | $0.0$ | $0.5$ | $0.2$ | $\begin{bmatrix} 1.0 \\ -1.0 \end{bmatrix}$ | $\begin{bmatrix} 1 \\ 0 \end{bmatrix}$ | $\begin{bmatrix} 0 \\ 1 \end{bmatrix}$ |

Table 1: Values of inputs, initial state, weights, biases, and targets.

</details>

[6] Source: 03_BUNDLE 45_paper_1.pdf | Q#18 (ID: 6406531862744)

Question 18 :
6406531862744
Total Mark : 3.00 | Type : SA
Using the loss used in previous question update the recurrent weight
once
using gradient descent and Backpropagation Through Time (BPTT). Use a learning
rate of
and the total loss computed previously. Provide the updated
weight
correct to two decimal places.
Answer (Numeric):
Answer
Accepted Answer : 0.13 to 0.23

[7] Source: 05_BUNDLE 27_paper_1.pdf | Q#6 (ID: 6406531249883)

Question 6 : 6406531249883
Total Mark : 3.00 | Type : MSQ
Consider the following tasks which can be solved using an encoder-decoder architecture. Which of these tasks has a
decoder
where an RNN is not necessary?
OPTIONS :
Video classification: outputs a single class label
Sentiment analysis: outputs a single class label

<!-- page 76 -->

Document summarization: outputs a sequence of text
Machine translation: outputs a sequence of text
Video captioning: outputs a sequence of text

[8] Source: 05_BUNDLE 27_paper_2.pdf | Q#6 (ID: 6406531249409)

<!-- figure: image #169, PDF page 76, match=page-order 0.059 -->
<details open>
<summary><b>OCR of the figure image (image #169, PDF page 76)</b></summary>

*(Plot of Error vs Model Complexity: curve (1) is U-shaped test/validation error; curve (2) monotonically decreases representing training error; vertical dashed line (3) marks a low-complexity/underfitting point.)*

### Animated Graph: Bias-Variance Tradeoff (Error vs Model Complexity)

<div id="anim-p169" style="border:1px solid #ccc; padding:10px; border-radius:8px; max-width:500px; background:#fff;">
  <canvas id="canvas-p169" width="440" height="290" style="width:100%; height:auto;"></canvas>
  <div style="margin-top:6px; font-family:sans-serif; font-size:13px;">
    <button onclick="resetP169()">Replay Complexity Sweep</button>
    <span id="info-p169" style="margin-left:10px;"></span>
  </div>
</div>
<script>
(function(){
  const canvas = document.getElementById('canvas-p169');
  const ctx = canvas.getContext('2d');
  const info = document.getElementById('info-p169');
  const errTrain = (c) => 0.15 + 1.8 / Math.pow(c + 0.6, 1.8);
  const errTest  = (c) => 0.35 + 1.9 / Math.pow(c + 0.6, 1.8) + 0.08 * Math.pow(Math.max(0, c - 1.1), 1.7);
  let maxC = 0.15;
  window.resetP169 = function(){ maxC = 0.15; };

  function toX(c){ return 60 + (c / 4.0) * 350; }
  function toY(e){ return 235 - (e / 2.2) * 195; }

  function draw(){
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    // Axes
    ctx.strokeStyle = '#222'; ctx.lineWidth = 1.6;
    ctx.beginPath(); ctx.moveTo(45, 235); ctx.lineTo(420, 235); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(60, 20); ctx.lineTo(60, 250); ctx.stroke();
    ctx.fillStyle = '#111'; ctx.font = '13px sans-serif';
    ctx.fillText('Error', 10, 120);
    ctx.fillText('Model Complexity', 175, 275);

    // (3) Dashed line
    ctx.strokeStyle = '#444'; ctx.setLineDash([4,4]); ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(toX(0.45), 25); ctx.lineTo(toX(0.45), 235); ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillText('(3)', toX(0.45)-10, 254);

    // (2) Training error
    ctx.strokeStyle = '#111'; ctx.lineWidth = 2.2; ctx.beginPath();
    for(let c = 0.15; c <= maxC; c += 0.04){
      const px = toX(c), py = toY(errTrain(c));
      c === 0.15 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
    }
    ctx.stroke();

    // (1) Validation/Test error
    ctx.strokeStyle = '#d9534f'; ctx.lineWidth = 2.2; ctx.beginPath();
    for(let c = 0.15; c <= maxC; c += 0.04){
      const px = toX(c), py = toY(errTest(c));
      c === 0.15 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
    }
    ctx.stroke();

    if(maxC > 3.5){
      ctx.fillStyle = '#d9534f'; ctx.fillText('(1)', toX(3.65), toY(errTest(3.65))-6);
      ctx.fillStyle = '#111'; ctx.fillText('(2)', toX(3.65), toY(errTrain(3.65))-8);
    }

    info.textContent = `Complexity = ${maxC.toFixed(2)} | Train=${errTrain(maxC).toFixed(2)} | Test=${errTest(maxC).toFixed(2)}`;
    if(maxC < 3.8) maxC += 0.03;
    requestAnimationFrame(draw);
  }
  requestAnimationFrame(draw);
})();
</script>

</details>

<!-- duplicate/continuation: image #170 (PDF page 77) -> image #169 -->
> _Image #170 (PDF page 77): Exact duplicate of Page 169. — same figure as image #169 above._


Question 6 : 6406531249409
Total Mark : 3.00 | Type : MSQ
Consider the following tasks which can be solved using an encoder-decoder
architecture. Which of these tasks has a decoder where an RNN is not necessary?
OPTIONS :
Video classification: outputs a single class label
Sentiment analysis: outputs a single class label
Document summarization: outputs a sequence of text
Machine translation: outputs a sequence of text
Video captioning: outputs a sequence of text

[9] Source: 05_BUNDLE 27_paper_3.pdf | Q#6 (ID: 6406531246558)

Question 6 : 6406531246558
Total Mark : 3.00 | Type : MSQ
Consider the following tasks which can be solved using an encoder-decoder
architecture. Which of these tasks has a decoder where an RNN is not necessary?
OPTIONS :
Video classification: outputs a single class label
Sentiment analysis: outputs a single class label
Document summarization: outputs a sequence of text

Machine translation: outputs a sequence of text
Video captioning: outputs a sequence of text

![image q0009 #4](../images/q0009/q0009_p076_04.png)

[10] Source: 05_BUNDLE 27_paper_4.pdf | Q#6 (ID: 6406531246083)

Question 6 : 6406531246083
Total Mark : 3.00 | Type : MSQ
Consider the following tasks which can be solved using an encoder-decoder
architecture. Which of these tasks has a decoder where an RNN is not necessary?
OPTIONS :

<!-- page 77 -->

Video classification: outputs a single class label
Sentiment analysis: outputs a single class label
Document summarization: outputs a sequence of text

Machine translation: outputs a sequence of text
Video captioning: outputs a sequence of text

![image q0010 #2](../images/q0010/q0010_p077_02.png)

[11] Source: 05_BUNDLE 27_paper_5.pdf | Q#6 (ID: 6406531252654)

Question 6 : 6406531252654
Total Mark : 3.00 | Type : MSQ
Consider the following tasks which can be solved using an encoder-decoder
architecture. Which of these tasks has a decoder where an RNN is not necessary?
OPTIONS :
Video classification: outputs a single class label
Sentiment analysis: outputs a single class label
Document summarization: outputs a sequence of text

Machine translation: outputs a sequence of text
Video captioning: outputs a sequence of text

<!-- page 78 -->

![image q0011 #3](../images/q0011/q0011_p078_03.png)

[12] Source: 05_BUNDLE 27_paper_6.pdf | Q#6 (ID: 6406531252167)

Question 6 : 6406531252167
Total Mark : 3.00 | Type : MSQ
Consider the following tasks which can be solved using an encoder-decoder
architecture. Which of these tasks has a decoder where an RNN is not necessary?
OPTIONS :
Video classification: outputs a single class label
Sentiment analysis: outputs a single class label
Document summarization: outputs a sequence of text

Machine translation: outputs a sequence of text
Video captioning: outputs a sequence of text

![image q0012 #2](../images/q0012/q0012_p078_02.png)

[13] Source: 05_BUNDLE 27_paper_7.pdf | Q#6 (ID: 6406531251629)

Question 6 : 6406531251629
Total Mark : 3.00 | Type : MSQ

<!-- page 79 -->

Consider the following tasks which can be solved using an encoder-decoder
architecture. Which of these tasks has a decoder where an RNN is not necessary?
OPTIONS :
Video classification: outputs a single class label
Sentiment analysis: outputs a single class label
Document summarization: outputs a sequence of text

Machine translation: outputs a sequence of text
Video captioning: outputs a sequence of text

![image q0013 #3](../images/q0013/q0013_p079_03.png)

[14] Source: 05_BUNDLE 27_paper_8.pdf | Q#6 (ID: 6406531251172)

Question 6 : 6406531251172
Total Mark : 3.00 | Type : MSQ
Consider the following tasks which can be solved using an encoder-decoder
architecture. Which of these tasks has a decoder where an RNN is not necessary?
OPTIONS :
Video classification: outputs a single class label
Sentiment analysis: outputs a single class label
Document summarization: outputs a sequence of text

Machine translation: outputs a sequence of text
Video captioning: outputs a sequence of text

<!-- page 80 -->

![image q0014 #2](../images/q0014/q0014_p080_02.png)

[15] Source: 07_BUNDLE 24_paper_1.pdf | Q#20 (ID: 640653902879)

Question 20 : 640653902879
Total Mark : 2.00 | Type : MCQ
Consider an encoder-decoder model trained with a batch size of 64. Each input
sequence has a length of 12 tokens, and each output sequence has a length of 18
tokens. How many computational steps do the encoder and decoder take per
batch respectively during training?
OPTIONS :
768, 1152
1152, 768
12, 18
18, 12
12, 1
1, 18

[16] Source: 07_BUNDLE 24_paper_1.pdf | Q#26 (ID: 640653902876)

Question 26 :
640653902876
Total Mark : 2.00 | Type : SA
Given that the GRU processes sequences of length 6 (T = 6), what is the total
number of parameters (including biases) in the network?
Answer (Numeric):
Answer
Accepted Answer : 113

<!-- page 81 -->

![image q0016 #3](../images/q0016/q0016_p081_03.png)

![image q0016 #4](../images/q0016/q0016_p081_04.png)

[17] Source: 07_BUNDLE 24_paper_2.pdf | Q#20 (ID: 640653904157)

Question 20 : 640653904157
Total Mark : 2.00 | Type : MCQ
Consider an encoder-decoder model trained with a batch size of 64. Each input
sequence has a length of 12 tokens, and each output sequence has a length of 18
tokens. How many computational steps do the encoder and decoder take per
batch respectively during training?
OPTIONS :
768, 1152
1152, 768
12, 18
18, 12
12, 1
1, 18

[18] Source: 07_BUNDLE 24_paper_2.pdf | Q#26 (ID: 640653904154)

Question 26 :
640653904154
Total Mark : 2.00 | Type : SA
Given that the GRU processes sequences of length 6 (T = 6), what is the total
number of parameters (including biases) in the network?
Answer (Numeric):
Answer
Accepted Answer : 113

<!-- page 82 -->

![image q0018 #3](../images/q0018/q0018_p082_03.png)

![image q0018 #4](../images/q0018/q0018_p082_04.png)

[19] Source: 07_BUNDLE 24_paper_3.pdf | Q#20 (ID: 640653906046)

Question 20 : 640653906046
Total Mark : 2.00 | Type : MCQ
Consider an encoder-decoder model trained with a batch size of 64. Each input
sequence has a length of 12 tokens, and each output sequence has a length of 18
tokens. How many computational steps do the encoder and decoder take per
batch respectively during training?
OPTIONS :
768, 1152
1152, 768
12, 18
18, 12
12, 1
1, 18

[20] Source: 07_BUNDLE 24_paper_3.pdf | Q#26 (ID: 640653906043)

Question 26 :
640653906043
Total Mark : 2.00 | Type : SA
Given that the GRU processes sequences of length 6 (T = 6), what is the total
number of parameters (including biases) in the network?
Answer (Numeric):
Answer
Accepted Answer : 113

<!-- page 83 -->

![image q0020 #3](../images/q0020/q0020_p083_03.png)

![image q0020 #4](../images/q0020/q0020_p083_04.png)

[21] Source: 07_BUNDLE 24_paper_4.pdf | Q#20 (ID: 640653907815)

Question 20 : 640653907815
Total Mark : 2.00 | Type : MCQ
Consider an encoder-decoder model trained with a batch size of 64. Each input
sequence has a length of 12 tokens, and each output sequence has a length of 18
tokens. How many computational steps do the encoder and decoder take per
batch respectively during training?
OPTIONS :
768, 1152
1152, 768
12, 18
18, 12
12, 1
1, 18

[22] Source: 07_BUNDLE 24_paper_4.pdf | Q#26 (ID: 640653907812)

Question 26 :
640653907812
Total Mark : 2.00 | Type : SA
Given that the GRU processes sequences of length 6 (T = 6), what is the total
number of parameters (including biases) in the network?
Answer (Numeric):
Answer
Accepted Answer : 113

<!-- page 84 -->

![image q0022 #2](../images/q0022/q0022_p084_02.png)

![image q0022 #3](../images/q0022/q0022_p084_03.png)

[23] Source: 08_BUNDLE 19_paper_1.pdf | Q#7 (ID: 640653821183)

Question 7 : 640653821183
Total Mark : 2.00 | Type : MCQ
How many weight matrices does a LSTM unit and GRU unit learns respectively
during backpropagation?
OPTIONS :
2,3
3,4
4,3
8,6

[24] Source: 08_BUNDLE 19_paper_1.pdf | Q#8 (ID: 640653821184)

Question 8 : 640653821184
Total Mark : 2.00 | Type : MCQ
Which statements about LSTM and GRU units in handling the problem of
exploding/vanishing gradients are correct?
OPTIONS :
LSTM units are more susceptible to exploding gradients compared to GRUunits due to
their complex gating mechanisms.
The gating mechanisms in LSTM and GRU units implicitly handle explodinggradients
without the need for additional techniques.
GRU units mitigate both vanishing and exploding gradient problems moreeffectively
than LSTM units due to their simplified architecture.
Both LSTM and GRU units utilize gating mechanisms to address vanishinggradient
problems, but GRU units typically converge faster due to their simpler design.

[25] Source: 08_BUNDLE 19_paper_2.pdf | Q#7 (ID: 640653820802)

Question 7 : 640653820802
Total Mark : 2.00 | Type : MCQ
How many weight matrices does a LSTM unit and GRU unit learns respectively
during backpropagation?
OPTIONS :
2,3
3,4

<!-- page 85 -->

4,3
8,6

[26] Source: 08_BUNDLE 19_paper_2.pdf | Q#8 (ID: 640653820803)

Question 8 : 640653820803
Total Mark : 2.00 | Type : MCQ
Which statements about LSTM and GRU units in handling the problem of
exploding/vanishing gradients are correct?
OPTIONS :
LSTM units are more susceptible to exploding gradients compared to GRUunits due to
their complex gating mechanisms.
The gating mechanisms in LSTM and GRU units implicitly handle explodinggradients
without the need for additional techniques.
GRU units mitigate both vanishing and exploding gradient problems moreeffectively
than LSTM units due to their simplified architecture.
Both LSTM and GRU units utilize gating mechanisms to address vanishinggradient
problems, but GRU units typically converge faster due to their simpler design.

[27] Source: 08_BUNDLE 19_paper_3.pdf | Q#19 (ID: 640653822323)

Question 19 : 640653822323
Total Mark : 3.00 | Type : MSQ
Consider training a Recurrent Neural Network (RNN) for a sequence prediction
task. Which of the following statements accurately describe challenges in training
RNNs?
OPTIONS :
RNNs suffer from the problem of ”short-term memory,” where they struggle toretain
information from earlier time steps when processing long sequences, leading to
limitationsin capturing long-term dependencies.
RNNs do not suffer from the problem of ’short-term memory’ and caneffectively retain
information from earlier time steps even when processing long sequences.
Training RNNs requires careful initialization of weights and biases to ensurestable
convergence during training, as poorly initialized weights can lead to gradient
saturationand slow learning.
Architectural modifications such as Long Short-Term Memory (LSTM) andGated
Recurrent Unit (GRU) have been introduced to address the problem of ”short-term
memory”in RNNs and improve their ability to capture long-term dependencies.

[28] Source: 08_BUNDLE 19_paper_4.pdf | Q#19 (ID: 640653821485)

Question 19 : 640653821485
Total Mark : 3.00 | Type : MSQ
Consider training a Recurrent Neural Network (RNN) for a sequence prediction task. Which of the following
statements accurately
describe challenges in training RNNs?
OPTIONS :

RNNs suffer from the problem of ”short-term memory,” where they struggle toretain information from earlier time steps
when processing long
sequences, leading to limitationsin capturing long-term dependencies.
RNNs do not suffer from the problem of ’short-term memory’ and caneffectively retain information from earlier time
steps even when
processing long sequences.
Training RNNs requires careful initialization of weights and biases to ensurestable convergence during training, as
poorly initialized weights
can lead to gradient saturationand slow learning.
Architectural modifications such as Long Short-Term Memory (LSTM) andGated Recurrent Unit (GRU) have been

<!-- page 86 -->

introduced to address the
problem of ”short-term memory”in RNNs and improve their ability to capture long-term dependencies.

![image q0028 #1](../images/q0028/q0028_p086_01.png)

[29] Source: 09_BUNDLE 10_paper_1.pdf | Q#20 (ID: 640653698908)

Question 20 :
640653698908
Total Mark : 2.00 | Type : SA
For the given input sentence containing 15 words, how many sequential time
steps does RNN take to make a final prediction?
Answer (Numeric):
Answer
Accepted Answer : 15

[30] Source: 09_BUNDLE 10_paper_1.pdf | Q#21 (ID: 640653698909)

Question 21 :
640653698909
Total Mark : 3.00 | Type : SA
Suppose we train the model using the BPTT algorithm for 100 iterations. In each
iteration, we feed the input sentence and make a prediction, compute the loss,
back-propagate through time and update the parameter. How many times does
the parameter matrix W get updated over 100 iterations?
Answer (Numeric):
Answer
Accepted Answer : 100

[31] Source: 09_BUNDLE 10_paper_2.pdf | Q#20 (ID: 640653698515)

Question 20 : 640653698515
Total Mark : 2.00 | Type : SA
For the given input sentence containing 15 words, how many sequential time steps does RNN take to make a final
prediction?
Answer (Numeric):
Answer
Accepted Answer : 15

<!-- page 87 -->

![image q0031 #2](../images/q0031/q0031_p087_02.png)

[32] Source: 09_BUNDLE 10_paper_2.pdf | Q#21 (ID: 640653698516)

Question 21 : 640653698516
Total Mark : 3.00 | Type : SA
Suppose we train the model using the BPTT algorithm for 100 iterations. In each iteration, we feed the input sentence
and make a
prediction, compute the loss, back-propagate through time and update the parameter. How many times does the
parameter matrix
W get updated over 100 iterations?
Answer (Numeric):
Answer

Accepted Answer : 100

![image q0032 #2](../images/q0032/q0032_p087_02.png)

[33] Source: 09_BUNDLE 10_paper_3.pdf | Q#19 (ID: 640653699716)

Question 19 : 640653699716
Total Mark : 2.00 | Type : SA
For the given input sentence containing 10 words, how many sequential time steps does RNN take to make a final
prediction?
Answer (Numeric):
Answer
Accepted Answer : 10

<!-- page 88 -->

![image q0033 #2](../images/q0033/q0033_p088_02.png)

[34] Source: 09_BUNDLE 10_paper_3.pdf | Q#20 (ID: 640653699717)

Question 20 : 640653699717
Total Mark : 3.00 | Type : SA
Suppose we train the model using the BPTT algorithm for 200 iterations. In each iteration, we feed the input sentence
and make a
prediction, compute the loss, back-propagate through time and update the parameter. How many times does the
parameter matrix
W get updated over 200 iterations?
Answer (Numeric):
Answer
Accepted Answer : 200

![image q0034 #3](../images/q0034/q0034_p088_03.png)

[35] Source: 09_BUNDLE 10_paper_4.pdf | Q#19 (ID: 640653699303)

Question 19 : 640653699303
Total Mark : 2.00 | Type : SA
For the given input sentence containing 10 words, how many sequential time steps does RNN take to make a final

<!-- page 89 -->

prediction?
Answer (Numeric):
Answer
Accepted Answer : 10

![image q0035 #3](../images/q0035/q0035_p089_03.png)

[36] Source: 09_BUNDLE 10_paper_4.pdf | Q#20 (ID: 640653699304)

Question 20 : 640653699304
Total Mark : 3.00 | Type : SA
Suppose we train the model using the BPTT algorithm for 200 iterations. In each iteration, we feed the input sentence
and make a
prediction, compute the loss, back-propagate through time and update the parameter. How many times does the
parameter matrix
W get updated over 200 iterations?
Answer (Numeric):
Answer
Accepted Answer : 200

![image q0036 #3](../images/q0036/q0036_p089_03.png)

<!-- page 90 -->

[37] Source: 10_BUNDLE 11_paper_1.pdf | Q#9 (ID: 640653614440)

Question 9 : 640653614440
Total Mark : 3.00 | Type : SA
Consider a simple RNN for a binary sequence classification problem.
Consider a simple RNN for a binary sequence classification problem.
Answer (Numeric):
Answer
Accepted Answer : 0.12 to 0.26

![image q0037 #2](../images/q0037/q0037_p090_02.png)

![image q0037 #3](../images/q0037/q0037_p090_03.png)

[38] Source: 10_BUNDLE 11_paper_2.pdf | Q#9 (ID: 640653614070)

Question 9 : 640653614070
Total Mark : 3.00 | Type : SA
Consider a simple RNN for a binary sequence classification problem.
Consider a simple RNN for a binary sequence classification problem.
Answer (Numeric):
Answer
Accepted Answer : 0.12 to 0.26

![image q0038 #2](../images/q0038/q0038_p090_02.png)

<!-- page 91 -->

![image q0038 #3](../images/q0038/q0038_p091_03.png)

[39] Source: 11_BUNDLE 22_paper_1.pdf | Q#17 (ID: 640653565076)

Question 17 : 640653565076
Total Mark : 0.00 | Type : COMPREHENSION
Consider a simple RNN for a binary sequence classification problem.

Consider a simple RNN for a binary sequence classification problem. Based on the above data, answer the given
subquestions.

![image q0039 #2](../images/q0039/q0039_p091_02.png)

<!-- page 92 -->

7. Attention & Transformers (129 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#9 (ID: 6406532266902)

Question 9 : 6406532266902
Total Mark : 3.00 | Type : SA
A multi-head attention block uses
,
heads, and
. Counting only the weight matrices
(each of
dimension
) for every head, plus the output projection
(dimension
), and ignoring all biases, compute the
total number of parameters in this multi-head attention block.
Answer (Numeric):
Answer
Accepted Answer : 1048576

[2] Source: 01_BUNDLE 54_paper_1.pdf | Q#10 (ID: 6406532266903)

Question 10 : 6406532266903
Total Mark : 0.00 | Type : COMPREHENSION
In a self-attention mechanism, each input vector has dimension
. The queries, keys, and values are computed using separate
linear transformations, each mapping from
. Suppose there are
input vectors. Based on the above data, answer the
given subquestions.

[3] Source: 01_BUNDLE 54_paper_1.pdf | Q#12 (ID: 6406532266905)

Question 12 : 6406532266905
Total Mark : 2.00 | Type : SA
How many attention weights
are computed in total if we have
and
?
Answer (Numeric):
Answer
Accepted Answer : 10000

[4] Source: 01_BUNDLE 54_paper_1.pdf | Q#15 (ID: 6406532266908)

Question 15 : 6406532266908
Total Mark : 2.00 | Type : SA
Which token receives the lowest dot-product score
from query ? Enter the token index (1, 2, or 3).
Answer (Numeric):

Answer
Accepted Answer : 2

<!-- page 93 -->

![image q0004 #3](../images/q0004/q0004_p093_03.png)

[5] Source: 01_BUNDLE 54_paper_1.pdf | Q#16 (ID: 6406532266909)

Question 16 : 6406532266909
Total Mark : 3.00 | Type : SA
Compute the attention weight
(the weight that query places on token 3). Enter the answer correct to three decimal places.
Answer (Numeric):
Answer
Accepted Answer : 0.483 to 0.489

![image q0005 #4](../images/q0005/q0005_p093_04.png)

[6] Source: 01_BUNDLE 54_paper_1.pdf | Q#24 (ID: 6406532266917)

Question 24 : 6406532266917
Total Mark : 1.00 | Type : SA
A second pair
has
Suppose its PMI is
. Under the PPMI (positive PMI) transformation, what value is stored for this pair?
Answer (Numeric):
Answer
Accepted Answer : 0

[7] Source: 01_BUNDLE 54_paper_2.pdf | Q#9 (ID: 6406532280164)

Question 9 : 6406532280164
Total Mark : 2.00 | Type : MCQ

<!-- page 94 -->

How many encoder states are made available to the attention mechanism?
OPTIONS :
7
49
14

2048

[8] Source: 01_BUNDLE 54_paper_2.pdf | Q#12 (ID: 6406532280167)

Question 12 : 6406532280167
Total Mark : 3.00 | Type : MCQ
Which encoder state receives the highest attention weight from the decoder at step ?
OPTIONS :

Encoder state
Encoder state
Encoder state
All three receive equal attention weight

![image q0008 #3](../images/q0008/q0008_p094_03.png)

[9] Source: 01_BUNDLE 54_paper_2.pdf | Q#13 (ID: 6406532280168)

Question 13 : 6406532280168
Total Mark : 2.00 | Type : SA
Compute the attention weight
. Enter the answer correct to three decimal places.
Answer (Numeric):
Answer
Accepted Answer : 0.540 to 0.548

<!-- page 95 -->

![image q0009 #5](../images/q0009/q0009_p095_05.png)

[10] Source: 02_BUNDLE 44_paper_1.pdf | Q#5 (ID: 6406532135782)

Question 5 : 6406532135782
Total Mark : 3.00 | Type : MCQ
Match the attention mechanism in Column I with the correct description in Column II.
OPTIONS :

![image q0010 #3](../images/q0010/q0010_p095_03.png)

[11] Source: 02_BUNDLE 44_paper_1.pdf | Q#14 (ID: 6406532135781)

Question 14 : 6406532135781
Total Mark : 3.00 | Type : MSQ
Consider a transformer model using scaled dot-product attention:
Assume a fixed input size and embedding dimension . The model may use either single-head or multi-head attention.
Which of the
following statements are correct?
OPTIONS :
Scaling by
helps prevent the dot-product values from becoming too large when
is high.
In multi-head attention, all heads share the same learned projections of
.
If all attention heads learn identical projection matrices, multi-head attention behaves equivalently to single-head
attention.
For a fixed embedding dimension, increasing the number of heads always increases the total number of parameters
in the query, key, and
value projections.

[12] Source: 02_BUNDLE 44_paper_1.pdf | Q#16 (ID: 6406532135784)

Question 16 : 6406532135784
Total Mark : 3.00 | Type : SA
Construct the co-occurrence matrix
, where rows represent target words and columns represent context words. Let

<!-- page 96 -->

denote the element in the -th row and -th column. Enter the value of
.
Answer (Numeric):
Answer
Accepted Answer : 2

[13] Source: 02_BUNDLE 44_paper_1.pdf | Q#18 (ID: 6406532135786)

Question 18 : 6406532135786
Total Mark : 3.00 | Type : MSQ
Which of the following problems of the co-occurrence matrix are addressed by applying Singular Value
Decomposition (SVD)?
Choose all the correct options.
OPTIONS :
High dimensional representation
Sparse matrix with many zeros
Captures latent semantic similarity between words
Increases vocabulary size
Produces dense low-dimensional embeddings

[14] Source: 02_BUNDLE 44_paper_1.pdf | Q#19 (ID: 6406532135788)

Question 19 : 6406532135788
Total Mark : 0.00 | Type : COMPREHENSION

You are given a transformer attention setup with the following configuration: • Sequence Length : • Number of Heads :
•
Embedding dimension :
• Input
•
•
•
•
•
Based on the above data, answer the given subquestions.

[15] Source: 02_BUNDLE 44_paper_1.pdf | Q#20 (ID: 6406532135789)

Question 20 : 6406532135789
Total Mark : 2.00 | Type : SA
Suppose
,
,
and
. The scaled dot-product attention operation for a single head, given by:
Compute the total number of elements in the resulting attention output.
Answer (Numeric):
Answer
Accepted Answer : 512

[16] Source: 02_BUNDLE 44_paper_1.pdf | Q#21 (ID: 6406532135790)

Question 21 : 6406532135790
Total Mark : 2.00 | Type : SA
Suppose
,
,
and

<!-- page 97 -->

. What will be the number of parameters in the Multihead Attention ? (ignore the bias)
Answer (Numeric):
Answer
Accepted Answer : 12288

[17] Source: 02_BUNDLE 44_paper_1.pdf | Q#22 (ID: 6406532135791)

Question 22 : 6406532135791
Total Mark : 2.00 | Type : SA
Assume a Feed-Forward Network (FFN) follows the Multi-Head Attention layer in the encoder. The FFN consists of
two linear
transformations:
Calculate the total number of parameters in the FFN layer (including bias terms), where
and
.
Answer (Numeric):
Answer
Accepted Answer : 33088

[18] Source: 03_BUNDLE 45_paper_1.pdf | Q#2 (ID: 6406531862728)

Question 2 : 6406531862728
Total Mark : 3.00 | Type : MCQ
Which of the following is not true about multi-head cross attention?
OPTIONS :
Keys and values are taken from the encoder outputs
Queries come from the decoder outputs
All heads attend to identical features due to shared projection matrices
Each head learns to attend to different representation subspaces

[19] Source: 03_BUNDLE 45_paper_1.pdf | Q#3 (ID: 6406531862729)

Question 3 : 6406531862729
Total Mark : 3.00 | Type : MCQ
Consider the masked self-attention mechanism in the decoder of the Transformer
architecture. Let
be the additive mask matrix applied to the scaled dot-
product scores (logits) before the softmax operation. If the sequence length is ,
what is the summation of all the diagonal elements of
(i.e.,
)?

OPTIONS :
0
Indeterminate

[20] Source: 03_BUNDLE 45_paper_1.pdf | Q#12 (ID: 6406531862738)

Question 12 :
6406531862738
Total Mark : 2.00 | Type : SA
Identify the word in the vocabulary with the highest predicted probability for the
missing word (???), and provide its corresponding integer index (key) from the
vocabulary list as your final answer.
Answer (Numeric):
Answer
Accepted Answer : 6

<!-- page 98 -->

[21] Source: 03_BUNDLE 45_paper_1.pdf | Q#20 (ID: 6406531859434)

Question 20 : 6406531859434
Total Mark : 2.00 | Type : MCQ
What is the primary advantage of Transformer encoders over RNN encoders for
long sequences?
OPTIONS :
Lower memory usage
Parallelization during training
Smaller model size
Simpler architecture

[22] Source: 03_BUNDLE 45_paper_1.pdf | Q#25 (ID: 6406531859439)

Question 25 : 6406531859439
Total Mark : 3.00 | Type : SA
A transformer with a single self-attention layer has batch size
, context
length (sequence length)
, and number of heads
. How many
attention scores are computed in total across two heads and all sequences for
one forward pass?

Answer (Numeric):
Answer
Accepted Answer : 1152

[23] Source: 03_BUNDLE 45_paper_1.pdf | Q#32 (ID: 6406531859446)

Question 32 :
6406531859446
Total Mark : 2.00 | Type : SA
Identify the word in the vocabulary that has the highest probability of being
predicted as a context word given the center word 'networks'. Provide the
corresponding integer index (key) from the vocabulary list as your answer.
Answer (Numeric):
Answer
Accepted Answer : 4

[24] Source: 03_BUNDLE 45_paper_1.pdf | Q#34 (ID: 6406531859448)

Question 34 : 6406531859448
Total Mark : 0.00 | Type : COMPREHENSION
Suppose you are given three encoder hidden states at time :
The previous decoder hidden state is:
Given the attention score function:
where the hyperbolic tangent function is defined as:
and
Based on the above data, answer the given subquestions.

[25] Source: 03_BUNDLE 45_paper_1.pdf | Q#35 (ID: 6406531859449)

Question 35 :
6406531859449
Total Mark : 2.00 | Type : SA
Compute the attention score for hidden state
using the given function. Submit
the final answer correct to two decimal places.
Answer (Numeric):

<!-- page 99 -->

Answer
Accepted Answer : 1.84 to 1.92

[26] Source: 03_BUNDLE 45_paper_1.pdf | Q#36 (ID: 6406531859450)

Question 36 :
6406531859450
Total Mark : 4.00 | Type : SA
Normalize the attention scores using the softmax function to obtain the attention
weights
. Submit
(i.e., first element of the
vector). Submit the final
answer correct to two decimal places.
Answer (Numeric):
Answer
Accepted Answer : 0.39 to 0.47

[27] Source: 05_BUNDLE 27_paper_1.pdf | Q#3 (ID: 6406531249880)

Question 3 : 6406531249880
Total Mark : 3.00 | Type : MCQ
In the transformer architecture, which of the following are true regarding cross attention in the decoder?
OPTIONS :
The query vectors come from the decoder stack, while the key and valuevectors come from the encoder stack.
The query and value vectors come from the decoder stack, while the keyvectors come from the encoder stack.
The query, key and value vectors come from the decoder stack.
The query, key and value vectors come from the encoder stack.

[28] Source: 05_BUNDLE 27_paper_1.pdf | Q#5 (ID: 6406531249882)

Question 5 : 6406531249882
Total Mark : 3.00 | Type : MSQ
Consider a problem in which we have images of digits, similar to the MNIST dataset. The image size is 100 × 100.
Each pixel value
lies in the range [0, 255]. In the context of data augmentation, which of the following transformations will help a neural
network
trained on this dataset to generalize better?
OPTIONS :

[29] Source: 05_BUNDLE 27_paper_1.pdf | Q#9 (ID: 6406531249886)

Question 9 : 6406531249886
Total Mark : 2.00 | Type : SA
Find the value of x at which the tower attains its maximum value.
Answer (Numeric):
Answer
Accepted Answer : 0

<!-- page 100 -->

![image q0029 #1](../images/q0029/q0029_p100_01.png)


<!-- figure: image #1, PDF page 100, match=page-order 0.045 -->
<details open>
<summary><b>OCR of the figure image (image #1, PDF page 100)</b></summary>

Consider two sigmoid neurons with the same weight, $w$, but different biases $b_1$ and $b_2$. Their outputs are denoted by the functions $\sigma_1(x)$ and $\sigma_2(x)$ respectively. The graph of $\sigma_1(x)$ crosses the $y$-axis at the point $A$ with a value of $0.2$, while $\sigma_2(x)$ crosses the $y$-axis at the point $B$ with a value of $0.8$. These two sigmoid neurons are combined to produce a tower whose function is given by $\sigma_2(x) - \sigma_1(x)$.

### Animated Graph: Sigmoid Pair $\sigma_1(x), \sigma_2(x)$ & Tower Function $\sigma_2(x) - \sigma_1(x)$

<div id="anim-p1" style="border:1px solid #ccc; padding:10px; border-radius:8px; max-width:520px; background:#fff;">
  <canvas id="canvas-p1" width="480" height="300" style="width:100%; height:auto;"></canvas>
  <div style="margin-top:6px; font-family:sans-serif; font-size:13px;">
    <button onclick="resetP1()">Replay Animation</button>
    <span id="info-p1" style="margin-left:10px;"></span>
  </div>
</div>
<script>
(function(){
  const canvas = document.getElementById('canvas-p1');
  const ctx = canvas.getContext('2d');
  const info = document.getElementById('info-p1');
  const w = 15; // steepness matching visual x in [-0.5, 0.5]
  const b1 = Math.log(0.2 / 0.8); // sigma_1(0) = 0.2
  const b2 = Math.log(0.8 / 0.2); // sigma_2(0) = 0.8
  const sig = (z) => 1 / (1 + Math.exp(-z));
  let t = 0;

  window.resetP1 = function(){ t = 0; };

  function toX(x){ return 60 + ((x + 0.5) / 1.0) * 380; }
  function toY(y){ return 260 - y * 220; }

  function draw(){
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    // Grid
    ctx.strokeStyle = '#eee'; ctx.lineWidth = 1;
    for(let gx = -0.4; gx <= 0.41; gx += 0.2){
      ctx.beginPath(); ctx.moveTo(toX(gx), 30); ctx.lineTo(toX(gx), 260); ctx.stroke();
    }
    for(let gy = 0; gy <= 1.01; gy += 0.2){
      ctx.beginPath(); ctx.moveTo(60, toY(gy)); ctx.lineTo(440, toY(gy)); ctx.stroke();
    }
    // Axes
    ctx.strokeStyle = '#333'; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(toX(0), 25); ctx.lineTo(toX(0), 265); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(55, toY(0)); ctx.lineTo(445, toY(0)); ctx.stroke();

    ctx.fillStyle = '#333'; ctx.font = '11px sans-serif';
    [-0.4, -0.2, 0, 0.2, 0.4].forEach(v => ctx.fillText(v.toFixed(1), toX(v)-10, 278));
    [0.2, 0.4, 0.6, 0.8, 1.0].forEach(v => ctx.fillText(v.toFixed(1), 32, toY(v)+4));

    const maxX = -0.5 + Math.min(1, t) * 1.0;

    // Curve sigma_2 (red)
    ctx.strokeStyle = '#d9534f'; ctx.lineWidth = 2; ctx.beginPath();
    for(let x = -0.5; x <= maxX; x += 0.01){
      const px = toX(x), py = toY(sig(w*x + b2));
      x === -0.5 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
    }
    ctx.stroke();

    // Curve sigma_1 (green)
    ctx.strokeStyle = '#5cb85c'; ctx.lineWidth = 2; ctx.beginPath();
    for(let x = -0.5; x <= maxX; x += 0.01){
      const px = toX(x), py = toY(sig(w*x + b1));
      x === -0.5 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
    }
    ctx.stroke();

    // Tower sigma_2 - sigma_1 (blue dashed)
    ctx.strokeStyle = '#0275d8'; ctx.lineWidth = 2.5; ctx.setLineDash([5,4]); ctx.beginPath();
    for(let x = -0.5; x <= maxX; x += 0.01){
      const px = toX(x), py = toY(sig(w*x + b2) - sig(w*x + b1));
      x === -0.5 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
    }
    ctx.stroke(); ctx.setLineDash([]);

    // Points A and B
    if(maxX >= 0){
      ctx.fillStyle = '#0275d8';
      ctx.beginPath(); ctx.arc(toX(0), toY(0.2), 4.5, 0, Math.PI*2); ctx.fill();
      ctx.fillText('A (0, 0.2)', toX(0)+8, toY(0.2)+4);
      ctx.beginPath(); ctx.arc(toX(0), toY(0.8), 4.5, 0, Math.PI*2); ctx.fill();
      ctx.fillText('B (0, 0.8)', toX(0)+8, toY(0.8)+4);
    }

    const curS1 = sig(w*maxX + b1), curS2 = sig(w*maxX + b2);
    info.textContent = `x=${maxX.toFixed(2)} | σ₂-σ₁=${(curS2-curS1).toFixed(2)}`;
    if(t < 1) t += 0.012;
    requestAnimationFrame(draw);
  }
  requestAnimationFrame(draw);
})();
</script>

</details>

<!-- duplicate/continuation: image #4 (PDF page 104) -> image #1 -->
> _Image #4 (PDF page 104): Exact duplicate of Page 1. — same figure as image #1 above._

[30] Source: 05_BUNDLE 27_paper_1.pdf | Q#10 (ID: 6406531249887)

Question 10 : 6406531249887
Total Mark : 1.00 | Type : SA
Find the maximum value that the tower attains.
Answer (Numeric):
Answer
Accepted Answer : 0.6

![image q0030 #2](../images/q0030/q0030_p100_02.png)

[31] Source: 05_BUNDLE 27_paper_1.pdf | Q#11 (ID: 6406531249888)

Question 11 : 6406531249888
Total Mark : 0.00 | Type : COMPREHENSION
Consider the multi-head self-attention mechanism in the encoder of a transformer with 8 heads. The word embedding
dimension is
32. In a given head, the query, key and value vectors have the same dimension and each of them is 4. The sequence
length is 5.
Based on the above data, answer the given subquestions.

<!-- page 101 -->

![image q0031 #3](../images/q0031/q0031_p101_03.png)


<!-- figure: image #2, PDF page 101, match=text 0.333 -->
<details open>
<summary><b>OCR of the figure image (image #2, PDF page 101)</b></summary>

If the dimension of the output of the multi-head self attention module is $5 \times x$, enter the value of $x$. Note that this is the final output produced by the entire module.

</details>

<!-- duplicate/continuation: image #5 (PDF page 105) -> image #2 -->
> _Image #5 (PDF page 105): Exact duplicate of Page 2. — same figure as image #2 above._

<!-- duplicate/continuation: image #76 (PDF page 284) -> image #2 -->
> _Image #76 (PDF page 284): Contains Page 2 (top) and Page 64 (bottom). — same figure as image #2 above._

[32] Source: 05_BUNDLE 27_paper_1.pdf | Q#13 (ID: 6406531249890)

Question 13 : 6406531249890
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the query-key product matrix?
OPTIONS :
5 × 5
4 × 4
8 × 8
32 × 32

![image q0032 #3](../images/q0032/q0032_p101_03.png)

[33] Source: 05_BUNDLE 27_paper_1.pdf | Q#22 (ID: 6406531249899)

Question 22 : 6406531249899
Total Mark : 1.00 | Type : MCQ

Which of the following is true?
OPTIONS :
The mask matrix is added to the query-key product matrix before applyingsoftmax.
The mask matrix is added to the query-key product matrix after applyingsoftmax.
The mask matrix could be added either before or after the softmax.

<!-- page 102 -->

![image q0033 #3](../images/q0033/q0033_p102_03.png)

[34] Source: 05_BUNDLE 27_paper_2.pdf | Q#3 (ID: 6406531249406)

Question 3 : 6406531249406
Total Mark : 3.00 | Type : MCQ
In the transformer architecture, which of the following are true regarding cross
attention in the decoder?
OPTIONS :
The query vectors come from the decoder stack, while the key and valuevectors come
from the encoder stack.
The query and value vectors come from the decoder stack, while the keyvectors come
from the encoder stack.
The query, key and value vectors come from the decoder stack.
The query, key and value vectors come from the encoder stack.

[35] Source: 05_BUNDLE 27_paper_2.pdf | Q#5 (ID: 6406531249408)

Question 5 : 6406531249408
Total Mark : 3.00 | Type : MSQ
Consider a problem in which we have images of digits, similar to the MNIST
dataset. The image size is 100 × 100. Each pixel value lies in the range [0, 255]. In

the context of data augmentation, which of the following transformations will
help a neural network trained on this dataset to generalize better?
OPTIONS :

[36] Source: 05_BUNDLE 27_paper_2.pdf | Q#9 (ID: 6406531249412)

Question 9 :
6406531249412
Total Mark : 2.00 | Type : SA
Find the value of x at which the tower attains its maximum value.
Answer (Numeric):
Answer
Accepted Answer : 0

[37] Source: 05_BUNDLE 27_paper_2.pdf | Q#10 (ID: 6406531249413)

Question 10 :
6406531249413
Total Mark : 1.00 | Type : SA
Find the maximum value that the tower attains.
Answer (Numeric):
Answer
Accepted Answer : 0.6

[38] Source: 05_BUNDLE 27_paper_2.pdf | Q#11 (ID: 6406531249414)

Question 11 : 6406531249414
Total Mark : 0.00 | Type : COMPREHENSION
Consider the multi-head self-attention mechanism in the encoder of a
transformer with 8 heads. The word embedding dimension is 32. In a given head,
the query, key and value vectors have the same dimension and each of them is 4.

<!-- page 103 -->

The sequence length is 5.
Based on the above data, answer the given subquestions.

[39] Source: 05_BUNDLE 27_paper_2.pdf | Q#13 (ID: 6406531249416)

<!-- figure: image #3, PDF page 102, match=text 0.23 -->
<details open>
<summary><b>OCR of the figure image (image #3, PDF page 102)</b></summary>

Consider the masked self attention mechanism in the decoder of the transformer architecture during training. The sequence length is 6. Let $M$ be the mask, a $6 \times 6$ matrix. $M_{ij}$ refers to the element in the $i^{th}$ row and $j^{th}$ column. Indices begin from 1.

</details>

<!-- duplicate/continuation: image #66 (PDF page 272) -> image #3 -->
> _Image #66 (PDF page 272): Exact duplicate of Page 3. — same figure as image #3 above._

<!-- duplicate/continuation: image #80 (PDF page 295) -> image #3 -->
> _Image #80 (PDF page 295): Exact duplicate of Page 3. — same figure as image #3 above._


Question 13 :
6406531249416
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the query-key product matrix?
OPTIONS :
5 × 5
4 × 4
8 × 8
32 × 32

[40] Source: 05_BUNDLE 27_paper_2.pdf | Q#22 (ID: 6406531249425)

Question 22 :
6406531249425
Total Mark : 1.00 | Type : MCQ
Which of the following is true?
OPTIONS :
The mask matrix is added to the query-key product matrix before applyingsoftmax.
The mask matrix is added to the query-key product matrix after applyingsoftmax.
The mask matrix could be added either before or after the softmax.

[41] Source: 05_BUNDLE 27_paper_3.pdf | Q#3 (ID: 6406531246555)

Question 3 : 6406531246555
Total Mark : 3.00 | Type : MCQ
In the transformer architecture, which of the following are true regarding cross
attention in the decoder?
OPTIONS :
The query vectors come from the decoder stack, while the key and valuevectors come
from the encoder stack.
The query and value vectors come from the decoder stack, while the keyvectors come
from the encoder stack.
The query, key and value vectors come from the decoder stack.
The query, key and value vectors come from the encoder stack.

[42] Source: 05_BUNDLE 27_paper_3.pdf | Q#9 (ID: 6406531246561)

Question 9 :
6406531246561
Total Mark : 2.00 | Type : SA
Find the value of x at which the tower attains its maximum value.
Answer (Numeric):
Answer
Accepted Answer : 0

<!-- page 104 -->

![image q0042 #2](../images/q0042/q0042_p104_02.png)

[43] Source: 05_BUNDLE 27_paper_3.pdf | Q#10 (ID: 6406531246562)

Question 10 :
6406531246562
Total Mark : 1.00 | Type : SA
Find the maximum value that the tower attains.
Answer (Numeric):
Answer
Accepted Answer : 0.6

[44] Source: 05_BUNDLE 27_paper_3.pdf | Q#11 (ID: 6406531246563)

Question 11 : 6406531246563
Total Mark : 0.00 | Type : COMPREHENSION
Consider the multi-head self-attention mechanism in the encoder of a
transformer with 8 heads. The word embedding dimension is 32. In a given head,
the query, key and value vectors have the same dimension and each of them is 4.
The sequence length is 5.
Based on the above data, answer the given subquestions.

[45] Source: 05_BUNDLE 27_paper_3.pdf | Q#13 (ID: 6406531246565)

Question 13 :
6406531246565
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the query-key product matrix?
OPTIONS :
5 × 5
4 × 4
8 × 8
32 × 32

<!-- page 105 -->

![image q0045 #1](../images/q0045/q0045_p105_01.png)


<!-- figure: image #6, PDF page 105, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #6, PDF page 105)</b></summary>

Consider the network given below with one hidden layer. Note that unlike a typical fully connected layer, the second neuron in the input is connected to only the second neuron in the hidden layer:

```mermaid
flowchart LR
    X1((x₁)) -->|w₁| H1((ReLU))
    X1 -->|w₂| H2((ReLU))
    X2((x₂)) -->|w₃| H2
    H1 -->|w₄| Y((ReLU))
    H2 -->|w₅| Y
    Y -->|y| Out(( ))
    style Out fill:none,stroke:none
```

$x_1$ and $x_2$ correspond to input neurons. The other three neurons are ReLU neurons. Ignore the biases. Given the following information:

- $w_1 = -5, w_2 = -1, w_3 = 2, w_4 = 2, w_5 = 3$
- $x_1 = 1, x_2 = 2$

</details>

<!-- duplicate/continuation: image #8 (PDF page 107) -> image #6 -->
> _Image #8 (PDF page 107): Exact duplicate of Page 6. — same figure as image #6 above._

[46] Source: 05_BUNDLE 27_paper_3.pdf | Q#16 (ID: 6406531246568)

Question 16 :
6406531246568
Total Mark : 1.00 | Type : SA
Find the value y at the end of the forward pass.
Answer (Numeric):
Answer
Accepted Answer : 9

![image q0046 #1](../images/q0046/q0046_p105_01.png)


<!-- figure: image #7, PDF page 105, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #7, PDF page 105)</b></summary>

Consider a sigmoid neuron with three inputs and weight vector $w = (-2, 2, 1)$. Ignore the bias. Among all inputs with unit norm, let $x^* = (a, b, c)$ be the unit-norm vector that maximizes the neuron's output. Use L2 norm.

Enter your answer correct to two decimal places for the given sub-questions.

</details>

<!-- duplicate/continuation: image #10 (PDF page 110) -> image #7 -->
> _Image #10 (PDF page 110): Exact duplicate of Page 7. — same figure as image #7 above._

[47] Source: 05_BUNDLE 27_paper_3.pdf | Q#22 (ID: 6406531246574)

Question 22 :
6406531246574
Total Mark : 1.00 | Type : MCQ
Which of the following is true?
OPTIONS :
The mask matrix is added to the query-key product matrix before applyingsoftmax.
The mask matrix is added to the query-key product matrix after applyingsoftmax.
The mask matrix could be added either before or after the softmax.

![image q0047 #2](../images/q0047/q0047_p105_02.png)

[48] Source: 05_BUNDLE 27_paper_4.pdf | Q#3 (ID: 6406531246080)

<!-- page 106 -->

Question 3 : 6406531246080
Total Mark : 3.00 | Type : MCQ
In the transformer architecture, which of the following are true regarding cross
attention in the decoder?
OPTIONS :
The query vectors come from the decoder stack, while the key and valuevectors come
from the encoder stack.
The query and value vectors come from the decoder stack, while the keyvectors come
from the encoder stack.
The query, key and value vectors come from the decoder stack.
The query, key and value vectors come from the encoder stack.

[49] Source: 05_BUNDLE 27_paper_4.pdf | Q#9 (ID: 6406531246086)

Question 9 :
6406531246086
Total Mark : 2.00 | Type : SA
Find the value of x at which the tower attains its maximum value.
Answer (Numeric):
Answer
Accepted Answer : 0

![image q0049 #1](../images/q0049/q0049_p106_01.png)

[50] Source: 05_BUNDLE 27_paper_4.pdf | Q#10 (ID: 6406531246087)

Question 10 :
6406531246087
Total Mark : 1.00 | Type : SA
Find the maximum value that the tower attains.
Answer (Numeric):
Answer
Accepted Answer : 0.6

[51] Source: 05_BUNDLE 27_paper_4.pdf | Q#11 (ID: 6406531246088)

Question 11 : 6406531246088
Total Mark : 0.00 | Type : COMPREHENSION
Consider the multi-head self-attention mechanism in the encoder of a
transformer with 8 heads. The word embedding dimension is 32. In a given head,
the query, key and value vectors have the same dimension and each of them is 4.

<!-- page 107 -->

The sequence length is 5.
Based on the above data, answer the given subquestions.

[52] Source: 05_BUNDLE 27_paper_4.pdf | Q#13 (ID: 6406531246090)

Question 13 :
6406531246090
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the query-key product matrix?
OPTIONS :
5 × 5
4 × 4
8 × 8
32 × 32

![image q0052 #1](../images/q0052/q0052_p107_01.png)

[53] Source: 05_BUNDLE 27_paper_4.pdf | Q#16 (ID: 6406531246093)

Question 16 :
6406531246093
Total Mark : 1.00 | Type : SA
Find the value y at the end of the forward pass.
Answer (Numeric):
Answer
Accepted Answer : 9

![image q0053 #1](../images/q0053/q0053_p107_01.png)

[54] Source: 05_BUNDLE 27_paper_4.pdf | Q#22 (ID: 6406531246099)

Question 22 :
6406531246099

<!-- page 108 -->

Total Mark : 1.00 | Type : MCQ
Which of the following is true?
OPTIONS :
The mask matrix is added to the query-key product matrix before applyingsoftmax.
The mask matrix is added to the query-key product matrix after applyingsoftmax.
The mask matrix could be added either before or after the softmax.

![image q0054 #1](../images/q0054/q0054_p108_01.png)

[55] Source: 05_BUNDLE 27_paper_5.pdf | Q#3 (ID: 6406531252651)

Question 3 : 6406531252651
Total Mark : 3.00 | Type : MCQ
In the transformer architecture, which of the following are true regarding cross
attention in the decoder?
OPTIONS :
The query vectors come from the decoder stack, while the key and valuevectors come
from the encoder stack.
The query and value vectors come from the decoder stack, while the keyvectors come
from the encoder stack.
The query, key and value vectors come from the decoder stack.
The query, key and value vectors come from the encoder stack.

[56] Source: 05_BUNDLE 27_paper_5.pdf | Q#9 (ID: 6406531252657)

Question 9 :
6406531252657
Total Mark : 2.00 | Type : SA
Find the value of x at which the tower attains its maximum value.
Answer (Numeric):
Answer
Accepted Answer : 0

![image q0056 #1](../images/q0056/q0056_p108_01.png)

<!-- page 109 -->

[57] Source: 05_BUNDLE 27_paper_5.pdf | Q#10 (ID: 6406531252658)

Question 10 :
6406531252658
Total Mark : 1.00 | Type : SA
Find the maximum value that the tower attains.
Answer (Numeric):
Answer
Accepted Answer : 0.6

[58] Source: 05_BUNDLE 27_paper_5.pdf | Q#11 (ID: 6406531252659)

Question 11 : 6406531252659
Total Mark : 0.00 | Type : COMPREHENSION
Consider the multi-head self-attention mechanism in the encoder of a
transformer with 8 heads. The word embedding dimension is 32. In a given head,
the query, key and value vectors have the same dimension and each of them is 4.
The sequence length is 5.
Based on the above data, answer the given subquestions.

[59] Source: 05_BUNDLE 27_paper_5.pdf | Q#13 (ID: 6406531252661)

Question 13 :
6406531252661
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the query-key product matrix?
OPTIONS :
5 × 5
4 × 4
8 × 8
32 × 32

![image q0059 #2](../images/q0059/q0059_p109_02.png)

[60] Source: 05_BUNDLE 27_paper_5.pdf | Q#16 (ID: 6406531252664)

Question 16 :
6406531252664
Total Mark : 1.00 | Type : SA
Find the value y at the end of the forward pass.
Answer (Numeric):
Answer
Accepted Answer : 9

<!-- page 110 -->

![image q0060 #2](../images/q0060/q0060_p110_02.png)

[61] Source: 05_BUNDLE 27_paper_5.pdf | Q#22 (ID: 6406531252670)

Question 22 :
6406531252670
Total Mark : 1.00 | Type : MCQ
Which of the following is true?
OPTIONS :
The mask matrix is added to the query-key product matrix before applyingsoftmax.
The mask matrix is added to the query-key product matrix after applyingsoftmax.
The mask matrix could be added either before or after the softmax.

![image q0061 #2](../images/q0061/q0061_p110_02.png)

[62] Source: 05_BUNDLE 27_paper_6.pdf | Q#3 (ID: 6406531252164)

Question 3 : 6406531252164
Total Mark : 3.00 | Type : MCQ
In the transformer architecture, which of the following are true regarding cross
attention in the decoder?
OPTIONS :
The query vectors come from the decoder stack, while the key and valuevectors come
from the encoder stack.
The query and value vectors come from the decoder stack, while the keyvectors come
from the encoder stack.
The query, key and value vectors come from the decoder stack.
The query, key and value vectors come from the encoder stack.

[63] Source: 05_BUNDLE 27_paper_6.pdf | Q#9 (ID: 6406531252170)

Question 9 :
6406531252170
Total Mark : 2.00 | Type : SA
Find the value of x at which the tower attains its maximum value.
Answer (Numeric):

<!-- page 111 -->

Answer
Accepted Answer : 0

![image q0063 #1](../images/q0063/q0063_p111_01.png)

[64] Source: 05_BUNDLE 27_paper_6.pdf | Q#10 (ID: 6406531252171)

Question 10 :
6406531252171
Total Mark : 1.00 | Type : SA
Find the maximum value that the tower attains.
Answer (Numeric):
Answer
Accepted Answer : 0.6

[65] Source: 05_BUNDLE 27_paper_6.pdf | Q#11 (ID: 6406531252172)

Question 11 : 6406531252172
Total Mark : 0.00 | Type : COMPREHENSION
Consider the multi-head self-attention mechanism in the encoder of a
transformer with 8 heads. The word embedding dimension is 32. In a given head,
the query, key and value vectors have the same dimension and each of them is 4.
The sequence length is 5.
Based on the above data, answer the given subquestions.

[66] Source: 05_BUNDLE 27_paper_6.pdf | Q#13 (ID: 6406531252174)

Question 13 :
6406531252174
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the query-key product matrix?
OPTIONS :
5 × 5
4 × 4
8 × 8
32 × 32

<!-- page 112 -->

![image q0066 #1](../images/q0066/q0066_p112_01.png)

[67] Source: 05_BUNDLE 27_paper_6.pdf | Q#16 (ID: 6406531252177)

Question 16 :
6406531252177
Total Mark : 1.00 | Type : SA
Find the value y at the end of the forward pass.
Answer (Numeric):
Answer
Accepted Answer : 9

![image q0067 #1](../images/q0067/q0067_p112_01.png)

[68] Source: 05_BUNDLE 27_paper_6.pdf | Q#22 (ID: 6406531252183)

Question 22 :
6406531252183
Total Mark : 1.00 | Type : MCQ
Which of the following is true?
OPTIONS :
The mask matrix is added to the query-key product matrix before applyingsoftmax.
The mask matrix is added to the query-key product matrix after applyingsoftmax.
The mask matrix could be added either before or after the softmax.

![image q0068 #1](../images/q0068/q0068_p112_01.png)

[69] Source: 05_BUNDLE 27_paper_7.pdf | Q#3 (ID: 6406531251626)

<!-- page 113 -->

Question 3 : 6406531251626
Total Mark : 3.00 | Type : MCQ
In the transformer architecture, which of the following are true regarding cross
attention in the decoder?
OPTIONS :
The query vectors come from the decoder stack, while the key and valuevectors come
from the encoder stack.
The query and value vectors come from the decoder stack, while the keyvectors come
from the encoder stack.
The query, key and value vectors come from the decoder stack.
The query, key and value vectors come from the encoder stack.

[70] Source: 05_BUNDLE 27_paper_7.pdf | Q#9 (ID: 6406531251632)

Question 9 :
6406531251632
Total Mark : 2.00 | Type : SA
Find the value of x at which the tower attains its maximum value.
Answer (Numeric):
Answer
Accepted Answer : 0

![image q0070 #1](../images/q0070/q0070_p113_01.png)

[71] Source: 05_BUNDLE 27_paper_7.pdf | Q#10 (ID: 6406531251633)

Question 10 :
6406531251633
Total Mark : 1.00 | Type : SA
Find the maximum value that the tower attains.
Answer (Numeric):
Answer
Accepted Answer : 0.6

[72] Source: 05_BUNDLE 27_paper_7.pdf | Q#11 (ID: 6406531251634)

Question 11 : 6406531251634
Total Mark : 0.00 | Type : COMPREHENSION
Consider the multi-head self-attention mechanism in the encoder of a
transformer with 8 heads. The word embedding dimension is 32. In a given head,
the query, key and value vectors have the same dimension and each of them is 4.

<!-- page 114 -->

The sequence length is 5.
Based on the above data, answer the given subquestions.

[73] Source: 05_BUNDLE 27_paper_7.pdf | Q#13 (ID: 6406531251636)

Question 13 :
6406531251636
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the query-key product matrix?
OPTIONS :
5 × 5
4 × 4
8 × 8
32 × 32

![image q0073 #1](../images/q0073/q0073_p114_01.png)

[74] Source: 05_BUNDLE 27_paper_7.pdf | Q#16 (ID: 6406531251639)

Question 16 :
6406531251639
Total Mark : 1.00 | Type : SA
Find the value y at the end of the forward pass.
Answer (Numeric):
Answer
Accepted Answer : 9

![image q0074 #1](../images/q0074/q0074_p114_01.png)

[75] Source: 05_BUNDLE 27_paper_7.pdf | Q#22 (ID: 6406531251645)

Question 22 :
6406531251645

<!-- page 115 -->

Total Mark : 1.00 | Type : MCQ
Which of the following is true ?
OPTIONS :
The mask matrix is added to the query-key product matrix before applyingsoftmax.
The mask matrix is added to the query-key product matrix after applyingsoftmax.
The mask matrix could be added either before or after the softmax.

![image q0075 #1](../images/q0075/q0075_p115_01.png)

[76] Source: 05_BUNDLE 27_paper_8.pdf | Q#3 (ID: 6406531251169)

Question 3 : 6406531251169
Total Mark : 3.00 | Type : MCQ
In the transformer architecture, which of the following are true regarding cross
attention in the decoder?
OPTIONS :
The query vectors come from the decoder stack, while the key and valuevectors come
from the encoder stack.
The query and value vectors come from the decoder stack, while the keyvectors come
from the encoder stack.
The query, key and value vectors come from the decoder stack.
The query, key and value vectors come from the encoder stack.

[77] Source: 05_BUNDLE 27_paper_8.pdf | Q#9 (ID: 6406531251175)

Question 9 :
6406531251175
Total Mark : 2.00 | Type : SA
Find the value of x at which the tower attains its maximum value.
Answer (Numeric):
Answer
Accepted Answer : 0

![image q0077 #1](../images/q0077/q0077_p115_01.png)

<!-- page 116 -->

[78] Source: 05_BUNDLE 27_paper_8.pdf | Q#10 (ID: 6406531251176)

Question 10 :
6406531251176
Total Mark : 1.00 | Type : SA
Find the maximum value that the tower attains.
Answer (Numeric):
Answer
Accepted Answer : 0.6

[79] Source: 05_BUNDLE 27_paper_8.pdf | Q#11 (ID: 6406531251177)

Question 11 : 6406531251177
Total Mark : 0.00 | Type : COMPREHENSION
Consider the multi-head self-attention mechanism in the encoder of a
transformer with 8 heads. The word embedding dimension is 32. In a given head,
the query, key and value vectors have the same dimension and each of them is 4.
The sequence length is 5.
Based on the above data, answer the given subquestions.

[80] Source: 05_BUNDLE 27_paper_8.pdf | Q#13 (ID: 6406531251179)

Question 13 :
6406531251179
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the query-key product matrix?
OPTIONS :
5 × 5
4 × 4
8 × 8
32 × 32

![image q0080 #1](../images/q0080/q0080_p116_01.png)

[81] Source: 05_BUNDLE 27_paper_8.pdf | Q#16 (ID: 6406531251182)

Question 16 :
6406531251182
Total Mark : 1.00 | Type : SA
Find the value y at the end of the forward pass.
Answer (Numeric):
Answer
Accepted Answer : 9

<!-- page 117 -->

![image q0081 #1](../images/q0081/q0081_p117_01.png)

[82] Source: 05_BUNDLE 27_paper_8.pdf | Q#22 (ID: 6406531251188)

Question 22 :
6406531251188
Total Mark : 1.00 | Type : MCQ
Which of the following is true ?
OPTIONS :
The mask matrix is added to the query-key product matrix before applyingsoftmax.
The mask matrix is added to the query-key product matrix after applyingsoftmax.
The mask matrix could be added either before or after the softmax.

![image q0082 #1](../images/q0082/q0082_p117_01.png)

[83] Source: 06_BUNDLE 21_paper_1.pdf | Q#7 (ID: 6406531046951)

Question 7 : 6406531046951
Total Mark : 3.00 | Type : MCQ
Which of the following statements about the parameter β in RMSProp is correct?
OPTIONS :
A higher value of β means that past gradients retain more influence on themoving
average.
A lower value of β means past gradients have a lesser influence on the
movingaverage.
A higher value of β means the current gradient will have lesser influence thanpast
gradients.

A lower value of β means the current gradient will have higher influence thanpast
gradients.
All of these

[84] Source: 06_BUNDLE 21_paper_1.pdf | Q#10 (ID: 6406531046965)

Question 10 : 6406531046965
Total Mark : 3.00 | Type : MCQ

<!-- page 118 -->

In the transformer model, how are self-attention weights calculated for a given
token?
OPTIONS :
By passing the token’s embeddings to softmax function.
Using a feedforward neural network applied to the token’s embeddings.
Through a convolutional operation applied to the token’s neighborhood.
As the dot product between the token’s embeddings and those of all othertokens,
followed by a softmax operation.

[85] Source: 06_BUNDLE 21_paper_1.pdf | Q#24 (ID: 6406531046966)

<!-- figure: image #11, PDF page 118, match=page-order 0.174 -->
<details open>
<summary><b>OCR of the figure image (image #11, PDF page 118)</b></summary>

If all the parameters (including bias) in the network are initialized to zero, what will be the total loss after 10 time steps (assume that indices start with 1) for the input $[0, 0, 1, 0, 0, 0]^T$? The ground truth ($y \in \mathbb{R}^5$) for each time step is given by the following sequence $[y_0, y_4, y_1, y_2, y_3, y_4, y_4, y_4, y_2, y_3]$. Assume the loss to be cross-entropy at each time step. (Use natural log and write the answer correct up to two decimal places.) each $y$ is one-hot encoder (i.e $y_0 \text{ means } = [1, 0, 0, 0, 0]^T$)

</details>


Question 24 : 6406531046966
Total Mark : 3.00 | Type : MSQ
In the context of the Transformer model’s encoder-decoder architecture, which of
the following statements are accurate?
OPTIONS :
The encoder in a Transformer model is responsible for converting the inputsequence
into a continuous representation that the decoder can then use to generate the output
sequence.

q
The decoder in a Transformer model only attends to the encoder’s outputwithout any
form of self-attention on its own inputs.
Multi-head attention in the encoder allows the model to jointly attend toinformation
from different representations at different positions.
The decoder’s self-attention mechanism includes a masking component toprevent
attending to future positions, ensuring the model generates outputs one step at a time.

![image q0085 #1](../images/q0085/q0085_p118_01.png)

[86] Source: 06_BUNDLE 21_paper_1.pdf | Q#25 (ID: 6406531046967)

Question 25 : 6406531046967
Total Mark : 2.00 | Type : SA
Consider a Transformer model with the following specifications for the decoder
part:
• Input dimension (embedding size): 16 • Number of heads in multi-head attention:
2 • Head output dimension: 8 • Dimension of the feed-forward network: 32 •
Number of layers in the decoder: 2 Note: The final output from the attention

<!-- page 119 -->

heads is obtained by concatenating the outputs from the individual heads and
hence does not cost any additional parameters.
Assume that each decoder layer contains: • One multi-head attention mechanism
for self-attention. • One multi-head attention mechanism for encoder-decoder
attention. • One feed-forward network. • No bias terms are included.
Calculate the total number of parameters in the decoder part.
Answer (Numeric):
Answer
Accepted Answer : 5120

[87] Source: 06_BUNDLE 21_paper_2.pdf | Q#7 (ID: 6406531045938)

Question 7 : 6406531045938
Total Mark : 3.00 | Type : MCQ
Which of the following statements about the parameter β in RMSProp is correct?
OPTIONS :
A higher value of β means that past gradients retain more influence on themoving
average.
A lower value of β means past gradients have a lesser influence on the
movingaverage.
A higher value of β means the current gradient will have lesser influence thanpast
gradients.

A lower value of β means the current gradient will have higher influence thanpast
gradients.
All of these

[88] Source: 06_BUNDLE 21_paper_2.pdf | Q#10 (ID: 6406531045952)

Question 10 : 6406531045952
Total Mark : 3.00 | Type : MCQ
In the transformer model, how are self-attention weights calculated for a given
token?
OPTIONS :
By passing the token’s embeddings to softmax function.
Using a feedforward neural network applied to the token’s embeddings.
Through a convolutional operation applied to the token’s neighborhood.
As the dot product between the token’s embeddings and those of all othertokens,
followed by a softmax operation.

[89] Source: 06_BUNDLE 21_paper_2.pdf | Q#24 (ID: 6406531045953)

Question 24 : 6406531045953
Total Mark : 3.00 | Type : MSQ
In the context of the Transformer model’s encoder-decoder architecture, which of
the following statements are accurate?
OPTIONS :
The encoder in a Transformer model is responsible for converting the inputsequence
into a continuous representation that the decoder can then use to generate the output
sequence.

q
The decoder in a Transformer model only attends to the encoder’s outputwithout any
form of self-attention on its own inputs.
Multi-head attention in the encoder allows the model to jointly attend toinformation
from different representations at different positions.
The decoder’s self-attention mechanism includes a masking component toprevent
attending to future positions, ensuring the model generates outputs one step at a time.

<!-- page 120 -->

![image q0089 #1](../images/q0089/q0089_p120_01.png)

[90] Source: 06_BUNDLE 21_paper_2.pdf | Q#25 (ID: 6406531045954)

Question 25 : 6406531045954
Total Mark : 2.00 | Type : SA
Consider a Transformer model with the following specifications for the decoder
part:
• Input dimension (embedding size): 16 • Number of heads in multi-head attention:
2 • Head output dimension: 8 • Dimension of the feed-forward network: 32 •
Number of layers in the decoder: 2 Note: The final output from the attention
heads is obtained by concatenating the outputs from the individual heads and
hence does not cost any additional parameters.
Assume that each decoder layer contains: • One multi-head attention mechanism
for self-attention. • One multi-head attention mechanism for encoder-decoder
attention. • One feed-forward network. • No bias terms are included.
Calculate the total number of parameters in the decoder part.
Answer (Numeric):
Answer
Accepted Answer : 5120

[91] Source: 06_BUNDLE 21_paper_3.pdf | Q#7 (ID: 6406531045508)

Question 7 : 6406531045508
Total Mark : 3.00 | Type : MCQ
Which of the following statements about the parameter β in RMSProp is correct?
OPTIONS :
A higher value of β means that past gradients retain more influence on themoving
average.
A lower value of β means past gradients have a lesser influence on the
movingaverage.
A higher value of β means the current gradient will have lesser influence thanpast
gradients.

A lower value of β means the current gradient will have higher influence thanpast
gradients.
All of these

[92] Source: 06_BUNDLE 21_paper_3.pdf | Q#10 (ID: 6406531045522)

<!-- page 121 -->

Question 10 : 6406531045522
Total Mark : 3.00 | Type : MCQ
In the transformer model, how are self-attention weights calculated for a given
token?
OPTIONS :
By passing the token’s embeddings to softmax function.
Using a feedforward neural network applied to the token’s embeddings.
Through a convolutional operation applied to the token’s neighborhood.
As the dot product between the token’s embeddings and those of all othertokens,
followed by a softmax operation.

[93] Source: 06_BUNDLE 21_paper_3.pdf | Q#24 (ID: 6406531045523)

Question 24 : 6406531045523
Total Mark : 3.00 | Type : MSQ
In the context of the Transformer model’s encoder-decoder architecture, which of
the following statements are accurate?
OPTIONS :
The encoder in a Transformer model is responsible for converting the inputsequence
into a continuous representation that the decoder can then use to generate the output
sequence.

q
The decoder in a Transformer model only attends to the encoder’s outputwithout any
form of self-attention on its own inputs.
Multi-head attention in the encoder allows the model to jointly attend toinformation
from different representations at different positions.
The decoder’s self-attention mechanism includes a masking component toprevent
attending to future positions, ensuring the model generates outputs one step at a time.

![image q0093 #1](../images/q0093/q0093_p121_01.png)

[94] Source: 06_BUNDLE 21_paper_3.pdf | Q#25 (ID: 6406531045524)

Question 25 : 6406531045524
Total Mark : 2.00 | Type : SA
Consider a Transformer model with the following specifications for the decoder
part:
• Input dimension (embedding size): 16 • Number of heads in multi-head attention:
2 • Head output dimension: 8 • Dimension of the feed-forward network: 32 •

<!-- page 122 -->

Number of layers in the decoder: 2 Note: The final output from the attention
heads is obtained by concatenating the outputs from the individual heads and
hence does not cost any additional parameters.
Assume that each decoder layer contains: • One multi-head attention mechanism
for self-attention. • One multi-head attention mechanism for encoder-decoder
attention. • One feed-forward network. • No bias terms are included.
Calculate the total number of parameters in the decoder part.
Answer (Numeric):
Answer
Accepted Answer : 5120

[95] Source: 07_BUNDLE 24_paper_1.pdf | Q#19 (ID: 640653902874)

<!-- figure: image #12, PDF page 122, match=text 0.206 -->
<details open>
<summary><b>OCR of the figure image (image #12, PDF page 122)</b></summary>

Given the following probabilities for a word pair $(w_i, w_j)$:

- $p(w_i, w_j) = 0.02$
- $p(w_i) = 0.2$
- $p(w_j) = 0.3$

Calculate the PMI and PPMI for $(w_i, w_j)$.

</details>


Question 19 : 640653902874
Total Mark : 2.00 | Type : MCQ

Given a matrix A with dimensions p × q, which of the following statements is NOT
true regarding the rank-k approximation of A obtained through Singular Value
Decomposition (SVD)?
OPTIONS :

![image q0095 #1](../images/q0095/q0095_p122_01.png)

[96] Source: 07_BUNDLE 24_paper_1.pdf | Q#21 (ID: 640653902880)

Question 21 : 640653902880
Total Mark : 2.00 | Type : MCQ
In an encoder-decoder model, what is the significance of the context vector?
OPTIONS :
It stores the hidden states of the decoder.
It summarizes the input sequence information to be used by the decoder.
It acts as the final output of the decoder.
It initiates the hidden states of the encoder.
It contains the parameters of the attention mechanism.

[97] Source: 07_BUNDLE 24_paper_1.pdf | Q#22 (ID: 640653902882)

Question 22 : 640653902882
Total Mark : 2.00 | Type : MCQ
Given the attention weights αt,1 = 0.3, αt,2 = 0.4, αt,3 = 0.3 and the corresponding
encoder hidden states h1 = [2, 1, 0], h2 = [1, 2, 1], h3 = [0, 1, 2], calculate the
context vector ct.
OPTIONS :
[0.7, 1.4, 0.9]
[1.1, 1.6, 1.3]
[0.6, 1.3, 0.9]

<!-- page 123 -->

[1.1, 1.4, 1.1]

[98] Source: 07_BUNDLE 24_paper_1.pdf | Q#23 (ID: 640653902883)

Question 23 : 640653902883
Total Mark : 2.00 | Type : MCQ

In the Transformer model, what is the purpose of the multi-head attention
mechanism?
OPTIONS :
To allow the model to focus on different parts of the input sequence usingdifferent
sets of attention weights.
To average the attention weights across multiple heads for more stabletraining.
To reduce the dimensionality of the input sequence before applying attention.
To apply attention in parallel across multiple layers of the Transformer model.

[99] Source: 07_BUNDLE 24_paper_1.pdf | Q#24 (ID: 640653902884)

Question 24 : 640653902884
Total Mark : 2.00 | Type : MSQ
In the context of the Transformer model’s encoder-decoder architecture, which of
the following statements are correct?
OPTIONS :
The encoder processes the entire input sequence at once at a particular timestep, and
its output serves as the context for the decoder during generation.
The multi-head attention mechanism in the decoder allows the model to focuson
different parts of the encoder’s output while generating the sequence.
The decoder applies self-attention over its entire sequence of inputs withoutany
restrictions, allowing it to consider all future tokens at once.
The decoder’s self-attention mechanism includes a masking component toprevent
attending to future positions, ensuring the model generates outputs one step at a time.

[100] Source: 07_BUNDLE 24_paper_2.pdf | Q#19 (ID: 640653904152)

Question 19 : 640653904152
Total Mark : 2.00 | Type : MCQ

Given a matrix A with dimensions p × q, which of the following statements is NOT
true regarding the rank-k approximation of A obtained through Singular Value
Decomposition (SVD)?
OPTIONS :

![image q0100 #1](../images/q0100/q0100_p123_01.png)

[101] Source: 07_BUNDLE 24_paper_2.pdf | Q#21 (ID: 640653904158)

<!-- page 124 -->

Question 21 : 640653904158
Total Mark : 2.00 | Type : MCQ
In an encoder-decoder model, what is the significance of the context vector?
OPTIONS :
It stores the hidden states of the decoder.
It summarizes the input sequence information to be used by the decoder.
It acts as the final output of the decoder.
It initiates the hidden states of the encoder.
It contains the parameters of the attention mechanism.

[102] Source: 07_BUNDLE 24_paper_2.pdf | Q#22 (ID: 640653904160)

Question 22 : 640653904160
Total Mark : 2.00 | Type : MCQ
Given the attention weights αt,1 = 0.3, αt,2 = 0.4, αt,3 = 0.3 and the corresponding
encoder hidden states h1 = [2, 1, 0], h2 = [1, 2, 1], h3 = [0, 1, 2], calculate the
context vector ct.
OPTIONS :
[0.7, 1.4, 0.9]
[1.1, 1.6, 1.3]
[0.6, 1.3, 0.9]
[1.1, 1.4, 1.1]

[103] Source: 07_BUNDLE 24_paper_2.pdf | Q#23 (ID: 640653904161)

Question 23 : 640653904161
Total Mark : 2.00 | Type : MCQ

In the Transformer model, what is the purpose of the multi-head attention
mechanism?
OPTIONS :
To allow the model to focus on different parts of the input sequence usingdifferent
sets of attention weights.
To average the attention weights across multiple heads for more stabletraining.
To reduce the dimensionality of the input sequence before applying attention.
To apply attention in parallel across multiple layers of the Transformer model.

[104] Source: 07_BUNDLE 24_paper_2.pdf | Q#24 (ID: 640653904162)

Question 24 : 640653904162
Total Mark : 2.00 | Type : MSQ
In the context of the Transformer model’s encoder-decoder architecture, which of
the following statements are correct?
OPTIONS :
The encoder processes the entire input sequence at once at a particular timestep, and
its output serves as the context for the decoder during generation.
The multi-head attention mechanism in the decoder allows the model to focuson
different parts of the encoder’s output while generating the sequence.
The decoder applies self-attention over its entire sequence of inputs withoutany
restrictions, allowing it to consider all future tokens at once.
The decoder’s self-attention mechanism includes a masking component toprevent
attending to future positions, ensuring the model generates outputs one step at a time.

[105] Source: 07_BUNDLE 24_paper_3.pdf | Q#19 (ID: 640653906041)

Question 19 : 640653906041
Total Mark : 2.00 | Type : MCQ

Given a matrix A with dimensions p × q, which of the following statements is NOT

<!-- page 125 -->

true regarding the rank-k approximation of A obtained through Singular Value
Decomposition (SVD)?
OPTIONS :

![image q0105 #1](../images/q0105/q0105_p125_01.png)

[106] Source: 07_BUNDLE 24_paper_3.pdf | Q#21 (ID: 640653906047)

Question 21 : 640653906047
Total Mark : 2.00 | Type : MCQ
In an encoder-decoder model, what is the significance of the context vector?
OPTIONS :
It stores the hidden states of the decoder.
It summarizes the input sequence information to be used by the decoder.
It acts as the final output of the decoder.
It initiates the hidden states of the encoder.
It contains the parameters of the attention mechanism.

[107] Source: 07_BUNDLE 24_paper_3.pdf | Q#22 (ID: 640653906049)

Question 22 : 640653906049
Total Mark : 2.00 | Type : MCQ
Given the attention weights αt,1 = 0.3, αt,2 = 0.4, αt,3 = 0.3 and the corresponding
encoder hidden states h1 = [2, 1, 0], h2 = [1, 2, 1], h3 = [0, 1, 2], calculate the
context vector ct.
OPTIONS :
[0.7, 1.4, 0.9]
[1.1, 1.6, 1.3]
[0.6, 1.3, 0.9]
[1.1, 1.4, 1.1]

[108] Source: 07_BUNDLE 24_paper_3.pdf | Q#23 (ID: 640653906050)

Question 23 : 640653906050
Total Mark : 2.00 | Type : MCQ

In the Transformer model, what is the purpose of the multi-head attention
mechanism?
OPTIONS :
To allow the model to focus on different parts of the input sequence usingdifferent
sets of attention weights.
To average the attention weights across multiple heads for more stabletraining.
To reduce the dimensionality of the input sequence before applying attention.
To apply attention in parallel across multiple layers of the Transformer model.

[109] Source: 07_BUNDLE 24_paper_3.pdf | Q#24 (ID: 640653906051)

<!-- page 126 -->

Question 24 : 640653906051
Total Mark : 2.00 | Type : MSQ
In the context of the Transformer model’s encoder-decoder architecture, which of
the following statements are correct?
OPTIONS :
The encoder processes the entire input sequence at once at a particular timestep, and
its output serves as the context for the decoder during generation.
The multi-head attention mechanism in the decoder allows the model to focuson
different parts of the encoder’s output while generating the sequence.
The decoder applies self-attention over its entire sequence of inputs withoutany
restrictions, allowing it to consider all future tokens at once.
The decoder’s self-attention mechanism includes a masking component toprevent
attending to future positions, ensuring the model generates outputs one step at a time.

[110] Source: 07_BUNDLE 24_paper_4.pdf | Q#19 (ID: 640653907810)

Question 19 : 640653907810
Total Mark : 2.00 | Type : MCQ

Given a matrix A with dimensions p × q, which of the following statements is NOT
true regarding the rank-k approximation of A obtained through Singular Value
Decomposition (SVD)?
OPTIONS :

![image q0110 #1](../images/q0110/q0110_p126_01.png)

[111] Source: 07_BUNDLE 24_paper_4.pdf | Q#21 (ID: 640653907816)

Question 21 : 640653907816
Total Mark : 2.00 | Type : MCQ
In an encoder-decoder model, what is the significance of the context vector?
OPTIONS :
It stores the hidden states of the decoder.
It summarizes the input sequence information to be used by the decoder.
It acts as the final output of the decoder.
It initiates the hidden states of the encoder.
It contains the parameters of the attention mechanism.

[112] Source: 07_BUNDLE 24_paper_4.pdf | Q#22 (ID: 640653907818)

Question 22 : 640653907818
Total Mark : 2.00 | Type : MCQ
Given the attention weights αt,1 = 0.3, αt,2 = 0.4, αt,3 = 0.3 and the corresponding
encoder hidden states h1 = [2, 1, 0], h2 = [1, 2, 1], h3 = [0, 1, 2], calculate the
context vector ct.
OPTIONS :
[0.7, 1.4, 0.9]

<!-- page 127 -->

[1.1, 1.6, 1.3]
[0.6, 1.3, 0.9]
[1.1, 1.4, 1.1]

[113] Source: 07_BUNDLE 24_paper_4.pdf | Q#23 (ID: 640653907819)

<!-- figure: image #13, PDF page 127, match=page-order 0.06 -->
<details open>
<summary><b>OCR of the figure image (image #13, PDF page 127)</b></summary>

Consider a neural network with three hidden layers and one output layer. The hidden layers contain 100 neurons each. Suppose we have a square image of size $30 \times 30$ containing either a cat (class-1) or a dog (class-2). The neural network is designed to recognize it by outputting a probability distribution over two classes using softmax activation at the output layer. The input image is flattened into an array of size 900. Assume that all neurons in the network have bias associated with them and use the sigmoid activation function in the hidden layers. How many parameters are there in the network?

</details>

<!-- duplicate/continuation: image #16 (PDF page 129) -> image #13 -->
> _Image #16 (PDF page 129): Combined page containing the text of Page 13 (top) and the problem & figure of Page 14 (bottom). — same figure as image #13 above._


Question 23 : 640653907819
Total Mark : 2.00 | Type : MCQ

In the Transformer model, what is the purpose of the multi-head attention
mechanism?
OPTIONS :
To allow the model to focus on different parts of the input sequence usingdifferent
sets of attention weights.
To average the attention weights across multiple heads for more stabletraining.
To reduce the dimensionality of the input sequence before applying attention.
To apply attention in parallel across multiple layers of the Transformer model.

[114] Source: 07_BUNDLE 24_paper_4.pdf | Q#24 (ID: 640653907820)

Question 24 : 640653907820
Total Mark : 2.00 | Type : MSQ
In the context of the Transformer model’s encoder-decoder architecture, which of
the following statements are correct?
OPTIONS :
The encoder processes the entire input sequence at once at a particular timestep, and
its output serves as the context for the decoder during generation.
The multi-head attention mechanism in the decoder allows the model to focuson
different parts of the encoder’s output while generating the sequence.
The decoder applies self-attention over its entire sequence of inputs withoutany
restrictions, allowing it to consider all future tokens at once.
The decoder’s self-attention mechanism includes a masking component toprevent
attending to future positions, ensuring the model generates outputs one step at a time.

[115] Source: 09_BUNDLE 10_paper_1.pdf | Q#6 (ID: 640653698895)

Question 6 : 640653698895
Total Mark : 5.00 | Type : MSQ
OPTIONS :

The loss surface is convex (with a global minimum)
The loss value oscillates over iterations
The loss value decreases consistently over iterations
The loss value increases consistently

![image q0115 #1](../images/q0115/q0115_p127_01.png)

<!-- page 128 -->

![image q0115 #2](../images/q0115/q0115_p128_02.png)


<!-- figure: image #14, PDF page 128, match=page-order 0.106 -->
<details open>
<summary><b>OCR of the figure image (image #14, PDF page 128)</b></summary>

Consider the contours of a loss surface as shown in the figure below. The parameters $(w_1, w_2)$ were initialized to $(w_1 = -2, w_2 = 0)$. Suppose we run an optimization algorithm (not necessarily gradient-based) for a few iterations. The dotted arrows in the figure show the trajectory of updated parameters in each iteration.

*(Concentric elliptical contours centered at $(0,0)$ labeled $0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4, 1.6$, with a zig-zagging dotted-arrow trajectory starting at $(-2,0)$ and moving inward toward $(-0.5, 0)$.)*

Choose the correct statements that are inferred from the figure

### Animated Graph: Elliptical Loss Contours & Optimization Trajectory

<div id="anim-p14" style="border:1px solid #ccc; padding:10px; border-radius:8px; max-width:520px; background:#fff;">
  <canvas id="canvas-p14" width="480" height="360" style="width:100%; height:auto;"></canvas>
  <div style="margin-top:6px; font-family:sans-serif; font-size:13px;">
    <button onclick="resetP14()">Replay Trajectory</button>
    <span id="info-p14" style="margin-left:10px;"></span>
  </div>
</div>
<script>
(function(){
  const canvas = document.getElementById('canvas-p14');
  const ctx = canvas.getContext('2d');
  const info = document.getElementById('info-p14');
  const pts = [
    [-2.0, 0.0], [-1.7, 0.5], [-1.62, -0.05], [-1.42, 0.35],
    [-1.4, -0.05], [-1.22, 0.32], [-1.1, 0.25], [-0.88, 0.3],
    [-0.6, -0.18], [-0.48, -0.02]
  ];
  let step = 0, prog = 0;
  window.resetP14 = function(){ step = 0; prog = 0; };

  function toX(w1){ return 240 + w1 * 95; }
  function toY(w2){ return 180 - w2 * 95; }

  function draw(){
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    // Elliptical contours
    const levels = [0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6];
    ctx.strokeStyle = '#e06666'; ctx.lineWidth = 1.2;
    levels.forEach(L => {
      const rx = Math.sqrt(L / 0.4) * 95;
      const ry = Math.sqrt(L / 0.8) * 95;
      ctx.beginPath();
      ctx.ellipse(240, 180, rx, ry, 0, 0, Math.PI*2);
      ctx.stroke();
    });
    // Axes
    ctx.strokeStyle = '#222'; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(30, 180); ctx.lineTo(450, 180); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(240, 20); ctx.lineTo(240, 340); ctx.stroke();
    ctx.fillStyle = '#222'; ctx.font = '12px sans-serif';
    ctx.fillText('w₁', 440, 196); ctx.fillText('w₂', 246, 26);

    // Completed segments
    ctx.strokeStyle = '#111'; ctx.lineWidth = 1.8;
    for(let i = 0; i < step; i++){
      ctx.setLineDash([3,3]);
      ctx.beginPath();
      ctx.moveTo(toX(pts[i][0]), toY(pts[i][1]));
      ctx.lineTo(toX(pts[i+1][0]), toY(pts[i+1][1]));
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = '#111';
      ctx.beginPath(); ctx.arc(toX(pts[i][0]), toY(pts[i][1]), 3, 0, Math.PI*2); ctx.fill();
    }
    if(step < pts.length - 1){
      const xA = pts[step][0], yA = pts[step][1];
      const xB = pts[step+1][0], yB = pts[step+1][1];
      const cx = xA + (xB - xA) * prog, cy = yA + (yB - yA) * prog;
      ctx.setLineDash([3,3]);
      ctx.beginPath(); ctx.moveTo(toX(xA), toY(yA)); ctx.lineTo(toX(cx), toY(cy)); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = '#0275d8';
      ctx.beginPath(); ctx.arc(toX(cx), toY(cy), 4.5, 0, Math.PI*2); ctx.fill();
      info.textContent = `Iteration ${step+1}/${pts.length-1} | (w₁, w₂) = (${cx.toFixed(2)}, ${cy.toFixed(2)})`;
      prog += 0.04;
      if(prog >= 1){ prog = 0; step++; }
    } else {
      const last = pts[pts.length-1];
      ctx.fillStyle = '#0275d8';
      ctx.beginPath(); ctx.arc(toX(last[0]), toY(last[1]), 4.5, 0, Math.PI*2); ctx.fill();
      info.textContent = `Converged near (${last[0].toFixed(2)}, ${last[1].toFixed(2)})`;
    }
    requestAnimationFrame(draw);
  }
  requestAnimationFrame(draw);
})();
</script>

</details>

<!-- duplicate/continuation: image #20 (PDF page 131) -> image #14 -->
> _Image #20 (PDF page 131): Combined page containing Page 14 (top) and Page 15 (bottom). — same figure as image #14 above._

[116] Source: 09_BUNDLE 10_paper_1.pdf | Q#7 (ID: 640653698898)

Question 7 : 640653698898
Total Mark : 5.00 | Type : MSQ
OPTIONS :
Definitely, the loss value at the end of the training is zero
The neuron in the hidden layer might be experiencing a vanishing gradientproblem
The loss could have converged to the local minimum after a finite number ofiterations
The loss value at the end of the training may not necessarily be zero

![image q0116 #1](../images/q0116/q0116_p128_01.png)


<!-- figure: image #15, PDF page 128, match=page-order 0.101 -->
<details open>
<summary><b>OCR of the figure image (image #15, PDF page 128)</b></summary>

Suppose we have a fully connected neural network with three hidden layers containing 10 neurons each. All the neurons in the network use the standard ReLU activation function. Suppose we use cross entropy loss with Adam optimizer with $\beta_1 = 0.9, \beta_2 = 0.99$ to update the parameters. The figure below shows the change in the value of one of the weights $w$ in the first hidden layer over the entire training duration.

*(Line plot of weight $w$ vs training iteration $t$: $w$ oscillates noisily while trending downward from $\approx 1.0$ to $\approx 0.6$, then abruptly flatlines around $\approx 0.52$ for the remainder of training.)*

Based on the given information and from the figure, it is implied that.

### Animated Graph: Weight $w$ vs Iteration $t$ (Adam + ReLU Dead Neuron Flatline)

<div id="anim-p15" style="border:1px solid #ccc; padding:10px; border-radius:8px; max-width:520px; background:#fff;">
  <canvas id="canvas-p15" width="480" height="280" style="width:100%; height:auto;"></canvas>
  <div style="margin-top:6px; font-family:sans-serif; font-size:13px;">
    <button onclick="resetP15()">Replay Training</button>
    <span id="info-p15" style="margin-left:10px;"></span>
  </div>
</div>
<script>
(function(){
  const canvas = document.getElementById('canvas-p15');
  const ctx = canvas.getContext('2d');
  const info = document.getElementById('info-p15');
  const N = 240, cutoff = 185;
  const series = [];
  for(let i=0; i<N; i++){
    if(i < cutoff){
      const trend = 1.0 - (i / cutoff) * 0.35;
      const noise = (Math.sin(i*1.7)*0.5 + Math.cos(i*3.1)*0.5) * 0.14;
      series.push(trend + noise);
    } else {
      series.push(0.52);
    }
  }
  let idx = 0;
  window.resetP15 = function(){ idx = 0; };

  function toX(i){ return 55 + (i / N) * 400; }
  function toY(v){ return 240 - ((v - 0.4) / 1.0) * 200; }

  function draw(){
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.strokeStyle = '#333'; ctx.lineWidth = 1.5;
    ctx.strokeRect(55, 40, 400, 200);
    ctx.fillStyle = '#333'; ctx.font = '12px sans-serif';
    [0.4, 0.6, 0.8, 1.0, 1.2, 1.4].forEach(v => {
      ctx.fillText(v.toFixed(1), 26, toY(v)+4);
    });
    ctx.fillText('w', 10, 145); ctx.fillText('t', 250, 265);

    ctx.strokeStyle = '#3b8ec2'; ctx.lineWidth = 1.3; ctx.beginPath();
    for(let i = 0; i <= Math.min(idx, N-1); i++){
      const px = toX(i), py = toY(series[i]);
      i === 0 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
    }
    ctx.stroke();

    info.textContent = idx < cutoff ? `Step ${idx}: Active updates` : `Step ${idx}: Zero gradient (flatline)`;
    if(idx < N - 1) idx += 2;
    requestAnimationFrame(draw);
  }
  requestAnimationFrame(draw);
})();
</script>

</details>

[117] Source: 09_BUNDLE 10_paper_2.pdf | Q#6 (ID: 640653698502)

Question 6 : 640653698502
Total Mark : 5.00 | Type : MSQ
OPTIONS :
The loss surface is convex (with a global minimum)
The loss value oscillates over iterations
The loss value decreases consistently over iterations

<!-- page 129 -->

The loss value increases consistently

![image q0117 #1](../images/q0117/q0117_p129_01.png)

![image q0117 #2](../images/q0117/q0117_p129_02.png)

[118] Source: 09_BUNDLE 10_paper_2.pdf | Q#7 (ID: 640653698505)

Question 7 : 640653698505
Total Mark : 5.00 | Type : MSQ

OPTIONS :
Definitely, the loss value at the end of the training is zero
The neuron in the hidden layer might be experiencing a vanishing gradientproblem
The loss could have converged to the local minimum after a finite number ofiterations
The loss value at the end of the training may not necessarily be zero

![image q0118 #1](../images/q0118/q0118_p129_01.png)

<!-- page 130 -->

![image q0118 #2](../images/q0118/q0118_p130_02.png)

[119] Source: 09_BUNDLE 10_paper_3.pdf | Q#4 (ID: 640653699699)

Question 4 : 640653699699
Total Mark : 3.00 | Type : MSQ
OPTIONS :
Increasing the value of b shifts the sigmoid function to the left (i.e., towardsnegative infinity)
Increasing the value of b shifts the sigmoid function to the right (i.e., towardspositive infinity)
Increasing the value of w increases the steepness of the sigmoid function
Increasing the value of w decreases the steepness of the sigmoid function

![image q0119 #1](../images/q0119/q0119_p130_01.png)


<!-- figure: image #18, PDF page 130, match=text 0.288 -->
<details open>
<summary><b>OCR of the figure image (image #18, PDF page 130)</b></summary>

Consider a sigmoid function

$$f(x) = \frac{1}{1 + e^{-(wx + b)}}$$

Suppose that $w$ is restricted to take only negative values ($w < 0$). Suppose further that we define the steepness of the curve as absolute value of the slope. Then, select all the correct statements about the function

</details>

[120] Source: 09_BUNDLE 10_paper_3.pdf | Q#9 (ID: 640653699704)

Question 9 : 640653699704
Total Mark : 5.00 | Type : MSQ

OPTIONS :
The loss surface is convex (with a global minimum)
The loss value oscillates over iterations
The loss value decreases consistently over iterations
The loss value increases consistently

![image q0120 #1](../images/q0120/q0120_p130_01.png)


<!-- figure: image #19, PDF page 130, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #19, PDF page 130)</b></summary>

Suppose that we use Dropout scheme to regularize the deep learning model. Assume that the dropout probability $p = 0.75$ for all the layers in the model and the model is trained using a Stochastic Gradient Descent (SGD) optimizer. Choose the correct statements about Dropout regularization.

</details>

<!-- duplicate/continuation: image #21 (PDF page 132) -> image #19 -->
> _Image #21 (PDF page 132): Exact duplicate of Page 19. — same figure as image #19 above._

[121] Source: 09_BUNDLE 10_paper_3.pdf | Q#10 (ID: 640653699708)

<!-- page 131 -->

Question 10 : 640653699708
Total Mark : 5.00 | Type : MSQ

OPTIONS :
definitely, the loss value at the end of the training is zero
The neuron in the hidden layer might be experiencing a vanishing gradientproblem
The loss could have converged to the local minimum after a finite number ofiterations
The loss value at the end of the training may not necessarily be zero

![image q0121 #1](../images/q0121/q0121_p131_01.png)

![image q0121 #2](../images/q0121/q0121_p131_02.png)

[122] Source: 09_BUNDLE 10_paper_4.pdf | Q#4 (ID: 640653699286)

Question 4 : 640653699286
Total Mark : 3.00 | Type : MSQ
OPTIONS :
Increasing the value of b shifts the sigmoid function to the left (i.e., towardsnegative infinity)
Increasing the value of b shifts the sigmoid function to the right (i.e., towardspositive infinity)
Increasing the value of w increases the steepness of the sigmoid function

<!-- page 132 -->

Increasing the value of w decreases the steepness of the sigmoid function

![image q0122 #1](../images/q0122/q0122_p132_01.png)

[123] Source: 09_BUNDLE 10_paper_4.pdf | Q#9 (ID: 640653699291)

Question 9 : 640653699291
Total Mark : 5.00 | Type : MSQ

OPTIONS :
The loss surface is convex (with a global minimum)
The loss value oscillates over iterations
The loss value decreases consistently over iterations
The loss value increases consistently

![image q0123 #1](../images/q0123/q0123_p132_01.png)

[124] Source: 09_BUNDLE 10_paper_4.pdf | Q#10 (ID: 640653699295)

Question 10 : 640653699295
Total Mark : 5.00 | Type : MSQ

OPTIONS :
definitely, the loss value at the end of the training is zero
The neuron in the hidden layer might be experiencing a vanishing gradientproblem
The loss could have converged to the local minimum after a finite number ofiterations
The loss value at the end of the training may not necessarily be zero

<!-- page 133 -->

![image q0124 #1](../images/q0124/q0124_p133_01.png)

![image q0124 #2](../images/q0124/q0124_p133_02.png)

[125] Source: 10_BUNDLE 11_paper_1.pdf | Q#3 (ID: 640653614441)

Question 3 : 640653614441
Total Mark : 2.00 | Type : MCQ
Consider the statement “the attention mechanism in RNN based Encoder- Decoder architecture helps the decoder to
understand
the context of words in a given sentence”. The statement is
OPTIONS :
True
False

<!-- page 134 -->

![image q0125 #1](../images/q0125/q0125_p134_01.png)


<!-- figure: image #22, PDF page 134, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #22, PDF page 134)</b></summary>

Which of the following threshold $\theta$ value of MP neuron implements AND Boolean function denoted by $f(\mathbf{x})$? Assume that the number of inputs $x_i$ to the neuron is seven and the neuron does not have any inhibitory inputs.

$$f(\mathbf{x}) = \begin{cases} 1, & \text{if } \sum_{i=0}^{6} x_i > \theta \\ 0, & \text{otherwise} \end{cases}$$

</details>

<!-- duplicate/continuation: image #142 (PDF page 423) -> image #22 -->
> _Image #142 (PDF page 423): Exact duplicate of Page 22. — same figure as image #22 above._

[126] Source: 10_BUNDLE 11_paper_2.pdf | Q#3 (ID: 640653614071)

Question 3 : 640653614071
Total Mark : 2.00 | Type : MCQ
Consider the statement “the attention mechanism in RNN based Encoder- Decoder architecture helps the decoder to
understand
the context of words in a given sentence”. The statement is
OPTIONS :
True
False

![image q0126 #1](../images/q0126/q0126_p134_01.png)

[127] Source: 11_BUNDLE 22_paper_1.pdf | Q#9 (ID: 640653565066)

Question 9 : 640653565066
Total Mark : 3.00 | Type : SA

Suppose that all the elements in the input vector are zero and the corresponding true label is also 0. Further, suppose
that all the
parameters are initialized to zero. What is the loss value if cross entropy loss is used? Use natural logarithm ln.
Answer (Numeric):
Answer
Accepted Answer : 2.9 to 3.1

<!-- page 135 -->

![image q0127 #1](../images/q0127/q0127_p135_01.png)

![image q0127 #2](../images/q0127/q0127_p135_02.png)


<!-- figure: image #23, PDF page 135, match=page-order 0.068 -->
<details open>
<summary><b>OCR of the figure image (image #23, PDF page 135)</b></summary>

```mermaid
flowchart BT
    X["x ∈ ℝ¹⁰⁰ : [0, 1, 0, ..., 0, 0, 0] ('on')"] -->|"W_word ∈ ℝ^(k×|V|)"| H["h ∈ ℝ⁵"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y1["he"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y2["sat"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y3["a"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y4["chair"]
```

A neural network contains an input layer $\mathbf{h_0} = \mathbf{x}$, five hidden layers $(\mathbf{h_1}, \mathbf{h_2}, \cdots, \mathbf{h_5})$ and an output layer $\mathbf{O}$. All the hidden layers use Relu activation and the output layer uses softmax activation.

</details>

<!-- figure: image #24, PDF page 135, match=text 0.237 -->
<details open>
<summary><b>OCR of the figure image (image #24, PDF page 135)</b></summary>

Compute the gradients for the weight matrix, that is $\nabla V$ and enter the sum of its (main) diagonal elements?

</details>

[128] Source: 11_BUNDLE 22_paper_1.pdf | Q#18 (ID: 640653565077)

Question 18 : 640653565077
Total Mark : 5.00 | Type : SA
What is the loss value? Use cross entropy loss with natural logarithm.
Answer (Numeric):
Answer
Accepted Answer : 2 to 2.1

![image q0128 #1](../images/q0128/q0128_p135_01.png)

[129] Source: 11_BUNDLE 22_paper_1.pdf | Q#20 (ID: 640653565079)

Question 20 : 640653565079
Total Mark : 2.00 | Type : MCQ
Consider the statement “the attention coefficients in RNN based Encoder- Decoder architecture are computed for
each time step
of the decoder”. The statement is
OPTIONS :
TRUE
FALSE

<!-- page 136 -->

![image q0129 #1](../images/q0129/q0129_p136_01.png)


<!-- figure: image #25, PDF page 137, match=page-order 0.142 -->
<details open>
<summary><b>OCR of the figure image (image #25, PDF page 137)</b></summary>

Assume a Feed-Forward Network (FFN) follows the Multi-Head Attention layer in the encoder. The FFN consists of two linear transformations:

$$\text{FFN}(x) = \max(0, xW_1 + b_1)W_2 + b_2$$

$$\text{where } W_1 \in \mathbb{R}^{d_{\text{model}} \times d_{\text{ff}}}, \quad W_2 \in \mathbb{R}^{d_{\text{ff}} \times d_{\text{model}}}$$

Calculate the total number of parameters in the FFN layer (including bias terms), where $d_{\text{ff}} = 256$ and $d_{\text{model}} = 64$.

$$W = \begin{bmatrix} \text{good} & \text{bad} & \text{ugly} \\ 1 & 0 & -1 \\ -1 & 1 & 0 \end{bmatrix}, \quad C = \begin{bmatrix} \text{good} & \text{bad} & \text{ugly} \\ 1 & -1 & 1 \\ 1 & -1 & -1 \end{bmatrix}$$

</details>

<!-- page 137 -->

9. Initialization, Hyperparameters & Evaluation (8 Questions)

[1] Source: 04_BUNDLE 32_paper_1.pdf | Q#14 (ID: 6406531433706)

Question 14 : 6406531433706
Total Mark : 0.00 | Type : COMPREHENSION
Consider a CBOW model for learning word embeddings. The vocabulary is made up of three words, {good, bad,
ugly}. W and C are
the matrices that contain the word and context embeddings respectively. The columns in each matrix correspond to
the
embeddings. Both matrices are of shape 2 x 3:
Consider a CBOW model for learning word embeddings. The vocabulary is made up of three words, {good, bad,
ugly}. W and C are
the matrices that contain the word and context embeddings respectively. The columns in each matrix correspond to
the
embeddings. Both matrices are of shape 2 x 3:
The context window is 1, meaning, the next word is predicted using just the current word as context. Recall that we
use softmax to
make predictions at the output.
Based on the above data, answer the given subquestions.

![image q0001 #2](../images/q0001/q0001_p137_02.png)

![image q0001 #3](../images/q0001/q0001_p137_03.png)

[2] Source: 04_BUNDLE 32_paper_2.pdf | Q#14 (ID: 6406531433279)

Question 14 : 6406531433279
Total Mark : 0.00 | Type : COMPREHENSION
Consider a CBOW model for learning word embeddings. The vocabulary is made
up of three words, {good, bad, ugly}. W and C are the matrices that contain the
word and context embeddings respectively. The columns in each matrix
correspond to the embeddings. Both matrices are of shape 2 x 3:
Consider a CBOW model for learning word embeddings. The vocabulary is made

<!-- page 138 -->

up of three words, {good, bad, ugly}. W and C are the matrices that contain the
word and context embeddings respectively. The columns in each matrix
correspond to the embeddings. Both matrices are of shape 2 x 3:
The context window is 1, meaning, the next word is predicted using just the current
word as context. Recall that we use softmax to make predictions at the output.
Based on the above data, answer the given subquestions.

![image q0002 #2](../images/q0002/q0002_p138_02.png)

![image q0002 #3](../images/q0002/q0002_p138_03.png)

[3] Source: 04_BUNDLE 32_paper_3.pdf | Q#14 (ID: 6406531415133)

Question 14 : 6406531415133
Total Mark : 0.00 | Type : COMPREHENSION
Consider a CBOW model for learning word embeddings. The vocabulary is made up of three words, {good, bad,
ugly}. W and C are
the matrices that contain the word and context embeddings respectively. The columns in each matrix correspond to
the
embeddings. Both matrices are of shape 2 x 3:
Consider a CBOW model for learning word embeddings. The vocabulary is made up of three words, {good, bad,
ugly}. W and C are
the matrices that contain the word and context embeddings respectively. The columns in each matrix correspond to
the
embeddings. Both matrices are of shape 2 x 3:
The context window is 1, meaning, the next word is predicted using just the current word as context. Recall that we
use softmax to
make predictions at the output.
Based on the above data, answer the given subquestions.

<!-- page 139 -->

![image q0003 #2](../images/q0003/q0003_p139_02.png)

![image q0003 #3](../images/q0003/q0003_p139_03.png)

[4] Source: 04_BUNDLE 32_paper_4.pdf | Q#14 (ID: 6406531415552)

Question 14 : 6406531415552
Total Mark : 0.00 | Type : COMPREHENSION
Consider a CBOW model for learning word embeddings. The vocabulary is made up of three words, {good, bad,
ugly}. W and C are
the matrices that contain the word and context embeddings respectively. The columns in each matrix correspond to
the
embeddings. Both matrices are of shape 2 x 3:
Consider a CBOW model for learning word embeddings. The vocabulary is made up of three words, {good, bad,
ugly}. W and C are
the matrices that contain the word and context embeddings respectively. The columns in each matrix correspond to
the
embeddings. Both matrices are of shape 2 x 3:
The context window is 1, meaning, the next word is predicted using just the current word as context. Recall that we
use softmax to
make predictions at the output.
Based on the above data, answer the given subquestions.

<!-- page 140 -->

![image q0004 #4](../images/q0004/q0004_p140_04.png)

![image q0004 #5](../images/q0004/q0004_p140_05.png)

[5] Source: 04_BUNDLE 32_paper_5.pdf | Q#14 (ID: 6406531424273)

Question 14 : 6406531424273
Total Mark : 0.00 | Type : COMPREHENSION
Consider a CBOW model for learning word embeddings. The vocabulary is made up of three words, {good, bad,
ugly}. W and C are
the matrices that contain the word and context embeddings respectively. The columns in each matrix correspond to
the
embeddings. Both matrices are of shape 2 x 3:
Consider a CBOW model for learning word embeddings. The vocabulary is made up of three words, {good, bad,
ugly}. W and C are
the matrices that contain the word and context embeddings respectively. The columns in each matrix correspond to
the
embeddings. Both matrices are of shape 2 x 3:
The context window is 1, meaning, the next word is predicted using just the current word as context. Recall that we
use softmax to
make predictions at the output.
Based on the above data, answer the given subquestions.

<!-- page 141 -->

![image q0005 #5](../images/q0005/q0005_p141_05.png)

![image q0005 #6](../images/q0005/q0005_p141_06.png)

[6] Source: 04_BUNDLE 32_paper_6.pdf | Q#14 (ID: 6406531423410)

Question 14 : 6406531423410
Total Mark : 0.00 | Type : COMPREHENSION
Consider a CBOW model for learning word embeddings. The vocabulary is made up of three words, {good, bad,
ugly}. W and C are
the matrices that contain the word and context embeddings respectively. The columns in each matrix correspond to
the
embeddings. Both matrices are of shape 2 x 3:
Consider a CBOW model for learning word embeddings. The vocabulary is made up of three words, {good, bad,
ugly}. W and C are
the matrices that contain the word and context embeddings respectively. The columns in each matrix correspond to
the
embeddings. Both matrices are of shape 2 x 3:
The context window is 1, meaning, the next word is predicted using just the current word as context. Recall that we
use softmax to
make predictions at the output.
Based on the above data, answer the given subquestions.

<!-- page 142 -->

![image q0006 #3](../images/q0006/q0006_p142_03.png)

![image q0006 #4](../images/q0006/q0006_p142_04.png)

[7] Source: 04_BUNDLE 32_paper_7.pdf | Q#14 (ID: 6406531428210)

Question 14 : 6406531428210
Total Mark : 0.00 | Type : COMPREHENSION
Consider a CBOW model for learning word embeddings. The vocabulary is made up of three words, {good, bad,
ugly}. W and C are
the matrices that contain the word and context embeddings respectively. The columns in each matrix correspond to
the
embeddings. Both matrices are of shape 2 x 3:
Consider a CBOW model for learning word embeddings. The vocabulary is made up of three words, {good, bad,
ugly}. W and C are
the matrices that contain the word and context embeddings respectively. The columns in each matrix correspond to
the
embeddings. Both matrices are of shape 2 x 3:
The context window is 1, meaning, the next word is predicted using just the current word as context. Recall that we
use softmax to
make predictions at the output.
Based on the above data, answer the given subquestions.

<!-- page 143 -->

![image q0007 #4](../images/q0007/q0007_p143_04.png)

![image q0007 #5](../images/q0007/q0007_p143_05.png)

[8] Source: 04_BUNDLE 32_paper_8.pdf | Q#14 (ID: 6406531425048)

Question 14 : 6406531425048
Total Mark : 0.00 | Type : COMPREHENSION
Consider a CBOW model for learning word embeddings. The vocabulary is made up of three words, {good, bad,
ugly}. W and C are
the matrices that contain the word and context embeddings respectively. The columns in each matrix correspond to
the
embeddings. Both matrices are of shape 2 x 3:
Consider a CBOW model for learning word embeddings. The vocabulary is made up of three words, {good, bad,
ugly}. W and C are
the matrices that contain the word and context embeddings respectively. The columns in each matrix correspond to
the
embeddings. Both matrices are of shape 2 x 3:
The context window is 1, meaning, the next word is predicted using just the current word as context. Recall that we
use softmax to
make predictions at the output.
Based on the above data, answer the given subquestions.

<!-- page 144 -->

![image q0008 #4](../images/q0008/q0008_p144_04.png)

![image q0008 #5](../images/q0008/q0008_p144_05.png)


<!-- figure: image #26, PDF page 145, match=page-order 0.186 -->
<details open>
<summary><b>OCR of the figure image (image #26, PDF page 145)</b></summary>

A sequence of length $T = 3$ has token embeddings arranged as rows of

$$X = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \\ 2 & 0 & 1 \end{bmatrix} \in \mathbb{R}^{T \times d_{\text{model}}}, \quad d_{\text{model}} = 3.$$

A single-head self-attention module computes queries, keys, and values as

$$Q = X W_Q, \quad K = X W_K, \quad V = X W_V,$$

where $W_Q, W_K, W_V \in \mathbb{R}^{d_{\text{model}} \times d_k}$ with $d_k = 2$, so that $Q, K, V \in \mathbb{R}^{T \times d_k}$. The $i$-th row of $Q$ (respectively $K, V$) is the query $q_i$ (respectively key $k_i$, value $v_i$) for token $i$. The parameter matrices are

$$W_Q = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{bmatrix}, \quad W_K = \begin{bmatrix} 1 & 1 \\ 0 & 1 \\ 1 & 0 \end{bmatrix}, \quad W_V = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix}.$$

Scaled dot-product attention computes the output for query $q_i$ as

$$z_i = \sum_{j=1}^{T} \alpha_{ij} v_j, \quad \alpha_{ij} = \frac{\exp(q_i \cdot k_j / \sqrt{d_k})}{\sum_{m=1}^{T} \exp(q_i \cdot k_m / \sqrt{d_k})},$$

with scale factor $\sqrt{d_k} = \sqrt{2}$.

</details>

<!-- page 145 -->

General / Other Deep Learning Concepts (683 Questions)

[1] Source: 01_BUNDLE 54_paper_1.pdf | Q#3 (ID: 6406532266895)

Question 3 : 6406532266895
Total Mark : 0.00 | Type : COMPREHENSION
Suppose we want to minimize the following function:
Let the initial point
. Based on the above data, answer the given subquestions.

[2] Source: 01_BUNDLE 54_paper_1.pdf | Q#6 (ID: 6406532266898)

Question 6 : 6406532266898
Total Mark : 3.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 0.101 to 0.107

[3] Source: 01_BUNDLE 54_paper_1.pdf | Q#11 (ID: 6406532266904)

Question 11 : 6406532266904
Total Mark : 3.00 | Type : MCQ
How many learnable parameters (including both weights and biases) are used to compute the queries, keys, and
values?
OPTIONS :

[4] Source: 01_BUNDLE 54_paper_1.pdf | Q#13 (ID: 6406532266906)

Question 13 : 6406532266906
Total Mark : 2.00 | Type : MCQ
How many learnable parameters (including both weights and biases) are there in a fully connected shallow network
that maps all
inputs to all
outputs?
OPTIONS :

![image q0004 #6](../images/q0004/q0004_p145_06.png)

[5] Source: 01_BUNDLE 54_paper_1.pdf | Q#14 (ID: 6406532266907)

<!-- page 146 -->

Question 14 : 6406532266907
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0005 #7](../images/q0005/q0005_p146_07.png)


<!-- figure: image #27, PDF page 146, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #27, PDF page 146)</b></summary>

Compute the attention output vector $z_1 = \begin{bmatrix} z_{11} \\ z_{12} \end{bmatrix}$ for query $q_1$, and enter the sum of its two components $z_{11} + z_{12}$, correct to two decimal places.

</details>

[6] Source: 01_BUNDLE 54_paper_1.pdf | Q#17 (ID: 6406532266910)

Question 17 : 6406532266910
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 3.95 to 4.00

![image q0006 #5](../images/q0006/q0006_p146_05.png)

[7] Source: 01_BUNDLE 54_paper_1.pdf | Q#20 (ID: 6406532266913)

Question 20 : 6406532266913
Total Mark : 3.00 | Type : SA
Calculate the loss for the given positive word-context pair
and negative sample. Give your answer correct to three decimal
places.
Answer (Numeric):
Answer
Accepted Answer : 1.623 to 1.630

[8] Source: 01_BUNDLE 54_paper_1.pdf | Q#22 (ID: 6406532266915)

<!-- page 147 -->

Question 22 : 6406532266915
Total Mark : 0.00 | Type : COMPREHENSION
Consider a corpus containing
total words. Based on this, answer the given subquestions:

[9] Source: 01_BUNDLE 54_paper_1.pdf | Q#23 (ID: 6406532266916)

<!-- figure: image #28, PDF page 147, match=page-order 0.19 -->
<details open>
<summary><b>OCR of the figure image (image #28, PDF page 147)</b></summary>

Consider a network with 2 inputs, one hidden layer containing 2 units, and one linear output neuron. The output layer has weights $w_{\text{out}} = [1 \quad 1]^T$ and bias 0. All hidden-layer biases are 0. The input is $x = [1 \quad 2]^T$.

The hidden layer is implemented in two scenarios:

**Scenario A:** We use the ReLU activation.

$$W_{\text{hidden}} = \begin{bmatrix} w_{11} & w_{12} \\ w_{21} & w_{22} \end{bmatrix} = \begin{bmatrix} 1 & -2 \\ -1 & 1 \end{bmatrix},$$

where $w_{ij}$ is the weight from the $j$-th input to the $i$-th neuron.

**Scenario B:** We use Maxout activation with two Maxout units, each computing max over $k = 2$ affine functions of $x$. The weight matrices for the two affine functions are:

$$G^{(1)}: \begin{bmatrix} 1 & -2 \\ -1 & 1 \end{bmatrix} \qquad G^{(1)} \text{ [sic, } G^{(2)}\text{]}: \begin{bmatrix} -1 & 2 \\ 1 & -1 \end{bmatrix}$$

```mermaid
flowchart LR
    X1((x₁)) --> A1["[1, -2]x"]
    X1 --> A2["[-1, 1]x"]
    X1 --> B1["[-1, 2]x"]
    X1 --> B2["[1, -1]x"]
    X2((x₂)) --> A1
    X2 --> A2
    X2 --> B1
    X2 --> B2
    subgraph "Maxout unit 1 (G⁽¹⁾)"
        A1 --> M1[max]
        A2 --> M1
    end
    subgraph "Maxout unit 2 (G⁽²⁾)"
        B1 --> M2[max]
        B2 --> M2
    end
    M1 --> H1((h₁))
    M2 --> H2((h₂))
    H1 -->|1| Y((ŷ))
    H2 -->|1| Y
```

</details>

<!-- duplicate/continuation: image #29 (PDF page 148) -> image #28 -->
> _Image #29 (PDF page 148): Exact duplicate of Page 28. — same figure as image #28 above._


Question 23 : 6406532266916
Total Mark : 3.00 | Type : SA
A word
occurs
times, a context occurs
times, and the pair
co-occurs
times.
Compute
. Use natural log and enter the answer correct to two decimal places.
Answer (Numeric):
Answer

Accepted Answer : 3.89 to 3.93

[10] Source: 01_BUNDLE 54_paper_2.pdf | Q#3 (ID: 6406532280158)

Question 3 : 6406532280158
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0010 #4](../images/q0010/q0010_p147_04.png)

[11] Source: 01_BUNDLE 54_paper_2.pdf | Q#5 (ID: 6406532280160)

Question 5 : 6406532280160
Total Mark : 3.00 | Type : SA

Compute the network output
under Scenario B (Maxout).
Answer (Numeric):
Answer
Accepted Answer : 4

<!-- page 148 -->

![image q0011 #4](../images/q0011/q0011_p148_04.png)


<!-- figure: image #30, PDF page 148, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #30, PDF page 148)</b></summary>

In an encoder-decoder model with additive attention, the encoder processes a source sequence and produces hidden states $e_1, e_2, \dots, e_n \in \mathbb{R}^d$. At each decoder time step $t$, the decoder's previous hidden state $s_{t-1} \in \mathbb{R}^d$ is used to compute a scalar attention score for each encoder state:

$$e_{jt} = V_{\text{att}}^\top \tanh(U_{\text{att}} s_{t-1} + W_{\text{att}} e_j),$$

where $U_{\text{att}}, W_{\text{att}} \in \mathbb{R}^{d \times d}$ and $V_{\text{att}} \in \mathbb{R}^d$ are learned parameters. The scores are converted to attention weights via softmax,

$$\alpha_{jt} = \frac{\exp(e_{jt})}{\sum_{j'=1}^{n} \exp(e_{j't})},$$

and the context vector at step $t$ is

$$c_t = \sum_{j=1}^{n} \alpha_{jt} e_j.$$

Suppose $d = 2, n = 3, U_{\text{att}} = W_{\text{att}} = I_2$, and $V_{\text{att}} = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$. At decoder step $t$, $s_{t-1} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, and the encoder states are

$$e_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \quad e_2 = \begin{bmatrix} -1 \\ 1 \end{bmatrix}, \quad e_3 = \begin{bmatrix} 2 \\ -1 \end{bmatrix}.$$

Use the following values: $\tanh(1) = 0.7616, \tanh(2) = 0.9640, \tanh(0) = 0$, $\tanh(-1) = -0.7616$; $e^{1.5232} \approx 4.587, e^{0.2024} \approx 1.224, e^{0.9640} \approx 2.622$.

</details>

[12] Source: 01_BUNDLE 54_paper_2.pdf | Q#10 (ID: 6406532280165)

Question 10 : 6406532280165
Total Mark : 2.00 | Type : SA
What is the dimensionality of each ?
Answer (Numeric):
Answer
Accepted Answer : 2048

![image q0012 #3](../images/q0012/q0012_p148_03.png)

[13] Source: 01_BUNDLE 54_paper_2.pdf | Q#11 (ID: 6406532280166)

Question 11 : 6406532280166
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 149 -->

![image q0013 #4](../images/q0013/q0013_p149_04.png)


<!-- figure: image #31, PDF page 149, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #31, PDF page 149)</b></summary>

Consider a vanilla RNN with hidden state equations

$$a_j = W s_{j-1}, \qquad s_j = \sigma(a_j),$$

where $a_j \in \mathbb{R}^2$ is the pre-activation, $\sigma$ is the logistic sigmoid applied element-wise, $W \in \mathbb{R}^{2 \times 2}$ is the weight matrix, and the hidden state $s_j \in \mathbb{R}^2$. From the BPTT derivation, the Jacobian of $s_j$ with respect to $s_{j-1}$ is

$$\frac{\partial s_j}{\partial s_{j-1}} = \text{diag}(\sigma'(a_j)) W.$$

For the questions given, assume $\sigma'(a_{j,i}) = 0.5$ for every hidden unit $i$ at every time step $j$.

</details>

<!-- duplicate/continuation: image #32 (PDF page 150) -> image #31 -->
> _Image #32 (PDF page 150): Exact duplicate of Page 31. — same figure as image #31 above._

[14] Source: 01_BUNDLE 54_paper_2.pdf | Q#14 (ID: 6406532280169)

Question 14 : 6406532280169
Total Mark : 3.00 | Type : SA
Compute the first component of the context vector . Enter the answer correct to two decimal places.
Answer (Numeric):
Answer
Accepted Answer : 1.00 to 1.04

![image q0014 #3](../images/q0014/q0014_p149_03.png)

[15] Source: 01_BUNDLE 54_paper_2.pdf | Q#15 (ID: 6406532280170)

Question 15 : 6406532280170
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 150 -->

![image q0015 #3](../images/q0015/q0015_p150_03.png)

[16] Source: 01_BUNDLE 54_paper_2.pdf | Q#16 (ID: 6406532280171)

Question 16 : 6406532280171
Total Mark : 3.00 | Type : SA

Let
Compute
and enter the sum of diagonal elements of the resulting matrix. Enter the answer correct to three decimal places.
Answer (Numeric):
Answer
Accepted Answer : 0.019 to 0.022

![image q0016 #5](../images/q0016/q0016_p150_05.png)

[17] Source: 01_BUNDLE 54_paper_2.pdf | Q#17 (ID: 6406532280172)

Question 17 : 6406532280172
Total Mark : 3.00 | Type : SA
Now let
Compute
and enter the sum of diagonal elements of the resulting matrix. Enter the answer correct to two decimal places.
Answer (Numeric):
Answer
Accepted Answer : 15.10 to 15.25

[18] Source: 01_BUNDLE 54_paper_2.pdf | Q#19 (ID: 6406532280174)

Question 19 : 6406532280174
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[19] Source: 01_BUNDLE 54_paper_2.pdf | Q#20 (ID: 6406532280175)

Question 20 : 6406532280175
Total Mark : 3.00 | Type : SA

<!-- page 151 -->

Compute and and enter the sum of the elements of .
Answer (Numeric):
Answer
Accepted Answer : 3

![image q0019 #5](../images/q0019/q0019_p151_05.png)


<!-- figure: image #33, PDF page 151, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #33, PDF page 151)</b></summary>

Consider the corpus

$$\text{he sat on a chair.}$$

Let the vocabulary be ordered as

$$V = [\text{he, sat, on, a, chair}].$$

The one-hot representation of the input word $\text{sat}$ is

$$x = \begin{bmatrix} 0 \\ 1 \\ 0 \\ 0 \\ 0 \end{bmatrix}.$$

A Skip-gram model has the following matrices:

$$W_{\text{context}} = \begin{bmatrix} 1 & 0 & -1 & 1 & 0 \\ 0 & 1 & 1 & 0 & -1 \end{bmatrix}, \quad W_{\text{word}} = \begin{bmatrix} 1 & 0 & 1 & -1 & 0 \\ 0 & 1 & 1 & 0 & 1 \end{bmatrix}.$$

The hidden representation and the scores for the vocabulary words are calculated as

$$h = W_{\text{context}} x, \qquad z = W_{\text{word}}^T h.$$

</details>

[20] Source: 01_BUNDLE 54_paper_2.pdf | Q#21 (ID: 6406532280176)

Question 21 : 6406532280176
Total Mark : 3.00 | Type : SA
Compute the probability
Enter the answer correct to three decimal places.
Answer (Numeric):
Answer
Accepted Answer : 0.264 to 0.272

![image q0020 #5](../images/q0020/q0020_p151_05.png)

[21] Source: 01_BUNDLE 54_paper_2.pdf | Q#22 (ID: 6406532280177)

<!-- page 152 -->

Question 22 : 6406532280177
Total Mark : 0.00 | Type : COMPREHENSION
A term-context co-occurrence matrix
is approximated by SVD as
, truncated to rank
,
where
,
, and
is diagonal with singular values
. Let
and denote the -th
columns of and respectively. Answer the given subquestions:

![image q0021 #4](../images/q0021/q0021_p152_04.png)

[22] Source: 01_BUNDLE 54_paper_2.pdf | Q#23 (ID: 6406532280178)

Question 23 : 6406532280178
Total Mark : 2.00 | Type : SA
How many numbers you need to store in total if you do a rank-1 truncation
?
Answer (Numeric):
Answer
Accepted Answer : 1801

[23] Source: 01_BUNDLE 54_paper_2.pdf | Q#24 (ID: 6406532280179)

Question 24 : 6406532280179
Total Mark : 3.00 | Type : MSQ
Which of the following statements are correct?
OPTIONS :
can be used as the
-dimensional representation of the
vocabulary words.
can be used as the representation of the
context words.
SVD requires an iterative gradient-based optimization procedure similar to the training of CBOW.
Since
, the matrix

<!-- page 153 -->

is equal to
.

[24] Source: 02_BUNDLE 44_paper_1.pdf | Q#3 (ID: 6406532135771)

<!-- figure: image #34, PDF page 153, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #34, PDF page 153)</b></summary>

```mermaid
flowchart LR
    X1((x₁)) -->|W⁽¹⁾| H1((ReLU))
    X1 --> H2(( ))
    X2((x₂)) --> H1
    X2 --> H2
    H1 -->|W⁽²⁾| Y((Linear))
    H2 --> Y
    Y --> Out["ŷ"]
    style Out fill:none,stroke:none
```

</details>


Question 3 : 6406532135771
Total Mark : 3.00 | Type : MCQ
Which of the functions given below has the steepest slope at the point
?
OPTIONS :

![image q0024 #3](../images/q0024/q0024_p153_03.png)


<!-- figure: image #35, PDF page 153, match=page-order 0.053 -->
<details open>
<summary><b>OCR of the figure image (image #35, PDF page 153)</b></summary>

| Column I | Column II |
| :--- | :--- |
| (P) Multi-Head Attention (Encoder) | (1) Queries come from decoder representations, while keys and values come from encoder outputs |
| (Q) Masked Multi-Head (Self) Attention | (2) Used in decoder to prevent access to future target tokens during training |
| (R) Multi-Head (Cross) Attention | (3) Used in encoder where each source token can attend to all source tokens |
| (S) Feed Forward Network | (4) Applied position-wise after attention sublayer inside encoder/decoder layer |

</details>

<!-- duplicate/continuation: image #165 (PDF page 5) -> image #35 -->
> _Image #165 (PDF page 5): Exact duplicate of Page 35. — same figure as image #35 above._

[25] Source: 02_BUNDLE 44_paper_1.pdf | Q#7 (ID: 6406532135773)

Question 7 : 6406532135773
Total Mark : 2.00 | Type : SA
What will be the output ? Enter the answer correct to one decimal place.
Answer (Numeric):
Answer
Accepted Answer : 0.5

![image q0025 #3](../images/q0025/q0025_p153_03.png)

[26] Source: 02_BUNDLE 44_paper_1.pdf | Q#11 (ID: 6406532135777)

Question 11 : 6406532135777
Total Mark : 2.00 | Type : SA
Find the total number of parameters in the network.
Answer (Numeric):
Answer
Accepted Answer : 9

<!-- page 154 -->

![image q0026 #2](../images/q0026/q0026_p154_02.png)


<!-- figure: image #36, PDF page 154, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #36, PDF page 154)</b></summary>

$$X = \begin{bmatrix} 2 & 1 & 0 & 1 & 2 \\ 3 & 2 & 1 & 0 & 1 \\ 0 & 1 & 2 & 3 & 2 \\ 1 & 0 & 1 & 2 & 1 \\ 2 & 1 & 0 & 1 & 0 \end{bmatrix}, \quad y = 1, \quad W = \begin{bmatrix} 1 & -3 & 0 \\ 0 & 1 & -2 \\ 1 & 0 & 2 \end{bmatrix}.$$

</details>

<!-- duplicate/continuation: image #37 (PDF page 154) -> image #36 -->
> _Image #37 (PDF page 154): Exact duplicate of Page 36. — same figure as image #36 above._

[27] Source: 02_BUNDLE 44_paper_1.pdf | Q#12 (ID: 6406532135778)

Question 12 : 6406532135778
Total Mark : 3.00 | Type : SA
The loss is defined as

. If
then compute
.
Answer (Numeric):
Answer
Accepted Answer : 0

![image q0027 #1](../images/q0027/q0027_p154_01.png)

[28] Source: 02_BUNDLE 44_paper_1.pdf | Q#15 (ID: 6406532135783)

Question 15 : 6406532135783
Total Mark : 0.00 | Type : COMPREHENSION

A text corpus contains the following three sentences: 1. students read the books in library 2. teachers read the books
after class 3.
students and teachers discuss in library After removing the stop words "the'', "in", and "and'', the vocabulary
becomes:
Assume the context window size is (one word to the left and one
word to the right). Based on the above data, answer the given subquestions.

[29] Source: 02_BUNDLE 44_paper_1.pdf | Q#17 (ID: 6406532135785)

Question 17 : 6406532135785
Total Mark : 3.00 | Type : MCQ
Based on the co-occurrence matrix constructed previously, determine whether
is positive, zero, or negative. (Use
natural log).
OPTIONS :
Positive
Zero
Negative

[30] Source: 02_BUNDLE 44_paper_1.pdf | Q#24 (ID: 6406532135793)

Question 24 : 6406532135793
Total Mark : 3.00 | Type : SA
In the Skip-gram model with a window size of 2 (on each side), how many unique pairs of target and context words

<!-- page 155 -->

will be
generated for the following sentence. Note: Ignore punctuation in your calculation 'Learning from data helps build
intelligent
systems for society'
Answer (Numeric):
Answer
Accepted Answer : 30

[31] Source: 03_BUNDLE 45_paper_1.pdf | Q#1 (ID: 6406531862727)

Question 1 : 6406531862727
Total Mark : 3.00 | Type : MCQ
What is a co-occurrence matrix in the context of Natural Language Processing?
OPTIONS :
A matrix representing similarity scores between documents
A matrix where rows and columns represent words, and each cell indicates how
frequently two words appear together in a context
A matrix that stores only the most frequent word in each document
A neural network used to compute word embeddings directly

[32] Source: 03_BUNDLE 45_paper_1.pdf | Q#10 (ID: 6406531862736)

Question 10 : 6406531862736
Total Mark : 0.00 | Type : COMPREHENSION
You are given a simplified Continuous Bag-of-Words (CBOW) model designed to
predict a missing word represented as ??? in the sentence given below based on
its context. The sentence is: red green ??? are colors Vocabulary = {0 : are , 1 :
blue , 2 : colors , 3 : green , 4 : pink , 5 : red , 6 : white, 7 : yellow } Use the one-hot
vector representation of each word in the sentence, represented in the matrix
below of size
, where each column corresponds to the one-hot vector of
size V=8 of a word.

The model's weight matrices are given below: Context Weight Matrix (
):
Word Matrix (
):
For a one hot representation (
) of a word , the context embedding is given by :
The combined context representation is obtained by summing
the embeddings of all context words in a window of size d:
Based on the above data, answer the given subquestions.

[33] Source: 03_BUNDLE 45_paper_1.pdf | Q#11 (ID: 6406531862737)

Question 11 :
6406531862737
Total Mark : 2.00 | Type : SA
What is the combined context representation of the missing word represented
as "???" for a window of size
( tokens from both the sides). Sum all the
values in and provide the answer correct up to two decimal places.
Answer (Numeric):

Answer
Accepted Answer : -7.5

<!-- page 156 -->

![image q0033 #4](../images/q0033/q0033_p156_04.png)

![image q0033 #5](../images/q0033/q0033_p156_05.png)


<!-- figure: image #38, PDF page 156, match=page-order 0.068 -->
<details open>
<summary><b>OCR of the figure image (image #38, PDF page 156)</b></summary>

$$X = \begin{bmatrix}
\text{are} & \text{blue} & \text{colors} & \text{green} & \text{pink} & \text{red} & \text{white} & \text{yellow} \\
\hline
1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 & 0 & 0 & 0 & 0 \\
0 & 0 & 1 & 0 & 0 & 0 & 0 & 0 \\
0 & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\
0 & 0 & 0 & 0 & 1 & 0 & 0 & 0 \\
0 & 0 & 0 & 0 & 0 & 1 & 0 & 0 \\
0 & 0 & 0 & 0 & 0 & 0 & 1 & 0 \\
0 & 0 & 0 & 0 & 0 & 0 & 0 & 1
\end{bmatrix}$$

$$W_{\text{word}} = \begin{bmatrix} -2 & 1 \\ 1 & 1 \\ 1 & -2 \\ -1.5 & -2 \\ -1.5 & -1.5 \\ -1 & 1 \\ -1 & -3 \\ 1 & -1 \end{bmatrix}$$

</details>

[34] Source: 03_BUNDLE 45_paper_1.pdf | Q#15 (ID: 6406531862741)

Question 15 :
6406531862741
Total Mark : 1.00 | Type : MCQ
Compute the output
at the first timestep (
). Choose the closest option
from below
OPTIONS :

[35] Source: 03_BUNDLE 45_paper_1.pdf | Q#16 (ID: 6406531862742)

Question 16 :
6406531862742
Total Mark : 1.00 | Type : MCQ
Compute the output
at the second timestep (
). Choose the closest
option from below
OPTIONS :

[36] Source: 03_BUNDLE 45_paper_1.pdf | Q#19 (ID: 6406531859433)

Question 19 : 6406531859433
Total Mark : 2.00 | Type : MCQ

What is the primary advantage of word embeddings compared to one-hot
encoding?

<!-- page 157 -->

OPTIONS :
Simpler implementation
Captures semantic relationships
They automatically correct spelling errors
Word embeddings are sparser than one-hot encoding

[37] Source: 03_BUNDLE 45_paper_1.pdf | Q#21 (ID: 6406531859435)

<!-- figure: image #39, PDF page 157, match=page-order 0.148 -->
<details open>
<summary><b>OCR of the figure image (image #39, PDF page 157)</b></summary>

In a time-series prediction task, an LSTM network is used to encode input sequences where each time step is represented by a 3-dimensional feature vector ($x_t \in \mathbb{R}^3$). The LSTM computes its internal gates and states at each time step using the following equations:

$$i_t = \sigma(W_i x_t + U_i h_{t-1} + b_i)$$
$$f_t = \sigma(W_f x_t + U_f h_{t-1} + b_f)$$
$$o_t = \sigma(W_o x_t + U_o h_{t-1} + b_o)$$
$$\tilde{s}_t = \tanh(W_s x_t + U_s h_{t-1} + b_s)$$
$$s_t = f_t \odot s_{t-1} + i_t \odot \tilde{s}_t$$
$$h_t = o_t \odot \sigma(s_t)$$
$$\hat{y}_t = V h_t + c$$

Here, $\odot$ denotes element-wise multiplication. The hidden state has dimension $h_t \in \mathbb{R}^4$, and the output vector at each time step satisfies $\hat{y}_t \in \mathbb{R}^3$.

If the LSTM is applied to sequences of length 5 ($T = 5$), compute the total number of trainable parameters in the entire network (including all weight matrices and biases).

</details>

<!-- duplicate/continuation: image #167 (PDF page 65) -> image #39 -->
> _Image #167 (PDF page 65): Exact duplicate of Page 39. — same figure as image #39 above._


Question 21 : 6406531859435
Total Mark : 3.00 | Type : MSQ
Suppose that we implement an OR function with two boolean inputs using the
McCulloch Pitts (MP) neuron. Assume that the neuron does not have any inhibitory
input. Which of the following option(s) represents correct and the Number of
Correctly Classified (NCC) data points for various values of threshold .

OPTIONS :
, NCC = 4
, NCC = 4
, NCC = 3
, NCC = 1
, NCC = 2
, NCC = 0

[38] Source: 03_BUNDLE 45_paper_1.pdf | Q#26 (ID: 6406531859440)

Question 26 : 6406531859440
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 143

![image q0038 #4](../images/q0038/q0038_p157_04.png)

[39] Source: 03_BUNDLE 45_paper_1.pdf | Q#28 (ID: 6406531859442)

Question 28 : 6406531859442
Total Mark : 0.00 | Type : COMPREHENSION
You are designing a Skip-Gram model to learn word embeddings. In this iteration,
the model focuses on a specific center word and attempts to predict the
surrounding context words within a window size of

<!-- page 158 -->

. The sentence is: Deep
neural networks learn complex data patterns. We are currently processing the
center word: networks. Vocabulary = {0: complex, 1: data, 2: deep, 3: learn, 4:
models, 5: networks, 6: neural, 7: patterns } The one-hot vector for the center
word (
) is a column vector of size
.
The
model's weight matrices are given below: Input/Center Weight Matrix (
):
(Note: Row 5 corresponds to word index 5 `networks') Output/Context Weight
Matrix (
):

For the center word
, the hidden layer representation is given by:
(Or simply selecting the row corresponding to the center word).
The unnormalized score vector for all words in the vocabulary is calculated as:
Based on the above data, answer the given subquestions.

![image q0039 #3](../images/q0039/q0039_p158_03.png)

![image q0039 #4](../images/q0039/q0039_p158_04.png)


<!-- figure: image #40, PDF page 158, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #40, PDF page 158)</b></summary>

$$X = \begin{bmatrix} 1 & -1 & 2 & 0 \\ 0 & 2 & 1 & -1 \\ 1 & 0 & -1 & 2 \\ 2 & 1 & 0 & -2 \end{bmatrix}, \quad K = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{bmatrix}$$

$$W_{\text{in}} = \begin{bmatrix} 0.5 & 1 \\ 1 & 0.5 \\ -1 & -1 \\ 0 & 2 \\ 1.5 & -0.5 \\ 1 & -2 \\ -0.5 & 1 \\ -1 & 1 \end{bmatrix}$$

</details>

[40] Source: 03_BUNDLE 45_paper_1.pdf | Q#29 (ID: 6406531859443)

Question 29 :
6406531859443
Total Mark : 2.00 | Type : SA
In the Skip-gram model with a window size of
(on each side), how many
unique input and output pairs will be generated for the following sentence. The
sentence is: deep neural networks learn complex data patterns.
Answer (Numeric):
Answer
Accepted Answer : 30

[41] Source: 03_BUNDLE 45_paper_1.pdf | Q#30 (ID: 6406531859444)

<!-- page 159 -->

Question 30 :
6406531859444
Total Mark : 1.00 | Type : MCQ
Calculate the hidden layer representation vector for the center word "networks".
OPTIONS :

[42] Source: 03_BUNDLE 45_paper_1.pdf | Q#31 (ID: 6406531859445)

Question 31 :
6406531859445
Total Mark : 2.00 | Type : SA
We want to predict the immediate next word to the word "networks" in the
sentence, which is "learn". Calculate the unnormalized score (
) for this
specific target word.
Answer (Numeric):
Answer
Accepted Answer : -4.00

[43] Source: 03_BUNDLE 45_paper_1.pdf | Q#33 (ID: 6406531859447)

Question 33 :
6406531859447
Total Mark : 2.00 | Type : SA
How many total weights from Win and Wout combined will be updated?
Answer (Numeric):
Answer
Accepted Answer : 18

[44] Source: 03_BUNDLE 45_paper_1.pdf | Q#37 (ID: 6406531859451)

Question 37 :
6406531859451
Total Mark : 2.00 | Type : SA

Calculate the context vector
:
Provide the sum of all the elements of
. Submit the final answer correct to two
decimal places.
Answer (Numeric):
Answer
Accepted Answer : 1.68 to 1.76

[45] Source: 04_BUNDLE 32_paper_1.pdf | Q#1 (ID: 6406531433693)

Question 1 : 6406531433693
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE
WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY
YOU)
OPTIONS :
YES
NO

<!-- page 160 -->

[46] Source: 04_BUNDLE 32_paper_1.pdf | Q#4 (ID: 6406531433696)

<!-- figure: image #41, PDF page 160, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #41, PDF page 160)</b></summary>

Given the input matrix $X$ and kernel $K$:

$$X = \begin{bmatrix} 2 & 1 & 0 & 1 \\ 0 & 1 & -1 & 0 \\ 3 & 2 & 1 & -1 \\ 1 & 0 & -2 & 2 \end{bmatrix}, \quad K = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$$

- Perform convolution of $K$ over $X$ with stride $= 1$ and no padding to get matrix $A$.
- Apply **average pooling** on all of $A$ to produce scalar $B$.
- Apply the **ReLU activation** on $B$ to obtain final output $\hat{y}$.

If $\frac{\partial L}{\partial \hat{y}} = 2$, compute $\frac{\partial L}{\partial K_{11}}$, where $K_{11}$ is the centre element of the kernel. Submit the final answer correct to two decimal places.

</details>

<!-- duplicate/continuation: image #58 (PDF page 200) -> image #41 -->
> _Image #58 (PDF page 200): Combined page containing Page 41 (top) and Page 42 (bottom). — same figure as image #41 above._


Question 4 : 6406531433696
Total Mark : 2.00 | Type : MSQ
OPTIONS :

![image q0046 #2](../images/q0046/q0046_p160_02.png)

[47] Source: 04_BUNDLE 32_paper_1.pdf | Q#5 (ID: 6406531433697)

Question 5 : 6406531433697
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1 to 2

![image q0047 #3](../images/q0047/q0047_p160_03.png)

<!-- page 161 -->

![image q0047 #4](../images/q0047/q0047_p161_04.png)


<!-- figure: image #42, PDF page 161, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #42, PDF page 161)</b></summary>

Suppose you are given three encoder hidden states at time $t$:

$$h_j = h_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \quad h_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}, \quad h_3 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$$

The previous decoder hidden state is:

$$s_{t-1} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$$

Given the attention score function:

$$\text{score}(s_{t-1}, h_j) = V_{\text{att}}^\top \tanh\left(U_{\text{att}} s_{t-1} + W_{\text{att}} h_j\right)$$

where the hyperbolic tangent function is defined as:

$$\tanh(x) = \frac{e^x - e^{-x}}{e^x + e^{-x}} = \frac{e^{2x} - 1}{e^{2x} + 1}$$

where

$$V_{\text{att}} = \begin{bmatrix} 1 \\ 1 \end{bmatrix}, \quad U_{\text{att}} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}, \quad W_{\text{att}} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$$

</details>

[48] Source: 04_BUNDLE 32_paper_1.pdf | Q#6 (ID: 6406531433698)

Question 6 : 6406531433698
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0048 #1](../images/q0048/q0048_p161_01.png)

<!-- page 162 -->

![image q0048 #2](../images/q0048/q0048_p162_02.png)

[49] Source: 04_BUNDLE 32_paper_1.pdf | Q#7 (ID: 6406531433699)

Question 7 : 6406531433699
Total Mark : 2.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 1.89 to 1.96

![image q0049 #2](../images/q0049/q0049_p162_02.png)

<!-- page 163 -->

![image q0049 #3](../images/q0049/q0049_p163_03.png)


<!-- figure: image #43, PDF page 163, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #43, PDF page 163)</b></summary>

Normalize the attention scores using the softmax function to obtain the attention weights $\alpha_{tj}$. submit $\alpha_{t1}$ (i.e first element of $\alpha$ vector). Submit the final answer correct to two decimal places.

$$\alpha_{tj} = \text{align}(s_{t-1}, h_j) = \frac{\exp(\text{score}(s_{t-1}, h_j))}{\sum_{i=1}^{n} \exp(\text{score}(s_{t-1}, h_i))}$$

</details>

<!-- duplicate/continuation: image #45 (PDF page 164) -> image #43 -->
> _Image #45 (PDF page 164): Combined page containing Page 43 (top) and Page 44 (bottom). — same figure as image #43 above._

[50] Source: 04_BUNDLE 32_paper_1.pdf | Q#8 (ID: 6406531433700)

Question 8 : 6406531433700
Total Mark : 4.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.38

![image q0050 #2](../images/q0050/q0050_p163_02.png)

<!-- page 164 -->

![image q0050 #3](../images/q0050/q0050_p164_03.png)


<!-- figure: image #44, PDF page 164, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #44, PDF page 164)</b></summary>

Calculate the context vector $c_t$

$$c_t = \sum_{j=1}^{n} \alpha_{tj} h_j$$

Provide the sum all the elements of $c_t$. Submit the final answer correct to two decimal places.

</details>

[51] Source: 04_BUNDLE 32_paper_1.pdf | Q#9 (ID: 6406531433701)

Question 9 : 6406531433701
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1.32 to 1.40

![image q0051 #1](../images/q0051/q0051_p164_01.png)

![image q0051 #2](../images/q0051/q0051_p164_02.png)

[52] Source: 04_BUNDLE 32_paper_1.pdf | Q#10 (ID: 6406531433702)

<!-- page 165 -->

Question 10 : 6406531433702
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0052 #2](../images/q0052/q0052_p165_02.png)

![image q0052 #3](../images/q0052/q0052_p165_03.png)

[53] Source: 04_BUNDLE 32_paper_1.pdf | Q#11 (ID: 6406531433703)

Question 11 : 6406531433703
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 512

<!-- page 166 -->

![image q0053 #2](../images/q0053/q0053_p166_02.png)

![image q0053 #3](../images/q0053/q0053_p166_03.png)


<!-- figure: image #46, PDF page 166, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #46, PDF page 166)</b></summary>

- Sequence Length : $t$
- Number of Heads : $h$
- Embedding dimension : $d_{\text{model}}$
- Input $X \in \mathbb{R}^{d_{\text{model}} \times t}$
- $d_k = d_q = \frac{d_{\text{model}}}{h}$
- $W_Q \in \mathbb{R}^{d_q \times d_{\text{model}}}$
- $W_K \in \mathbb{R}^{d_k \times d_{\text{model}}}$
- $W_V \in \mathbb{R}^{d_v \times d_{\text{model}}}$
- $W_o \in \mathbb{R}^{d_{\text{model}} \times (h \times d_v)}$

Suppose $t = 32, d_{\text{model}} = 64, h = 2$ and $d_v = 16$. What will be the shape of the output of the scaled dot-product attention operation for a single head, given by:

$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q^T K}{\sqrt{d_k}}\right) V^T$$

Compute the resulting output dimension and report the **total number of elements** in the resulting attention output.

</details>

<!-- duplicate/continuation: image #54 (PDF page 178) -> image #46 -->
> _Image #54 (PDF page 178): Top portion of Page 46 (specifications list up to $W_o \in \mathbb{R}^{d_{\text{model}} \times (h \times d_v)}$). — same figure as image #46 above._

[54] Source: 04_BUNDLE 32_paper_1.pdf | Q#12 (ID: 6406531433704)

Question 12 : 6406531433704
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 12288

<!-- page 167 -->

![image q0054 #2](../images/q0054/q0054_p167_02.png)

![image q0054 #3](../images/q0054/q0054_p167_03.png)

[55] Source: 04_BUNDLE 32_paper_1.pdf | Q#13 (ID: 6406531433705)

Question 13 : 6406531433705
Total Mark : 1.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 33088

<!-- page 168 -->

![image q0055 #1](../images/q0055/q0055_p168_01.png)

![image q0055 #2](../images/q0055/q0055_p168_02.png)

[56] Source: 04_BUNDLE 32_paper_1.pdf | Q#15 (ID: 6406531433707)

Question 15 : 6406531433707
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.62 to 0.72

<!-- page 169 -->

![image q0056 #2](../images/q0056/q0056_p169_02.png)

![image q0056 #3](../images/q0056/q0056_p169_03.png)

[57] Source: 04_BUNDLE 32_paper_1.pdf | Q#16 (ID: 6406531433708)

Question 16 : 6406531433708
Total Mark : 2.00 | Type : MCQ

The CBOW model is now used to generate a “sentence” or a string of words. First we pass the word “good” and retain
the word
with highest probability as the output, say word1, which is in turn passed as input to the model. If the model is run this
way for
exactly three time steps, what is the sentence that it outputs? Note that the sentence here is “word1 word2 word3”.
The CBOW model is now used to generate a “sentence” or a string of words. First we pass the word “good” and retain
the word
with highest probability as the output, say word1, which is in turn passed as input to the model. If the model is run this
way for
exactly three time steps, what is the sentence that it outputs? Note that the sentence here is “word1 word2 word3”.
OPTIONS :
bad ugly good
good bad ugly
bad bad bad
good good good
bad ugly bad

<!-- page 170 -->

![image q0057 #1](../images/q0057/q0057_p170_01.png)

![image q0057 #2](../images/q0057/q0057_p170_02.png)


<!-- figure: image #48, PDF page 170, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #48, PDF page 170)</b></summary>

```mermaid
flowchart LR
    G["good"] --> C1["CBOW<br/>model"]
    C1 --> W1["word₁"]
    W1 --> C2["CBOW<br/>model"]
    C2 --> W2["word₂"]
    W2 --> C3["CBOW<br/>model"]
    C3 --> W3["word₃"]
```

</details>

[58] Source: 04_BUNDLE 32_paper_1.pdf | Q#18 (ID: 6406531433710)

Question 18 : 6406531433710
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0058 #1](../images/q0058/q0058_p170_01.png)

[59] Source: 04_BUNDLE 32_paper_1.pdf | Q#19 (ID: 6406531433711)

Question 19 : 6406531433711
Total Mark : 1.00 | Type : SA
Answer (Numeric):

<!-- page 171 -->

Answer
Accepted Answer : 0.25

![image q0059 #3](../images/q0059/q0059_p171_03.png)


<!-- figure: image #49, PDF page 171, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #49, PDF page 171)</b></summary>

Consider a toy-RNN for a regression problem with input $\in \mathbb{R}$ and just one neuron in the hidden layer unrolled in time for two time steps:

```mermaid
flowchart LR
    S0["s₀"] -->|w| H1((σ))
    X1["x₁"] -->|u| H1
    H1 -->|w| H2((σ))
    X2["x₂"] -->|u| H2
    H2 -->|v| F((f))
    F --> Y["ŷ"]
```

The hidden layer neuron is a sigmoid neuron and the output layer neuron is linear.

- $w$ is the weight corresponding to the recurrent connection
- $u$ is the weight of the connection between the input and the hidden layer neuron
- $v$ is the weight of the connection between the hidden layer neuron and the output neuron
- $s_0$ is the hidden state at time step $t = 0$. $s_1$ and $s_2$ are the outputs (activations) of the hidden layer neurons at time step $t = 1$ and $t = 2$ respectively.

Ignore biases everywhere. The loss is squared error and given by $L(y, \hat{y}) = \frac{1}{2} \cdot (\hat{y} - y)^2$.

**Numerical Data** *(note: bottom lines are low-resolution)*
- $w = 1, u = 1, v = 2$
- $s_0 = 0$
- $x_1 = -\log_e 3, x_2 = \frac{-1}{4}$ and $y = 0$ *(low-resolution; $x_2$ denominator could be $4$ or $3$)*

</details>

[60] Source: 04_BUNDLE 32_paper_1.pdf | Q#20 (ID: 6406531433712)

Question 20 : 6406531433712
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer

Accepted Answer : 0.5

![image q0060 #3](../images/q0060/q0060_p171_03.png)

[61] Source: 04_BUNDLE 32_paper_1.pdf | Q#21 (ID: 6406531433713)

Question 21 : 6406531433713
Total Mark : 1.00 | Type : SA
Answer (Numeric):

<!-- page 172 -->

Answer
Accepted Answer : 1

![image q0061 #3](../images/q0061/q0061_p172_03.png)

![image q0061 #4](../images/q0061/q0061_p172_04.png)


<!-- figure: image #50, PDF page 172, part 1/2, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #50, PDF page 172)</b></summary>

Find $\frac{\partial L}{\partial w}$.

**Hint:** Expressing $\hat{y}$ as a function of $u, v, w$, and then computing the partial derivative might help.

</details>

[62] Source: 04_BUNDLE 32_paper_1.pdf | Q#22 (ID: 6406531433714)

Question 22 : 6406531433714
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.125

![image q0062 #1](../images/q0062/q0062_p172_01.png)

![image q0062 #2](../images/q0062/q0062_p172_02.png)


<!-- figure: image #50, PDF page 172, part 2/2, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #50, PDF page 172)</b></summary>

Consider a setup where we use what are called skip connections. The operation $\oplus$ adds the output activation of the ReLU neuron before it and the input to that ReLU neuron. For example, the first $\oplus$ would output $x + \max(0, w_1 x)$. Ignore biases.

```mermaid
flowchart LR
    X["x"] -->|w₁| R1(("ReLU"))
    R1 --> P1(("+"))
    X --> P1
    P1 -->|w₂| R2(("ReLU"))
    R2 --> P2(("+"))
    P1 --> P2
    P2 --> Out["f(x)"]
```

</details>

[63] Source: 04_BUNDLE 32_paper_1.pdf | Q#23 (ID: 6406531433715)

<!-- page 173 -->

Question 23 : 6406531433715
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0063 #2](../images/q0063/q0063_p173_02.png)

![image q0063 #3](../images/q0063/q0063_p173_03.png)

[64] Source: 04_BUNDLE 32_paper_1.pdf | Q#24 (ID: 6406531433716)

Question 24 : 6406531433716
Total Mark : 2.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 2

![image q0064 #1](../images/q0064/q0064_p173_01.png)

![image q0064 #2](../images/q0064/q0064_p173_02.png)


<!-- figure: image #51, PDF page 174, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #51, PDF page 174)</b></summary>

Find $\frac{\partial f}{\partial w_1}$ and evaluate it at $w_1 = 1, w_2 = -5, x = 1$.

</details>

<!-- page 174 -->

[65] Source: 04_BUNDLE 32_paper_1.pdf | Q#25 (ID: 6406531433717)

Question 25 : 6406531433717
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1

![image q0065 #1](../images/q0065/q0065_p174_01.png)

[66] Source: 04_BUNDLE 32_paper_2.pdf | Q#1 (ID: 6406531433266)

Question 1 : 6406531433266
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR
THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS
CHECK THE SECTION AT THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[67] Source: 04_BUNDLE 32_paper_2.pdf | Q#4 (ID: 6406531433269)

Question 4 : 6406531433269
Total Mark : 2.00 | Type : MSQ
OPTIONS :

![image q0067 #2](../images/q0067/q0067_p174_02.png)

[68] Source: 04_BUNDLE 32_paper_2.pdf | Q#5 (ID: 6406531433270)

Question 5 : 6406531433270
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1 to 2

<!-- page 175 -->

![image q0068 #2](../images/q0068/q0068_p175_02.png)

[69] Source: 04_BUNDLE 32_paper_2.pdf | Q#6 (ID: 6406531433271)

Question 6 : 6406531433271
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0069 #1](../images/q0069/q0069_p175_01.png)

[70] Source: 04_BUNDLE 32_paper_2.pdf | Q#7 (ID: 6406531433272)

Question 7 :
6406531433272
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1.89 to 1.96

<!-- page 176 -->

![image q0070 #2](../images/q0070/q0070_p176_02.png)

![image q0070 #3](../images/q0070/q0070_p176_03.png)


<!-- figure: image #53, PDF page 176, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #53, PDF page 176)</b></summary>

> *Contains **Page 42** (top) followed by:*

Compute the attention score for hidden state $h_1$ using the given function.
Submit the final answer correct to two decimal places.

</details>

[71] Source: 04_BUNDLE 32_paper_2.pdf | Q#8 (ID: 6406531433273)

Question 8 :
6406531433273
Total Mark : 4.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.38

![image q0071 #1](../images/q0071/q0071_p176_01.png)

<!-- page 177 -->

![image q0071 #2](../images/q0071/q0071_p177_02.png)

[72] Source: 04_BUNDLE 32_paper_2.pdf | Q#9 (ID: 6406531433274)

Question 9 :
6406531433274
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1.32 to 1.40

![image q0072 #1](../images/q0072/q0072_p177_01.png)

![image q0072 #2](../images/q0072/q0072_p177_02.png)

<!-- page 178 -->

[73] Source: 04_BUNDLE 32_paper_2.pdf | Q#10 (ID: 6406531433275)

Question 10 : 6406531433275
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0073 #2](../images/q0073/q0073_p178_02.png)

[74] Source: 04_BUNDLE 32_paper_2.pdf | Q#11 (ID: 6406531433276)

Question 11 :
6406531433276
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 512

![image q0074 #2](../images/q0074/q0074_p178_02.png)

[75] Source: 04_BUNDLE 32_paper_2.pdf | Q#12 (ID: 6406531433277)

<!-- page 179 -->

Question 12 :
6406531433277
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 12288

![image q0075 #2](../images/q0075/q0075_p179_02.png)

![image q0075 #3](../images/q0075/q0075_p179_03.png)


<!-- figure: image #55, PDF page 179, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #55, PDF page 179)</b></summary>

> *Contains the question from **Page 46** (bottom), followed by:*

Suppose $t = 32, d_{\text{model}} = 64, h = 2$ and $d_v = 16$. What will be the number of parameters in the Multihead Attention ? (ignore the bias)

</details>

[76] Source: 04_BUNDLE 32_paper_2.pdf | Q#13 (ID: 6406531433278)

Question 13 :
6406531433278
Total Mark : 1.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 33088

<!-- page 180 -->

![image q0076 #1](../images/q0076/q0076_p180_01.png)

![image q0076 #2](../images/q0076/q0076_p180_02.png)


<!-- figure: image #57, PDF page 180, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #57, PDF page 180)</b></summary>

With what probability does the model output the word "bad" given the word "good" as context? In other words, find $P(\text{bad} \mid \text{good})$. Enter your answer correct to two places after the decimal. \_\_\_\_\_\_\_\_\_\_

</details>

[77] Source: 04_BUNDLE 32_paper_2.pdf | Q#15 (ID: 6406531433280)

Question 15 :
6406531433280
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.62 to 0.72

![image q0077 #2](../images/q0077/q0077_p180_02.png)

<!-- page 181 -->

![image q0077 #3](../images/q0077/q0077_p181_03.png)

[78] Source: 04_BUNDLE 32_paper_2.pdf | Q#16 (ID: 6406531433281)

Question 16 :
6406531433281
Total Mark : 2.00 | Type : MCQ
The CBOW model is now used to generate a “sentence” or a string of words. First
we pass the word “good” and retain the word with highest probability as the
output, say word1, which is in turn passed as input to the model. If the model is
run this way for exactly three time steps, what is the sentence that it outputs?
Note that the sentence here is “word1 word2 word3”.

The CBOW model is now used to generate a “sentence” or a string of words. First
we pass the word “good” and retain the word with highest probability as the
output, say word1, which is in turn passed as input to the model. If the model is
run this way for exactly three time steps, what is the sentence that it outputs?
Note that the sentence here is “word1 word2 word3”.
OPTIONS :
bad ugly good
good bad ugly
bad bad bad
good good good
bad ugly bad

![image q0078 #1](../images/q0078/q0078_p181_01.png)

<!-- page 182 -->

![image q0078 #2](../images/q0078/q0078_p182_02.png)

[79] Source: 04_BUNDLE 32_paper_2.pdf | Q#18 (ID: 6406531433283)

Question 18 : 6406531433283
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[80] Source: 04_BUNDLE 32_paper_2.pdf | Q#19 (ID: 6406531433284)

Question 19 :
6406531433284
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.25

[81] Source: 04_BUNDLE 32_paper_2.pdf | Q#20 (ID: 6406531433285)

Question 20 :
6406531433285
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.5

[82] Source: 04_BUNDLE 32_paper_2.pdf | Q#21 (ID: 6406531433286)

Question 21 :
6406531433286
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1

[83] Source: 04_BUNDLE 32_paper_2.pdf | Q#22 (ID: 6406531433287)

Question 22 :
6406531433287
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer

<!-- page 183 -->

Accepted Answer : 0.125

![image q0083 #1](../images/q0083/q0083_p183_01.png)

![image q0083 #2](../images/q0083/q0083_p183_02.png)

[84] Source: 04_BUNDLE 32_paper_2.pdf | Q#23 (ID: 6406531433288)

Question 23 : 6406531433288
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0084 #1](../images/q0084/q0084_p183_01.png)

![image q0084 #2](../images/q0084/q0084_p183_02.png)

[85] Source: 04_BUNDLE 32_paper_2.pdf | Q#24 (ID: 6406531433289)

Question 24 :
6406531433289
Total Mark : 2.00 | Type : SA

<!-- page 184 -->

Answer (Numeric):
Answer
Accepted Answer : 2

![image q0085 #2](../images/q0085/q0085_p184_02.png)

[86] Source: 04_BUNDLE 32_paper_2.pdf | Q#25 (ID: 6406531433290)

Question 25 :
6406531433290
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1

![image q0086 #1](../images/q0086/q0086_p184_01.png)

[87] Source: 04_BUNDLE 32_paper_3.pdf | Q#1 (ID: 6406531415120)

Question 1 : 6406531415120
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE
WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY
YOU)
OPTIONS :
YES
NO

[88] Source: 04_BUNDLE 32_paper_3.pdf | Q#4 (ID: 6406531415123)

Question 4 : 6406531415123
Total Mark : 2.00 | Type : MSQ
OPTIONS :

<!-- page 185 -->

![image q0088 #1](../images/q0088/q0088_p185_01.png)

[89] Source: 04_BUNDLE 32_paper_3.pdf | Q#5 (ID: 6406531415124)

Question 5 : 6406531415124
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1 to 2

![image q0089 #2](../images/q0089/q0089_p185_02.png)

<!-- page 186 -->

![image q0089 #3](../images/q0089/q0089_p186_03.png)

[90] Source: 04_BUNDLE 32_paper_3.pdf | Q#6 (ID: 6406531415125)

Question 6 : 6406531415125
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0090 #1](../images/q0090/q0090_p186_01.png)

<!-- page 187 -->

![image q0090 #2](../images/q0090/q0090_p187_02.png)

[91] Source: 04_BUNDLE 32_paper_3.pdf | Q#7 (ID: 6406531415126)

Question 7 : 6406531415126
Total Mark : 2.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 1.89 to 1.96

![image q0091 #1](../images/q0091/q0091_p187_01.png)

<!-- page 188 -->

![image q0091 #2](../images/q0091/q0091_p188_02.png)

[92] Source: 04_BUNDLE 32_paper_3.pdf | Q#8 (ID: 6406531415127)

Question 8 : 6406531415127
Total Mark : 4.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.38

![image q0092 #1](../images/q0092/q0092_p188_01.png)

<!-- page 189 -->

![image q0092 #2](../images/q0092/q0092_p189_02.png)

[93] Source: 04_BUNDLE 32_paper_3.pdf | Q#9 (ID: 6406531415128)

Question 9 : 6406531415128
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1.32 to 1.40

![image q0093 #2](../images/q0093/q0093_p189_02.png)

![image q0093 #3](../images/q0093/q0093_p189_03.png)

[94] Source: 04_BUNDLE 32_paper_3.pdf | Q#10 (ID: 6406531415129)

<!-- page 190 -->

Question 10 : 6406531415129
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0094 #1](../images/q0094/q0094_p190_01.png)

![image q0094 #2](../images/q0094/q0094_p190_02.png)

[95] Source: 04_BUNDLE 32_paper_3.pdf | Q#11 (ID: 6406531415130)

Question 11 : 6406531415130
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 512

<!-- page 191 -->

![image q0095 #2](../images/q0095/q0095_p191_02.png)

![image q0095 #3](../images/q0095/q0095_p191_03.png)

[96] Source: 04_BUNDLE 32_paper_3.pdf | Q#12 (ID: 6406531415131)

Question 12 : 6406531415131
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 12288

<!-- page 192 -->

![image q0096 #1](../images/q0096/q0096_p192_01.png)

![image q0096 #2](../images/q0096/q0096_p192_02.png)

[97] Source: 04_BUNDLE 32_paper_3.pdf | Q#13 (ID: 6406531415132)

Question 13 : 6406531415132
Total Mark : 1.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 33088

<!-- page 193 -->

![image q0097 #1](../images/q0097/q0097_p193_01.png)

![image q0097 #2](../images/q0097/q0097_p193_02.png)

[98] Source: 04_BUNDLE 32_paper_3.pdf | Q#15 (ID: 6406531415134)

Question 15 : 6406531415134
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.62 to 0.72

<!-- page 194 -->

![image q0098 #1](../images/q0098/q0098_p194_01.png)

![image q0098 #2](../images/q0098/q0098_p194_02.png)

[99] Source: 04_BUNDLE 32_paper_3.pdf | Q#16 (ID: 6406531415135)

Question 16 : 6406531415135
Total Mark : 2.00 | Type : MCQ

The CBOW model is now used to generate a “sentence” or a string of words. First we pass the word “good” and retain
the word
with highest probability as the output, say word1, which is in turn passed as input to the model. If the model is run this
way for
exactly three time steps, what is the sentence that it outputs? Note that the sentence here is “word1 word2 word3”.
The CBOW model is now used to generate a “sentence” or a string of words. First we pass the word “good” and retain
the word
with highest probability as the output, say word1, which is in turn passed as input to the model. If the model is run this
way for
exactly three time steps, what is the sentence that it outputs? Note that the sentence here is “word1 word2 word3”.
OPTIONS :
bad ugly good
good bad ugly
bad bad bad
good good good
bad ugly bad

<!-- page 195 -->

![image q0099 #1](../images/q0099/q0099_p195_01.png)

![image q0099 #2](../images/q0099/q0099_p195_02.png)

[100] Source: 04_BUNDLE 32_paper_3.pdf | Q#18 (ID: 6406531415137)

Question 18 : 6406531415137
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0100 #2](../images/q0100/q0100_p195_02.png)

[101] Source: 04_BUNDLE 32_paper_3.pdf | Q#19 (ID: 6406531415138)

Question 19 : 6406531415138
Total Mark : 1.00 | Type : SA
Answer (Numeric):

<!-- page 196 -->

Answer
Accepted Answer : 0.25

![image q0101 #1](../images/q0101/q0101_p196_01.png)

[102] Source: 04_BUNDLE 32_paper_3.pdf | Q#20 (ID: 6406531415139)

Question 20 : 6406531415139
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer

Accepted Answer : 0.5

![image q0102 #1](../images/q0102/q0102_p196_01.png)

[103] Source: 04_BUNDLE 32_paper_3.pdf | Q#21 (ID: 6406531415140)

Question 21 : 6406531415140
Total Mark : 1.00 | Type : SA
Answer (Numeric):

<!-- page 197 -->

Answer
Accepted Answer : 1

![image q0103 #1](../images/q0103/q0103_p197_01.png)

![image q0103 #2](../images/q0103/q0103_p197_02.png)

[104] Source: 04_BUNDLE 32_paper_3.pdf | Q#22 (ID: 6406531415141)

Question 22 : 6406531415141
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.125

![image q0104 #1](../images/q0104/q0104_p197_01.png)

![image q0104 #2](../images/q0104/q0104_p197_02.png)

[105] Source: 04_BUNDLE 32_paper_3.pdf | Q#23 (ID: 6406531415142)

<!-- page 198 -->

Question 23 : 6406531415142
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0105 #2](../images/q0105/q0105_p198_02.png)

![image q0105 #3](../images/q0105/q0105_p198_03.png)

[106] Source: 04_BUNDLE 32_paper_3.pdf | Q#24 (ID: 6406531415143)

Question 24 : 6406531415143
Total Mark : 2.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 2

![image q0106 #1](../images/q0106/q0106_p198_01.png)

![image q0106 #2](../images/q0106/q0106_p198_02.png)

<!-- page 199 -->

[107] Source: 04_BUNDLE 32_paper_3.pdf | Q#25 (ID: 6406531415144)

Question 25 : 6406531415144
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1

![image q0107 #1](../images/q0107/q0107_p199_01.png)

[108] Source: 04_BUNDLE 32_paper_4.pdf | Q#1 (ID: 6406531415539)

Question 1 : 6406531415539
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE
WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY
YOU)
OPTIONS :
YES
NO

[109] Source: 04_BUNDLE 32_paper_4.pdf | Q#4 (ID: 6406531415542)

Question 4 : 6406531415542
Total Mark : 2.00 | Type : MSQ
OPTIONS :

![image q0109 #1](../images/q0109/q0109_p199_01.png)

[110] Source: 04_BUNDLE 32_paper_4.pdf | Q#5 (ID: 6406531415543)

Question 5 : 6406531415543
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1 to 2

<!-- page 200 -->

![image q0110 #2](../images/q0110/q0110_p200_02.png)

![image q0110 #3](../images/q0110/q0110_p200_03.png)

[111] Source: 04_BUNDLE 32_paper_4.pdf | Q#6 (ID: 6406531415544)

Question 6 : 6406531415544
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 201 -->

![image q0111 #1](../images/q0111/q0111_p201_01.png)

![image q0111 #2](../images/q0111/q0111_p201_02.png)

[112] Source: 04_BUNDLE 32_paper_4.pdf | Q#7 (ID: 6406531415545)

Question 7 : 6406531415545
Total Mark : 2.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 1.89 to 1.96

<!-- page 202 -->

![image q0112 #1](../images/q0112/q0112_p202_01.png)

![image q0112 #2](../images/q0112/q0112_p202_02.png)

[113] Source: 04_BUNDLE 32_paper_4.pdf | Q#8 (ID: 6406531415546)

Question 8 : 6406531415546
Total Mark : 4.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.38

<!-- page 203 -->

![image q0113 #1](../images/q0113/q0113_p203_01.png)

![image q0113 #2](../images/q0113/q0113_p203_02.png)

[114] Source: 04_BUNDLE 32_paper_4.pdf | Q#9 (ID: 6406531415547)

Question 9 : 6406531415547
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1.32 to 1.40

![image q0114 #1](../images/q0114/q0114_p203_01.png)

<!-- page 204 -->

![image q0114 #2](../images/q0114/q0114_p204_02.png)

[115] Source: 04_BUNDLE 32_paper_4.pdf | Q#10 (ID: 6406531415548)

Question 10 : 6406531415548
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0115 #3](../images/q0115/q0115_p204_03.png)

![image q0115 #4](../images/q0115/q0115_p204_04.png)

[116] Source: 04_BUNDLE 32_paper_4.pdf | Q#11 (ID: 6406531415549)

Question 11 : 6406531415549
Total Mark : 2.00 | Type : SA

<!-- page 205 -->

Answer (Numeric):
Answer
Accepted Answer : 512

![image q0116 #2](../images/q0116/q0116_p205_02.png)

![image q0116 #3](../images/q0116/q0116_p205_03.png)

[117] Source: 04_BUNDLE 32_paper_4.pdf | Q#12 (ID: 6406531415550)

Question 12 : 6406531415550
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 12288

<!-- page 206 -->

![image q0117 #3](../images/q0117/q0117_p206_03.png)

![image q0117 #4](../images/q0117/q0117_p206_04.png)

[118] Source: 04_BUNDLE 32_paper_4.pdf | Q#13 (ID: 6406531415551)

Question 13 : 6406531415551
Total Mark : 1.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 33088

<!-- page 207 -->

![image q0118 #3](../images/q0118/q0118_p207_03.png)

![image q0118 #4](../images/q0118/q0118_p207_04.png)

[119] Source: 04_BUNDLE 32_paper_4.pdf | Q#15 (ID: 6406531415553)

Question 15 : 6406531415553
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.62 to 0.72

<!-- page 208 -->

![image q0119 #2](../images/q0119/q0119_p208_02.png)

![image q0119 #3](../images/q0119/q0119_p208_03.png)

[120] Source: 04_BUNDLE 32_paper_4.pdf | Q#16 (ID: 6406531415554)

Question 16 : 6406531415554
Total Mark : 2.00 | Type : MCQ

The CBOW model is now used to generate a “sentence” or a string of words. First we pass the word “good” and retain
the word
with highest probability as the output, say word1, which is in turn passed as input to the model. If the model is run this
way for
exactly three time steps, what is the sentence that it outputs? Note that the sentence here is “word1 word2 word3”.
The CBOW model is now used to generate a “sentence” or a string of words. First we pass the word “good” and retain
the word
with highest probability as the output, say word1, which is in turn passed as input to the model. If the model is run this
way for
exactly three time steps, what is the sentence that it outputs? Note that the sentence here is “word1 word2 word3”.
OPTIONS :
bad ugly good
good bad ugly
bad bad bad
good good good
bad ugly bad

<!-- page 209 -->

![image q0120 #2](../images/q0120/q0120_p209_02.png)

![image q0120 #3](../images/q0120/q0120_p209_03.png)

[121] Source: 04_BUNDLE 32_paper_4.pdf | Q#18 (ID: 6406531415556)

Question 18 : 6406531415556
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0121 #3](../images/q0121/q0121_p209_03.png)

[122] Source: 04_BUNDLE 32_paper_4.pdf | Q#19 (ID: 6406531415557)

Question 19 : 6406531415557
Total Mark : 1.00 | Type : SA
Answer (Numeric):

<!-- page 210 -->

Answer
Accepted Answer : 0.25

![image q0122 #2](../images/q0122/q0122_p210_02.png)

[123] Source: 04_BUNDLE 32_paper_4.pdf | Q#20 (ID: 6406531415558)

Question 20 : 6406531415558
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer

Accepted Answer : 0.5

![image q0123 #2](../images/q0123/q0123_p210_02.png)

[124] Source: 04_BUNDLE 32_paper_4.pdf | Q#21 (ID: 6406531415559)

Question 21 : 6406531415559
Total Mark : 1.00 | Type : SA
Answer (Numeric):

<!-- page 211 -->

Answer
Accepted Answer : 1

![image q0124 #3](../images/q0124/q0124_p211_03.png)

![image q0124 #4](../images/q0124/q0124_p211_04.png)

[125] Source: 04_BUNDLE 32_paper_4.pdf | Q#22 (ID: 6406531415560)

Question 22 : 6406531415560
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.125

![image q0125 #2](../images/q0125/q0125_p211_02.png)

![image q0125 #3](../images/q0125/q0125_p211_03.png)

[126] Source: 04_BUNDLE 32_paper_4.pdf | Q#23 (ID: 6406531415561)

<!-- page 212 -->

Question 23 : 6406531415561
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0126 #2](../images/q0126/q0126_p212_02.png)

![image q0126 #3](../images/q0126/q0126_p212_03.png)

[127] Source: 04_BUNDLE 32_paper_4.pdf | Q#24 (ID: 6406531415562)

Question 24 : 6406531415562
Total Mark : 2.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 2

![image q0127 #3](../images/q0127/q0127_p212_03.png)

![image q0127 #4](../images/q0127/q0127_p212_04.png)

<!-- page 213 -->

[128] Source: 04_BUNDLE 32_paper_4.pdf | Q#25 (ID: 6406531415563)

Question 25 : 6406531415563
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1

![image q0128 #2](../images/q0128/q0128_p213_02.png)

[129] Source: 04_BUNDLE 32_paper_5.pdf | Q#1 (ID: 6406531424260)

Question 1 : 6406531424260
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE
WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY
YOU)
OPTIONS :
YES
NO

[130] Source: 04_BUNDLE 32_paper_5.pdf | Q#4 (ID: 6406531424263)

Question 4 : 6406531424263
Total Mark : 2.00 | Type : MSQ
OPTIONS :

![image q0130 #1](../images/q0130/q0130_p213_01.png)

[131] Source: 04_BUNDLE 32_paper_5.pdf | Q#5 (ID: 6406531424264)

Question 5 : 6406531424264
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1 to 2

<!-- page 214 -->

![image q0131 #1](../images/q0131/q0131_p214_01.png)

![image q0131 #2](../images/q0131/q0131_p214_02.png)

[132] Source: 04_BUNDLE 32_paper_5.pdf | Q#6 (ID: 6406531424265)

Question 6 : 6406531424265
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 215 -->

![image q0132 #1](../images/q0132/q0132_p215_01.png)

![image q0132 #2](../images/q0132/q0132_p215_02.png)

[133] Source: 04_BUNDLE 32_paper_5.pdf | Q#7 (ID: 6406531424266)

Question 7 : 6406531424266
Total Mark : 2.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 1.89 to 1.96

<!-- page 216 -->

![image q0133 #1](../images/q0133/q0133_p216_01.png)

![image q0133 #2](../images/q0133/q0133_p216_02.png)

[134] Source: 04_BUNDLE 32_paper_5.pdf | Q#8 (ID: 6406531424267)

Question 8 : 6406531424267
Total Mark : 4.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.38

<!-- page 217 -->

![image q0134 #1](../images/q0134/q0134_p217_01.png)

![image q0134 #2](../images/q0134/q0134_p217_02.png)

[135] Source: 04_BUNDLE 32_paper_5.pdf | Q#9 (ID: 6406531424268)

Question 9 : 6406531424268
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1.32 to 1.40

![image q0135 #1](../images/q0135/q0135_p217_01.png)

<!-- page 218 -->

![image q0135 #2](../images/q0135/q0135_p218_02.png)

[136] Source: 04_BUNDLE 32_paper_5.pdf | Q#10 (ID: 6406531424269)

Question 10 : 6406531424269
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0136 #1](../images/q0136/q0136_p218_01.png)

![image q0136 #2](../images/q0136/q0136_p218_02.png)

[137] Source: 04_BUNDLE 32_paper_5.pdf | Q#11 (ID: 6406531424270)

Question 11 : 6406531424270
Total Mark : 2.00 | Type : SA

<!-- page 219 -->

Answer (Numeric):
Answer
Accepted Answer : 512

![image q0137 #1](../images/q0137/q0137_p219_01.png)

![image q0137 #2](../images/q0137/q0137_p219_02.png)

[138] Source: 04_BUNDLE 32_paper_5.pdf | Q#12 (ID: 6406531424271)

Question 12 : 6406531424271
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 12288

<!-- page 220 -->

![image q0138 #1](../images/q0138/q0138_p220_01.png)

![image q0138 #2](../images/q0138/q0138_p220_02.png)

[139] Source: 04_BUNDLE 32_paper_5.pdf | Q#13 (ID: 6406531424272)

Question 13 : 6406531424272
Total Mark : 1.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 33088

<!-- page 221 -->

![image q0139 #1](../images/q0139/q0139_p221_01.png)

![image q0139 #2](../images/q0139/q0139_p221_02.png)

[140] Source: 04_BUNDLE 32_paper_5.pdf | Q#15 (ID: 6406531424274)

Question 15 : 6406531424274
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.62 to 0.72

<!-- page 222 -->

![image q0140 #1](../images/q0140/q0140_p222_01.png)

![image q0140 #2](../images/q0140/q0140_p222_02.png)

[141] Source: 04_BUNDLE 32_paper_5.pdf | Q#16 (ID: 6406531424275)

Question 16 : 6406531424275
Total Mark : 2.00 | Type : MCQ

The CBOW model is now used to generate a “sentence” or a string of words. First we pass the word “good” and retain
the word
with highest probability as the output, say word1, which is in turn passed as input to the model. If the model is run this
way for
exactly three time steps, what is the sentence that it outputs? Note that the sentence here is “word1 word2 word3”.
The CBOW model is now used to generate a “sentence” or a string of words. First we pass the word “good” and retain
the word
with highest probability as the output, say word1, which is in turn passed as input to the model. If the model is run this
way for
exactly three time steps, what is the sentence that it outputs? Note that the sentence here is “word1 word2 word3”.
OPTIONS :
bad ugly good
good bad ugly
bad bad bad
good good good
bad ugly bad

<!-- page 223 -->

![image q0141 #1](../images/q0141/q0141_p223_01.png)

![image q0141 #2](../images/q0141/q0141_p223_02.png)

[142] Source: 04_BUNDLE 32_paper_5.pdf | Q#18 (ID: 6406531424277)

Question 18 : 6406531424277
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0142 #1](../images/q0142/q0142_p223_01.png)

[143] Source: 04_BUNDLE 32_paper_5.pdf | Q#19 (ID: 6406531424278)

Question 19 : 6406531424278
Total Mark : 1.00 | Type : SA
Answer (Numeric):

<!-- page 224 -->

Answer
Accepted Answer : 0.25

![image q0143 #1](../images/q0143/q0143_p224_01.png)

[144] Source: 04_BUNDLE 32_paper_5.pdf | Q#20 (ID: 6406531424279)

Question 20 : 6406531424279
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer

Accepted Answer : 0.5

![image q0144 #1](../images/q0144/q0144_p224_01.png)

[145] Source: 04_BUNDLE 32_paper_5.pdf | Q#21 (ID: 6406531424280)

Question 21 : 6406531424280
Total Mark : 1.00 | Type : SA
Answer (Numeric):

<!-- page 225 -->

Answer
Accepted Answer : 1

![image q0145 #1](../images/q0145/q0145_p225_01.png)

![image q0145 #2](../images/q0145/q0145_p225_02.png)

[146] Source: 04_BUNDLE 32_paper_5.pdf | Q#22 (ID: 6406531424281)

Question 22 : 6406531424281
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.125

![image q0146 #1](../images/q0146/q0146_p225_01.png)

![image q0146 #2](../images/q0146/q0146_p225_02.png)

[147] Source: 04_BUNDLE 32_paper_5.pdf | Q#23 (ID: 6406531424282)

<!-- page 226 -->

Question 23 : 6406531424282
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0147 #1](../images/q0147/q0147_p226_01.png)

![image q0147 #2](../images/q0147/q0147_p226_02.png)

[148] Source: 04_BUNDLE 32_paper_5.pdf | Q#24 (ID: 6406531424283)

Question 24 : 6406531424283
Total Mark : 2.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 2

![image q0148 #1](../images/q0148/q0148_p226_01.png)

![image q0148 #2](../images/q0148/q0148_p226_02.png)

<!-- page 227 -->

[149] Source: 04_BUNDLE 32_paper_5.pdf | Q#25 (ID: 6406531424284)

Question 25 : 6406531424284
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1

![image q0149 #1](../images/q0149/q0149_p227_01.png)

[150] Source: 04_BUNDLE 32_paper_6.pdf | Q#1 (ID: 6406531423397)

Question 1 : 6406531423397
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE
WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY
YOU)
OPTIONS :
YES
NO

[151] Source: 04_BUNDLE 32_paper_6.pdf | Q#4 (ID: 6406531423400)

Question 4 : 6406531423400
Total Mark : 2.00 | Type : MSQ
OPTIONS :

![image q0151 #1](../images/q0151/q0151_p227_01.png)

[152] Source: 04_BUNDLE 32_paper_6.pdf | Q#5 (ID: 6406531423401)

Question 5 : 6406531423401
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1 to 2

<!-- page 228 -->

![image q0152 #1](../images/q0152/q0152_p228_01.png)

![image q0152 #2](../images/q0152/q0152_p228_02.png)

[153] Source: 04_BUNDLE 32_paper_6.pdf | Q#6 (ID: 6406531423402)

Question 6 : 6406531423402
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 229 -->

![image q0153 #1](../images/q0153/q0153_p229_01.png)

![image q0153 #2](../images/q0153/q0153_p229_02.png)

[154] Source: 04_BUNDLE 32_paper_6.pdf | Q#7 (ID: 6406531423403)

Question 7 : 6406531423403
Total Mark : 2.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 1.89 to 1.96

<!-- page 230 -->

![image q0154 #1](../images/q0154/q0154_p230_01.png)

![image q0154 #2](../images/q0154/q0154_p230_02.png)

[155] Source: 04_BUNDLE 32_paper_6.pdf | Q#8 (ID: 6406531423404)

Question 8 : 6406531423404
Total Mark : 4.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.38

<!-- page 231 -->

![image q0155 #1](../images/q0155/q0155_p231_01.png)

![image q0155 #2](../images/q0155/q0155_p231_02.png)

[156] Source: 04_BUNDLE 32_paper_6.pdf | Q#9 (ID: 6406531423405)

Question 9 : 6406531423405
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1.32 to 1.40

![image q0156 #1](../images/q0156/q0156_p231_01.png)

<!-- page 232 -->

![image q0156 #2](../images/q0156/q0156_p232_02.png)

[157] Source: 04_BUNDLE 32_paper_6.pdf | Q#10 (ID: 6406531423406)

Question 10 : 6406531423406
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0157 #1](../images/q0157/q0157_p232_01.png)

![image q0157 #2](../images/q0157/q0157_p232_02.png)

[158] Source: 04_BUNDLE 32_paper_6.pdf | Q#11 (ID: 6406531423407)

Question 11 : 6406531423407
Total Mark : 2.00 | Type : SA

<!-- page 233 -->

Answer (Numeric):
Answer
Accepted Answer : 512

![image q0158 #1](../images/q0158/q0158_p233_01.png)

![image q0158 #2](../images/q0158/q0158_p233_02.png)

[159] Source: 04_BUNDLE 32_paper_6.pdf | Q#12 (ID: 6406531423408)

Question 12 : 6406531423408
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 12288

<!-- page 234 -->

![image q0159 #1](../images/q0159/q0159_p234_01.png)

![image q0159 #2](../images/q0159/q0159_p234_02.png)

[160] Source: 04_BUNDLE 32_paper_6.pdf | Q#13 (ID: 6406531423409)

Question 13 : 6406531423409
Total Mark : 1.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 33088

<!-- page 235 -->

![image q0160 #1](../images/q0160/q0160_p235_01.png)

![image q0160 #2](../images/q0160/q0160_p235_02.png)

[161] Source: 04_BUNDLE 32_paper_6.pdf | Q#15 (ID: 6406531423411)

Question 15 : 6406531423411
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.62 to 0.72

<!-- page 236 -->

![image q0161 #1](../images/q0161/q0161_p236_01.png)

![image q0161 #2](../images/q0161/q0161_p236_02.png)

[162] Source: 04_BUNDLE 32_paper_6.pdf | Q#16 (ID: 6406531423412)

Question 16 : 6406531423412
Total Mark : 2.00 | Type : MCQ

The CBOW model is now used to generate a “sentence” or a string of words. First we pass the word “good” and retain
the word
with highest probability as the output, say word1, which is in turn passed as input to the model. If the model is run this
way for
exactly three time steps, what is the sentence that it outputs? Note that the sentence here is “word1 word2 word3”.
The CBOW model is now used to generate a “sentence” or a string of words. First we pass the word “good” and retain
the word
with highest probability as the output, say word1, which is in turn passed as input to the model. If the model is run this
way for
exactly three time steps, what is the sentence that it outputs? Note that the sentence here is “word1 word2 word3”.
OPTIONS :
bad ugly good
good bad ugly
bad bad bad
good good good
bad ugly bad

<!-- page 237 -->

![image q0162 #1](../images/q0162/q0162_p237_01.png)

![image q0162 #2](../images/q0162/q0162_p237_02.png)

[163] Source: 04_BUNDLE 32_paper_6.pdf | Q#18 (ID: 6406531423414)

Question 18 : 6406531423414
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0163 #1](../images/q0163/q0163_p237_01.png)

[164] Source: 04_BUNDLE 32_paper_6.pdf | Q#19 (ID: 6406531423415)

Question 19 : 6406531423415
Total Mark : 1.00 | Type : SA
Answer (Numeric):

<!-- page 238 -->

Answer
Accepted Answer : 0.25

![image q0164 #1](../images/q0164/q0164_p238_01.png)

[165] Source: 04_BUNDLE 32_paper_6.pdf | Q#20 (ID: 6406531423416)

Question 20 : 6406531423416
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer

Accepted Answer : 0.5

![image q0165 #1](../images/q0165/q0165_p238_01.png)

[166] Source: 04_BUNDLE 32_paper_6.pdf | Q#21 (ID: 6406531423417)

Question 21 : 6406531423417
Total Mark : 1.00 | Type : SA
Answer (Numeric):

<!-- page 239 -->

Answer
Accepted Answer : 1

![image q0166 #1](../images/q0166/q0166_p239_01.png)

![image q0166 #2](../images/q0166/q0166_p239_02.png)

[167] Source: 04_BUNDLE 32_paper_6.pdf | Q#22 (ID: 6406531423418)

Question 22 : 6406531423418
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.125

![image q0167 #1](../images/q0167/q0167_p239_01.png)

![image q0167 #2](../images/q0167/q0167_p239_02.png)

[168] Source: 04_BUNDLE 32_paper_6.pdf | Q#23 (ID: 6406531423419)

<!-- page 240 -->

Question 23 : 6406531423419
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0168 #1](../images/q0168/q0168_p240_01.png)

![image q0168 #2](../images/q0168/q0168_p240_02.png)

[169] Source: 04_BUNDLE 32_paper_6.pdf | Q#24 (ID: 6406531423420)

Question 24 : 6406531423420
Total Mark : 2.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 2

![image q0169 #1](../images/q0169/q0169_p240_01.png)

![image q0169 #2](../images/q0169/q0169_p240_02.png)

<!-- page 241 -->

[170] Source: 04_BUNDLE 32_paper_6.pdf | Q#25 (ID: 6406531423421)

Question 25 : 6406531423421
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1

![image q0170 #1](../images/q0170/q0170_p241_01.png)

[171] Source: 04_BUNDLE 32_paper_7.pdf | Q#1 (ID: 6406531428197)

Question 1 : 6406531428197
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE
WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY
YOU)
OPTIONS :
YES
NO

[172] Source: 04_BUNDLE 32_paper_7.pdf | Q#4 (ID: 6406531428200)

Question 4 : 6406531428200
Total Mark : 2.00 | Type : MSQ
OPTIONS :
w0
w1
w2
w3
w4

![image q0172 #1](../images/q0172/q0172_p241_01.png)

[173] Source: 04_BUNDLE 32_paper_7.pdf | Q#5 (ID: 6406531428201)

<!-- page 242 -->

Question 5 : 6406531428201
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1 to 2

![image q0173 #1](../images/q0173/q0173_p242_01.png)

![image q0173 #2](../images/q0173/q0173_p242_02.png)

[174] Source: 04_BUNDLE 32_paper_7.pdf | Q#6 (ID: 6406531428202)

Question 6 : 6406531428202
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 243 -->

![image q0174 #1](../images/q0174/q0174_p243_01.png)

![image q0174 #2](../images/q0174/q0174_p243_02.png)

[175] Source: 04_BUNDLE 32_paper_7.pdf | Q#7 (ID: 6406531428203)

Question 7 : 6406531428203
Total Mark : 2.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 1.89 to 1.96

<!-- page 244 -->

![image q0175 #1](../images/q0175/q0175_p244_01.png)

![image q0175 #2](../images/q0175/q0175_p244_02.png)

[176] Source: 04_BUNDLE 32_paper_7.pdf | Q#8 (ID: 6406531428204)

Question 8 : 6406531428204
Total Mark : 4.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.38

<!-- page 245 -->

![image q0176 #1](../images/q0176/q0176_p245_01.png)

![image q0176 #2](../images/q0176/q0176_p245_02.png)

[177] Source: 04_BUNDLE 32_paper_7.pdf | Q#9 (ID: 6406531428205)

Question 9 : 6406531428205
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1.32 to 1.40

![image q0177 #1](../images/q0177/q0177_p245_01.png)

<!-- page 246 -->

![image q0177 #2](../images/q0177/q0177_p246_02.png)

[178] Source: 04_BUNDLE 32_paper_7.pdf | Q#10 (ID: 6406531428206)

Question 10 : 6406531428206
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0178 #1](../images/q0178/q0178_p246_01.png)

![image q0178 #2](../images/q0178/q0178_p246_02.png)

[179] Source: 04_BUNDLE 32_paper_7.pdf | Q#11 (ID: 6406531428207)

Question 11 : 6406531428207
Total Mark : 2.00 | Type : SA

<!-- page 247 -->

Answer (Numeric):
Answer
Accepted Answer : 512

![image q0179 #1](../images/q0179/q0179_p247_01.png)

![image q0179 #2](../images/q0179/q0179_p247_02.png)

[180] Source: 04_BUNDLE 32_paper_7.pdf | Q#12 (ID: 6406531428208)

Question 12 : 6406531428208
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 12288

<!-- page 248 -->

![image q0180 #1](../images/q0180/q0180_p248_01.png)

![image q0180 #2](../images/q0180/q0180_p248_02.png)

[181] Source: 04_BUNDLE 32_paper_7.pdf | Q#13 (ID: 6406531428209)

Question 13 : 6406531428209
Total Mark : 1.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 33088

<!-- page 249 -->

![image q0181 #1](../images/q0181/q0181_p249_01.png)

![image q0181 #2](../images/q0181/q0181_p249_02.png)

[182] Source: 04_BUNDLE 32_paper_7.pdf | Q#15 (ID: 6406531428211)

Question 15 : 6406531428211
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.62 to 0.72

<!-- page 250 -->

![image q0182 #1](../images/q0182/q0182_p250_01.png)

![image q0182 #2](../images/q0182/q0182_p250_02.png)

[183] Source: 04_BUNDLE 32_paper_7.pdf | Q#16 (ID: 6406531428212)

Question 16 : 6406531428212
Total Mark : 2.00 | Type : MCQ

The CBOW model is now used to generate a “sentence” or a string of words. First we pass the word “good” and retain
the word
with highest probability as the output, say word1, which is in turn passed as input to the model. If the model is run this
way for
exactly three time steps, what is the sentence that it outputs? Note that the sentence here is “word1 word2 word3”.
The CBOW model is now used to generate a “sentence” or a string of words. First we pass the word “good” and retain
the word
with highest probability as the output, say word1, which is in turn passed as input to the model. If the model is run this
way for
exactly three time steps, what is the sentence that it outputs? Note that the sentence here is “word1 word2 word3”.
OPTIONS :
bad ugly good
good bad ugly
bad bad bad
good good good
bad ugly bad

<!-- page 251 -->

![image q0183 #1](../images/q0183/q0183_p251_01.png)

![image q0183 #2](../images/q0183/q0183_p251_02.png)

[184] Source: 04_BUNDLE 32_paper_7.pdf | Q#18 (ID: 6406531428214)

Question 18 : 6406531428214
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0184 #1](../images/q0184/q0184_p251_01.png)

[185] Source: 04_BUNDLE 32_paper_7.pdf | Q#19 (ID: 6406531428215)

Question 19 : 6406531428215
Total Mark : 1.00 | Type : SA
Answer (Numeric):

<!-- page 252 -->

Answer
Accepted Answer : 0.25

![image q0185 #1](../images/q0185/q0185_p252_01.png)

[186] Source: 04_BUNDLE 32_paper_7.pdf | Q#20 (ID: 6406531428216)

Question 20 : 6406531428216
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer

Accepted Answer : 0.5

![image q0186 #1](../images/q0186/q0186_p252_01.png)

[187] Source: 04_BUNDLE 32_paper_7.pdf | Q#21 (ID: 6406531428217)

Question 21 : 6406531428217
Total Mark : 1.00 | Type : SA
Answer (Numeric):

<!-- page 253 -->

Answer
Accepted Answer : 1

![image q0187 #1](../images/q0187/q0187_p253_01.png)

![image q0187 #2](../images/q0187/q0187_p253_02.png)

[188] Source: 04_BUNDLE 32_paper_7.pdf | Q#22 (ID: 6406531428218)

Question 22 : 6406531428218
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.125

![image q0188 #1](../images/q0188/q0188_p253_01.png)

![image q0188 #2](../images/q0188/q0188_p253_02.png)

[189] Source: 04_BUNDLE 32_paper_7.pdf | Q#23 (ID: 6406531428219)

<!-- page 254 -->

Question 23 : 6406531428219
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0189 #1](../images/q0189/q0189_p254_01.png)

![image q0189 #2](../images/q0189/q0189_p254_02.png)

[190] Source: 04_BUNDLE 32_paper_7.pdf | Q#24 (ID: 6406531428220)

Question 24 : 6406531428220
Total Mark : 2.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 2

![image q0190 #1](../images/q0190/q0190_p254_01.png)

![image q0190 #2](../images/q0190/q0190_p254_02.png)

<!-- page 255 -->

[191] Source: 04_BUNDLE 32_paper_7.pdf | Q#25 (ID: 6406531428221)

Question 25 : 6406531428221
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1

![image q0191 #1](../images/q0191/q0191_p255_01.png)

[192] Source: 04_BUNDLE 32_paper_8.pdf | Q#1 (ID: 6406531425035)

Question 1 : 6406531425035
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE
WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY
YOU)
OPTIONS :
YES
NO

[193] Source: 04_BUNDLE 32_paper_8.pdf | Q#4 (ID: 6406531425038)

Question 4 : 6406531425038
Total Mark : 2.00 | Type : MSQ
OPTIONS :
w0
w1
w2
w3
w4

![image q0193 #1](../images/q0193/q0193_p255_01.png)

[194] Source: 04_BUNDLE 32_paper_8.pdf | Q#5 (ID: 6406531425039)

<!-- page 256 -->

Question 5 : 6406531425039
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1 to 2

![image q0194 #1](../images/q0194/q0194_p256_01.png)

![image q0194 #2](../images/q0194/q0194_p256_02.png)

[195] Source: 04_BUNDLE 32_paper_8.pdf | Q#6 (ID: 6406531425040)

Question 6 : 6406531425040
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 257 -->

![image q0195 #1](../images/q0195/q0195_p257_01.png)

![image q0195 #2](../images/q0195/q0195_p257_02.png)

[196] Source: 04_BUNDLE 32_paper_8.pdf | Q#7 (ID: 6406531425041)

Question 7 : 6406531425041
Total Mark : 2.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 1.89 to 1.96

<!-- page 258 -->

![image q0196 #1](../images/q0196/q0196_p258_01.png)

![image q0196 #2](../images/q0196/q0196_p258_02.png)

[197] Source: 04_BUNDLE 32_paper_8.pdf | Q#8 (ID: 6406531425042)

Question 8 : 6406531425042
Total Mark : 4.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.38

<!-- page 259 -->

![image q0197 #1](../images/q0197/q0197_p259_01.png)

![image q0197 #2](../images/q0197/q0197_p259_02.png)

[198] Source: 04_BUNDLE 32_paper_8.pdf | Q#9 (ID: 6406531425043)

Question 9 : 6406531425043
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1.32 to 1.40

![image q0198 #1](../images/q0198/q0198_p259_01.png)

<!-- page 260 -->

![image q0198 #2](../images/q0198/q0198_p260_02.png)

[199] Source: 04_BUNDLE 32_paper_8.pdf | Q#10 (ID: 6406531425044)

Question 10 : 6406531425044
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0199 #1](../images/q0199/q0199_p260_01.png)

![image q0199 #2](../images/q0199/q0199_p260_02.png)

[200] Source: 04_BUNDLE 32_paper_8.pdf | Q#11 (ID: 6406531425045)

Question 11 : 6406531425045
Total Mark : 2.00 | Type : SA

<!-- page 261 -->

Answer (Numeric):
Answer
Accepted Answer : 512

![image q0200 #1](../images/q0200/q0200_p261_01.png)

![image q0200 #2](../images/q0200/q0200_p261_02.png)

[201] Source: 04_BUNDLE 32_paper_8.pdf | Q#12 (ID: 6406531425046)

Question 12 : 6406531425046
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 12288

<!-- page 262 -->

![image q0201 #1](../images/q0201/q0201_p262_01.png)

![image q0201 #2](../images/q0201/q0201_p262_02.png)

[202] Source: 04_BUNDLE 32_paper_8.pdf | Q#13 (ID: 6406531425047)

Question 13 : 6406531425047
Total Mark : 1.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 33088

<!-- page 263 -->

![image q0202 #1](../images/q0202/q0202_p263_01.png)

![image q0202 #2](../images/q0202/q0202_p263_02.png)

[203] Source: 04_BUNDLE 32_paper_8.pdf | Q#15 (ID: 6406531425049)

Question 15 : 6406531425049
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.62 to 0.72

<!-- page 264 -->

![image q0203 #1](../images/q0203/q0203_p264_01.png)

![image q0203 #2](../images/q0203/q0203_p264_02.png)

[204] Source: 04_BUNDLE 32_paper_8.pdf | Q#16 (ID: 6406531425050)

Question 16 : 6406531425050
Total Mark : 2.00 | Type : MCQ

The CBOW model is now used to generate a “sentence” or a string of words. First we pass the word “good” and retain
the word
with highest probability as the output, say word1, which is in turn passed as input to the model. If the model is run this
way for
exactly three time steps, what is the sentence that it outputs? Note that the sentence here is “word1 word2 word3”.
The CBOW model is now used to generate a “sentence” or a string of words. First we pass the word “good” and retain
the word
with highest probability as the output, say word1, which is in turn passed as input to the model. If the model is run this
way for
exactly three time steps, what is the sentence that it outputs? Note that the sentence here is “word1 word2 word3”.
OPTIONS :
bad ugly good
good bad ugly
bad bad bad
good good good
bad ugly bad

<!-- page 265 -->

![image q0204 #1](../images/q0204/q0204_p265_01.png)

![image q0204 #2](../images/q0204/q0204_p265_02.png)

[205] Source: 04_BUNDLE 32_paper_8.pdf | Q#18 (ID: 6406531425052)

Question 18 : 6406531425052
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0205 #1](../images/q0205/q0205_p265_01.png)

[206] Source: 04_BUNDLE 32_paper_8.pdf | Q#19 (ID: 6406531425053)

Question 19 : 6406531425053
Total Mark : 1.00 | Type : SA
Answer (Numeric):

<!-- page 266 -->

Answer
Accepted Answer : 0.25

![image q0206 #1](../images/q0206/q0206_p266_01.png)

[207] Source: 04_BUNDLE 32_paper_8.pdf | Q#20 (ID: 6406531425054)

Question 20 : 6406531425054
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer

Accepted Answer : 0.5

![image q0207 #1](../images/q0207/q0207_p266_01.png)

[208] Source: 04_BUNDLE 32_paper_8.pdf | Q#21 (ID: 6406531425055)

Question 21 : 6406531425055
Total Mark : 1.00 | Type : SA
Answer (Numeric):

<!-- page 267 -->

Answer
Accepted Answer : 1

![image q0208 #1](../images/q0208/q0208_p267_01.png)

![image q0208 #2](../images/q0208/q0208_p267_02.png)

[209] Source: 04_BUNDLE 32_paper_8.pdf | Q#22 (ID: 6406531425056)

Question 22 : 6406531425056
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.125

![image q0209 #1](../images/q0209/q0209_p267_01.png)

![image q0209 #2](../images/q0209/q0209_p267_02.png)

[210] Source: 04_BUNDLE 32_paper_8.pdf | Q#23 (ID: 6406531425057)

<!-- page 268 -->

Question 23 : 6406531425057
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0210 #1](../images/q0210/q0210_p268_01.png)

![image q0210 #2](../images/q0210/q0210_p268_02.png)

[211] Source: 04_BUNDLE 32_paper_8.pdf | Q#24 (ID: 6406531425058)

Question 24 : 6406531425058
Total Mark : 2.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 2

![image q0211 #1](../images/q0211/q0211_p268_01.png)

![image q0211 #2](../images/q0211/q0211_p268_02.png)

<!-- page 269 -->

[212] Source: 04_BUNDLE 32_paper_8.pdf | Q#25 (ID: 6406531425059)

Question 25 : 6406531425059
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1

![image q0212 #1](../images/q0212/q0212_p269_01.png)

[213] Source: 05_BUNDLE 27_paper_1.pdf | Q#1 (ID: 6406531249878)

Question 1 : 6406531249878
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE
WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY
YOU)
OPTIONS :
YES
NO

[214] Source: 05_BUNDLE 27_paper_1.pdf | Q#8 (ID: 6406531249885)

Question 8 : 6406531249885
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[215] Source: 05_BUNDLE 27_paper_1.pdf | Q#12 (ID: 6406531249889)

Question 12 : 6406531249889
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the WQ matrix?
OPTIONS :
32 × 4
32 × 32
4 × 4
32 × 8
5 × 5

![image q0215 #1](../images/q0215/q0215_p269_01.png)

[216] Source: 05_BUNDLE 27_paper_1.pdf | Q#14 (ID: 6406531249891)

<!-- page 270 -->

Question 14 : 6406531249891
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 32

![image q0216 #1](../images/q0216/q0216_p270_01.png)

[217] Source: 05_BUNDLE 27_paper_1.pdf | Q#15 (ID: 6406531249892)

Question 15 : 6406531249892
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0217 #1](../images/q0217/q0217_p270_01.png)

[218] Source: 05_BUNDLE 27_paper_1.pdf | Q#16 (ID: 6406531249893)

Question 16 : 6406531249893
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 4

<!-- page 271 -->

![image q0218 #1](../images/q0218/q0218_p271_01.png)

![image q0218 #2](../images/q0218/q0218_p271_02.png)


<!-- figure: image #63, PDF page 271, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #63, PDF page 271)</b></summary>

Consider the network given below with one hidden layer. Note that unlike a typical fully connected layer, the first neuron in the input is connected to only the first neuron in the hidden layer:

```mermaid
flowchart LR
    X1((x₁)) -->|w₁| H1((ReLU))
    X2((x₂)) -->|w₂| H1
    X2 -->|w₃| H2((ReLU))
    H1 -->|w₄| Y((ReLU))
    H2 -->|w₅| Y
    Y -->|y| Out(( ))
    style Out fill:none,stroke:none
```

$x_1$ and $x_2$ correspond to input neurons. The other three neurons are ReLU neurons. Ignore the biases. Given the following information:

- $w_1 = 2, w_2 = -1, w_3 = -5, w_4 = 2, w_5 = 3$
- $x_1 = 2, x_2 = 1$

In the backward pass, find the value of $\frac{\partial y}{\partial w_1}$ evaluated at the given configuration.

</details>

<!-- duplicate/continuation: image #64 (PDF page 271) -> image #63 -->
> _Image #64 (PDF page 271): Top portion of Page 63 (architecture & numerical configuration). — same figure as image #63 above._

<!-- duplicate/continuation: image #65 (PDF page 272) -> image #63 -->
> _Image #65 (PDF page 272): Bottom portion of Page 63 ($\frac{\partial y}{\partial w_1}$ question). — same figure as image #63 above._

[219] Source: 05_BUNDLE 27_paper_1.pdf | Q#17 (ID: 6406531249894)

Question 17 : 6406531249894
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 4

![image q0219 #1](../images/q0219/q0219_p271_01.png)

<!-- page 272 -->

![image q0219 #2](../images/q0219/q0219_p272_02.png)

[220] Source: 05_BUNDLE 27_paper_1.pdf | Q#18 (ID: 6406531249895)

Question 18 : 6406531249895
Total Mark : 1.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 0

![image q0220 #1](../images/q0220/q0220_p272_01.png)

![image q0220 #2](../images/q0220/q0220_p272_02.png)

[221] Source: 05_BUNDLE 27_paper_1.pdf | Q#19 (ID: 6406531249896)

Question 19 : 6406531249896
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0221 #1](../images/q0221/q0221_p272_01.png)

[222] Source: 05_BUNDLE 27_paper_1.pdf | Q#20 (ID: 6406531249897)

<!-- page 273 -->

Question 20 : 6406531249897
Total Mark : 1.00 | Type : MCQ
What is M12?
OPTIONS :

![image q0222 #1](../images/q0222/q0222_p273_01.png)


<!-- figure: image #67, PDF page 273, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #67, PDF page 273)</b></summary>

Consider a sigmoid neuron with three inputs and weight vector $w = (1, 2, -2)$. Ignore the bias. Among all inputs with unit norm, let $x^* = (a, b, c)$ be the unit-norm vector that maximizes the neuron's output. use L2 norm. Enter your answer correct to two decimal places for all three given sub-questions.

</details>

[223] Source: 05_BUNDLE 27_paper_1.pdf | Q#21 (ID: 6406531249898)

Question 21 : 6406531249898
Total Mark : 1.00 | Type : MCQ
What is M33?
OPTIONS :

![image q0223 #1](../images/q0223/q0223_p273_01.png)

[224] Source: 05_BUNDLE 27_paper_1.pdf | Q#23 (ID: 6406531249900)

Question 23 : 6406531249900
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0224 #1](../images/q0224/q0224_p273_01.png)

[225] Source: 05_BUNDLE 27_paper_1.pdf | Q#24 (ID: 6406531249901)

Question 24 : 6406531249901
Total Mark : 1.00 | Type : SA
Find a.
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.36

![image q0225 #1](../images/q0225/q0225_p273_01.png)

<!-- page 274 -->

[226] Source: 05_BUNDLE 27_paper_1.pdf | Q#25 (ID: 6406531249902)

Question 25 : 6406531249902
Total Mark : 1.00 | Type : SA
Find b.
Answer (Numeric):
Answer
Accepted Answer : 0.64 to 0.70

![image q0226 #1](../images/q0226/q0226_p274_01.png)

[227] Source: 05_BUNDLE 27_paper_1.pdf | Q#26 (ID: 6406531249903)

Question 26 : 6406531249903
Total Mark : 1.00 | Type : SA
Find c.
Answer (Numeric):
Answer

Accepted Answer : -0.70 to -0.64

![image q0227 #1](../images/q0227/q0227_p274_01.png)

[228] Source: 05_BUNDLE 27_paper_1.pdf | Q#27 (ID: 6406531249904)

Question 27 : 6406531249904
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 275 -->

![image q0228 #1](../images/q0228/q0228_p275_01.png)

![image q0228 #2](../images/q0228/q0228_p275_02.png)


<!-- figure: image #68, PDF page 275, match=page-order 0.042 -->
<details open>
<summary><b>OCR of the figure image (image #68, PDF page 275)</b></summary>

Consider the CBOW model for learning word embeddings with embedding dimension two. The window size is one, that is, we only use the previous word as the context to predict the current word. The vocabulary is made up of the words $\{\text{"one"}, \text{"two"}, \text{"three"}, \text{"four"}\}$. At some point during training, the word and context matrices are given below. The first column in each matrix corresponds to the embedding for "one", the second column is for "two" and so on:

$$W_{\text{word}} = \begin{bmatrix} 1 & 1 & 1 & 1 \\ -1 & 1 & 2 & -2 \end{bmatrix}, \quad W_{\text{context}} = \begin{bmatrix} 0 & 1 & 0 & 1 \\ -1 & 0 & 1 & 1 \end{bmatrix}$$

The sample that has come up now during training is "two three". Note that "three" is to be considered as the true label here. Enter your answer correct to two places after the decimal for both sub-questions.

Using the given sample, perform one update of gradient descent using $\eta = 1$ for the word embedding corresponding to "three". If the updated word embedding of "three" is the vector $(a, b)$, enter $b - a$ as the answer. Note that we are interested in the word embedding of "three" and not its context embedding.

</details>

<!-- duplicate/continuation: image #78 (PDF page 288) -> image #68 -->
> _Image #78 (PDF page 288): Top portion of Page 68 (CBOW setup and matrices). — same figure as image #68 above._

<!-- duplicate/continuation: image #79 (PDF page 289) -> image #68 -->
> _Image #79 (PDF page 289): Bottom portion of Page 68 (gradient descent update question). — same figure as image #68 above._

<!-- duplicate/continuation: image #81 (PDF page 297) -> image #68 -->
> _Image #81 (PDF page 297): Exact duplicate of Page 68. — same figure as image #68 above._

<!-- duplicate/continuation: image #89 (PDF page 306) -> image #68 -->
> _Image #89 (PDF page 306): Exact duplicate of Page 68. — same figure as image #68 above._

[229] Source: 05_BUNDLE 27_paper_1.pdf | Q#28 (ID: 6406531249905)

Question 28 : 6406531249905
Total Mark : 2.00 | Type : SA
Find the probability of predicting “three” given “two” as context.
Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

<!-- page 276 -->

![image q0229 #1](../images/q0229/q0229_p276_01.png)

![image q0229 #2](../images/q0229/q0229_p276_02.png)

[230] Source: 05_BUNDLE 27_paper_1.pdf | Q#29 (ID: 6406531249906)

Question 29 : 6406531249906
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

<!-- page 277 -->

![image q0230 #1](../images/q0230/q0230_p277_01.png)

![image q0230 #2](../images/q0230/q0230_p277_02.png)

[231] Source: 05_BUNDLE 27_paper_1.pdf | Q#30 (ID: 6406531249907)

Question 30 : 6406531249907
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 278 -->

![image q0231 #1](../images/q0231/q0231_p278_01.png)


<!-- figure: image #69, PDF page 278, match=page-order 0.062 -->
<details open>
<summary><b>OCR of the figure image (image #69, PDF page 278)</b></summary>

Consider an RNN employing the following formulae to compute the state vector and output at time step $t$:

$$s_t = \sigma(U x_t + W s_{t-1} + b)$$
$$\hat{y}_t = O(V s_t + c)$$

Here, $\sigma$ and $O$ denote the sigmoid and softmax functions, respectively.
Assume that $s_t \in \mathbb{R}^2, \hat{y}_t \in \mathbb{R}^5$ and $x_t \in \mathbb{R}^6$

</details>

<!-- duplicate/continuation: image #70 (PDF page 279) -> image #69 -->
> _Image #70 (PDF page 279): Exact duplicate of Page 69. — same figure as image #69 above._

<!-- duplicate/continuation: image #83 (PDF page 299) -> image #69 -->
> _Image #83 (PDF page 299): Exact duplicate of Page 69. — same figure as image #69 above._

[232] Source: 05_BUNDLE 27_paper_1.pdf | Q#33 (ID: 6406531249910)

Question 33 : 6406531249910
Total Mark : 2.00 | Type : MCQ
The parameters associated with the fully connected layers, namely “FC- 1” and “Output”, represent what percentage
of the total
number of parameters in the network? Ignore biases.
OPTIONS :
85%
70%
20%
50%

![image q0232 #1](../images/q0232/q0232_p278_01.png)

[233] Source: 05_BUNDLE 27_paper_1.pdf | Q#34 (ID: 6406531249911)

Question 34 : 6406531249911
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 279 -->

![image q0233 #1](../images/q0233/q0233_p279_01.png)

[234] Source: 05_BUNDLE 27_paper_1.pdf | Q#35 (ID: 6406531249912)

Question 35 : 6406531249912
Total Mark : 2.00 | Type : SA
With a total of 7 time steps (T = 7), what is the total count of parameters (including bias) within the network?
Answer (Numeric):
Answer
Accepted Answer : 33

![image q0234 #1](../images/q0234/q0234_p279_01.png)

[235] Source: 05_BUNDLE 27_paper_1.pdf | Q#36 (ID: 6406531249913)

Question 36 : 6406531249913
Total Mark : 2.00 | Type : MCQ

OPTIONS :

![image q0235 #1](../images/q0235/q0235_p279_01.png)

[236] Source: 05_BUNDLE 27_paper_1.pdf | Q#37 (ID: 6406531249914)

Question 37 : 6406531249914
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 16 to 16.2

<!-- page 280 -->

![image q0236 #1](../images/q0236/q0236_p280_01.png)

![image q0236 #2](../images/q0236/q0236_p280_02.png)


<!-- figure: image #71, PDF page 280, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #71, PDF page 280)</b></summary>

If all the parameters (including the bias) in the network are initialized to zero, what will be the predicted $\hat{y}_2$ at time step 2 (assuming indices start at 1) for the input $[0, 0, 1, 0, 0, 0]^T$?

If all the parameters (including bias) in the network are initialized to zero, what will be the total loss after 10 time steps (assume that indices start with 1) for the input $[0, 0, 1, 0, 0, 0]^T$? The ground truth ($y \in \mathbb{R}^5$) for each time step is given by the following sequence $[y_0, y_4, y_1, y_2, y_3, y_4, y_4, y_4, y_2, y_3]$. Assume the loss to be cross-entropy at each time step. (Use natural log and enter the answer correct up to two decimal places.) Each $y$ is one-hot vector (i.e $y_0$ means $y = [1, 0, 0, 0, 0]^T$, $y_4$ means $y = [0, 0, 0, 0, 1]^T$ and so on).

</details>

<!-- duplicate/continuation: image #72 (PDF page 280) -> image #71 -->
> _Image #72 (PDF page 280): Top portion of Page 71 ($\hat{y}_2$ question). — same figure as image #71 above._

<!-- duplicate/continuation: image #73 (PDF page 281) -> image #71 -->
> _Image #73 (PDF page 281): Bottom portion of Page 71 (total loss after 10 time steps question). — same figure as image #71 above._

<!-- duplicate/continuation: image #85 (PDF page 300) -> image #72 -->
> _Image #85 (PDF page 300): Exact duplicate of Page 72. — same figure as image #72 above._

<!-- duplicate/continuation: image #86 (PDF page 301) -> image #73 -->
> _Image #86 (PDF page 301): Exact duplicate of Page 73. — same figure as image #73 above._

<!-- duplicate/continuation: image #97 (PDF page 352) -> image #72 -->
> _Image #97 (PDF page 352): Exact duplicate of Page 72. — same figure as image #72 above._

[237] Source: 05_BUNDLE 27_paper_1.pdf | Q#38 (ID: 6406531249915)

Question 38 : 6406531249915
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0237 #1](../images/q0237/q0237_p280_01.png)

<!-- page 281 -->

![image q0237 #2](../images/q0237/q0237_p281_02.png)


<!-- figure: image #74, PDF page 281, match=page-order 0.064 -->
<details open>
<summary><b>OCR of the figure image (image #74, PDF page 281)</b></summary>

Consider optimizing a function $f(x, y) = bx^2 + y^2$ with $b = 0.1$ using gradient descent. Starting with $(x_0, y_0) = (-0.5, 0.5)$, three separate runs of gradient descent are done with three distinct learning rates, $\eta_1, \eta_2, \eta_3$. The algorithm is run for seven iterations in each case. The contours of the objective function along with the individual iterates are shown below. Assume that the images are drawn to scale:

*(Three contour plots of $f(x,y) = 0.1x^2 + y^2$: $\eta_1$ shows large vertical oscillations crossing $y=0$; $\eta_2$ shows slow, monotonic curved steps in the second quadrant; $\eta_3$ jumps directly to $y=0$ on the first step and then steps horizontally toward the origin.)*

### Animated Graph: Gradient Descent on $f(x,y) = 0.1x^2 + y^2$ for $\eta_1, \eta_2, \eta_3$

<div id="anim-p74" style="border:1px solid #ccc; padding:10px; border-radius:8px; max-width:680px; background:#fff;">
  <canvas id="canvas-p74" width="660" height="230" style="width:100%; height:auto;"></canvas>
  <div style="margin-top:6px; font-family:sans-serif; font-size:13px;">
    <button onclick="resetP74()">Replay 7 Iterations</button>
    <span id="info-p74" style="margin-left:10px;"></span>
  </div>
</div>
<script>
(function(){
  const canvas = document.getElementById('canvas-p74');
  const ctx = canvas.getContext('2d');
  const info = document.getElementById('info-p74');
  const etas = [
    { label: 'η₁ (oscillating, η=0.9)', eta: 0.9, ox: 110 },
    { label: 'η₂ (small, η=0.1)', eta: 0.1, ox: 330 },
    { label: 'η₃ (exact y-step, η=0.5)', eta: 0.5, ox: 550 }
  ];
  const traj = etas.map(e => {
    let x = -0.5, y = 0.5, pts = [[x, y]];
    for(let k=0; k<7; k++){
      x = x - e.eta * 0.2 * x;
      y = y - e.eta * 2.0 * y;
      pts.push([x, y]);
    }
    return pts;
  });
  let frame = 0;
  window.resetP74 = function(){ frame = 0; };

  function draw(){
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    const curStep = Math.min(7, Math.floor(frame / 25));
    const subProg = (frame % 25) / 25;

    etas.forEach((e, idx) => {
      const cx = e.ox, cy = 120, sc = 130;
      ctx.strokeStyle = '#333'; ctx.lineWidth = 1;
      ctx.strokeRect(cx - 95, cy - 85, 190, 170);
      ctx.fillStyle = '#111'; ctx.font = 'bold 11px sans-serif';
      ctx.fillText(e.label, cx - 75, 24);

      // Contours 0.1x^2 + y^2 = c
      ctx.strokeStyle = '#bbb'; ctx.lineWidth = 0.8;
      [0.01, 0.03, 0.07, 0.14, 0.24].forEach(c => {
        ctx.beginPath();
        ctx.ellipse(cx, cy, Math.min(90, Math.sqrt(c/0.1)*sc), Math.sqrt(c)*sc, 0, 0, Math.PI*2);
        ctx.stroke();
      });
      // Axes
      ctx.strokeStyle = '#999'; ctx.setLineDash([2,2]);
      ctx.beginPath(); ctx.moveTo(cx-95, cy); ctx.lineTo(cx+95, cy); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(cx, cy-85); ctx.lineTo(cx, cy+85); ctx.stroke();
      ctx.setLineDash([]);

      const pts = traj[idx];
      ctx.strokeStyle = '#2a7ae2'; ctx.lineWidth = 1.5;
      for(let k=0; k < curStep; k++){
        ctx.beginPath();
        ctx.moveTo(cx + pts[k][0]*sc, cy - pts[k][1]*sc);
        ctx.lineTo(cx + pts[k+1][0]*sc, cy - pts[k+1][1]*sc);
        ctx.stroke();
      }
      if(curStep < 7){
        const p0 = pts[curStep], p1 = pts[curStep+1];
        const px = p0[0] + (p1[0]-p0[0])*subProg;
        const py = p0[1] + (p1[1]-p0[1])*subProg;
        ctx.beginPath();
        ctx.moveTo(cx + p0[0]*sc, cy - p0[1]*sc);
        ctx.lineTo(cx + px*sc, cy - py*sc);
        ctx.stroke();
      }
      ctx.fillStyle = '#1d5bbf';
      for(let k=0; k <= curStep; k++){
        ctx.beginPath(); ctx.arc(cx + pts[k][0]*sc, cy - pts[k][1]*sc, 2.8, 0, Math.PI*2); ctx.fill();
      }
    });
    info.textContent = `Iteration: ${curStep}/7`;
    if(frame < 7 * 25) frame++;
    requestAnimationFrame(draw);
  }
  requestAnimationFrame(draw);
})();
</script>

</details>

<!-- duplicate/continuation: image #87 (PDF page 301) -> image #74 -->
> _Image #87 (PDF page 301): Exact duplicate of Page 74. — same figure as image #74 above._

[238] Source: 05_BUNDLE 27_paper_1.pdf | Q#39 (ID: 6406531249916)

Question 39 : 6406531249916
Total Mark : 2.00 | Type : MCQ
Which of these is the correct ordering among the learning rates?
OPTIONS :

![image q0238 #1](../images/q0238/q0238_p281_01.png)

[239] Source: 05_BUNDLE 27_paper_1.pdf | Q#40 (ID: 6406531249917)

Question 40 : 6406531249917
Total Mark : 2.00 | Type : MCQ
OPTIONS :
0.5
0.9

0.1
1

<!-- page 282 -->

![image q0239 #1](../images/q0239/q0239_p282_01.png)


<!-- figure: image #75, PDF page 282, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #75, PDF page 282)</b></summary>

Starting with $(x_0, y_0) = (1, 1)$, run 5 iterations of gradient descent with $\eta = \eta_3$ (as identified in the previous question). Enter the value of $x_5$ correct to two places after the decimal. Note that you will obtain the iterates, $(x_1, y_1), \cdots, (x_5, y_5)$, in this process.

</details>

<!-- duplicate/continuation: image #88 (PDF page 302) -> image #75 -->
> _Image #88 (PDF page 302): Exact duplicate of Page 75. — same figure as image #75 above._

[240] Source: 05_BUNDLE 27_paper_1.pdf | Q#41 (ID: 6406531249918)

Question 41 : 6406531249918
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.54 to 0.64

![image q0240 #1](../images/q0240/q0240_p282_01.png)

[241] Source: 05_BUNDLE 27_paper_2.pdf | Q#1 (ID: 6406531249404)

Question 1 : 6406531249404
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR
THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS
CHECK THE SECTION AT THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[242] Source: 05_BUNDLE 27_paper_2.pdf | Q#8 (ID: 6406531249411)

<!-- page 283 -->

Question 8 : 6406531249411
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0242 #1](../images/q0242/q0242_p283_01.png)

[243] Source: 05_BUNDLE 27_paper_2.pdf | Q#12 (ID: 6406531249415)

Question 12 :
6406531249415
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the WQ matrix?
OPTIONS :
32 × 4
32 × 32
4 × 4
32 × 8
5 × 5

[244] Source: 05_BUNDLE 27_paper_2.pdf | Q#14 (ID: 6406531249417)

Question 14 :
6406531249417
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 32

![image q0244 #1](../images/q0244/q0244_p283_01.png)

<!-- page 284 -->

![image q0244 #2](../images/q0244/q0244_p284_02.png)

[245] Source: 05_BUNDLE 27_paper_2.pdf | Q#15 (ID: 6406531249418)

Question 15 : 6406531249418
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0245 #1](../images/q0245/q0245_p284_01.png)

![image q0245 #2](../images/q0245/q0245_p284_02.png)

[246] Source: 05_BUNDLE 27_paper_2.pdf | Q#16 (ID: 6406531249419)

<!-- page 285 -->

Question 16 :
6406531249419
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 4

![image q0246 #1](../images/q0246/q0246_p285_01.png)


<!-- figure: image #77, PDF page 285, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #77, PDF page 285)</b></summary>

In the backward pass, find the value of $\frac{\partial y}{\partial w_3}$ evaluated at the given configuration.

</details>

[247] Source: 05_BUNDLE 27_paper_2.pdf | Q#17 (ID: 6406531249420)

Question 17 :
6406531249420
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 4

![image q0247 #1](../images/q0247/q0247_p285_01.png)

[248] Source: 05_BUNDLE 27_paper_2.pdf | Q#18 (ID: 6406531249421)

Question 18 :
6406531249421
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0

![image q0248 #1](../images/q0248/q0248_p285_01.png)

![image q0248 #2](../images/q0248/q0248_p285_02.png)

[249] Source: 05_BUNDLE 27_paper_2.pdf | Q#19 (ID: 6406531249422)

Question 19 : 6406531249422
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 286 -->

![image q0249 #1](../images/q0249/q0249_p286_01.png)

![image q0249 #2](../images/q0249/q0249_p286_02.png)

[250] Source: 05_BUNDLE 27_paper_2.pdf | Q#20 (ID: 6406531249423)

Question 20 :
6406531249423
Total Mark : 1.00 | Type : MCQ
What is M12?
OPTIONS :

![image q0250 #1](../images/q0250/q0250_p286_01.png)

![image q0250 #2](../images/q0250/q0250_p286_02.png)

[251] Source: 05_BUNDLE 27_paper_2.pdf | Q#21 (ID: 6406531249424)

Question 21 :
6406531249424
Total Mark : 1.00 | Type : MCQ
What is M33?
OPTIONS :

[252] Source: 05_BUNDLE 27_paper_2.pdf | Q#23 (ID: 6406531249426)

Question 23 : 6406531249426
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 287 -->

![image q0252 #1](../images/q0252/q0252_p287_01.png)

[253] Source: 05_BUNDLE 27_paper_2.pdf | Q#24 (ID: 6406531249427)

Question 24 :
6406531249427
Total Mark : 1.00 | Type : SA
Find a.
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.36

![image q0253 #1](../images/q0253/q0253_p287_01.png)

[254] Source: 05_BUNDLE 27_paper_2.pdf | Q#25 (ID: 6406531249428)

Question 25 :
6406531249428
Total Mark : 1.00 | Type : SA
Find b.
Answer (Numeric):

Answer
Accepted Answer : 0.64 to 0.70

![image q0254 #1](../images/q0254/q0254_p287_01.png)

[255] Source: 05_BUNDLE 27_paper_2.pdf | Q#26 (ID: 6406531249429)

Question 26 :
6406531249429
Total Mark : 1.00 | Type : SA
Find c.
Answer (Numeric):
Answer
Accepted Answer : -0.70 to -0.64

<!-- page 288 -->

![image q0255 #1](../images/q0255/q0255_p288_01.png)

[256] Source: 05_BUNDLE 27_paper_2.pdf | Q#27 (ID: 6406531249430)

Question 27 : 6406531249430
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0256 #1](../images/q0256/q0256_p288_01.png)

[257] Source: 05_BUNDLE 27_paper_2.pdf | Q#28 (ID: 6406531249431)

Question 28 :
6406531249431
Total Mark : 2.00 | Type : SA
Find the probability of predicting “three” given “two” as context.
Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

<!-- page 289 -->

![image q0257 #1](../images/q0257/q0257_p289_01.png)

[258] Source: 05_BUNDLE 27_paper_2.pdf | Q#29 (ID: 6406531249432)

Question 29 :
6406531249432
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

![image q0258 #1](../images/q0258/q0258_p289_01.png)

[259] Source: 05_BUNDLE 27_paper_2.pdf | Q#30 (ID: 6406531249433)

Question 30 : 6406531249433
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 290 -->

![image q0259 #1](../images/q0259/q0259_p290_01.png)

[260] Source: 05_BUNDLE 27_paper_2.pdf | Q#33 (ID: 6406531249436)

Question 33 :
6406531249436
Total Mark : 2.00 | Type : MCQ
The parameters associated with the fully connected layers, namely “FC- 1” and
“Output”, represent what percentage of the total number of parameters in the
network? Ignore biases.
OPTIONS :
85%
70%

20%
50%

[261] Source: 05_BUNDLE 27_paper_2.pdf | Q#34 (ID: 6406531249437)

Question 34 : 6406531249437
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0261 #1](../images/q0261/q0261_p290_01.png)

[262] Source: 05_BUNDLE 27_paper_2.pdf | Q#35 (ID: 6406531249438)

Question 35 :
6406531249438
Total Mark : 2.00 | Type : SA
With a total of 7 time steps (T = 7), what is the total count of parameters

<!-- page 291 -->

(including bias) within the network?
Answer (Numeric):
Answer
Accepted Answer : 33

![image q0262 #1](../images/q0262/q0262_p291_01.png)

[263] Source: 05_BUNDLE 27_paper_2.pdf | Q#36 (ID: 6406531249439)

Question 36 :
6406531249439
Total Mark : 2.00 | Type : MCQ
OPTIONS :

![image q0263 #1](../images/q0263/q0263_p291_01.png)

[264] Source: 05_BUNDLE 27_paper_2.pdf | Q#37 (ID: 6406531249440)

Question 37 :
6406531249440
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 16 to 16.2

![image q0264 #1](../images/q0264/q0264_p291_01.png)

[265] Source: 05_BUNDLE 27_paper_2.pdf | Q#38 (ID: 6406531249441)

<!-- page 292 -->

Question 38 : 6406531249441
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0265 #1](../images/q0265/q0265_p292_01.png)

[266] Source: 05_BUNDLE 27_paper_2.pdf | Q#39 (ID: 6406531249442)

Question 39 :
6406531249442
Total Mark : 2.00 | Type : MCQ
Which of these is the correct ordering among the learning rates?
OPTIONS :

![image q0266 #1](../images/q0266/q0266_p292_01.png)

[267] Source: 05_BUNDLE 27_paper_2.pdf | Q#40 (ID: 6406531249443)

Question 40 :
6406531249443
Total Mark : 2.00 | Type : MCQ
OPTIONS :

<!-- page 293 -->

0.5
0.9
0.1
1

![image q0267 #1](../images/q0267/q0267_p293_01.png)

[268] Source: 05_BUNDLE 27_paper_2.pdf | Q#41 (ID: 6406531249444)

Question 41 :
6406531249444
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer

Accepted Answer : 0.54 to 0.64

![image q0268 #1](../images/q0268/q0268_p293_01.png)

[269] Source: 05_BUNDLE 27_paper_3.pdf | Q#1 (ID: 6406531246553)

Question 1 : 6406531246553
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR
THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS
CHECK THE SECTION AT THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

<!-- page 294 -->

[270] Source: 05_BUNDLE 27_paper_3.pdf | Q#5 (ID: 6406531246557)

Question 5 : 6406531246557
Total Mark : 3.00 | Type : MSQ
Consider the following plot of error versus model complexity. Models of varying
complexity are evaluated on the same training and test datasets. Model
complexity increases from left to right:

Consider the following plot of error versus model complexity. Models of varying
complexity are evaluated on the same training and test datasets. Model
complexity increases from left to right:
Select all true options.
OPTIONS :
(1) corresponds to the test error.
(2) corresponds to the training error.
(3) corresponds to a model with high bias and low variance.
(1) corresponds to the training error.
(2) corresponds to the test error.
(3) corresponds to a model with low bias and high variance.

[271] Source: 05_BUNDLE 27_paper_3.pdf | Q#8 (ID: 6406531246560)

Question 8 : 6406531246560
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[272] Source: 05_BUNDLE 27_paper_3.pdf | Q#12 (ID: 6406531246564)

Question 12 :
6406531246564
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the WQ matrix?
OPTIONS :
32 × 4
32 × 32
4 × 4
32 × 8

5 × 5

[273] Source: 05_BUNDLE 27_paper_3.pdf | Q#14 (ID: 6406531246566)

Question 14 :
6406531246566
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 32

![image q0273 #1](../images/q0273/q0273_p294_01.png)

[274] Source: 05_BUNDLE 27_paper_3.pdf | Q#15 (ID: 6406531246567)

<!-- page 295 -->

Question 15 : 6406531246567
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0274 #1](../images/q0274/q0274_p295_01.png)

[275] Source: 05_BUNDLE 27_paper_3.pdf | Q#17 (ID: 6406531246569)

Question 17 :
6406531246569
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0

![image q0275 #1](../images/q0275/q0275_p295_01.png)

[276] Source: 05_BUNDLE 27_paper_3.pdf | Q#18 (ID: 6406531246570)

Question 18 :
6406531246570
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 6

![image q0276 #1](../images/q0276/q0276_p295_01.png)

[277] Source: 05_BUNDLE 27_paper_3.pdf | Q#19 (ID: 6406531246571)

<!-- page 296 -->

Question 19 : 6406531246571
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0277 #1](../images/q0277/q0277_p296_01.png)

[278] Source: 05_BUNDLE 27_paper_3.pdf | Q#20 (ID: 6406531246572)

Question 20 :
6406531246572
Total Mark : 1.00 | Type : MCQ
OPTIONS :

[279] Source: 05_BUNDLE 27_paper_3.pdf | Q#21 (ID: 6406531246573)

Question 21 :
6406531246573
Total Mark : 1.00 | Type : MCQ
OPTIONS :

[280] Source: 05_BUNDLE 27_paper_3.pdf | Q#23 (ID: 6406531246575)

Question 23 : 6406531246575
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0280 #1](../images/q0280/q0280_p296_01.png)

[281] Source: 05_BUNDLE 27_paper_3.pdf | Q#24 (ID: 6406531246576)

Question 24 :
6406531246576
Total Mark : 1.00 | Type : SA
Find a.
Answer (Numeric):
Answer

Accepted Answer : -0.70 to -0.64

![image q0281 #1](../images/q0281/q0281_p296_01.png)

[282] Source: 05_BUNDLE 27_paper_3.pdf | Q#25 (ID: 6406531246577)

Question 25 :
6406531246577
Total Mark : 1.00 | Type : SA
Find b.
Answer (Numeric):

<!-- page 297 -->

Answer
Accepted Answer : 0.64 to 0.70

[283] Source: 05_BUNDLE 27_paper_3.pdf | Q#26 (ID: 6406531246578)

Question 26 :
6406531246578
Total Mark : 1.00 | Type : SA
Find c.
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.36

[284] Source: 05_BUNDLE 27_paper_3.pdf | Q#27 (ID: 6406531246579)

Question 27 : 6406531246579
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[285] Source: 05_BUNDLE 27_paper_3.pdf | Q#28 (ID: 6406531246580)

Question 28 :
6406531246580
Total Mark : 2.00 | Type : SA
Find the probability of predicting “three” given “two” as context.
Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

![image q0285 #1](../images/q0285/q0285_p297_01.png)

![image q0285 #2](../images/q0285/q0285_p297_02.png)

<!-- page 298 -->

[286] Source: 05_BUNDLE 27_paper_3.pdf | Q#29 (ID: 6406531246581)

Question 29 :
6406531246581
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

![image q0286 #1](../images/q0286/q0286_p298_01.png)

![image q0286 #2](../images/q0286/q0286_p298_02.png)

[287] Source: 05_BUNDLE 27_paper_3.pdf | Q#30 (ID: 6406531246582)

Question 30 : 6406531246582
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 299 -->

![image q0287 #1](../images/q0287/q0287_p299_01.png)


<!-- figure: image #82, PDF page 299, match=page-order 0.053 -->
<details open>
<summary><b>OCR of the figure image (image #82, PDF page 299)</b></summary>

For a multi-class classification problem with five classes, consider the following CNN architecture:

| Layer | Specs | Volume |
| :--- | :--- | :--- |
| Input | NA | $64 \times 64 \times 3$ |
| Convolution-1 | $F = 3, S = 1, P = 1, K = 6$ | $V_1$ |
| MaxPooling-1 | $F = 2, S = 2, P = 0$ | $V_2$ |
| Convolution-2 | $F = 3, S = 1, P = 1, K = 12$ | $V_3$ |
| MaxPooling-2 | $F = 2, S = 2, P = 0$ | $V_4$ |
| Convolution-3 | $F = 1, S = 1, P = 0, K = 8$ | $V_5$ |
| FC-1 | $20$ | NA |
| Output | $5$ | NA |

- The first column is the type of layer.
- The second column is the layer specification. If it is an FC layer, it is the number of neurons. If it is a convolution or pooling layer, it is the information pertaining to kernels. NA refers to "Not Applicable" wherever this information is not needed. In a convolutional/pooling layer, $K$ is the number of filters, $F$ is the spatial dimension of the filter, $P$ is the padding and $S$ is the stride.
- The third column corresponds to the activation volumes output by the non-FC layers. For example, the input layer passes on a volume of size $64 \times 64 \times 3$ to "Convolution-1", which outputs a volume of size $V_1$. Each volume is of the type $W \times H \times D$.

Note that $V_5$ is flattened before it is passed on to "FC-1". Output layer is also considered as an FC layer with a softmax activation function.

</details>

[288] Source: 05_BUNDLE 27_paper_3.pdf | Q#33 (ID: 6406531246585)

Question 33 :
6406531246585
Total Mark : 2.00 | Type : MCQ
The parameters associated with the fully connected layers, namely “FC- 1” and
“Output”, represent what percentage of the total number of parameters in the
network? The answer should be rounded off to the nearest integer. Ignore biases.

OPTIONS :
98%
85%
50%
10%

[289] Source: 05_BUNDLE 27_paper_3.pdf | Q#34 (ID: 6406531246586)

Question 34 : 6406531246586
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0289 #1](../images/q0289/q0289_p299_01.png)

[290] Source: 05_BUNDLE 27_paper_3.pdf | Q#35 (ID: 6406531246587)

Question 35 :
6406531246587
Total Mark : 2.00 | Type : SA
With a total of 7 time steps (T = 7), what is the total count of parameters
(including bias) within the network?

<!-- page 300 -->

Answer (Numeric):
Answer
Accepted Answer : 33

![image q0290 #1](../images/q0290/q0290_p300_01.png)

[291] Source: 05_BUNDLE 27_paper_3.pdf | Q#36 (ID: 6406531246588)

Question 36 :
6406531246588
Total Mark : 2.00 | Type : MCQ
OPTIONS :

![image q0291 #1](../images/q0291/q0291_p300_01.png)

[292] Source: 05_BUNDLE 27_paper_3.pdf | Q#37 (ID: 6406531246589)

Question 37 :
6406531246589
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 16 to 16.2

![image q0292 #1](../images/q0292/q0292_p300_01.png)

[293] Source: 05_BUNDLE 27_paper_3.pdf | Q#38 (ID: 6406531246590)

Question 38 : 6406531246590
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 301 -->

![image q0293 #1](../images/q0293/q0293_p301_01.png)

[294] Source: 05_BUNDLE 27_paper_3.pdf | Q#39 (ID: 6406531246591)

Question 39 :
6406531246591
Total Mark : 2.00 | Type : MCQ
Which of these is the correct ordering among the learning rates?
OPTIONS :

![image q0294 #1](../images/q0294/q0294_p301_01.png)

[295] Source: 05_BUNDLE 27_paper_3.pdf | Q#40 (ID: 6406531246592)

Question 40 :
6406531246592
Total Mark : 2.00 | Type : MCQ
OPTIONS :
0.5
0.9
0.1
1

<!-- page 302 -->

![image q0295 #1](../images/q0295/q0295_p302_01.png)

[296] Source: 05_BUNDLE 27_paper_3.pdf | Q#41 (ID: 6406531246593)

Question 41 :
6406531246593
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.54 to 0.64

![image q0296 #1](../images/q0296/q0296_p302_01.png)

[297] Source: 05_BUNDLE 27_paper_4.pdf | Q#1 (ID: 6406531246078)

Question 1 : 6406531246078
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR
THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS
CHECK THE SECTION AT THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[298] Source: 05_BUNDLE 27_paper_4.pdf | Q#5 (ID: 6406531246082)

Question 5 : 6406531246082
Total Mark : 3.00 | Type : MSQ
Consider the following plot of error versus model complexity. Models of varying
complexity are evaluated on the same training and test datasets. Model
complexity increases from left to right:

Consider the following plot of error versus model complexity. Models of varying
complexity are evaluated on the same training and test datasets. Model
complexity increases from left to right:
Select all true options.
OPTIONS :
(1) corresponds to the test error.

<!-- page 303 -->

(2) corresponds to the training error.
(3) corresponds to a model with high bias and low variance.
(1) corresponds to the training error.
(2) corresponds to the test error.
(3) corresponds to a model with low bias and high variance.

[299] Source: 05_BUNDLE 27_paper_4.pdf | Q#8 (ID: 6406531246085)

Question 8 : 6406531246085
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[300] Source: 05_BUNDLE 27_paper_4.pdf | Q#12 (ID: 6406531246089)

Question 12 :
6406531246089
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the WQ matrix?
OPTIONS :
32 × 4
32 × 32
4 × 4
32 × 8

5 × 5

[301] Source: 05_BUNDLE 27_paper_4.pdf | Q#14 (ID: 6406531246091)

Question 14 :
6406531246091
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 32

![image q0301 #1](../images/q0301/q0301_p303_01.png)

[302] Source: 05_BUNDLE 27_paper_4.pdf | Q#15 (ID: 6406531246092)

Question 15 : 6406531246092
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 304 -->

![image q0302 #1](../images/q0302/q0302_p304_01.png)

[303] Source: 05_BUNDLE 27_paper_4.pdf | Q#17 (ID: 6406531246094)

Question 17 :
6406531246094
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0

![image q0303 #1](../images/q0303/q0303_p304_01.png)

[304] Source: 05_BUNDLE 27_paper_4.pdf | Q#18 (ID: 6406531246095)

Question 18 :
6406531246095
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 6

![image q0304 #1](../images/q0304/q0304_p304_01.png)

[305] Source: 05_BUNDLE 27_paper_4.pdf | Q#19 (ID: 6406531246096)

Question 19 : 6406531246096
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 305 -->

![image q0305 #1](../images/q0305/q0305_p305_01.png)

[306] Source: 05_BUNDLE 27_paper_4.pdf | Q#20 (ID: 6406531246097)

Question 20 :
6406531246097
Total Mark : 1.00 | Type : MCQ
OPTIONS :

[307] Source: 05_BUNDLE 27_paper_4.pdf | Q#21 (ID: 6406531246098)

Question 21 :
6406531246098
Total Mark : 1.00 | Type : MCQ
OPTIONS :

[308] Source: 05_BUNDLE 27_paper_4.pdf | Q#23 (ID: 6406531246100)

Question 23 : 6406531246100
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0308 #1](../images/q0308/q0308_p305_01.png)

[309] Source: 05_BUNDLE 27_paper_4.pdf | Q#24 (ID: 6406531246101)

Question 24 :
6406531246101
Total Mark : 1.00 | Type : SA
Find a.
Answer (Numeric):
Answer

Accepted Answer : -0.70 to -0.64

![image q0309 #1](../images/q0309/q0309_p305_01.png)

[310] Source: 05_BUNDLE 27_paper_4.pdf | Q#25 (ID: 6406531246102)

Question 25 :
6406531246102
Total Mark : 1.00 | Type : SA
Find b.
Answer (Numeric):
Answer
Accepted Answer : 0.64 to 0.70

<!-- page 306 -->

[311] Source: 05_BUNDLE 27_paper_4.pdf | Q#26 (ID: 6406531246103)

Question 26 :
6406531246103
Total Mark : 1.00 | Type : SA
Find c.
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.36

[312] Source: 05_BUNDLE 27_paper_4.pdf | Q#27 (ID: 6406531246104)

Question 27 : 6406531246104
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[313] Source: 05_BUNDLE 27_paper_4.pdf | Q#28 (ID: 6406531246105)

Question 28 :
6406531246105
Total Mark : 2.00 | Type : SA
Find the probability of predicting “three” given “two” as context.
Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

![image q0313 #1](../images/q0313/q0313_p306_01.png)

![image q0313 #2](../images/q0313/q0313_p306_02.png)

[314] Source: 05_BUNDLE 27_paper_4.pdf | Q#29 (ID: 6406531246106)

Question 29 :
6406531246106
Total Mark : 2.00 | Type : SA

<!-- page 307 -->

Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

![image q0314 #1](../images/q0314/q0314_p307_01.png)

![image q0314 #2](../images/q0314/q0314_p307_02.png)

[315] Source: 05_BUNDLE 27_paper_4.pdf | Q#30 (ID: 6406531246107)

Question 30 : 6406531246107
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 308 -->

![image q0315 #1](../images/q0315/q0315_p308_01.png)

[316] Source: 05_BUNDLE 27_paper_4.pdf | Q#33 (ID: 6406531246110)

Question 33 :
6406531246110
Total Mark : 2.00 | Type : MCQ
The parameters associated with the fully connected layers, namely “FC- 1” and
“Output”, represent what percentage of the total number of parameters in the
network? The answer should be rounded off to the nearest integer. Ignore biases.

OPTIONS :
98%
85%
50%
10%

[317] Source: 05_BUNDLE 27_paper_4.pdf | Q#34 (ID: 6406531246111)

Question 34 : 6406531246111
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0317 #1](../images/q0317/q0317_p308_01.png)

[318] Source: 05_BUNDLE 27_paper_4.pdf | Q#35 (ID: 6406531246112)

Question 35 :
6406531246112
Total Mark : 2.00 | Type : SA
With a total of 7 time steps (T = 7), what is the total count of parameters
(including bias) within the network?

<!-- page 309 -->

Answer (Numeric):
Answer
Accepted Answer : 33

![image q0318 #1](../images/q0318/q0318_p309_01.png)

[319] Source: 05_BUNDLE 27_paper_4.pdf | Q#36 (ID: 6406531246113)

Question 36 :
6406531246113
Total Mark : 2.00 | Type : MCQ
OPTIONS :

![image q0319 #1](../images/q0319/q0319_p309_01.png)

[320] Source: 05_BUNDLE 27_paper_4.pdf | Q#37 (ID: 6406531246114)

Question 37 :
6406531246114
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 16 to 16.2

![image q0320 #1](../images/q0320/q0320_p309_01.png)

[321] Source: 05_BUNDLE 27_paper_4.pdf | Q#38 (ID: 6406531246115)

Question 38 : 6406531246115
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 310 -->

![image q0321 #1](../images/q0321/q0321_p310_01.png)

[322] Source: 05_BUNDLE 27_paper_4.pdf | Q#39 (ID: 6406531246116)

Question 39 :
6406531246116
Total Mark : 2.00 | Type : MCQ
Which of these is the correct ordering among the learning rates?
OPTIONS :

![image q0322 #1](../images/q0322/q0322_p310_01.png)

[323] Source: 05_BUNDLE 27_paper_4.pdf | Q#40 (ID: 6406531246117)

Question 40 :
6406531246117
Total Mark : 2.00 | Type : MCQ
OPTIONS :
0.5
0.9
0.1
1

<!-- page 311 -->

![image q0323 #1](../images/q0323/q0323_p311_01.png)

[324] Source: 05_BUNDLE 27_paper_4.pdf | Q#41 (ID: 6406531246118)

Question 41 :
6406531246118
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.54 to 0.64

![image q0324 #1](../images/q0324/q0324_p311_01.png)

[325] Source: 05_BUNDLE 27_paper_5.pdf | Q#1 (ID: 6406531252649)

Question 1 : 6406531252649
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR
THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS
CHECK THE SECTION AT THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[326] Source: 05_BUNDLE 27_paper_5.pdf | Q#5 (ID: 6406531252653)

Question 5 : 6406531252653
Total Mark : 3.00 | Type : MSQ
Consider the following plot of error versus model complexity. Models of varying
complexity are evaluated on the same training and test datasets. Model
complexity increases from left to right:

Consider the following plot of error versus model complexity. Models of varying
complexity are evaluated on the same training and test datasets. Model
complexity increases from left to right:
Select all true options.
OPTIONS :
(1) corresponds to the test error.

<!-- page 312 -->

(2) corresponds to the training error.
(3) corresponds to a model with high bias and low variance.
(1) corresponds to the training error.
(2) corresponds to the test error.
(3) corresponds to a model with low bias and high variance.

[327] Source: 05_BUNDLE 27_paper_5.pdf | Q#8 (ID: 6406531252656)

Question 8 : 6406531252656
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[328] Source: 05_BUNDLE 27_paper_5.pdf | Q#12 (ID: 6406531252660)

Question 12 :
6406531252660
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the WQ matrix?
OPTIONS :
32 × 4
32 × 32
4 × 4
32 × 8

5 × 5

[329] Source: 05_BUNDLE 27_paper_5.pdf | Q#14 (ID: 6406531252662)

Question 14 :
6406531252662
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 32

![image q0329 #1](../images/q0329/q0329_p312_01.png)

[330] Source: 05_BUNDLE 27_paper_5.pdf | Q#15 (ID: 6406531252663)

Question 15 : 6406531252663
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 313 -->

![image q0330 #1](../images/q0330/q0330_p313_01.png)

[331] Source: 05_BUNDLE 27_paper_5.pdf | Q#17 (ID: 6406531252665)

Question 17 :
6406531252665
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0

![image q0331 #1](../images/q0331/q0331_p313_01.png)

[332] Source: 05_BUNDLE 27_paper_5.pdf | Q#18 (ID: 6406531252666)

Question 18 :
6406531252666
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 6

![image q0332 #1](../images/q0332/q0332_p313_01.png)

[333] Source: 05_BUNDLE 27_paper_5.pdf | Q#19 (ID: 6406531252667)

Question 19 : 6406531252667
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 314 -->

![image q0333 #1](../images/q0333/q0333_p314_01.png)

[334] Source: 05_BUNDLE 27_paper_5.pdf | Q#20 (ID: 6406531252668)

Question 20 :
6406531252668
Total Mark : 1.00 | Type : MCQ
OPTIONS :

[335] Source: 05_BUNDLE 27_paper_5.pdf | Q#21 (ID: 6406531252669)

Question 21 :
6406531252669
Total Mark : 1.00 | Type : MCQ
OPTIONS :

[336] Source: 05_BUNDLE 27_paper_5.pdf | Q#23 (ID: 6406531252671)

Question 23 : 6406531252671
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0336 #1](../images/q0336/q0336_p314_01.png)

[337] Source: 05_BUNDLE 27_paper_5.pdf | Q#24 (ID: 6406531252672)

Question 24 :
6406531252672
Total Mark : 1.00 | Type : SA
Find a.
Answer (Numeric):
Answer

Accepted Answer : -0.70 to -0.64

![image q0337 #1](../images/q0337/q0337_p314_01.png)

[338] Source: 05_BUNDLE 27_paper_5.pdf | Q#25 (ID: 6406531252673)

Question 25 :
6406531252673
Total Mark : 1.00 | Type : SA
Find b.
Answer (Numeric):
Answer
Accepted Answer : 0.64 to 0.70

<!-- page 315 -->

[339] Source: 05_BUNDLE 27_paper_5.pdf | Q#26 (ID: 6406531252674)

Question 26 :
6406531252674
Total Mark : 1.00 | Type : SA
Find c.
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.36

[340] Source: 05_BUNDLE 27_paper_5.pdf | Q#27 (ID: 6406531252675)

Question 27 : 6406531252675
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[341] Source: 05_BUNDLE 27_paper_5.pdf | Q#28 (ID: 6406531252676)

Question 28 :
6406531252676
Total Mark : 2.00 | Type : SA
Find the probability of predicting “three” given “two” as context.
Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

![image q0341 #1](../images/q0341/q0341_p315_01.png)

![image q0341 #2](../images/q0341/q0341_p315_02.png)

[342] Source: 05_BUNDLE 27_paper_5.pdf | Q#29 (ID: 6406531252677)

Question 29 :
6406531252677
Total Mark : 2.00 | Type : SA

<!-- page 316 -->

Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

![image q0342 #1](../images/q0342/q0342_p316_01.png)

![image q0342 #2](../images/q0342/q0342_p316_02.png)

[343] Source: 05_BUNDLE 27_paper_5.pdf | Q#30 (ID: 6406531252678)

Question 30 : 6406531252678
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 317 -->

![image q0343 #1](../images/q0343/q0343_p317_01.png)

[344] Source: 05_BUNDLE 27_paper_5.pdf | Q#33 (ID: 6406531252681)

Question 33 :
6406531252681
Total Mark : 2.00 | Type : MCQ
The parameters associated with the fully connected layers, namely “FC- 1” and
“Output”, represent what percentage of the total number of parameters in the
network? The answer should be rounded off to the nearest integer. Ignore biases.

OPTIONS :
98%
85%
50%
10%

[345] Source: 05_BUNDLE 27_paper_5.pdf | Q#34 (ID: 6406531252682)

Question 34 : 6406531252682
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0345 #1](../images/q0345/q0345_p317_01.png)

[346] Source: 05_BUNDLE 27_paper_5.pdf | Q#35 (ID: 6406531252683)

Question 35 :
6406531252683
Total Mark : 2.00 | Type : SA
With a total of 7 time steps (T = 7), what is the total count of parameters
(including bias) within the network?

<!-- page 318 -->

Answer (Numeric):
Answer
Accepted Answer : 33

![image q0346 #1](../images/q0346/q0346_p318_01.png)

[347] Source: 05_BUNDLE 27_paper_5.pdf | Q#36 (ID: 6406531252684)

Question 36 :
6406531252684
Total Mark : 2.00 | Type : MCQ
OPTIONS :

![image q0347 #1](../images/q0347/q0347_p318_01.png)

[348] Source: 05_BUNDLE 27_paper_5.pdf | Q#37 (ID: 6406531252685)

Question 37 :
6406531252685
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 16 to 16.2

![image q0348 #1](../images/q0348/q0348_p318_01.png)

[349] Source: 05_BUNDLE 27_paper_5.pdf | Q#38 (ID: 6406531252686)

Question 38 : 6406531252686
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 319 -->

![image q0349 #1](../images/q0349/q0349_p319_01.png)

[350] Source: 05_BUNDLE 27_paper_5.pdf | Q#39 (ID: 6406531252687)

Question 39 :
6406531252687
Total Mark : 2.00 | Type : MCQ
Which of these is the correct ordering among the learning rates?
OPTIONS :

![image q0350 #1](../images/q0350/q0350_p319_01.png)

[351] Source: 05_BUNDLE 27_paper_5.pdf | Q#40 (ID: 6406531252688)

Question 40 :
6406531252688
Total Mark : 2.00 | Type : MCQ
OPTIONS :
0.5
0.9
0.1
1

<!-- page 320 -->

![image q0351 #1](../images/q0351/q0351_p320_01.png)

[352] Source: 05_BUNDLE 27_paper_5.pdf | Q#41 (ID: 6406531252689)

Question 41 :
6406531252689
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.54 to 0.64

![image q0352 #1](../images/q0352/q0352_p320_01.png)

[353] Source: 05_BUNDLE 27_paper_6.pdf | Q#1 (ID: 6406531252162)

Question 1 : 6406531252162
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR
THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS
CHECK THE SECTION AT THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[354] Source: 05_BUNDLE 27_paper_6.pdf | Q#5 (ID: 6406531252166)

Question 5 : 6406531252166
Total Mark : 3.00 | Type : MSQ
Consider the following plot of error versus model complexity. Models of varying
complexity are evaluated on the same training and test datasets. Model
complexity increases from left to right:

Consider the following plot of error versus model complexity. Models of varying
complexity are evaluated on the same training and test datasets. Model
complexity increases from left to right:
Select all true options.
OPTIONS :
(1) corresponds to the test error.

<!-- page 321 -->

(2) corresponds to the training error.
(3) corresponds to a model with high bias and low variance.
(1) corresponds to the training error.
(2) corresponds to the test error.
(3) corresponds to a model with low bias and high variance.

[355] Source: 05_BUNDLE 27_paper_6.pdf | Q#8 (ID: 6406531252169)

Question 8 : 6406531252169
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[356] Source: 05_BUNDLE 27_paper_6.pdf | Q#12 (ID: 6406531252173)

Question 12 :
6406531252173
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the WQ matrix?
OPTIONS :
32 × 4
32 × 32
4 × 4
32 × 8

5 × 5

[357] Source: 05_BUNDLE 27_paper_6.pdf | Q#14 (ID: 6406531252175)

Question 14 :
6406531252175
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 32

![image q0357 #1](../images/q0357/q0357_p321_01.png)

[358] Source: 05_BUNDLE 27_paper_6.pdf | Q#15 (ID: 6406531252176)

Question 15 : 6406531252176
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 322 -->

![image q0358 #1](../images/q0358/q0358_p322_01.png)

[359] Source: 05_BUNDLE 27_paper_6.pdf | Q#17 (ID: 6406531252178)

Question 17 :
6406531252178
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0

![image q0359 #1](../images/q0359/q0359_p322_01.png)

[360] Source: 05_BUNDLE 27_paper_6.pdf | Q#18 (ID: 6406531252179)

Question 18 :
6406531252179
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 6

![image q0360 #1](../images/q0360/q0360_p322_01.png)

[361] Source: 05_BUNDLE 27_paper_6.pdf | Q#19 (ID: 6406531252180)

Question 19 : 6406531252180
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 323 -->

![image q0361 #1](../images/q0361/q0361_p323_01.png)

[362] Source: 05_BUNDLE 27_paper_6.pdf | Q#20 (ID: 6406531252181)

Question 20 :
6406531252181
Total Mark : 1.00 | Type : MCQ
OPTIONS :

[363] Source: 05_BUNDLE 27_paper_6.pdf | Q#21 (ID: 6406531252182)

Question 21 :
6406531252182
Total Mark : 1.00 | Type : MCQ
OPTIONS :

[364] Source: 05_BUNDLE 27_paper_6.pdf | Q#23 (ID: 6406531252184)

Question 23 : 6406531252184
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0364 #1](../images/q0364/q0364_p323_01.png)

[365] Source: 05_BUNDLE 27_paper_6.pdf | Q#24 (ID: 6406531252185)

Question 24 :
6406531252185
Total Mark : 1.00 | Type : SA
Find a.
Answer (Numeric):
Answer

Accepted Answer : -0.70 to -0.64

![image q0365 #1](../images/q0365/q0365_p323_01.png)

[366] Source: 05_BUNDLE 27_paper_6.pdf | Q#25 (ID: 6406531252186)

Question 25 :
6406531252186
Total Mark : 1.00 | Type : SA
Find b.
Answer (Numeric):
Answer
Accepted Answer : 0.64 to 0.70

<!-- page 324 -->

[367] Source: 05_BUNDLE 27_paper_6.pdf | Q#26 (ID: 6406531252187)

Question 26 :
6406531252187
Total Mark : 1.00 | Type : SA
Find c.
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.36

[368] Source: 05_BUNDLE 27_paper_6.pdf | Q#27 (ID: 6406531252188)

Question 27 : 6406531252188
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[369] Source: 05_BUNDLE 27_paper_6.pdf | Q#28 (ID: 6406531252189)

Question 28 :
6406531252189
Total Mark : 2.00 | Type : SA
Find the probability of predicting “three” given “two” as context.
Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

![image q0369 #1](../images/q0369/q0369_p324_01.png)

![image q0369 #2](../images/q0369/q0369_p324_02.png)

[370] Source: 05_BUNDLE 27_paper_6.pdf | Q#29 (ID: 6406531252190)

Question 29 :
6406531252190
Total Mark : 2.00 | Type : SA

<!-- page 325 -->

Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

![image q0370 #1](../images/q0370/q0370_p325_01.png)

![image q0370 #2](../images/q0370/q0370_p325_02.png)

[371] Source: 05_BUNDLE 27_paper_6.pdf | Q#30 (ID: 6406531252191)

Question 30 : 6406531252191
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 326 -->

![image q0371 #1](../images/q0371/q0371_p326_01.png)

[372] Source: 05_BUNDLE 27_paper_6.pdf | Q#33 (ID: 6406531252194)

Question 33 :
6406531252194
Total Mark : 2.00 | Type : MCQ
The parameters associated with the fully connected layers, namely “FC- 1” and
“Output”, represent what percentage of the total number of parameters in the
network? The answer should be rounded off to the nearest integer. Ignore biases.

OPTIONS :
98%
85%
50%
10%

[373] Source: 05_BUNDLE 27_paper_6.pdf | Q#34 (ID: 6406531252195)

Question 34 : 6406531252195
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0373 #1](../images/q0373/q0373_p326_01.png)

[374] Source: 05_BUNDLE 27_paper_6.pdf | Q#35 (ID: 6406531252196)

Question 35 :
6406531252196
Total Mark : 2.00 | Type : SA
With a total of 7 time steps (T = 7), what is the total count of parameters
(including bias) within the network?

<!-- page 327 -->

Answer (Numeric):
Answer
Accepted Answer : 33

![image q0374 #1](../images/q0374/q0374_p327_01.png)

[375] Source: 05_BUNDLE 27_paper_6.pdf | Q#36 (ID: 6406531252197)

Question 36 :
6406531252197
Total Mark : 2.00 | Type : MCQ
OPTIONS :

![image q0375 #1](../images/q0375/q0375_p327_01.png)

[376] Source: 05_BUNDLE 27_paper_6.pdf | Q#37 (ID: 6406531252198)

Question 37 :
6406531252198
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 16 to 16.2

![image q0376 #1](../images/q0376/q0376_p327_01.png)

[377] Source: 05_BUNDLE 27_paper_6.pdf | Q#38 (ID: 6406531252199)

Question 38 : 6406531252199
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 328 -->

![image q0377 #1](../images/q0377/q0377_p328_01.png)

[378] Source: 05_BUNDLE 27_paper_6.pdf | Q#39 (ID: 6406531252200)

Question 39 :
6406531252200
Total Mark : 2.00 | Type : MCQ
Which of these is the correct ordering among the learning rates?
OPTIONS :

![image q0378 #1](../images/q0378/q0378_p328_01.png)

[379] Source: 05_BUNDLE 27_paper_6.pdf | Q#40 (ID: 6406531252201)

Question 40 :
6406531252201
Total Mark : 2.00 | Type : MCQ
OPTIONS :
0.5
0.9
0.1
1

<!-- page 329 -->

![image q0379 #1](../images/q0379/q0379_p329_01.png)

[380] Source: 05_BUNDLE 27_paper_6.pdf | Q#41 (ID: 6406531252202)

Question 41 :
6406531252202
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.54 to 0.64

![image q0380 #1](../images/q0380/q0380_p329_01.png)

[381] Source: 05_BUNDLE 27_paper_7.pdf | Q#1 (ID: 6406531251624)

Question 1 : 6406531251624
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR
THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS
CHECK THE SECTION AT THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[382] Source: 05_BUNDLE 27_paper_7.pdf | Q#5 (ID: 6406531251628)

Question 5 : 6406531251628
Total Mark : 3.00 | Type : MSQ
Consider the following plot of error versus model complexity. Models of varying
complexity are evaluated on the same training and test datasets. Model
complexity increases from left to right:

Consider the following plot of error versus model complexity. Models of varying
complexity are evaluated on the same training and test datasets. Model
complexity increases from left to right:
Select all true options.
OPTIONS :
(1) corresponds to the test error.

<!-- page 330 -->

(2) corresponds to the training error.
(3) corresponds to a model with high bias and low variance.
(1) corresponds to the training error.
(2) corresponds to the test error.
(3) corresponds to a model with low bias and high variance.

[383] Source: 05_BUNDLE 27_paper_7.pdf | Q#8 (ID: 6406531251631)

Question 8 : 6406531251631
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[384] Source: 05_BUNDLE 27_paper_7.pdf | Q#12 (ID: 6406531251635)

Question 12 :
6406531251635
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the WQ matrix?
OPTIONS :
32 × 4
32 × 32
4 × 4
32 × 8

5 × 5

[385] Source: 05_BUNDLE 27_paper_7.pdf | Q#14 (ID: 6406531251637)

Question 14 :
6406531251637
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 32

![image q0385 #1](../images/q0385/q0385_p330_01.png)

[386] Source: 05_BUNDLE 27_paper_7.pdf | Q#15 (ID: 6406531251638)

Question 15 : 6406531251638
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 331 -->

![image q0386 #1](../images/q0386/q0386_p331_01.png)

[387] Source: 05_BUNDLE 27_paper_7.pdf | Q#17 (ID: 6406531251640)

Question 17 :
6406531251640
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0

![image q0387 #1](../images/q0387/q0387_p331_01.png)

[388] Source: 05_BUNDLE 27_paper_7.pdf | Q#18 (ID: 6406531251641)

Question 18 :
6406531251641
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 6

![image q0388 #1](../images/q0388/q0388_p331_01.png)

[389] Source: 05_BUNDLE 27_paper_7.pdf | Q#19 (ID: 6406531251642)

Question 19 : 6406531251642
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 332 -->

![image q0389 #1](../images/q0389/q0389_p332_01.png)

[390] Source: 05_BUNDLE 27_paper_7.pdf | Q#20 (ID: 6406531251643)

Question 20 :
6406531251643
Total Mark : 1.00 | Type : MCQ
OPTIONS :

[391] Source: 05_BUNDLE 27_paper_7.pdf | Q#21 (ID: 6406531251644)

Question 21 :
6406531251644
Total Mark : 1.00 | Type : MCQ
OPTIONS :

[392] Source: 05_BUNDLE 27_paper_7.pdf | Q#23 (ID: 6406531251646)

Question 23 : 6406531251646
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0392 #1](../images/q0392/q0392_p332_01.png)

[393] Source: 05_BUNDLE 27_paper_7.pdf | Q#24 (ID: 6406531251647)

Question 24 :
6406531251647
Total Mark : 1.00 | Type : SA
Find a.
Answer (Numeric):
Answer

Accepted Answer : -0.70 to -0.64

![image q0393 #1](../images/q0393/q0393_p332_01.png)

[394] Source: 05_BUNDLE 27_paper_7.pdf | Q#25 (ID: 6406531251648)

Question 25 :
6406531251648
Total Mark : 1.00 | Type : SA
Find b.
Answer (Numeric):
Answer
Accepted Answer : 0.64 to 0.70

<!-- page 333 -->

[395] Source: 05_BUNDLE 27_paper_7.pdf | Q#26 (ID: 6406531251649)

Question 26 :
6406531251649
Total Mark : 1.00 | Type : SA
Find c.
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.36

[396] Source: 05_BUNDLE 27_paper_7.pdf | Q#27 (ID: 6406531251650)

Question 27 : 6406531251650
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[397] Source: 05_BUNDLE 27_paper_7.pdf | Q#28 (ID: 6406531251651)

Question 28 :
6406531251651
Total Mark : 2.00 | Type : SA
Find the probability of predicting “three” given “two” as context.
Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

![image q0397 #1](../images/q0397/q0397_p333_01.png)

![image q0397 #2](../images/q0397/q0397_p333_02.png)

[398] Source: 05_BUNDLE 27_paper_7.pdf | Q#29 (ID: 6406531251652)

Question 29 :
6406531251652
Total Mark : 2.00 | Type : SA

<!-- page 334 -->

Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

![image q0398 #1](../images/q0398/q0398_p334_01.png)

![image q0398 #2](../images/q0398/q0398_p334_02.png)

[399] Source: 05_BUNDLE 27_paper_7.pdf | Q#30 (ID: 6406531251653)

Question 30 : 6406531251653
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 335 -->

![image q0399 #1](../images/q0399/q0399_p335_01.png)

[400] Source: 05_BUNDLE 27_paper_7.pdf | Q#33 (ID: 6406531251656)

Question 33 :
6406531251656
Total Mark : 2.00 | Type : MCQ
The parameters associated with the fully connected layers, namely “FC- 1” and
“Output”, represent what percentage of the total number of parameters in the
network? The answer should be rounded off to the nearest integer. Ignore biases.

OPTIONS :
98%
85%
50%
10%

[401] Source: 05_BUNDLE 27_paper_7.pdf | Q#34 (ID: 6406531251657)

Question 34 : 6406531251657
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0401 #1](../images/q0401/q0401_p335_01.png)

[402] Source: 05_BUNDLE 27_paper_7.pdf | Q#35 (ID: 6406531251658)

Question 35 :
6406531251658
Total Mark : 2.00 | Type : SA
With a total of 7 time steps (T = 7), what is the total count of parameters
(including bias) within the network?

<!-- page 336 -->

Answer (Numeric):
Answer
Accepted Answer : 33

![image q0402 #1](../images/q0402/q0402_p336_01.png)

[403] Source: 05_BUNDLE 27_paper_7.pdf | Q#36 (ID: 6406531251659)

Question 36 :
6406531251659
Total Mark : 2.00 | Type : MCQ
OPTIONS :

![image q0403 #1](../images/q0403/q0403_p336_01.png)

[404] Source: 05_BUNDLE 27_paper_7.pdf | Q#37 (ID: 6406531251660)

Question 37 :
6406531251660
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 16 to 16.2

![image q0404 #1](../images/q0404/q0404_p336_01.png)

[405] Source: 05_BUNDLE 27_paper_7.pdf | Q#38 (ID: 6406531251661)

Question 38 : 6406531251661
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 337 -->

![image q0405 #1](../images/q0405/q0405_p337_01.png)

[406] Source: 05_BUNDLE 27_paper_7.pdf | Q#39 (ID: 6406531251662)

Question 39 :
6406531251662
Total Mark : 2.00 | Type : MCQ
Which of these is the correct ordering among the learning rates?
OPTIONS :

![image q0406 #1](../images/q0406/q0406_p337_01.png)

[407] Source: 05_BUNDLE 27_paper_7.pdf | Q#40 (ID: 6406531251663)

Question 40 :
6406531251663
Total Mark : 2.00 | Type : MCQ
OPTIONS :
0.5
0.9
0.1
1

<!-- page 338 -->

![image q0407 #1](../images/q0407/q0407_p338_01.png)

[408] Source: 05_BUNDLE 27_paper_7.pdf | Q#41 (ID: 6406531251664)

Question 41 :
6406531251664
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.54 to 0.64

![image q0408 #1](../images/q0408/q0408_p338_01.png)

[409] Source: 05_BUNDLE 27_paper_8.pdf | Q#1 (ID: 6406531251167)

Question 1 : 6406531251167
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR
THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS
CHECK THE SECTION AT THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[410] Source: 05_BUNDLE 27_paper_8.pdf | Q#5 (ID: 6406531251171)

Question 5 : 6406531251171
Total Mark : 3.00 | Type : MSQ
Consider the following plot of error versus model complexity. Models of varying
complexity are evaluated on the same training and test datasets. Model
complexity increases from left to right:

Consider the following plot of error versus model complexity. Models of varying
complexity are evaluated on the same training and test datasets. Model
complexity increases from left to right:
Select all true options.
OPTIONS :
(1) corresponds to the test error.

<!-- page 339 -->

(2) corresponds to the training error.
(3) corresponds to a model with high bias and low variance.
(1) corresponds to the training error.
(2) corresponds to the test error.
(3) corresponds to a model with low bias and high variance.

[411] Source: 05_BUNDLE 27_paper_8.pdf | Q#8 (ID: 6406531251174)

Question 8 : 6406531251174
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[412] Source: 05_BUNDLE 27_paper_8.pdf | Q#12 (ID: 6406531251178)

Question 12 :
6406531251178
Total Mark : 1.00 | Type : MCQ
In any given head, what is the dimension of the WQ matrix?
OPTIONS :
32 × 4
32 × 32
4 × 4
32 × 8

5 × 5

[413] Source: 05_BUNDLE 27_paper_8.pdf | Q#14 (ID: 6406531251180)

Question 14 :
6406531251180
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 32

![image q0413 #1](../images/q0413/q0413_p339_01.png)

[414] Source: 05_BUNDLE 27_paper_8.pdf | Q#15 (ID: 6406531251181)

Question 15 : 6406531251181
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 340 -->

![image q0414 #1](../images/q0414/q0414_p340_01.png)

[415] Source: 05_BUNDLE 27_paper_8.pdf | Q#17 (ID: 6406531251183)

Question 17 :
6406531251183
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0

![image q0415 #1](../images/q0415/q0415_p340_01.png)

[416] Source: 05_BUNDLE 27_paper_8.pdf | Q#18 (ID: 6406531251184)

Question 18 :
6406531251184
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 6

![image q0416 #1](../images/q0416/q0416_p340_01.png)

[417] Source: 05_BUNDLE 27_paper_8.pdf | Q#19 (ID: 6406531251185)

Question 19 : 6406531251185
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 341 -->

![image q0417 #1](../images/q0417/q0417_p341_01.png)

[418] Source: 05_BUNDLE 27_paper_8.pdf | Q#20 (ID: 6406531251186)

Question 20 :
6406531251186
Total Mark : 1.00 | Type : MCQ
OPTIONS :

[419] Source: 05_BUNDLE 27_paper_8.pdf | Q#21 (ID: 6406531251187)

Question 21 :
6406531251187
Total Mark : 1.00 | Type : MCQ
OPTIONS :

[420] Source: 05_BUNDLE 27_paper_8.pdf | Q#23 (ID: 6406531251189)

Question 23 : 6406531251189
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0420 #1](../images/q0420/q0420_p341_01.png)

[421] Source: 05_BUNDLE 27_paper_8.pdf | Q#24 (ID: 6406531251190)

Question 24 :
6406531251190
Total Mark : 1.00 | Type : SA
Find a.
Answer (Numeric):
Answer

Accepted Answer : -0.70 to -0.64

![image q0421 #1](../images/q0421/q0421_p341_01.png)

[422] Source: 05_BUNDLE 27_paper_8.pdf | Q#25 (ID: 6406531251191)

Question 25 :
6406531251191
Total Mark : 1.00 | Type : SA
Find b.
Answer (Numeric):
Answer
Accepted Answer : 0.64 to 0.70

<!-- page 342 -->

[423] Source: 05_BUNDLE 27_paper_8.pdf | Q#26 (ID: 6406531251192)

Question 26 :
6406531251192
Total Mark : 1.00 | Type : SA
Find c.
Answer (Numeric):
Answer
Accepted Answer : 0.30 to 0.36

[424] Source: 05_BUNDLE 27_paper_8.pdf | Q#27 (ID: 6406531251193)

Question 27 : 6406531251193
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[425] Source: 05_BUNDLE 27_paper_8.pdf | Q#28 (ID: 6406531251194)

Question 28 :
6406531251194
Total Mark : 2.00 | Type : SA
Find the probability of predicting “three” given “two” as context.
Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

![image q0425 #1](../images/q0425/q0425_p342_01.png)

![image q0425 #2](../images/q0425/q0425_p342_02.png)

[426] Source: 05_BUNDLE 27_paper_8.pdf | Q#29 (ID: 6406531251195)

Question 29 :
6406531251195
Total Mark : 2.00 | Type : SA

<!-- page 343 -->

Answer (Numeric):
Answer
Accepted Answer : 0.2 to 0.3

![image q0426 #1](../images/q0426/q0426_p343_01.png)

![image q0426 #2](../images/q0426/q0426_p343_02.png)

[427] Source: 05_BUNDLE 27_paper_8.pdf | Q#30 (ID: 6406531251196)

Question 30 : 6406531251196
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 344 -->

![image q0427 #1](../images/q0427/q0427_p344_01.png)

[428] Source: 05_BUNDLE 27_paper_8.pdf | Q#33 (ID: 6406531251199)

Question 33 :
6406531251199
Total Mark : 2.00 | Type : MCQ
The parameters associated with the fully connected layers, namely “FC- 1” and
“Output”, represent what percentage of the total number of parameters in the
network? The answer should be rounded off to the nearest integer. Ignore biases.

OPTIONS :
98%
85%
50%
10%

[429] Source: 05_BUNDLE 27_paper_8.pdf | Q#34 (ID: 6406531251200)

Question 34 : 6406531251200
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0429 #1](../images/q0429/q0429_p344_01.png)

[430] Source: 05_BUNDLE 27_paper_8.pdf | Q#35 (ID: 6406531251201)

Question 35 :
6406531251201
Total Mark : 2.00 | Type : SA
With a total of 7 time steps (T = 7), what is the total count of parameters
(including bias) within the network?

<!-- page 345 -->

Answer (Numeric):
Answer
Accepted Answer : 33

![image q0430 #1](../images/q0430/q0430_p345_01.png)

[431] Source: 05_BUNDLE 27_paper_8.pdf | Q#36 (ID: 6406531251202)

Question 36 :
6406531251202
Total Mark : 2.00 | Type : MCQ
OPTIONS :

![image q0431 #1](../images/q0431/q0431_p345_01.png)

[432] Source: 05_BUNDLE 27_paper_8.pdf | Q#37 (ID: 6406531251203)

Question 37 :
6406531251203
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 16 to 16.2

![image q0432 #1](../images/q0432/q0432_p345_01.png)

[433] Source: 05_BUNDLE 27_paper_8.pdf | Q#38 (ID: 6406531251204)

Question 38 : 6406531251204
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 346 -->

![image q0433 #1](../images/q0433/q0433_p346_01.png)

[434] Source: 05_BUNDLE 27_paper_8.pdf | Q#39 (ID: 6406531251205)

Question 39 :
6406531251205
Total Mark : 2.00 | Type : MCQ
Which of these is the correct ordering among the learning rates?
OPTIONS :

![image q0434 #1](../images/q0434/q0434_p346_01.png)

[435] Source: 05_BUNDLE 27_paper_8.pdf | Q#40 (ID: 6406531251206)

Question 40 :
6406531251206
Total Mark : 2.00 | Type : MCQ
OPTIONS :
0.5
0.9
0.1
1

<!-- page 347 -->

![image q0435 #1](../images/q0435/q0435_p347_01.png)

[436] Source: 05_BUNDLE 27_paper_8.pdf | Q#41 (ID: 6406531251207)

Question 41 :
6406531251207
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.54 to 0.64

![image q0436 #1](../images/q0436/q0436_p347_01.png)

[437] Source: 06_BUNDLE 21_paper_1.pdf | Q#1 (ID: 6406531046943)

Question 1 : 6406531046943
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR
THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS
CHECK THE SECTION AT THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[438] Source: 06_BUNDLE 21_paper_1.pdf | Q#2 (ID: 6406531046944)

Question 2 : 6406531046944
Total Mark : 0.00 | Type : MCQ
Note: If the base of log is not mentioned, use log base e.
OPTIONS :
Instructions has been mentioned above.
This Instruction is just for a reference & not for an evaluation.

<!-- page 348 -->

![image q0438 #1](../images/q0438/q0438_p348_01.png)


<!-- figure: image #91, PDF page 348, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #91, PDF page 348)</b></summary>

Which of the following threshold $\theta$ values for an MP neuron implements the AND Boolean function, denoted as $f(\mathbf{x})$? Assume that the number of inputs $x_i$ to the neuron is five and the neuron does not have any inhibitory inputs.

$$f(\mathbf{x}) = \begin{cases} 1, & \text{if } \sum_{i=1}^{5} x_i \geq \theta \\ 0, & \text{otherwise} \end{cases}$$

</details>

<!-- duplicate/continuation: image #98 (PDF page 353) -> image #91 -->
> _Image #98 (PDF page 353): Exact duplicate of Page 91. — same figure as image #91 above._

[439] Source: 06_BUNDLE 21_paper_1.pdf | Q#3 (ID: 6406531046945)

Question 3 : 6406531046945
Total Mark : 2.00 | Type : MCQ
OPTIONS :
5
3

1
0

![image q0439 #1](../images/q0439/q0439_p348_01.png)


<!-- figure: image #92, PDF page 348, match=page-order 0.009 -->
<details open>
<summary><b>OCR of the figure image (image #92, PDF page 348)</b></summary>

You are given a dataset of $10 \times 10$ *grayscale* images. Your goal is to build a 5-class classifier. You have to adopt one of the following two options:

- **Model A**: the input is flattened into a 100-dimensional vector, followed by a fully-connected layer with 5 neurons without bias
- **Model B**: the input is directly given to a convolutional layer with five $10 \times 10$ filters

Suppose you make your choice on the basis of the number of parameters in the models, $p_A =$ number of parameters in **ModelA**, and similarly let $p_B =$ number of parameters in **ModelB**.

</details>

[440] Source: 06_BUNDLE 21_paper_1.pdf | Q#4 (ID: 6406531046954)

Question 4 : 6406531046954
Total Mark : 2.00 | Type : MCQ
OPTIONS :

![image q0440 #1](../images/q0440/q0440_p348_01.png)

[441] Source: 06_BUNDLE 21_paper_1.pdf | Q#9 (ID: 6406531046963)

Question 9 : 6406531046963
Total Mark : 3.00 | Type : MCQ

OPTIONS :
[0.7, 0.3, 0.6]
[0.4, 0.2, 0.8]
[0.7, 0.6, 0.3]
[0.2, 0.4, 0.8]

<!-- page 349 -->

[442] Source: 06_BUNDLE 21_paper_1.pdf | Q#11 (ID: 6406531046947)

<!-- figure: image #93, PDF page 349, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #93, PDF page 349)</b></summary>

Consider a sigmoid neuron that takes in an input vector $\mathbf{x} = \begin{bmatrix} 1 \\ 0.5 \\ 1 \end{bmatrix}$. The weight vector $\mathbf{w}$ is initialized to $\begin{bmatrix} 0.5 \\ 1 \\ 0.5 \end{bmatrix}$ and $\mathbf{b} = 1$. The output from the sigmoid neuron is

$$z = \mathbf{w}^T \mathbf{x} + \mathbf{b}$$
$$\hat{y} = \frac{1}{1 + exp^{-(z)}}$$

Suppose we use the following loss function

$$\mathcal{L} = \frac{1}{2}(y - \hat{y})^2$$

</details>

<!-- duplicate/continuation: image #94 (PDF page 350) -> image #93 -->
> _Image #94 (PDF page 350): Exact duplicate of Page 93. — same figure as image #93 above._


Question 11 : 6406531046947
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[443] Source: 06_BUNDLE 21_paper_1.pdf | Q#12 (ID: 6406531046948)

Question 12 :
6406531046948
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 2.47 to 2.53

![image q0443 #1](../images/q0443/q0443_p349_01.png)

[444] Source: 06_BUNDLE 21_paper_1.pdf | Q#13 (ID: 6406531046949)

Question 13 :
6406531046949
Total Mark : 1.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 0.89 to 0.95

<!-- page 350 -->

![image q0444 #1](../images/q0444/q0444_p350_01.png)


<!-- figure: image #95, PDF page 350, match=page-order 0.047 -->
<details open>
<summary><b>OCR of the figure image (image #95, PDF page 350)</b></summary>

Update the weight vector once by running the vanilla Gradient Descent algorithm with $\eta = 2$. Assume the true label is $\mathbf{y} = \mathbf{0}$. What is the new loss value (that is, the loss computed after updating the weights and biases)? (consider upto two digits after the decimal for all the calculations)

</details>

[445] Source: 06_BUNDLE 21_paper_1.pdf | Q#14 (ID: 6406531046950)

Question 14 :
6406531046950
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.36 to 0.42

![image q0445 #1](../images/q0445/q0445_p350_01.png)

[446] Source: 06_BUNDLE 21_paper_1.pdf | Q#16 (ID: 6406531046955)

Question 16 : 6406531046955
Total Mark : 3.00 | Type : SA
Suppose you have a vocabulary of 5,000 unique words and you want to train a
CBOW model with a window size of 3 (on each side) and with an embedding
dimension of 100. How many parameters (weights) will the embedding layer have?
Answer (Numeric):
Answer
Accepted Answer : 500000

[447] Source: 06_BUNDLE 21_paper_1.pdf | Q#18 (ID: 6406531046957)

Question 18 : 6406531046957
Total Mark : 3.00 | Type : SA

In a Skip-gram model with a window size of 2 (on each side), how many unique
pairs of target and context words will be generated for the following sentence:
‘Predicting the future is not magic, it is artificial intelligence’
Note: Ignore the punctuations in your calculation

<!-- page 351 -->

Answer (Numeric):
Answer
Accepted Answer : 32

[448] Source: 06_BUNDLE 21_paper_1.pdf | Q#19 (ID: 6406531046964)

<!-- figure: image #96, PDF page 351, match=page-order 0.125 -->
<details open>
<summary><b>OCR of the figure image (image #96, PDF page 351)</b></summary>

An encoder RNN in a sequence-to-sequence model has the following specifications:
Embedding dimension $= 11$
Hidden state dimension $= 7$
Vocabulary size $= 15$
How many parameters does the encoder RNN have? (Assume no biases and assume we already have embeddings of all the input words).

Consider an RNN employing the following formulas to compute the state vector and output at time step $t$:

$$s_t = \sigma(U x_i + W s_{t-1} + b)$$
$$\hat{y}_t = O(V s_t + c)$$

Here, $\sigma$ and $O$ denote the sigmoid and softmax functions, respectively. Assume that $s_t \in \mathbb{R}^2$, $\hat{y}_t \in \mathbb{R}^5$ and $x_i \in \mathbb{R}^6$

</details>

<!-- duplicate/continuation: image #99 (PDF page 356) -> image #96 -->
> _Image #99 (PDF page 356): Top portion of Page 96 (encoder RNN parameters question). — same figure as image #96 above._

<!-- duplicate/continuation: image #100 (PDF page 357) -> image #96 -->
> _Image #100 (PDF page 357): Bottom portion of Page 96 (RNN formulae). — same figure as image #96 above._

<!-- duplicate/continuation: image #101 (PDF page 357) -> image #96 -->
> _Image #101 (PDF page 357): Exact duplicate of Page 96. — same figure as image #96 above._


Question 19 : 6406531046964
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 126

![image q0448 #1](../images/q0448/q0448_p351_01.png)

![image q0448 #2](../images/q0448/q0448_p351_02.png)

[449] Source: 06_BUNDLE 21_paper_1.pdf | Q#20 (ID: 6406531046958)

Question 20 : 6406531046958
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0449 #1](../images/q0449/q0449_p351_01.png)

![image q0449 #2](../images/q0449/q0449_p351_02.png)

[450] Source: 06_BUNDLE 21_paper_1.pdf | Q#21 (ID: 6406531046959)

Question 21 :
6406531046959
Total Mark : 2.00 | Type : SA
With a total of 7 time steps (T = 7), implying prediction for a word of length 6),
what is the total count of parameters (including bias) within the network?

<!-- page 352 -->

Answer (Numeric):
Answer
Accepted Answer : 33

![image q0450 #1](../images/q0450/q0450_p352_01.png)

[451] Source: 06_BUNDLE 21_paper_1.pdf | Q#22 (ID: 6406531046960)

Question 22 :
6406531046960
Total Mark : 3.00 | Type : MCQ
OPTIONS :

![image q0451 #1](../images/q0451/q0451_p352_01.png)

[452] Source: 06_BUNDLE 21_paper_1.pdf | Q#23 (ID: 6406531046961)

Question 23 :
6406531046961
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 16 to 16.2

<!-- page 353 -->

![image q0452 #1](../images/q0452/q0452_p353_01.png)

[453] Source: 06_BUNDLE 21_paper_2.pdf | Q#1 (ID: 6406531045930)

Question 1 : 6406531045930
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR
THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS
CHECK THE SECTION AT THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[454] Source: 06_BUNDLE 21_paper_2.pdf | Q#2 (ID: 6406531045931)

Question 2 : 6406531045931
Total Mark : 0.00 | Type : MCQ
Note: If the base of log is not mentioned, use log base e.
OPTIONS :
Instructions has been mentioned above.
This Instruction is just for a reference & not for an evaluation.

![image q0454 #1](../images/q0454/q0454_p353_01.png)

[455] Source: 06_BUNDLE 21_paper_2.pdf | Q#3 (ID: 6406531045932)

Question 3 : 6406531045932
Total Mark : 2.00 | Type : MCQ
OPTIONS :
5
3

<!-- page 354 -->

1
0

![image q0455 #1](../images/q0455/q0455_p354_01.png)

[456] Source: 06_BUNDLE 21_paper_2.pdf | Q#4 (ID: 6406531045941)

Question 4 : 6406531045941
Total Mark : 2.00 | Type : MCQ
OPTIONS :

![image q0456 #1](../images/q0456/q0456_p354_01.png)

[457] Source: 06_BUNDLE 21_paper_2.pdf | Q#9 (ID: 6406531045950)

Question 9 : 6406531045950
Total Mark : 3.00 | Type : MCQ

OPTIONS :
[0.7, 0.3, 0.6]
[0.4, 0.2, 0.8]
[0.7, 0.6, 0.3]
[0.2, 0.4, 0.8]

[458] Source: 06_BUNDLE 21_paper_2.pdf | Q#11 (ID: 6406531045934)

Question 11 : 6406531045934
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[459] Source: 06_BUNDLE 21_paper_2.pdf | Q#12 (ID: 6406531045935)

Question 12 :
6406531045935
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 2.47 to 2.53

<!-- page 355 -->

![image q0459 #1](../images/q0459/q0459_p355_01.png)

[460] Source: 06_BUNDLE 21_paper_2.pdf | Q#13 (ID: 6406531045936)

Question 13 :
6406531045936
Total Mark : 1.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 0.89 to 0.95

![image q0460 #1](../images/q0460/q0460_p355_01.png)

[461] Source: 06_BUNDLE 21_paper_2.pdf | Q#14 (ID: 6406531045937)

Question 14 :
6406531045937
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.36 to 0.42

<!-- page 356 -->

![image q0461 #1](../images/q0461/q0461_p356_01.png)

[462] Source: 06_BUNDLE 21_paper_2.pdf | Q#16 (ID: 6406531045942)

Question 16 : 6406531045942
Total Mark : 3.00 | Type : SA
Suppose you have a vocabulary of 5,000 unique words and you want to train a
CBOW model with a window size of 3 (on each side) and with an embedding
dimension of 100. How many parameters (weights) will the embedding layer have?
Answer (Numeric):
Answer
Accepted Answer : 500000

[463] Source: 06_BUNDLE 21_paper_2.pdf | Q#18 (ID: 6406531045944)

Question 18 : 6406531045944
Total Mark : 3.00 | Type : SA

In a Skip-gram model with a window size of 2 (on each side), how many unique
pairs of target and context words will be generated for the following sentence:
‘Predicting the future is not magic, it is artificial intelligence’
Note: Ignore the punctuations in your calculation
Answer (Numeric):
Answer
Accepted Answer : 32

[464] Source: 06_BUNDLE 21_paper_2.pdf | Q#19 (ID: 6406531045951)

Question 19 : 6406531045951
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 126

![image q0464 #1](../images/q0464/q0464_p356_01.png)

<!-- page 357 -->

![image q0464 #2](../images/q0464/q0464_p357_02.png)

[465] Source: 06_BUNDLE 21_paper_2.pdf | Q#20 (ID: 6406531045945)

Question 20 : 6406531045945
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0465 #1](../images/q0465/q0465_p357_01.png)

![image q0465 #2](../images/q0465/q0465_p357_02.png)

[466] Source: 06_BUNDLE 21_paper_2.pdf | Q#21 (ID: 6406531045946)

Question 21 :
6406531045946
Total Mark : 2.00 | Type : SA
With a total of 7 time steps (T = 7), implying prediction for a word of length 6),
what is the total count of parameters (including bias) within the network?
Answer (Numeric):
Answer
Accepted Answer : 33

![image q0466 #1](../images/q0466/q0466_p357_01.png)

[467] Source: 06_BUNDLE 21_paper_2.pdf | Q#22 (ID: 6406531045947)

Question 22 :
6406531045947
Total Mark : 3.00 | Type : MCQ
OPTIONS :

<!-- page 358 -->

![image q0467 #1](../images/q0467/q0467_p358_01.png)

[468] Source: 06_BUNDLE 21_paper_2.pdf | Q#23 (ID: 6406531045948)

Question 23 :
6406531045948
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 16 to 16.2

![image q0468 #1](../images/q0468/q0468_p358_01.png)

[469] Source: 06_BUNDLE 21_paper_3.pdf | Q#1 (ID: 6406531045500)

Question 1 : 6406531045500
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR
THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS
CHECK THE SECTION AT THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[470] Source: 06_BUNDLE 21_paper_3.pdf | Q#2 (ID: 6406531045501)

Question 2 : 6406531045501
Total Mark : 0.00 | Type : MCQ
Note: If the base of log is not mentioned, use log base e.
OPTIONS :
Instructions has been mentioned above.

<!-- page 359 -->

This Instruction is just for a reference & not for an evaluation.

![image q0470 #1](../images/q0470/q0470_p359_01.png)

[471] Source: 06_BUNDLE 21_paper_3.pdf | Q#3 (ID: 6406531045502)

Question 3 : 6406531045502
Total Mark : 2.00 | Type : MCQ
OPTIONS :
5
3

1
0

![image q0471 #1](../images/q0471/q0471_p359_01.png)

[472] Source: 06_BUNDLE 21_paper_3.pdf | Q#4 (ID: 6406531045511)

Question 4 : 6406531045511
Total Mark : 2.00 | Type : MCQ
OPTIONS :

![image q0472 #1](../images/q0472/q0472_p359_01.png)

[473] Source: 06_BUNDLE 21_paper_3.pdf | Q#9 (ID: 6406531045520)

Question 9 : 6406531045520
Total Mark : 3.00 | Type : MCQ

OPTIONS :
[0.7, 0.3, 0.6]
[0.4, 0.2, 0.8]
[0.7, 0.6, 0.3]

<!-- page 360 -->

[0.2, 0.4, 0.8]

[474] Source: 06_BUNDLE 21_paper_3.pdf | Q#11 (ID: 6406531045504)

Question 11 : 6406531045504
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[475] Source: 06_BUNDLE 21_paper_3.pdf | Q#12 (ID: 6406531045505)

Question 12 :
6406531045505
Total Mark : 1.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 2.47 to 2.53

![image q0475 #1](../images/q0475/q0475_p360_01.png)

[476] Source: 06_BUNDLE 21_paper_3.pdf | Q#13 (ID: 6406531045506)

Question 13 :
6406531045506
Total Mark : 1.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 0.89 to 0.95

<!-- page 361 -->

![image q0476 #1](../images/q0476/q0476_p361_01.png)

[477] Source: 06_BUNDLE 21_paper_3.pdf | Q#14 (ID: 6406531045507)

Question 14 :
6406531045507
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.36 to 0.42

![image q0477 #1](../images/q0477/q0477_p361_01.png)

[478] Source: 06_BUNDLE 21_paper_3.pdf | Q#16 (ID: 6406531045512)

Question 16 : 6406531045512
Total Mark : 3.00 | Type : SA
Suppose you have a vocabulary of 5,000 unique words and you want to train a
CBOW model with a window size of 3 (on each side) and with an embedding
dimension of 100. How many parameters (weights) will the embedding layer have?
Answer (Numeric):
Answer
Accepted Answer : 500000

[479] Source: 06_BUNDLE 21_paper_3.pdf | Q#18 (ID: 6406531045514)

Question 18 : 6406531045514
Total Mark : 3.00 | Type : SA

In a Skip-gram model with a window size of 2 (on each side), how many unique
pairs of target and context words will be generated for the following sentence:
‘Predicting the future is not magic, it is artificial intelligence’
Note: Ignore the punctuations in your calculation

<!-- page 362 -->

Answer (Numeric):
Answer
Accepted Answer : 32

[480] Source: 06_BUNDLE 21_paper_3.pdf | Q#19 (ID: 6406531045521)

Question 19 : 6406531045521
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 126

![image q0480 #1](../images/q0480/q0480_p362_01.png)

![image q0480 #2](../images/q0480/q0480_p362_02.png)

[481] Source: 06_BUNDLE 21_paper_3.pdf | Q#20 (ID: 6406531045515)

Question 20 : 6406531045515
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0481 #1](../images/q0481/q0481_p362_01.png)

![image q0481 #2](../images/q0481/q0481_p362_02.png)

[482] Source: 06_BUNDLE 21_paper_3.pdf | Q#21 (ID: 6406531045516)

Question 21 :
6406531045516
Total Mark : 2.00 | Type : SA
With a total of 7 time steps (T = 7), implying prediction for a word of length 6),
what is the total count of parameters (including bias) within the network?

<!-- page 363 -->

Answer (Numeric):
Answer
Accepted Answer : 33

![image q0482 #1](../images/q0482/q0482_p363_01.png)

[483] Source: 06_BUNDLE 21_paper_3.pdf | Q#22 (ID: 6406531045517)

Question 22 :
6406531045517
Total Mark : 3.00 | Type : MCQ
OPTIONS :

![image q0483 #1](../images/q0483/q0483_p363_01.png)

[484] Source: 06_BUNDLE 21_paper_3.pdf | Q#23 (ID: 6406531045518)

Question 23 :
6406531045518
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 16 to 16.2

<!-- page 364 -->

![image q0484 #1](../images/q0484/q0484_p364_01.png)


<!-- figure: image #102, PDF page 364, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #102, PDF page 364)</b></summary>

Given a neuron with three binary inputs $x_1, x_2$, and $x_3$ (all take values either $0$ or $1$). The neuron gives the output as follows:

$$\hat{y} = \begin{cases} 1 & \text{if } x_1 - 2x_2 + 4x_3 > \theta \\ 0 & \text{if } x_1 - 2x_2 + 4x_3 \leq \theta \end{cases}$$

What is the minimum threshold value $\theta$ for which the neuron outputs 0 for all possible input vectors $(x_1, x_2, x_3)$?

</details>

<!-- duplicate/continuation: image #103 (PDF page 365) -> image #102 -->
> _Image #103 (PDF page 365): Exact duplicate of Page 102. — same figure as image #102 above._

[485] Source: 07_BUNDLE 24_paper_1.pdf | Q#1 (ID: 640653902858)

Question 1 : 640653902858
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR THIS
SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE SUBJECTS TO
BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT
THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0485 #1](../images/q0485/q0485_p364_01.png)

[486] Source: 07_BUNDLE 24_paper_1.pdf | Q#2 (ID: 640653902859)

Question 2 : 640653902859
Total Mark : 0.00 | Type : MCQ
Note: If the base of log is not mentioned, use log base e.
OPTIONS :
Instructions has been mentioned above.
This Instructions is just for a reference & not for an evaluation.

<!-- page 365 -->

![image q0486 #1](../images/q0486/q0486_p365_01.png)

[487] Source: 07_BUNDLE 24_paper_1.pdf | Q#3 (ID: 640653902860)

Question 3 : 640653902860
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 5

![image q0487 #1](../images/q0487/q0487_p365_01.png)

[488] Source: 07_BUNDLE 24_paper_1.pdf | Q#4 (ID: 640653902863)

Question 4 : 640653902863
Total Mark : 2.00 | Type : SA
Consider a dataset with 150 samples and a batch size of 15. If each minibatch
iteration contributes an average loss of 0.4, what will be the total loss after 15
epochs?
Answer (Numeric):
Answer
Accepted Answer : 60

[489] Source: 07_BUNDLE 24_paper_1.pdf | Q#6 (ID: 640653902872)

Question 6 : 640653902872
Total Mark : 2.00 | Type : SA
In a Skip-gram model with a vocabulary size V = 100, an embedding dimension D
= 10, and a window size of 3 (on each side), using negative sampling with 5
negative samples per positive sample, what is the total number of parameters in
the model?
Answer (Numeric):
Answer
Accepted Answer : 2000

<!-- page 366 -->

![image q0489 #1](../images/q0489/q0489_p366_01.png)


<!-- figure: image #104, PDF page 366, match=text 0.349 -->
<details open>
<summary><b>OCR of the figure image (image #104, PDF page 366)</b></summary>

An encoder RNN in a sequence-to-sequence model has the following specifications:
Embedding dimension $= 10$
Hidden state dimension $= 8$
Vocabulary size $= 12$
How many parameters does the encoder RNN have? (Assume no biases and assume we already have embeddings of all the input words).

</details>

<!-- duplicate/continuation: image #112 (PDF page 381) -> image #104 -->
> _Image #112 (PDF page 381): Exact duplicate of Page 104. — same figure as image #104 above._

[490] Source: 07_BUNDLE 24_paper_1.pdf | Q#7 (ID: 640653902881)

Question 7 : 640653902881
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 176

![image q0490 #1](../images/q0490/q0490_p366_01.png)

[491] Source: 07_BUNDLE 24_paper_1.pdf | Q#8 (ID: 640653902885)

Question 8 : 640653902885
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 3680

![image q0491 #1](../images/q0491/q0491_p366_01.png)

[492] Source: 07_BUNDLE 24_paper_1.pdf | Q#9 (ID: 640653902861)

Question 9 : 640653902861
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer

Accepted Answer : 1 to 1.5

<!-- page 367 -->

![image q0492 #1](../images/q0492/q0492_p367_01.png)

![image q0492 #2](../images/q0492/q0492_p367_02.png)


<!-- figure: image #105, PDF page 367, part 1/2, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #105, PDF page 367)</b></summary>

Consider a Transformer model with the following specifications for the decoder part:

- Input dimension (embedding size): 20
- Number of heads in multi-head attention: 2
- head output dimension: 10
- Dimension of feed-forward network: 16
- Number of layers in the decoder: 3

Assume that each decoder layer contains:

- One multi-head attention mechanism for self-attention.
- One multi-head attention mechanism for encoder-decoder attention.
- One feed-forward network.
- No bias terms are included.

Calculate the total number of parameters in the decoder part.

</details>

[493] Source: 07_BUNDLE 24_paper_1.pdf | Q#10 (ID: 640653902862)

Question 10 : 640653902862
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 2 to 2.2

![image q0493 #1](../images/q0493/q0493_p367_01.png)


<!-- figure: image #105, PDF page 367, part 2/2, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #105, PDF page 367)</b></summary>

Consider a feedforward neural network with the following structure:
One input layer with 2 nodes
One hidden layer with 2 nodes
One output layer with 1 node
All weights and biases are initialized to zero. The activation function used in the hidden layer is the Rectified Linear Unit (ReLU), and the output layer uses the Sigmoid activation for binary classification. The network is trained with a binary cross-entropy loss function.
Two training examples are given: 1. Input vector: $[2, -3]$, true label: $1$ 2. Input vector: $[-1, 1]$, true label: $0$
What will be the value of the total binary cross-entropy loss given these two training examples?

</details>

<!-- figure: image #106, PDF page 367, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #106, PDF page 367)</b></summary>

A neural network has the following structure:

- **Input Layer:** $\mathbf{h_0} = \mathbf{x}$, where $\mathbf{x} \in \mathbb{R}^{100}$
- **Hidden Layers:** Two hidden layers ($\mathbf{h_1}$ and $\mathbf{h_2}$), each with 120 neurons, using the sigmoid activation function.
- **Output Layer:** $\mathbf{O}$ with 8 neurons, using the softmax activation function.

Assuming that all weights between layers $\mathbf{h_2}$ and $\mathbf{O}$ are initialized to $0.2$, with no bias associated with any neuron, what would be the computed cross-entropy loss for a given single data point? If the provided information is insufficient, please enter $-1$.

</details>

<!-- duplicate/continuation: image #109 (PDF page 378) -> image #106 -->
> _Image #109 (PDF page 378): Exact duplicate of Page 106. — same figure as image #106 above._

<!-- page 368 -->

[494] Source: 07_BUNDLE 24_paper_1.pdf | Q#11 (ID: 640653902870)

Question 11 : 640653902870
Total Mark : 3.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 0.02 to 0.22

![image q0494 #1](../images/q0494/q0494_p368_01.png)

[495] Source: 07_BUNDLE 24_paper_1.pdf | Q#18 (ID: 640653902873)

Question 18 : 640653902873
Total Mark : 2.00 | Type : MCQ
OPTIONS :
-0.477, 0
-0.301, 0
0.301, 0
0.477, 0.477
-0.477, 0.477

![image q0495 #1](../images/q0495/q0495_p368_01.png)

[496] Source: 07_BUNDLE 24_paper_1.pdf | Q#25 (ID: 640653902875)

Question 25 : 640653902875
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[497] Source: 07_BUNDLE 24_paper_1.pdf | Q#27 (ID: 640653902877)

Question 27 :
640653902877
Total Mark : 2.00 | Type : MCQ
OPTIONS :

<!-- page 369 -->

![image q0497 #1](../images/q0497/q0497_p369_01.png)

![image q0497 #2](../images/q0497/q0497_p369_02.png)


<!-- figure: image #107, PDF page 369, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #107, PDF page 369)</b></summary>

In a time series prediction task using a GRU (Gated Recurrent Unit) network, the GRU processes input sequences where each input is represented by a 2-dimensional vector ($x_t \in \mathbb{R}^2$). The GRU uses the following formulas for the hidden state and output at time step $t$:

$$i_t = \sigma(W_i s_{t-1} + U_i x_t + b_i)$$
$$o_t = \sigma(W_o s_{t-1} + U_o x_t + b_o)$$
$$\tilde{s}_t = \tanh(U x_t + W(o_t \odot s_{t-1}) + b)$$
$$s_t = (1 - i_t) \odot s_{t-1} + i_t \odot \tilde{s}_t$$
$$\hat{y}_t = V h_t + c$$

where $\odot$ denotes element-wise multiplication. Assume that $h_t \in \mathbb{R}^3$ and $\hat{y}_t \in \mathbb{R}^2$.

If all parameters (including biases) are initialized to zero, what will be the predicted $\hat{y}_4$ at time step 4 (assuming indices start with 1) for the input vector $[1, 0]^T$?

</details>

<!-- duplicate/continuation: image #110 (PDF page 379) -> image #107 -->
> _Image #110 (PDF page 379): Exact duplicate of Page 107. — same figure as image #107 above._

<!-- duplicate/continuation: image #113 (PDF page 384) -> image #107 -->
> _Image #113 (PDF page 384): Exact duplicate of Page 107. — same figure as image #107 above._

[498] Source: 07_BUNDLE 24_paper_1.pdf | Q#28 (ID: 640653902878)

Question 28 :
640653902878
Total Mark : 2.00 | Type : MCQ
OPTIONS :
3 × 2
3 × 4
4 × 3
2 × 4

![image q0498 #1](../images/q0498/q0498_p369_01.png)


<!-- figure: image #108, PDF page 369, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #108, PDF page 369)</b></summary>

If the GRU is modified such that $\hat{y}_t \in \mathbb{R}^4$, and all parameters are initialized randomly, what will be the dimensionality of the weight matrix $V$?

</details>

[499] Source: 07_BUNDLE 24_paper_2.pdf | Q#1 (ID: 640653904136)

Question 1 : 640653904136
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR THIS
SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE SUBJECTS TO
BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT
THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[500] Source: 07_BUNDLE 24_paper_2.pdf | Q#2 (ID: 640653904137)

Question 2 : 640653904137
Total Mark : 0.00 | Type : MCQ
Note: If the base of log is not mentioned, use log base e.

<!-- page 370 -->

OPTIONS :
Instructions has been mentioned above.
This Instructions is just for a reference & not for an evaluation.

![image q0500 #1](../images/q0500/q0500_p370_01.png)

[501] Source: 07_BUNDLE 24_paper_2.pdf | Q#3 (ID: 640653904138)

Question 3 : 640653904138
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer

Accepted Answer : 5

![image q0501 #1](../images/q0501/q0501_p370_01.png)

[502] Source: 07_BUNDLE 24_paper_2.pdf | Q#4 (ID: 640653904141)

Question 4 : 640653904141
Total Mark : 2.00 | Type : SA
Consider a dataset with 150 samples and a batch size of 15. If each minibatch
iteration contributes an average loss of 0.4, what will be the total loss after 15
epochs?
Answer (Numeric):
Answer
Accepted Answer : 60

[503] Source: 07_BUNDLE 24_paper_2.pdf | Q#6 (ID: 640653904150)

Question 6 : 640653904150
Total Mark : 2.00 | Type : SA

In a Skip-gram model with a vocabulary size V = 100, an embedding dimension D
= 10, and a window size of 3 (on each side), using negative sampling with 5
negative samples per positive sample, what is the total number of parameters in
the model?
Answer (Numeric):
Answer
Accepted Answer : 2000

[504] Source: 07_BUNDLE 24_paper_2.pdf | Q#7 (ID: 640653904159)

<!-- page 371 -->

Question 7 : 640653904159
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 176

![image q0504 #1](../images/q0504/q0504_p371_01.png)

[505] Source: 07_BUNDLE 24_paper_2.pdf | Q#8 (ID: 640653904163)

Question 8 : 640653904163
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 3680

![image q0505 #1](../images/q0505/q0505_p371_01.png)

[506] Source: 07_BUNDLE 24_paper_2.pdf | Q#9 (ID: 640653904139)

Question 9 : 640653904139
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer

Accepted Answer : 1 to 1.5

<!-- page 372 -->

![image q0506 #1](../images/q0506/q0506_p372_01.png)

![image q0506 #2](../images/q0506/q0506_p372_02.png)

[507] Source: 07_BUNDLE 24_paper_2.pdf | Q#10 (ID: 640653904140)

Question 10 : 640653904140
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 2 to 2.2

![image q0507 #1](../images/q0507/q0507_p372_01.png)

<!-- page 373 -->

[508] Source: 07_BUNDLE 24_paper_2.pdf | Q#11 (ID: 640653904148)

Question 11 : 640653904148
Total Mark : 3.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 0.02 to 0.22

![image q0508 #1](../images/q0508/q0508_p373_01.png)

[509] Source: 07_BUNDLE 24_paper_2.pdf | Q#18 (ID: 640653904151)

Question 18 : 640653904151
Total Mark : 2.00 | Type : MCQ
OPTIONS :
-0.477, 0
-0.301, 0
0.301, 0
0.477, 0.477
-0.477, 0.477

![image q0509 #1](../images/q0509/q0509_p373_01.png)

[510] Source: 07_BUNDLE 24_paper_2.pdf | Q#25 (ID: 640653904153)

Question 25 : 640653904153
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[511] Source: 07_BUNDLE 24_paper_2.pdf | Q#27 (ID: 640653904155)

Question 27 :
640653904155
Total Mark : 2.00 | Type : MCQ
OPTIONS :

<!-- page 374 -->

![image q0511 #1](../images/q0511/q0511_p374_01.png)

![image q0511 #2](../images/q0511/q0511_p374_02.png)

[512] Source: 07_BUNDLE 24_paper_2.pdf | Q#28 (ID: 640653904156)

Question 28 :
640653904156
Total Mark : 2.00 | Type : MCQ
OPTIONS :
3 × 2
3 × 4
4 × 3
2 × 4

![image q0512 #1](../images/q0512/q0512_p374_01.png)

[513] Source: 07_BUNDLE 24_paper_3.pdf | Q#1 (ID: 640653906025)

Question 1 : 640653906025
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR THIS
SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE SUBJECTS TO
BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT
THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

<!-- page 375 -->

![image q0513 #1](../images/q0513/q0513_p375_01.png)

[514] Source: 07_BUNDLE 24_paper_3.pdf | Q#2 (ID: 640653906026)

Question 2 : 640653906026
Total Mark : 0.00 | Type : MCQ
Note: If the base of log is not mentioned, use log base e.
OPTIONS :
Instructions has been mentioned above.
This Instructions is just for a reference & not for an evaluation.

![image q0514 #1](../images/q0514/q0514_p375_01.png)

[515] Source: 07_BUNDLE 24_paper_3.pdf | Q#3 (ID: 640653906027)

Question 3 : 640653906027
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 5

![image q0515 #1](../images/q0515/q0515_p375_01.png)

[516] Source: 07_BUNDLE 24_paper_3.pdf | Q#4 (ID: 640653906030)

Question 4 : 640653906030
Total Mark : 2.00 | Type : SA
Consider a dataset with 150 samples and a batch size of 15. If each minibatch
iteration contributes an average loss of 0.4, what will be the total loss after 15
epochs?
Answer (Numeric):
Answer
Accepted Answer : 60

<!-- page 376 -->

[517] Source: 07_BUNDLE 24_paper_3.pdf | Q#6 (ID: 640653906039)

Question 6 : 640653906039
Total Mark : 2.00 | Type : SA
In a Skip-gram model with a vocabulary size V = 100, an embedding dimension D
= 10, and a window size of 3 (on each side), using negative sampling with 5
negative samples per positive sample, what is the total number of parameters in
the model?
Answer (Numeric):
Answer
Accepted Answer : 2000

![image q0517 #1](../images/q0517/q0517_p376_01.png)

[518] Source: 07_BUNDLE 24_paper_3.pdf | Q#7 (ID: 640653906048)

Question 7 : 640653906048
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 176

![image q0518 #1](../images/q0518/q0518_p376_01.png)

[519] Source: 07_BUNDLE 24_paper_3.pdf | Q#8 (ID: 640653906052)

Question 8 : 640653906052
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 3680

![image q0519 #1](../images/q0519/q0519_p376_01.png)

[520] Source: 07_BUNDLE 24_paper_3.pdf | Q#9 (ID: 640653906028)

Question 9 : 640653906028
Total Mark : 3.00 | Type : SA
Answer (Numeric):

<!-- page 377 -->

Answer

Accepted Answer : 1 to 1.5

![image q0520 #1](../images/q0520/q0520_p377_01.png)

![image q0520 #2](../images/q0520/q0520_p377_02.png)

[521] Source: 07_BUNDLE 24_paper_3.pdf | Q#10 (ID: 640653906029)

Question 10 : 640653906029
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 2 to 2.2

<!-- page 378 -->

![image q0521 #1](../images/q0521/q0521_p378_01.png)

[522] Source: 07_BUNDLE 24_paper_3.pdf | Q#11 (ID: 640653906037)

Question 11 : 640653906037
Total Mark : 3.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 0.02 to 0.22

![image q0522 #1](../images/q0522/q0522_p378_01.png)

[523] Source: 07_BUNDLE 24_paper_3.pdf | Q#18 (ID: 640653906040)

Question 18 : 640653906040
Total Mark : 2.00 | Type : MCQ
OPTIONS :
-0.477, 0
-0.301, 0
0.301, 0
0.477, 0.477
-0.477, 0.477

![image q0523 #1](../images/q0523/q0523_p378_01.png)

[524] Source: 07_BUNDLE 24_paper_3.pdf | Q#25 (ID: 640653906042)

<!-- page 379 -->

Question 25 : 640653906042
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[525] Source: 07_BUNDLE 24_paper_3.pdf | Q#27 (ID: 640653906044)

Question 27 :
640653906044
Total Mark : 2.00 | Type : MCQ
OPTIONS :

![image q0525 #1](../images/q0525/q0525_p379_01.png)

![image q0525 #2](../images/q0525/q0525_p379_02.png)

[526] Source: 07_BUNDLE 24_paper_3.pdf | Q#28 (ID: 640653906045)

Question 28 :
640653906045
Total Mark : 2.00 | Type : MCQ
OPTIONS :
3 × 2
3 × 4
4 × 3
2 × 4

![image q0526 #1](../images/q0526/q0526_p379_01.png)

[527] Source: 07_BUNDLE 24_paper_4.pdf | Q#1 (ID: 640653907794)

Question 1 : 640653907794
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR THIS
SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE SUBJECTS TO
BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT

<!-- page 380 -->

THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

![image q0527 #1](../images/q0527/q0527_p380_01.png)

[528] Source: 07_BUNDLE 24_paper_4.pdf | Q#2 (ID: 640653907795)

Question 2 : 640653907795
Total Mark : 0.00 | Type : MCQ
Note: If the base of log is not mentioned, use log base e.
OPTIONS :
Instructions has been mentioned above.
This Instructions is just for a reference & not for an evaluation.

![image q0528 #1](../images/q0528/q0528_p380_01.png)

[529] Source: 07_BUNDLE 24_paper_4.pdf | Q#3 (ID: 640653907796)

Question 3 : 640653907796
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 5

![image q0529 #1](../images/q0529/q0529_p380_01.png)

[530] Source: 07_BUNDLE 24_paper_4.pdf | Q#4 (ID: 640653907799)

Question 4 : 640653907799
Total Mark : 2.00 | Type : SA
Consider a dataset with 150 samples and a batch size of 15. If each minibatch

<!-- page 381 -->

iteration contributes an average loss of 0.4, what will be the total loss after 15
epochs?
Answer (Numeric):
Answer
Accepted Answer : 60

[531] Source: 07_BUNDLE 24_paper_4.pdf | Q#6 (ID: 640653907808)

Question 6 : 640653907808
Total Mark : 2.00 | Type : SA
In a Skip-gram model with a vocabulary size V = 100, an embedding dimension D
= 10, and a window size of 3 (on each side), using negative sampling with 5
negative samples per positive sample, what is the total number of parameters in
the model?
Answer (Numeric):
Answer
Accepted Answer : 2000

![image q0531 #1](../images/q0531/q0531_p381_01.png)

[532] Source: 07_BUNDLE 24_paper_4.pdf | Q#7 (ID: 640653907817)

Question 7 : 640653907817
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 176

![image q0532 #1](../images/q0532/q0532_p381_01.png)

[533] Source: 07_BUNDLE 24_paper_4.pdf | Q#8 (ID: 640653907821)

Question 8 : 640653907821
Total Mark : 2.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 3680

<!-- page 382 -->

![image q0533 #1](../images/q0533/q0533_p382_01.png)

[534] Source: 07_BUNDLE 24_paper_4.pdf | Q#9 (ID: 640653907797)

Question 9 : 640653907797
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer

Accepted Answer : 1 to 1.5

![image q0534 #1](../images/q0534/q0534_p382_01.png)

![image q0534 #2](../images/q0534/q0534_p382_02.png)

[535] Source: 07_BUNDLE 24_paper_4.pdf | Q#10 (ID: 640653907798)

<!-- page 383 -->

Question 10 : 640653907798
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 2 to 2.2

![image q0535 #1](../images/q0535/q0535_p383_01.png)

[536] Source: 07_BUNDLE 24_paper_4.pdf | Q#11 (ID: 640653907806)

Question 11 : 640653907806
Total Mark : 3.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 0.02 to 0.22

![image q0536 #1](../images/q0536/q0536_p383_01.png)

[537] Source: 07_BUNDLE 24_paper_4.pdf | Q#18 (ID: 640653907809)

Question 18 : 640653907809
Total Mark : 2.00 | Type : MCQ
OPTIONS :
-0.477, 0
-0.301, 0
0.301, 0
0.477, 0.477
-0.477, 0.477

<!-- page 384 -->

![image q0537 #1](../images/q0537/q0537_p384_01.png)

[538] Source: 07_BUNDLE 24_paper_4.pdf | Q#25 (ID: 640653907811)

Question 25 : 640653907811
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

[539] Source: 07_BUNDLE 24_paper_4.pdf | Q#27 (ID: 640653907813)

Question 27 :
640653907813
Total Mark : 2.00 | Type : MCQ
OPTIONS :

![image q0539 #1](../images/q0539/q0539_p384_01.png)

![image q0539 #2](../images/q0539/q0539_p384_02.png)

[540] Source: 07_BUNDLE 24_paper_4.pdf | Q#28 (ID: 640653907814)

Question 28 :
640653907814
Total Mark : 2.00 | Type : MCQ
OPTIONS :
3 × 2
3 × 4
4 × 3
2 × 4

<!-- page 385 -->

![image q0540 #1](../images/q0540/q0540_p385_01.png)

[541] Source: 08_BUNDLE 19_paper_1.pdf | Q#1 (ID: 640653821165)

Question 1 : 640653821165
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR THIS
SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE SUBJECTS TO
BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT
THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[542] Source: 08_BUNDLE 19_paper_1.pdf | Q#3 (ID: 640653821168)

Question 3 : 640653821168
Total Mark : 3.00 | Type : MCQ

OPTIONS :

[543] Source: 08_BUNDLE 19_paper_1.pdf | Q#9 (ID: 640653821171)

Question 9 : 640653821171
Total Mark : 3.00 | Type : SA
Consider an ensemble consisting of 3 models, where each model has an individual
error rate of 50% on the test set. Assuming a simple majority voting scheme, what
is the probability that a given instance is misclassified by the ensemble? Assume
that the models are independent and their errors are uncorrelated.
Answer (Numeric):
Answer
Accepted Answer : 0.45 to 0.55

[544] Source: 08_BUNDLE 19_paper_1.pdf | Q#10 (ID: 640653821172)

Question 10 : 640653821172
Total Mark : 3.00 | Type : SA
Given the true outputs for a dataset, y = [1,2,3,4], and the predictions from three
different models (A, B, and C) trained on different subsets of the training data, as
follows: Model A predictions: A = [1.1,1.9,3.1,3.9] Model B predictions: B =
[0.9,2.1,2.9,4.1] Model C predictions: C = [2,2,3,4] Calculate the squared bias
(bias2) for these models evaluated in a regression task. Assume that each model
uses the same parameters but is trained on different subsets of the training data.
(Enter your answer up to 3 decimal places.)
Answer (Numeric):
Answer
Accepted Answer : 0.02 to 0.03

[545] Source: 08_BUNDLE 19_paper_1.pdf | Q#12 (ID: 640653821174)

Question 12 : 640653821174
Total Mark : 3.00 | Type : SA
Suppose you have a vocabulary of 10,000 unique words and you want to train a

<!-- page 386 -->

CBOW model with a window size of 2 (on each side) and with an embedding
dimension of 300. How many parameters (weights) will the embedding layer
have?
Answer (Numeric):
Answer
Accepted Answer : 3000000

[546] Source: 08_BUNDLE 19_paper_1.pdf | Q#14 (ID: 640653821176)

<!-- figure: image #114, PDF page 386, match=page-order 0.095 -->
<details open>
<summary><b>OCR of the figure image (image #114, PDF page 386)</b></summary>

Given a scenario where there are 5 possible letters represented as one-hot encoded vectors of length 5, the RNN employs the following formulas for the state vector and output at time step $t$:

$$s_t = \sigma(U x_i + W s_{t-1} + b)$$
$$\hat{y}_t = O(V s_t + c)$$

Here, $\sigma$ and $O$ denote the sigmoid and softmax functions, respectively. Assume that $s_t \in \mathbb{R}^2$ and $y_t \in \mathbb{R}^5$

</details>


Question 14 : 640653821176
Total Mark : 3.00 | Type : SA
In a Skip-gram model with a window size of 2 (on each side), how many unique
pairs of target and context words will be generated for the following sentence:
‘The idea is to die young as late as possible’
Answer (Numeric):
Answer
Accepted Answer : 31

[547] Source: 08_BUNDLE 19_paper_1.pdf | Q#15 (ID: 640653821177)

Question 15 : 640653821177
Total Mark : 3.00 | Type : SA
In a Skip-gram model with a vocabulary of 15000 words, if you choose a negative
sampling rate of 10 negative samples for each positive sample, how many total
samples will be generated for a sentence with 8 unique words and a window size
of 3 (on each side)?
Answer (Numeric):
Answer
Accepted Answer : 396

[548] Source: 08_BUNDLE 19_paper_1.pdf | Q#16 (ID: 640653821178)

Question 16 : 640653821178
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0548 #1](../images/q0548/q0548_p386_01.png)

[549] Source: 08_BUNDLE 19_paper_1.pdf | Q#17 (ID: 640653821179)

Question 17 :
640653821179
Total Mark : 2.00 | Type : SA
With a total of 10 time steps (T = 10, implying prediction for a word of length 9),
what is the total count of parameters (including bias) within the network?
Answer (Numeric):
Answer
Accepted Answer : 31

<!-- page 387 -->

![image q0549 #1](../images/q0549/q0549_p387_01.png)

[550] Source: 08_BUNDLE 19_paper_1.pdf | Q#18 (ID: 640653821180)

Question 18 :
640653821180
Total Mark : 3.00 | Type : MCQ

OPTIONS :

![image q0550 #1](../images/q0550/q0550_p387_01.png)

[551] Source: 08_BUNDLE 19_paper_2.pdf | Q#1 (ID: 640653820784)

Question 1 : 640653820784
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR THIS
SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE SUBJECTS TO
BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT
THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[552] Source: 08_BUNDLE 19_paper_2.pdf | Q#3 (ID: 640653820787)

Question 3 : 640653820787
Total Mark : 3.00 | Type : MCQ

OPTIONS :

[553] Source: 08_BUNDLE 19_paper_2.pdf | Q#9 (ID: 640653820790)

Question 9 : 640653820790
Total Mark : 3.00 | Type : SA
Consider an ensemble consisting of 3 models, where each model has an individual

<!-- page 388 -->

error rate of 50% on the test set. Assuming a simple majority voting scheme, what
is the probability that a given instance is misclassified by the ensemble? Assume
that the models are independent and their errors are uncorrelated.
Answer (Numeric):
Answer
Accepted Answer : 0.45 to 0.55

[554] Source: 08_BUNDLE 19_paper_2.pdf | Q#10 (ID: 640653820791)

Question 10 : 640653820791
Total Mark : 3.00 | Type : SA
Given the true outputs for a dataset, y = [1,2,3,4], and the predictions from three
different models (A, B, and C) trained on different subsets of the training data, as
follows: Model A predictions: A = [1.1,1.9,3.1,3.9] Model B predictions: B =
[0.9,2.1,2.9,4.1] Model C predictions: C = [2,2,3,4] Calculate the squared bias
(bias2) for these models evaluated in a regression task. Assume that each model
uses the same parameters but is trained on different subsets of the training data.
(Enter your answer up to 3 decimal places.)
Answer (Numeric):
Answer
Accepted Answer : 0.02 to 0.03

[555] Source: 08_BUNDLE 19_paper_2.pdf | Q#12 (ID: 640653820793)

Question 12 : 640653820793
Total Mark : 3.00 | Type : SA
Suppose you have a vocabulary of 10,000 unique words and you want to train a
CBOW model with a window size of 2 (on each side) and with an embedding
dimension of 300. How many parameters (weights) will the embedding layer
have?
Answer (Numeric):
Answer
Accepted Answer : 3000000

[556] Source: 08_BUNDLE 19_paper_2.pdf | Q#14 (ID: 640653820795)

Question 14 : 640653820795
Total Mark : 3.00 | Type : SA
In a Skip-gram model with a window size of 2 (on each side), how many unique
pairs of target and context words will be generated for the following sentence:
‘The idea is to die young as late as possible’
Answer (Numeric):
Answer
Accepted Answer : 31

[557] Source: 08_BUNDLE 19_paper_2.pdf | Q#15 (ID: 640653820796)

Question 15 : 640653820796
Total Mark : 3.00 | Type : SA
In a Skip-gram model with a vocabulary of 15000 words, if you choose a negative
sampling rate of 10 negative samples for each positive sample, how many total
samples will be generated for a sentence with 8 unique words and a window size
of 3 (on each side)?
Answer (Numeric):
Answer
Accepted Answer : 396

[558] Source: 08_BUNDLE 19_paper_2.pdf | Q#16 (ID: 640653820797)

<!-- page 389 -->

Question 16 : 640653820797
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0558 #1](../images/q0558/q0558_p389_01.png)

[559] Source: 08_BUNDLE 19_paper_2.pdf | Q#17 (ID: 640653820798)

Question 17 :
640653820798
Total Mark : 2.00 | Type : SA
With a total of 10 time steps (T = 10, implying prediction for a word of length 9),
what is the total count of parameters (including bias) within the network?
Answer (Numeric):
Answer
Accepted Answer : 31

![image q0559 #1](../images/q0559/q0559_p389_01.png)

[560] Source: 08_BUNDLE 19_paper_2.pdf | Q#18 (ID: 640653820799)

Question 18 :
640653820799
Total Mark : 3.00 | Type : MCQ

OPTIONS :

<!-- page 390 -->

![image q0560 #1](../images/q0560/q0560_p390_01.png)

[561] Source: 08_BUNDLE 19_paper_3.pdf | Q#1 (ID: 640653822305)

Question 1 : 640653822305
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR THIS
SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE SUBJECTS TO
BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT
THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[562] Source: 08_BUNDLE 19_paper_3.pdf | Q#4 (ID: 640653822308)

Question 4 : 640653822308
Total Mark : 3.00 | Type : MCQ
OPTIONS :

![image q0562 #1](../images/q0562/q0562_p390_01.png)

[563] Source: 08_BUNDLE 19_paper_3.pdf | Q#8 (ID: 640653822312)

Question 8 : 640653822312
Total Mark : 3.00 | Type : SA
Consider an ensemble consisting of 5 models, where each model has an individual
error rate of 50% on the test set. Assuming a simple majority voting scheme, what
is the probability that a given instance is misclassified by the ensemble? Assume

<!-- page 391 -->

that the models are independent and their errors are uncorrelated.
Answer (Numeric):
Answer
Accepted Answer : 0.45 to 0.55

[564] Source: 08_BUNDLE 19_paper_3.pdf | Q#9 (ID: 640653822313)

Question 9 : 640653822313
Total Mark : 3.00 | Type : SA

Given the true outputs for a dataset, y = [1,2,3,4], and the predictions from three
different models (A, B, and C) trained on different subsets of the training data, as
follows: Model A predictions: A = [1.1,1.9,3.1,3.9] Model B predictions: B =
[0.9,2.1,2.9,4.1] Model C predictions: C = [2,2,3,4] Calculate the average variance
for these models evaluated in a regression task. Assume that each model uses
the same parameters but is trained on different subsets of the training data.
(Enter your answer up to 3 decimal places.)
Answer (Numeric):
Answer
Accepted Answer : 0.05 to 0.07

[565] Source: 08_BUNDLE 19_paper_3.pdf | Q#11 (ID: 640653822315)

Question 11 : 640653822315
Total Mark : 3.00 | Type : SA

Suppose you have a vocabulary of 5,000 unique words and you want to train a
CBOW model with a window size of 3 (on each side) and with an embedding
dimension of 500. How many parameters (weights) will the embedding layer
have?
Answer (Numeric):
Answer
Accepted Answer : 2500000

[566] Source: 08_BUNDLE 19_paper_3.pdf | Q#13 (ID: 640653822317)

Question 13 : 640653822317
Total Mark : 3.00 | Type : SA
In a Skip-gram model with a window size of 2 (on each side), how many unique
pairs of target and context words will be generated for the following sentence:
‘Finish easy questions as early as possible’
Answer (Numeric):
Answer
Accepted Answer : 19

[567] Source: 08_BUNDLE 19_paper_3.pdf | Q#14 (ID: 640653822318)

Question 14 : 640653822318
Total Mark : 3.00 | Type : SA
In a Skip-gram model with a vocabulary of 20000 words, if you choose a negative
sampling rate of 5 negative samples for each positive sample, how many total
samples will be generated for a sentence with 10 words and a window size of 2
(on each side)?
Answer (Numeric):
Answer
Accepted Answer : 204

<!-- page 392 -->

![image q0567 #1](../images/q0567/q0567_p392_01.png)


<!-- figure: image #115, PDF page 392, match=page-order 0.095 -->
<details open>
<summary><b>OCR of the figure image (image #115, PDF page 392)</b></summary>

Given a scenario where there are 8 possible letters represented as one-hot encoded vectors of length 8, the RNN employs the following formulas for the state vector and output at time step $t$:

$$s_t = \sigma(U x_i + W s_{t-1} + b)$$
$$\hat{y}_t = O(V s_t + c)$$

Here, $\sigma$ and $O$ denote the sigmoid and softmax functions, respectively. Assume that $s_t \in \mathbb{R}^2$ and $y_t \in \mathbb{R}^8$

</details>

<!-- duplicate/continuation: image #117 (PDF page 395) -> image #115 -->
> _Image #117 (PDF page 395): Exact duplicate of Page 115. — same figure as image #115 above._

[568] Source: 08_BUNDLE 19_paper_3.pdf | Q#15 (ID: 640653822319)

Question 15 : 640653822319
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0568 #1](../images/q0568/q0568_p392_01.png)

[569] Source: 08_BUNDLE 19_paper_3.pdf | Q#16 (ID: 640653822320)

Question 16 :
640653822320
Total Mark : 2.00 | Type : SA
With a total of 20 time steps (T = 20, implying prediction for a word of length 19),
what is the total count of parameters (including bias) within the network?
Answer (Numeric):
Answer
Accepted Answer : 46

![image q0569 #1](../images/q0569/q0569_p392_01.png)


<!-- figure: image #116, PDF page 392, match=text 0.306 -->
<details open>
<summary><b>OCR of the figure image (image #116, PDF page 392)</b></summary>

If all the parameters (including bias) in the network are initialized to zero, what will be the predicted $\hat{y}_2$ at time step 2 (assume that indices start with 1) for the input $[0, 0, 0, 1, 0, 0, 0, 0]^T$?

</details>

<!-- page 393 -->

[570] Source: 08_BUNDLE 19_paper_3.pdf | Q#17 (ID: 640653822321)

Question 17 :
640653822321
Total Mark : 3.00 | Type : MCQ
OPTIONS :
[0, 0, 0.5, 0.5, 0, 0, 0, 0]T
[0.1, 0.1, 0.1, 0.3, 0.1, 0.1, 0.1,0.1]T
[0, 0, 0, 1, 0, 0, 0, 0]T
[1/8, 1/8, 1/8, 1/8, 1/8, 1/8, 1/8, 1/8]T

![image q0570 #1](../images/q0570/q0570_p393_01.png)

[571] Source: 08_BUNDLE 19_paper_3.pdf | Q#20 (ID: 640653822324)

Question 20 : 640653822324
Total Mark : 2.00 | Type : MCQ

State True or False. GRUs are popular variant of LSTMs in which output and forget
gates are combined.
OPTIONS :
TRUE
FALSE

[572] Source: 08_BUNDLE 19_paper_4.pdf | Q#1 (ID: 640653821467)

Question 1 : 640653821467
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE YOU
HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF
IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

[573] Source: 08_BUNDLE 19_paper_4.pdf | Q#4 (ID: 640653821470)

Question 4 : 640653821470
Total Mark : 3.00 | Type : MCQ
OPTIONS :

<!-- page 394 -->

![image q0573 #1](../images/q0573/q0573_p394_01.png)

[574] Source: 08_BUNDLE 19_paper_4.pdf | Q#8 (ID: 640653821474)

Question 8 : 640653821474
Total Mark : 3.00 | Type : SA

Consider an ensemble consisting of 5 models, where each model has an individual error rate of 50% on the test set.
Assuming a
simple majority voting scheme, what is the probability that a given instance is misclassified by the ensemble? Assume
that the
models are independent and their errors are uncorrelated.
Answer (Numeric):
Answer
Accepted Answer : 0.45 to 0.55

[575] Source: 08_BUNDLE 19_paper_4.pdf | Q#9 (ID: 640653821475)

Question 9 : 640653821475
Total Mark : 3.00 | Type : SA
Given the true outputs for a dataset, y = [1,2,3,4], and the predictions from three different models (A, B, and C) trained
on different
subsets of the training data, as follows: Model A predictions: A = [1.1,1.9,3.1,3.9] Model B predictions: B =
[0.9,2.1,2.9,4.1] Model C
predictions: C = [2,2,3,4] Calculate the average variance for these models evaluated in a regression task. Assume
that each model
uses the same parameters but is trained on different subsets of the training data. (Enter your answer up to 3 decimal
places.)
Answer (Numeric):
Answer
Accepted Answer : 0.05 to 0.07

[576] Source: 08_BUNDLE 19_paper_4.pdf | Q#11 (ID: 640653821477)

Question 11 : 640653821477
Total Mark : 3.00 | Type : SA
Suppose you have a vocabulary of 5,000 unique words and you want to train a CBOW model with a window size of 3
(on each side)
and with an embedding dimension of 500. How many parameters (weights) will the embedding layer have?
Answer (Numeric):

<!-- page 395 -->

Answer
Accepted Answer : 2500000

[577] Source: 08_BUNDLE 19_paper_4.pdf | Q#13 (ID: 640653821479)

Question 13 : 640653821479
Total Mark : 3.00 | Type : SA
In a Skip-gram model with a window size of 2 (on each side), how many unique pairs of target and context words will
be generated
for the following sentence: ‘Finish easy questions as early as possible’
Answer (Numeric):
Answer
Accepted Answer : 19

![image q0577 #1](../images/q0577/q0577_p395_01.png)

[578] Source: 08_BUNDLE 19_paper_4.pdf | Q#14 (ID: 640653821480)

Question 14 : 640653821480
Total Mark : 3.00 | Type : SA
In a Skip-gram model with a vocabulary of 20000 words, if you choose a negative sampling rate of 5 negative
samples for each
positive sample, how many total samples will be generated for a sentence with 10 words and a window size of 2 (on
each side)?
Answer (Numeric):
Answer
Accepted Answer : 204

![image q0578 #1](../images/q0578/q0578_p395_01.png)

[579] Source: 08_BUNDLE 19_paper_4.pdf | Q#15 (ID: 640653821481)

Question 15 : 640653821481
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 396 -->

![image q0579 #1](../images/q0579/q0579_p396_01.png)

[580] Source: 08_BUNDLE 19_paper_4.pdf | Q#16 (ID: 640653821482)

Question 16 : 640653821482
Total Mark : 2.00 | Type : SA
With a total of 20 time steps (T = 20, implying prediction for a word of length 19), what is the total count of parameters
(including
bias) within the network?
Answer (Numeric):
Answer
Accepted Answer : 46

![image q0580 #1](../images/q0580/q0580_p396_01.png)

[581] Source: 08_BUNDLE 19_paper_4.pdf | Q#17 (ID: 640653821483)

Question 17 : 640653821483
Total Mark : 3.00 | Type : MCQ
OPTIONS :
[0, 0, 0.5, 0.5, 0, 0, 0, 0]T
[0.1, 0.1, 0.1, 0.3, 0.1, 0.1, 0.1,0.1]T
[0, 0, 0, 1, 0, 0, 0, 0]T
[1/8, 1/8, 1/8, 1/8, 1/8, 1/8, 1/8, 1/8]T

<!-- page 397 -->

![image q0581 #1](../images/q0581/q0581_p397_01.png)


<!-- figure: image #118, PDF page 397, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #118, PDF page 397)</b></summary>

Which of the following threshold $\theta$ values of MP neuron implements OR Boolean function denoted by $f(\mathbf{x})$? Assume that the number of inputs $x_i$ to the neuron is five and the neuron does not have any inhibitory inputs.

$$f(\mathbf{x}) = \begin{cases} 1, & \text{if } \sum_{i=0}^{4} x_i > \theta \\ 0, & \text{otherwise} \end{cases}$$

</details>

<!-- duplicate/continuation: image #127 (PDF page 404) -> image #118 -->
> _Image #127 (PDF page 404): Exact duplicate of Page 118. — same figure as image #118 above._

[582] Source: 08_BUNDLE 19_paper_4.pdf | Q#20 (ID: 640653821486)

Question 20 : 640653821486
Total Mark : 2.00 | Type : MCQ
State True or False. GRUs are popular variant of LSTMs in which output and forget gates are combined.
OPTIONS :
TRUE
FALSE

[583] Source: 09_BUNDLE 10_paper_1.pdf | Q#1 (ID: 640653698890)

Question 1 : 640653698890
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING
(COMPUTER BASED EXAM)" ARE YOU SURE YOU HAVE TO WRITE EXAM FOR THIS
SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE SUBJECTS TO
BE WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT
THE TOP FOR THE SUBJECTS REGISTERED BY YOU)
OPTIONS :
YES
NO

[584] Source: 09_BUNDLE 10_paper_1.pdf | Q#2 (ID: 640653698891)

Question 2 : 640653698891
Total Mark : 2.00 | Type : MSQ
OPTIONS :
4
3
2
0
1

![image q0584 #1](../images/q0584/q0584_p397_01.png)

[585] Source: 09_BUNDLE 10_paper_1.pdf | Q#3 (ID: 640653698892)

<!-- page 398 -->

Question 3 : 640653698892
Total Mark : 3.00 | Type : MCQ

OPTIONS :
1
2
4
It oscillates and never converges

![image q0585 #1](../images/q0585/q0585_p398_01.png)


<!-- figure: image #119, PDF page 398, part 1/2, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #119, PDF page 398)</b></summary>

Consider two data points $\mathbf{x_1} = \begin{bmatrix} a \\ a \end{bmatrix}$ and $\mathbf{x_2} = -1 * \mathbf{x_1}$, where $a > 0$. The data point $\mathbf{x_1}$ belongs to positive class (denoted as 1) and the datapoint $\mathbf{x_2}$ belongs to negative class (denoted by 0). Suppose that the perceptron learning algorithm is used to find the decision boundary that separates these data points with the following rule,

$$f(\mathbf{x}) = \begin{cases} 1, & \text{if } \mathbf{w^T x} \geq 0, \\ 0 & \mathbf{w^T x} < 0 \end{cases}$$

The algorithm checks $\mathbf{x_1}$ in the first iteration and $\mathbf{x_2}$ in the second iteration and so on. How many times the weights get updated until convergence (That is, the algorithm classifies both the points correctly)? The weights do not include bias.
Assume the weights are initialized to zero

</details>

<!-- duplicate/continuation: image #120 (PDF page 399) -> image #119 -->
> _Image #120 (PDF page 399): Exact duplicate of Page 119. — same figure as image #119 above._

<!-- duplicate/continuation: image #128 (PDF page 404) -> image #119 -->
> _Image #128 (PDF page 404): Top portion of Page 119 (Perceptron problem). — same figure as image #119 above._

<!-- duplicate/continuation: image #129 (PDF page 405) -> image #119 -->
> _Image #129 (PDF page 405): Bottom portion of Page 119 (Sigmoid neuron GD problem). — same figure as image #119 above._

<!-- duplicate/continuation: image #130 (PDF page 405) -> image #128 -->
> _Image #130 (PDF page 405): Exact duplicate of Page 128. — same figure as image #128 above._

[586] Source: 09_BUNDLE 10_paper_1.pdf | Q#4 (ID: 640653698893)

Question 4 : 640653698893
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.68 to 0.72

![image q0586 #1](../images/q0586/q0586_p398_01.png)

![image q0586 #2](../images/q0586/q0586_p398_02.png)


<!-- figure: image #119, PDF page 398, part 2/2, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #119, PDF page 398)</b></summary>

Consider a sigmoid neuron. Suppose that input $x = 10$, output $y = 1$ and the parameters, $w = 0.1, b = 0.1$. The loss function is $L = \frac{1}{2}(y - \hat{y})^2$. Update the parameters once using GD with $\eta = 1$. Enter the sum of updated parameter values. (that is, if $w = 0.01$ and $b = 0.09$ after updating them, then you need to enter the sum $0.1$)

</details>

[587] Source: 09_BUNDLE 10_paper_1.pdf | Q#5 (ID: 640653698894)

Question 5 : 640653698894
Total Mark : 3.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 110502

<!-- page 399 -->

![image q0587 #1](../images/q0587/q0587_p399_01.png)

![image q0587 #2](../images/q0587/q0587_p399_02.png)


<!-- figure: image #121, PDF page 399, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #121, PDF page 399)</b></summary>

The diagram below shows contours of a loss function $\tilde{L}(\theta)$ where, $\tilde{L}(\theta) = L(\theta) + \alpha\Omega(\theta)$. Here, $L(\theta)$ is an un-regularied [sic] loss function and $\Omega(\theta)$ is a regularization term. Suppose we use $L_2$ regularization, then choose the correct statements from the following statements (with respect to this diagram)

*(Figure 1: Contours — Solid elliptical contours of $L(\theta)$ centered at $w^*$ in the first quadrant, tangent at $\tilde{w}$ to dashed circular contours of $\Omega(\theta)$ centered at the origin.)*

### Animated Graph: $L_2$-Regularized Loss Contours ($\tilde{w}$ Tangent Point)

<div id="anim-p121" style="border:1px solid #ccc; padding:10px; border-radius:8px; max-width:480px; background:#fff;">
  <canvas id="canvas-p121" width="420" height="320" style="width:100%; height:auto;"></canvas>
  <div style="margin-top:6px; font-family:sans-serif; font-size:13px;">
    <button onclick="resetP121()">Replay Regularization Sweep</button>
    <span id="info-p121" style="margin-left:10px;"></span>
  </div>
</div>
<script>
(function(){
  const canvas = document.getElementById('canvas-p121');
  const ctx = canvas.getContext('2d');
  const info = document.getElementById('info-p121');
  // Unregularized minimum w* = (1.5, 1.4), quadratic L(w) = 0.5*(w1-1.5)^2 + 1.8*(w2-1.4)^2
  // L2 regularized w_tilde(alpha): w1 = 1.5 / (1 + alpha), w2 = 3.6*1.4 / (3.6 + alpha)
  let alpha = 0;
  window.resetP121 = function(){ alpha = 0; };

  function toX(w1){ return 130 + w1 * 120; }
  function toY(w2){ return 220 - w2 * 100; }

  function draw(){
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    // Axes
    ctx.strokeStyle = '#222'; ctx.lineWidth = 1.3;
    ctx.beginPath(); ctx.moveTo(20, 220); ctx.lineTo(400, 220); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(130, 15); ctx.lineTo(130, 305); ctx.stroke();
    ctx.fillStyle = '#222'; ctx.font = '12px sans-serif';
    ctx.fillText('w₁', 385, 236); ctx.fillText('w₂', 112, 26);

    // Current regularized solution
    const wt1 = 1.5 / (1 + alpha);
    const wt2 = (3.6 * 1.4) / (3.6 + alpha);
    const rNorm = Math.hypot(wt1, wt2);

    // Dashed L2 circles
    ctx.strokeStyle = '#555'; ctx.setLineDash([5,4]); ctx.lineWidth = 1.2;
    [0.4, 0.75, 1.1, rNorm].forEach((r, idx) => {
      ctx.strokeStyle = idx === 3 ? '#0275d8' : '#777';
      ctx.beginPath();
      ctx.ellipse(toX(0), toY(0), r*120, r*100, 0, 0, Math.PI*2);
      ctx.stroke();
    });
    ctx.setLineDash([]);

    // Solid loss ellipses around w* = (1.5, 1.4)
    const lossAtWt = 0.5*(wt1-1.5)*(wt1-1.5) + 1.8*(wt2-1.4)*(wt2-1.4);
    [0.08, 0.25, 0.55, Math.max(0.02, lossAtWt)].forEach((L, idx) => {
      ctx.strokeStyle = idx === 3 ? '#d9534f' : '#444';
      ctx.lineWidth = idx === 3 ? 1.8 : 1.1;
      ctx.beginPath();
      ctx.ellipse(toX(1.5), toY(1.4), Math.sqrt(L/0.5)*120, Math.sqrt(L/1.8)*100, 0, 0, Math.PI*2);
      ctx.stroke();
    });

    // Points w* and w_tilde
    ctx.fillStyle = '#111';
    ctx.beginPath(); ctx.arc(toX(1.5), toY(1.4), 4, 0, Math.PI*2); ctx.fill();
    ctx.fillText('w*', toX(1.5)+6, toY(1.4)+4);

    ctx.fillStyle = '#0275d8';
    ctx.beginPath(); ctx.arc(toX(wt1), toY(wt2), 5, 0, Math.PI*2); ctx.fill();
    ctx.fillText('w̃', toX(wt1)+6, toY(wt2)+12);

    info.textContent = `α = ${alpha.toFixed(2)} | w̃ = (${wt1.toFixed(2)}, ${wt2.toFixed(2)})`;
    if(alpha < 2.2) alpha += 0.015;
    requestAnimationFrame(draw);
  }
  requestAnimationFrame(draw);
})();
</script>

</details>

[588] Source: 09_BUNDLE 10_paper_1.pdf | Q#10 (ID: 640653698897)

Question 10 : 640653698897
Total Mark : 4.00 | Type : MSQ
OPTIONS :

![image q0588 #1](../images/q0588/q0588_p399_01.png)

[589] Source: 09_BUNDLE 10_paper_1.pdf | Q#11 (ID: 640653698899)

Question 11 : 640653698899
Total Mark : 5.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 2.5

<!-- page 400 -->

![image q0589 #1](../images/q0589/q0589_p400_01.png)


<!-- figure: image #122, PDF page 400, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #122, PDF page 400)</b></summary>

Consider an intermediate feature map $H$ obtained after applying convolution operation on the input $X$ using kernel $F$.

$$H = \begin{bmatrix} 1 & 2 & 0 & 0 & -1 & 1 \\ 3 & 0 & 2 & 1 & 3 & 0 \\ 1 & 1 & 0 & 0 & 1 & 0 \\ 1 & -1 & 1 & 2 & 0 & 0 \\ 4 & 0 & 0 & 3 & -2 & 1 \end{bmatrix}$$

Apply the max-pooling operation with stride $s = 2$ and no padding ($p = 0$) and store the resultant output in matrix $H_m$. The prediction $\hat{y}$ is simply the sum of elements in $H_m$. Suppose $\frac{\partial L}{\partial \hat{y}} = 2.5$ (that is, the gradient of loss with respect to the prediction).
What is the gradient $\frac{\partial L}{\partial H_{10}}$ where $H_{10}$ is the element at the 1-st row and 0-th column? If you think the given info is insufficient, enter -1 as the answer.

</details>

<!-- duplicate/continuation: image #131 (PDF page 407) -> image #122 -->
> _Image #131 (PDF page 407): Exact duplicate of Page 122. — same figure as image #122 above._

<!-- duplicate/continuation: image #137 (PDF page 416) -> image #122 -->
> _Image #137 (PDF page 416): Same as Page 122, except $\frac{\partial L}{\partial \hat{y}} = 1.5$. — same figure as image #122 above._

[590] Source: 09_BUNDLE 10_paper_1.pdf | Q#12 (ID: 640653698903)

Question 12 : 640653698903
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0590 #1](../images/q0590/q0590_p400_01.png)

[591] Source: 09_BUNDLE 10_paper_1.pdf | Q#13 (ID: 640653698904)

Question 13 :
640653698904
Total Mark : 2.00 | Type : SA
How many number of parameters are there in the network (excluding bias)?
Answer (Numeric):
Answer
Accepted Answer : 1500

<!-- page 401 -->

![image q0591 #1](../images/q0591/q0591_p401_01.png)


<!-- figure: image #123, PDF page 401, match=page-order 0.11 -->
<details open>
<summary><b>OCR of the figure image (image #123, PDF page 401)</b></summary>

Suppose we use the CBOW (Continuous Bag of words) model shown below to find a distributed vector representation for all the words in the vocabulary. The size of the vocabulary $|V|$ is 150 and all the words in the vocabulary are one hot encoded (as a **column vector**) and fed as input to the network. The output layer uses softmax to produce the probability score for each word given the context. Here, $\mathbf{W_{\text{word}}}$ and $\mathbf{W_{\text{context}}}$ are weight matrices.

```mermaid
flowchart BT
    X["x : [0, 1, 0, ..., 0, 0, 0] ('knows')"] -->|"W_context"| H["h ∈ ℝ⁵"]
    H -->|"W_word"| Out["Softmax Output (|V|=150)"]
```

</details>

[592] Source: 09_BUNDLE 10_paper_1.pdf | Q#14 (ID: 640653698905)

Question 14 :
640653698905
Total Mark : 1.00 | Type : MCQ
The word representation for the 2-nd word in the vocabulary corresponds to

OPTIONS :

![image q0592 #1](../images/q0592/q0592_p401_01.png)

[593] Source: 09_BUNDLE 10_paper_1.pdf | Q#15 (ID: 640653698900)

Question 15 : 640653698900
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 402 -->

![image q0593 #1](../images/q0593/q0593_p402_01.png)

[594] Source: 09_BUNDLE 10_paper_1.pdf | Q#16 (ID: 640653698901)

Question 16 :
640653698901
Total Mark : 2.00 | Type : SA
What is the size of the vocabulary |V |?
Answer (Numeric):
Answer
Accepted Answer : 9

![image q0594 #1](../images/q0594/q0594_p402_01.png)

[595] Source: 09_BUNDLE 10_paper_1.pdf | Q#17 (ID: 640653698902)

Question 17 :
640653698902
Total Mark : 2.00 | Type : MCQ
Suppose we consider the three words (wood,woodchuck, much). Assume we use
one-hot encoded vector representation for all these words. The statement
that,“The cosine similarity between the pair (wood,woodchuck) is greater than the
pair (wood,much)” is
OPTIONS :
True
False

![image q0595 #1](../images/q0595/q0595_p402_01.png)


<!-- figure: image #124, PDF page 402, match=text 0.365 -->
<details open>
<summary><b>OCR of the figure image (image #124, PDF page 402)</b></summary>

Construct a vocabulary $V$ from the following text corpus

- How much wood could a woodchuck chuck
- If a woodchuck could chuck wood
- as much wood as a woodchuck could chuck

</details>

<!-- duplicate/continuation: image #134 (PDF page 414) -> image #124 -->
> _Image #134 (PDF page 414): Combined page containing Page 124 (top) and the RNN sentiment model from Page 125 (bottom, except sentence length is 10 words instead of 15 words). — same figure as image #124 above._

<!-- duplicate/continuation: image #135 (PDF page 414) -> image #134 -->
> _Image #135 (PDF page 414): Exact duplicate of Page 134. — same figure as image #134 above._

<!-- duplicate/continuation: image #140 (PDF page 420) -> image #124 -->
> _Image #140 (PDF page 420): Exact duplicate of Page 124. — same figure as image #124 above._

<!-- duplicate/continuation: image #141 (PDF page 421) -> image #134 -->
> _Image #141 (PDF page 421): Bottom portion of Page 134 (RNN sentiment model with 10-word sentence). — same figure as image #134 above._

[596] Source: 09_BUNDLE 10_paper_1.pdf | Q#18 (ID: 640653698906)

<!-- page 403 -->

Question 18 : 640653698906
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0596 #1](../images/q0596/q0596_p403_01.png)


<!-- figure: image #125, PDF page 402, match=page-order 0.196 -->
<details open>
<summary><b>OCR of the figure image (image #125, PDF page 402)</b></summary>

Suppose that we need to develop an RNN model for sentiment classification tasks. The input to the model is a **sentence composed of 15 words** and the output is the sentiment (positive or negative). Assume that each word is represented as a vector of length $100 \times 1$ and the output labels are one-hot encoded. Further, the state vector $s_t$ and the prediction $\hat{y}_t$ are computed as follows

$$s_t = \sigma(U x_t + W s_{t-1} + b)$$
$$\hat{y}_t = \mathcal{O}(V s_t + c)$$

The state vector $s_t$ is initialized with all zeros of size $50 \times 1$.

</details>

<!-- duplicate/continuation: image #126 (PDF page 403) -> image #125 -->
> _Image #126 (PDF page 403): Exact duplicate of Page 125. — same figure as image #125 above._

[597] Source: 09_BUNDLE 10_paper_1.pdf | Q#19 (ID: 640653698907)

Question 19 :
640653698907
Total Mark : 2.00 | Type : SA

How many parameters (including bias) are there in the network?
Answer (Numeric):
Answer
Accepted Answer : 7652

![image q0597 #1](../images/q0597/q0597_p403_01.png)

[598] Source: 09_BUNDLE 10_paper_2.pdf | Q#1 (ID: 640653698497)

Question 1 : 640653698497
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE YOU
HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF
IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

<!-- page 404 -->

![image q0598 #1](../images/q0598/q0598_p404_01.png)

[599] Source: 09_BUNDLE 10_paper_2.pdf | Q#2 (ID: 640653698498)

Question 2 : 640653698498
Total Mark : 2.00 | Type : MSQ
OPTIONS :
4
3
2
0
1

![image q0599 #1](../images/q0599/q0599_p404_01.png)

[600] Source: 09_BUNDLE 10_paper_2.pdf | Q#3 (ID: 640653698499)

Question 3 : 640653698499
Total Mark : 3.00 | Type : MCQ
OPTIONS :
1
2
4
It oscillates and never converges

![image q0600 #1](../images/q0600/q0600_p404_01.png)

<!-- page 405 -->

![image q0600 #2](../images/q0600/q0600_p405_02.png)

[601] Source: 09_BUNDLE 10_paper_2.pdf | Q#4 (ID: 640653698500)

Question 4 : 640653698500
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.68 to 0.72

![image q0601 #1](../images/q0601/q0601_p405_01.png)

![image q0601 #2](../images/q0601/q0601_p405_02.png)

[602] Source: 09_BUNDLE 10_paper_2.pdf | Q#5 (ID: 640653698501)

Question 5 : 640653698501
Total Mark : 3.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 110502

![image q0602 #1](../images/q0602/q0602_p405_01.png)

<!-- page 406 -->

![image q0602 #2](../images/q0602/q0602_p406_02.png)

[603] Source: 09_BUNDLE 10_paper_2.pdf | Q#10 (ID: 640653698504)

Question 10 : 640653698504
Total Mark : 4.00 | Type : MSQ
OPTIONS :

![image q0603 #1](../images/q0603/q0603_p406_01.png)

[604] Source: 09_BUNDLE 10_paper_2.pdf | Q#11 (ID: 640653698506)

Question 11 : 640653698506
Total Mark : 5.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 2.5

![image q0604 #1](../images/q0604/q0604_p406_01.png)

<!-- page 407 -->

![image q0604 #2](../images/q0604/q0604_p407_02.png)

[605] Source: 09_BUNDLE 10_paper_2.pdf | Q#12 (ID: 640653698510)

Question 12 : 640653698510
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0605 #1](../images/q0605/q0605_p407_01.png)

<!-- page 408 -->

![image q0605 #2](../images/q0605/q0605_p408_02.png)

[606] Source: 09_BUNDLE 10_paper_2.pdf | Q#13 (ID: 640653698511)

Question 13 : 640653698511
Total Mark : 2.00 | Type : SA
How many number of parameters are there in the network (excluding bias)?
Answer (Numeric):
Answer

Accepted Answer : 1500

![image q0606 #1](../images/q0606/q0606_p408_01.png)

<!-- page 409 -->

![image q0606 #2](../images/q0606/q0606_p409_02.png)

[607] Source: 09_BUNDLE 10_paper_2.pdf | Q#14 (ID: 640653698512)

Question 14 : 640653698512
Total Mark : 1.00 | Type : MCQ
The word representation for the 2-nd word in the vocabulary corresponds to
OPTIONS :

![image q0607 #1](../images/q0607/q0607_p409_01.png)

[608] Source: 09_BUNDLE 10_paper_2.pdf | Q#15 (ID: 640653698507)

Question 15 : 640653698507
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0608 #1](../images/q0608/q0608_p409_01.png)

[609] Source: 09_BUNDLE 10_paper_2.pdf | Q#16 (ID: 640653698508)

Question 16 : 640653698508
Total Mark : 2.00 | Type : SA
What is the size of the vocabulary |V |?

<!-- page 410 -->

Answer (Numeric):
Answer
Accepted Answer : 9

![image q0609 #1](../images/q0609/q0609_p410_01.png)

[610] Source: 09_BUNDLE 10_paper_2.pdf | Q#17 (ID: 640653698509)

Question 17 : 640653698509
Total Mark : 2.00 | Type : MCQ
Suppose we consider the three words (wood,woodchuck, much). Assume we use one-hot encoded vector
representation for all
these words. The statement that,“The cosine similarity between the pair (wood,woodchuck) is greater than the pair
(wood,much)” is
OPTIONS :
True

False

![image q0610 #1](../images/q0610/q0610_p410_01.png)

[611] Source: 09_BUNDLE 10_paper_2.pdf | Q#18 (ID: 640653698513)

Question 18 : 640653698513
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0611 #1](../images/q0611/q0611_p410_01.png)

[612] Source: 09_BUNDLE 10_paper_2.pdf | Q#19 (ID: 640653698514)

<!-- page 411 -->

Question 19 : 640653698514
Total Mark : 2.00 | Type : SA
How many parameters (including bias) are there in the network?
Answer (Numeric):
Answer
Accepted Answer : 7652

![image q0612 #1](../images/q0612/q0612_p411_01.png)

[613] Source: 09_BUNDLE 10_paper_3.pdf | Q#1 (ID: 640653699697)

Question 1 : 640653699697
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE YOU
HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF
IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

[614] Source: 09_BUNDLE 10_paper_3.pdf | Q#2 (ID: 640653699698)

Question 2 : 640653699698
Total Mark : 3.00 | Type : MCQ
OPTIONS :
reduces
remains 90o
increases
insufficient information

[615] Source: 09_BUNDLE 10_paper_3.pdf | Q#3 (ID: 640653699700)

Question 3 : 640653699700
Total Mark : 1.00 | Type : MCQ
OPTIONS :
200
100
301
201
300

<!-- page 412 -->

![image q0615 #1](../images/q0615/q0615_p412_01.png)

![image q0615 #2](../images/q0615/q0615_p412_02.png)


<!-- figure: image #132, PDF page 412, part 1/2, match=page-order 0.022 -->
<details open>
<summary><b>OCR of the figure image (image #132, PDF page 412)</b></summary>

The diagram below shows a decision boundary of a perceptron. The weight vector $w$ is perpendicular to the decision boundary initially. The current decision boundary misclassifies some data points. After running the perceptron learning algorithm for a few iterations, the weight gets updated and the corresponding decision boundary separates all the data points correctly. Then the angle between the updated weight vector and its corresponding decision boundary

*(Scatter plot with blue circles $A=(1,1), B=(0.5,1), C=(1,0.5)$ and blue crosses $D=(-0.5,-1), E=(-1,-1), F=(-0.25,0.6)$. Initial decision boundary $w_1 + w_2 = 0$ passes through origin with normal vector $w = (0.5, 0.5)$ pointing into the first quadrant; $F$ is misclassified on the positive side.)*

</details>

<!-- duplicate/continuation: image #138 (PDF page 417) -> image #132 -->
> _Image #138 (PDF page 417): Top portion of Page 132 (Perceptron decision boundary problem & scatter plot). — same figure as image #132 above._

<!-- duplicate/continuation: image #139 (PDF page 418) -> image #132 -->
> _Image #139 (PDF page 418): Bottom portion of Page 132 (100-tower function approximation problem & graph). — same figure as image #132 above._

[616] Source: 09_BUNDLE 10_paper_3.pdf | Q#7 (ID: 640653699706)

Question 7 : 640653699706
Total Mark : 2.00 | Type : MSQ
Select all correct statements about the bias and variance of deep learning models.
OPTIONS :
A model with high bias produces high training error and high validation error
A model with high variance produces high training error and low validationerror
A model with high variance produces low training error and high validationerror
Bias and variance can be both made zero if the underlying distribution of thesamples are known and also the samples
are not corrupted by
noise

![image q0616 #1](../images/q0616/q0616_p412_01.png)


<!-- figure: image #132, PDF page 412, part 2/2, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #132, PDF page 412)</b></summary>

The function $f(x)$ shown below is approximated using 100 tower functions. What is the minimum number of neurons required to construct the network that approximates the function?

*(Smooth curve $f(x)$ over $[-2, 2]$ starting near $-0.85$ at $x=-2$, crossing $0$ near $-1.6$, peaking at $\approx 1.0$ around $x=-0.3$, crossing $0$ near $1.55$, ending near $-0.25$ at $x=2$, filled underneath with 100 vertical reddish-orange tower bars.)*

### Animated Graph 1: Perceptron Decision Boundary Update

<div id="anim-p132a" style="border:1px solid #ccc; padding:10px; border-radius:8px; max-width:460px; background:#fff; margin-bottom:14px;">
  <canvas id="canvas-p132a" width="380" height="360" style="width:100%; height:auto;"></canvas>
  <div style="margin-top:6px; font-family:sans-serif; font-size:13px;">
    <button onclick="resetP132a()">Replay Perceptron Update</button>
    <span id="info-p132a" style="margin-left:10px;"></span>
  </div>
</div>
<script>
(function(){
  const canvas = document.getElementById('canvas-p132a');
  const ctx = canvas.getContext('2d');
  const info = document.getElementById('info-p132a');
  const pos = [{x:1,y:1,l:'A'},{x:0.5,y:1,l:'B'},{x:1,y:0.5,l:'C'}];
  const neg = [{x:-0.5,y:-1,l:'D'},{x:-1,y:-1,l:'E'},{x:-0.25,y:0.6,l:'F'}];
  let prog = 0;
  window.resetP132a = function(){ prog = 0; };

  function toX(x){ return 190 + x * 120; }
  function toY(y){ return 180 - y * 120; }

  function draw(){
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    // Grid & Axes
    ctx.strokeStyle = '#eee'; ctx.lineWidth = 1;
    [-1,-0.5,0.5,1].forEach(v => {
      ctx.beginPath(); ctx.moveTo(toX(v), 20); ctx.lineTo(toX(v), 340); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(20, toY(v)); ctx.lineTo(360, toY(v)); ctx.stroke();
    });
    ctx.strokeStyle = '#333'; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(20, 180); ctx.lineTo(360, 180); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(190, 20); ctx.lineTo(190, 340); ctx.stroke();

    // Interpolate w from (0.5, 0.5) to (0.75, -0.1) so F(-0.25, 0.6) is separated!
    const wx = 0.5 + prog * 0.25;
    const wy = 0.5 - prog * 0.6;
    // Decision boundary wx*x + wy*y = 0 -> perpendicular direction (-wy, wx)
    const dx = -wy, dy = wx, len = Math.hypot(dx, dy);
    const ux = (dx/len)*2, uy = (dy/len)*2;
    ctx.strokeStyle = '#111'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(toX(-ux), toY(-uy)); ctx.lineTo(toX(ux), toY(uy)); ctx.stroke();

    // Weight vector w
    ctx.strokeStyle = '#d9534f'; ctx.lineWidth = 2.2;
    ctx.beginPath(); ctx.moveTo(toX(0), toY(0)); ctx.lineTo(toX(wx), toY(wy)); ctx.stroke();
    ctx.fillStyle = '#d9534f'; ctx.font = 'bold 12px sans-serif';
    ctx.fillText('w', toX(wx)+5, toY(wy)-5);

    // Points
    ctx.font = '12px sans-serif';
    pos.forEach(p => {
      ctx.fillStyle = '#2a52be';
      ctx.beginPath(); ctx.arc(toX(p.x), toY(p.y), 4.5, 0, Math.PI*2); ctx.fill();
      ctx.fillText(p.l, toX(p.x)+6, toY(p.y)-4);
    });
    neg.forEach(p => {
      ctx.strokeStyle = '#2a52be'; ctx.lineWidth = 2;
      const px = toX(p.x), py = toY(p.y);
      ctx.beginPath(); ctx.moveTo(px-4,py-4); ctx.lineTo(px+4,py+4); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(px+4,py-4); ctx.lineTo(px-4,py+4); ctx.stroke();
      ctx.fillStyle = '#2a52be'; ctx.fillText(p.l, px+6, py-4);
    });

    info.textContent = `Angle(w, boundary) = 90° | w = (${wx.toFixed(2)}, ${wy.toFixed(2)})`;
    if(prog < 1) prog += 0.008;
    requestAnimationFrame(draw);
  }
  requestAnimationFrame(draw);
})();
</script>

### Animated Graph 2: 100-Tower Function Approximation

<div id="anim-p132b" style="border:1px solid #ccc; padding:10px; border-radius:8px; max-width:520px; background:#fff;">
  <canvas id="canvas-p132b" width="480" height="280" style="width:100%; height:auto;"></canvas>
  <div style="margin-top:6px; font-family:sans-serif; font-size:13px;">
    <button onclick="resetP132b()">Replay 100 Towers</button>
    <span id="info-p132b" style="margin-left:10px;"></span>
  </div>
</div>
<script>
(function(){
  const canvas = document.getElementById('canvas-p132b');
  const ctx = canvas.getContext('2d');
  const info = document.getElementById('info-p132b');
  const f = (x) => Math.cos(x * 0.9 + 0.2) * 0.85 + 0.15 - 0.1 * x * x;
  let count = 1;
  window.resetP132b = function(){ count = 1; };

  function toX(x){ return 50 + ((x + 2.0) / 4.0) * 390; }
  function toY(y){ return 145 - y * 100; }

  function draw(){
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    // Axes
    ctx.strokeStyle = '#333'; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(40, toY(0)); ctx.lineTo(450, toY(0)); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(toX(0), 20); ctx.lineTo(toX(0), 260); ctx.stroke();

    // Towers
    const total = 100, dx = 4.0 / total;
    for(let i = 0; i < Math.floor(count); i++){
      const x = -2.0 + (i + 0.5) * dx;
      const val = f(x);
      ctx.fillStyle = 'rgba(180, 90, 40, 0.45)';
      ctx.strokeStyle = '#a04010';
      ctx.lineWidth = 0.8;
      const px = toX(-2.0 + i * dx), w = (390 / total);
      const y0 = toY(0), yv = toY(val);
      ctx.fillRect(px, Math.min(y0, yv), w, Math.abs(yv - y0));
      ctx.strokeRect(px, Math.min(y0, yv), w, Math.abs(yv - y0));
    }

    // Target curve f(x)
    ctx.strokeStyle = '#2e7d32'; ctx.lineWidth = 2.2; ctx.beginPath();
    for(let x = -2.0; x <= 2.01; x += 0.02){
      const px = toX(x), py = toY(f(x));
      x === -2.0 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
    }
    ctx.stroke();

    info.textContent = `Towers drawn: ${Math.floor(count)} / 100`;
    if(count < 100) count += 0.8;
    requestAnimationFrame(draw);
  }
  requestAnimationFrame(draw);
})();
</script>

</details>

<!-- page 413 -->

[617] Source: 09_BUNDLE 10_paper_3.pdf | Q#11 (ID: 640653699701)

Question 11 : 640653699701
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0617 #1](../images/q0617/q0617_p413_01.png)

[618] Source: 09_BUNDLE 10_paper_3.pdf | Q#12 (ID: 640653699702)

Question 12 : 640653699702
Total Mark : 2.00 | Type : SA
How many neurons are there in the network? Every neuron in the network has bias associated with it? Note: A
neuron is a
computation unit that takes in some inputs and produces an output.
Answer (Numeric):
Answer
Accepted Answer : 263

![image q0618 #1](../images/q0618/q0618_p413_01.png)

[619] Source: 09_BUNDLE 10_paper_3.pdf | Q#14 (ID: 640653699710)

Question 14 : 640653699710
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0619 #1](../images/q0619/q0619_p413_01.png)

[620] Source: 09_BUNDLE 10_paper_3.pdf | Q#15 (ID: 640653699711)

Question 15 : 640653699711
Total Mark : 2.00 | Type : SA
What is the size of the vocabulary |V |?
Answer (Numeric):
Answer
Accepted Answer : 9

<!-- page 414 -->

![image q0620 #1](../images/q0620/q0620_p414_01.png)

![image q0620 #2](../images/q0620/q0620_p414_02.png)

[621] Source: 09_BUNDLE 10_paper_3.pdf | Q#16 (ID: 640653699712)

Question 16 : 640653699712
Total Mark : 2.00 | Type : MCQ
Suppose we consider the three words (wood,woodchuck, much). Assume we use one-hot encoded vector
representation for all
these words. The statement that,“The cosine similarity between the pair (wood,woodchuck) is greater than the pair
(wood,much)” is
OPTIONS :
True
False

![image q0621 #1](../images/q0621/q0621_p414_01.png)

![image q0621 #2](../images/q0621/q0621_p414_02.png)

[622] Source: 09_BUNDLE 10_paper_3.pdf | Q#17 (ID: 640653699714)

<!-- page 415 -->

Question 17 : 640653699714
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0622 #1](../images/q0622/q0622_p415_01.png)

![image q0622 #2](../images/q0622/q0622_p415_02.png)

[623] Source: 09_BUNDLE 10_paper_3.pdf | Q#18 (ID: 640653699715)

Question 18 : 640653699715
Total Mark : 2.00 | Type : SA
How many parameters (including bias) are there in the network?

Answer (Numeric):
Answer
Accepted Answer : 7652

![image q0623 #1](../images/q0623/q0623_p415_01.png)

![image q0623 #2](../images/q0623/q0623_p415_02.png)


<!-- figure: image #136, PDF page 416, match=page-order 0.138 -->
<details open>
<summary><b>OCR of the figure image (image #136, PDF page 416)</b></summary>

Consider a skip-gram model shown below. Each word in the vocabulary is represented as one-hot vector of size $100 \times 1$. The embedding dimension $h$ is $5 \times 1$. Enter the number of parameters (exclude bias) in the entire network

```mermaid
flowchart BT
    X["x ∈ ℝ¹⁰⁰ : [0, 1, 0, ..., 0, 0, 0] ('on')"] -->|"W_word ∈ ℝ^(k×|V|)"| H["h ∈ ℝ⁵"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y1["he"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y2["sat"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y3["a"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y4["chair"]
```

</details>

<!-- page 416 -->

[624] Source: 09_BUNDLE 10_paper_3.pdf | Q#21 (ID: 640653699713)

Question 21 : 640653699713
Total Mark : 3.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 2500

![image q0624 #1](../images/q0624/q0624_p416_01.png)

[625] Source: 09_BUNDLE 10_paper_3.pdf | Q#22 (ID: 640653699709)

Question 22 : 640653699709
Total Mark : 5.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1.5

![image q0625 #1](../images/q0625/q0625_p416_01.png)

[626] Source: 09_BUNDLE 10_paper_4.pdf | Q#1 (ID: 640653699284)

Question 1 : 640653699284
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE YOU
HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE

<!-- page 417 -->

SUBJECTS TO BE WRITTEN. (IF
IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

[627] Source: 09_BUNDLE 10_paper_4.pdf | Q#2 (ID: 640653699285)

Question 2 : 640653699285
Total Mark : 3.00 | Type : MCQ
OPTIONS :
reduces
remains 90o
increases
insufficient information

[628] Source: 09_BUNDLE 10_paper_4.pdf | Q#3 (ID: 640653699287)

Question 3 : 640653699287
Total Mark : 1.00 | Type : MCQ
OPTIONS :
200
100
301
201
300

![image q0628 #1](../images/q0628/q0628_p417_01.png)

<!-- page 418 -->

![image q0628 #2](../images/q0628/q0628_p418_02.png)

[629] Source: 09_BUNDLE 10_paper_4.pdf | Q#7 (ID: 640653699293)

Question 7 : 640653699293
Total Mark : 2.00 | Type : MSQ
Select all correct statements about the bias and variance of deep learning models.
OPTIONS :
A model with high bias produces high training error and high validation error
A model with high variance produces high training error and low validationerror
A model with high variance produces low training error and high validationerror
Bias and variance can be both made zero if the underlying distribution of thesamples are known and also the samples
are not corrupted by
noise

![image q0629 #1](../images/q0629/q0629_p418_01.png)

[630] Source: 09_BUNDLE 10_paper_4.pdf | Q#11 (ID: 640653699288)

Question 11 : 640653699288
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0630 #1](../images/q0630/q0630_p418_01.png)

[631] Source: 09_BUNDLE 10_paper_4.pdf | Q#12 (ID: 640653699289)

Question 12 : 640653699289
Total Mark : 2.00 | Type : SA
How many neurons are there in the network? Every neuron in the network has bias associated with it? Note: A
neuron is a
computation unit that takes in some inputs and produces an output.

<!-- page 419 -->

Answer (Numeric):
Answer
Accepted Answer : 263

![image q0631 #1](../images/q0631/q0631_p419_01.png)

[632] Source: 09_BUNDLE 10_paper_4.pdf | Q#14 (ID: 640653699297)

Question 14 : 640653699297
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0632 #1](../images/q0632/q0632_p419_01.png)

[633] Source: 09_BUNDLE 10_paper_4.pdf | Q#15 (ID: 640653699298)

Question 15 : 640653699298
Total Mark : 2.00 | Type : SA
What is the size of the vocabulary |V |?
Answer (Numeric):
Answer
Accepted Answer : 9

![image q0633 #1](../images/q0633/q0633_p419_01.png)

![image q0633 #2](../images/q0633/q0633_p419_02.png)

[634] Source: 09_BUNDLE 10_paper_4.pdf | Q#16 (ID: 640653699299)

<!-- page 420 -->

Question 16 : 640653699299
Total Mark : 2.00 | Type : MCQ
Suppose we consider the three words (wood,woodchuck, much). Assume we use one-hot encoded vector
representation for all
these words. The statement that,“The cosine similarity between the pair (wood,woodchuck) is greater than the pair
(wood,much)” is
OPTIONS :
True
False

![image q0634 #1](../images/q0634/q0634_p420_01.png)

![image q0634 #2](../images/q0634/q0634_p420_02.png)

[635] Source: 09_BUNDLE 10_paper_4.pdf | Q#17 (ID: 640653699301)

Question 17 : 640653699301
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0635 #1](../images/q0635/q0635_p420_01.png)

<!-- page 421 -->

![image q0635 #2](../images/q0635/q0635_p421_02.png)

[636] Source: 09_BUNDLE 10_paper_4.pdf | Q#18 (ID: 640653699302)

Question 18 : 640653699302
Total Mark : 2.00 | Type : SA
How many parameters (including bias) are there in the network?

Answer (Numeric):
Answer
Accepted Answer : 7652

![image q0636 #1](../images/q0636/q0636_p421_01.png)

![image q0636 #2](../images/q0636/q0636_p421_02.png)

[637] Source: 09_BUNDLE 10_paper_4.pdf | Q#21 (ID: 640653699300)

Question 21 : 640653699300
Total Mark : 3.00 | Type : SA
Answer (Numeric):

Answer
Accepted Answer : 2500

<!-- page 422 -->

![image q0637 #1](../images/q0637/q0637_p422_01.png)

[638] Source: 09_BUNDLE 10_paper_4.pdf | Q#22 (ID: 640653699296)

Question 22 : 640653699296
Total Mark : 5.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 1.5

![image q0638 #1](../images/q0638/q0638_p422_01.png)

[639] Source: 10_BUNDLE 11_paper_1.pdf | Q#1 (ID: 640653614421)

Question 1 : 640653614421
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE YOU
HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF
IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

<!-- page 423 -->

[640] Source: 10_BUNDLE 11_paper_1.pdf | Q#2 (ID: 640653614422)

<!-- figure: image #143, PDF page 423, part 1/2, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #143, PDF page 423)</b></summary>

The logistic sigmoid function is defined as follows,

$$f(x) = \frac{1}{1 + exp(-(wx + b))}$$

The parameters are initialized to $w = 1 \quad b = 1$. Suppose the loss in [sic] defined as

$$L = \frac{1}{2}(f(x) - y)^2$$

where $y$ is the true value. Compute the gradient of $b$ for the following sample $x = 0.2, y = 0$.

</details>

<!-- duplicate/continuation: image #144 (PDF page 424) -> image #143 -->
> _Image #144 (PDF page 424): Exact duplicate of Page 143. — same figure as image #143 above._

<!-- duplicate/continuation: image #145 (PDF page 424) -> image #143 -->
> _Image #145 (PDF page 424): Top portion of Page 143 (logistic sigmoid gradient of $b$). — same figure as image #143 above._

<!-- duplicate/continuation: image #146 (PDF page 425) -> image #143 -->
> _Image #146 (PDF page 425): Bottom portion of Page 143 (mini-batch GD exponentially decaying learning rate). — same figure as image #143 above._


Question 2 : 640653614422
Total Mark : 2.00 | Type : MCQ
OPTIONS :
0
-6
6
7
-7

[641] Source: 10_BUNDLE 11_paper_1.pdf | Q#4 (ID: 640653614423)

<!-- figure: image #143, PDF page 423, part 2/2, match=page-order 0.026 -->
<details open>
<summary><b>OCR of the figure image (image #143, PDF page 423)</b></summary>

Consider a training set that contains 10 samples to train a neural network. Further, mini-batch GD algorithm has been chosen to update the parameters of the network with a batch size of 2. Suppose that we use an exponentially decaying learning rate scheme $\eta_t = 2\exp(-\frac{t}{4})$ and train the model for 2 epochs. What will be the value of the learning rate $\eta_t$ at the end of the training? Assume, $t$ starts from zero.
Enter the answer to 3 decimal points (that is, if your answer is -0.12145, then enter it as -0.121)

</details>


Question 4 : 640653614423
Total Mark : 3.00 | Type : MSQ
OPTIONS :

![image q0641 #1](../images/q0641/q0641_p423_01.png)

[642] Source: 10_BUNDLE 11_paper_1.pdf | Q#6 (ID: 640653614424)

Question 6 : 640653614424
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.024 to 0.029

![image q0642 #1](../images/q0642/q0642_p423_01.png)

![image q0642 #2](../images/q0642/q0642_p423_02.png)

<!-- page 424 -->

[643] Source: 10_BUNDLE 11_paper_1.pdf | Q#7 (ID: 640653614429)

Question 7 : 640653614429
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.19 to 0.23

![image q0643 #1](../images/q0643/q0643_p424_01.png)

![image q0643 #2](../images/q0643/q0643_p424_02.png)

[644] Source: 10_BUNDLE 11_paper_1.pdf | Q#8 (ID: 640653614433)

Question 8 : 640653614433
Total Mark : 3.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 11648

![image q0644 #1](../images/q0644/q0644_p424_01.png)

<!-- page 425 -->

![image q0644 #2](../images/q0644/q0644_p425_02.png)


<!-- figure: image #147, PDF page 425, part 1/2, match=page-order 0.113 -->
<details open>
<summary><b>OCR of the figure image (image #147, PDF page 425)</b></summary>

Consider an input image of size $256 \times 256 \times 3$, where 3 is the number of channels. Suppose we apply a set of convolution kernels on the input image that generates the output feature maps of size $248 \times 248 \times 32$. How many parameters (including bias) do the kernels have? Assume stride ($s = 1$) and padding $p = 1$.

</details>

<!-- duplicate/continuation: image #171 (PDF page 90) -> image #147 -->
> _Image #171 (PDF page 90): Top portion of Page 147 (convolution parameters on $256 \times 256 \times 3$ input). — same figure as image #147 above._

<!-- duplicate/continuation: image #172 (PDF page 91) -> image #147 -->
> _Image #172 (PDF page 91): Bottom portion of Page 147 (RNN diagram, $W = U = V = \begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix}$, cross-entropy loss question, and two-decimal truncation note). — same figure as image #147 above._

[645] Source: 10_BUNDLE 11_paper_1.pdf | Q#10 (ID: 640653614425)

Question 10 : 640653614425
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0645 #1](../images/q0645/q0645_p425_01.png)

![image q0645 #2](../images/q0645/q0645_p425_02.png)


<!-- figure: image #147, PDF page 425, part 2/2, match=page-order 0.057 -->
<details open>
<summary><b>OCR of the figure image (image #147, PDF page 425)</b></summary>

```mermaid
flowchart LR
    S0["s₀ = [0, 0]ᵀ"] -->|W| S1["s₁"]
    X1["x₁ = [1, 0]ᵀ"] -->|U| S1
    S1 -->|W| S2["s₂"]
    X2["x₂ = [0, 1]ᵀ"] -->|U| S2
    S2 -->|V| Out["ŷ / y = [0, 1]ᵀ"]
```

*(Note: low-resolution text below diagram)*

Suppose the weight matrices $U, V, W$ are initialized as follows

$$W = U = V = \begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix}$$

The state vector $s_t$ is computed as follows

$$s_t = \tanh(U x_t + W s_{t-1})$$

What is the loss value? Use cross entropy loss with natural logarithm.
Note: In all your calculations, consider only the first two decimal places of any number (such as inputs, intermediate results...). That is, if the number is -1.0234, take it as -1.02.

</details>

[646] Source: 10_BUNDLE 11_paper_1.pdf | Q#11 (ID: 640653614426)

Question 11 : 640653614426
Total Mark : 2.00 | Type : SA
How many neurons are there in the network. Every neuron in the network has bias associated with it? Note: A neuron
is a
computation unit that takes in some inputs and produce an output.
Answer (Numeric):
Answer
Accepted Answer : 263

![image q0646 #1](../images/q0646/q0646_p425_01.png)


<!-- figure: image #148, PDF page 426, part 1/2, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #148, PDF page 426)</b></summary>

Suppose all words in the vocabulary are represented using one-hot-encoded vector of size $|V|$. Then compute the ordered pair-wise (that is, Cartesian product of $V \times V$) cosine similarity between word representations and enter their sum.

</details>

<!-- duplicate/continuation: image #149 (PDF page 427) -> image #148 -->
> _Image #149 (PDF page 427): Exact duplicate of Page 148. — same figure as image #148 above._

<!-- duplicate/continuation: image #154 (PDF page 435) -> image #148 -->
> _Image #154 (PDF page 435): Top portion of Page 148 (one-hot pairwise cosine similarity). — same figure as image #148 above._

<!-- duplicate/continuation: image #155 (PDF page 436) -> image #148 -->
> _Image #155 (PDF page 436): Bottom portion of Page 148 (ADAM bias correction). — same figure as image #148 above._

<!-- page 426 -->

[647] Source: 10_BUNDLE 11_paper_1.pdf | Q#14 (ID: 640653614434)

Question 14 : 640653614434
Total Mark : 0.00 | Type : COMPREHENSION
Consider a sentence inside the quote “I may be wrong, and you may be right, and by an effort, we may get nearer to
the truth”
Based on the above data, answer the given subquestions.

![image q0647 #1](../images/q0647/q0647_p426_01.png)


<!-- figure: image #148, PDF page 426, part 2/2, match=page-order 0.067 -->
<details open>
<summary><b>OCR of the figure image (image #148, PDF page 426)</b></summary>

The update rule for the ADAM (Adaptive Moments) optimization algorithm is given below,

$$m_t = \beta_1 m_{t-1} + (1 - \beta_1)\nabla w_t$$
$$v_t = \beta_2 v_{t-1} + (1 - \beta_2)(\nabla w_t)^2$$
$$w_{t+1} = w_t - \frac{\eta}{\sqrt{\hat{v}_t + \epsilon}} \hat{m}_t$$

Here, $0 \leq \beta_1 < 1$ and $0 \leq \beta_2 < 1$ and $t$ starts from zero (that is, $t = 0, 1, 2, \cdots$). Both $m_t$ and $v_t$ are initialized to zero. However, the update rule uses the bias corrected version of $m_t$ and $v_t$. Which of the following is the bias corrected version of $m_t$?

**Helper:**

$$m_t = (1 - \beta_1) \sum_{\tau=0}^{t} \beta_1^{t-\tau} \nabla w_\tau$$

and assume that $E[\nabla w_\tau] = E[\nabla w] \quad \forall \tau$, if required.

</details>

[648] Source: 10_BUNDLE 11_paper_1.pdf | Q#15 (ID: 640653614435)

Question 15 : 640653614435
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 16

![image q0648 #1](../images/q0648/q0648_p426_01.png)

![image q0648 #2](../images/q0648/q0648_p426_02.png)

[649] Source: 10_BUNDLE 11_paper_1.pdf | Q#16 (ID: 640653614436)

<!-- page 427 -->

Question 16 : 640653614436
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 16

![image q0649 #1](../images/q0649/q0649_p427_01.png)

![image q0649 #2](../images/q0649/q0649_p427_02.png)

[650] Source: 10_BUNDLE 11_paper_1.pdf | Q#17 (ID: 640653614430)

Question 17 : 640653614430
Total Mark : 5.00 | Type : MCQ
OPTIONS :

<!-- page 428 -->

![image q0650 #1](../images/q0650/q0650_p428_01.png)

![image q0650 #2](../images/q0650/q0650_p428_02.png)

[651] Source: 10_BUNDLE 11_paper_1.pdf | Q#18 (ID: 640653614431)

Question 18 : 640653614431
Total Mark : 3.00 | Type : MCQ
OPTIONS :
True, due to the presence of noise in the target
True, due to the high variance of the prediction model
False, due to the high variance of the prediction model
False, due to zero mean of the noise added to the target

![image q0651 #1](../images/q0651/q0651_p428_01.png)


<!-- figure: image #150, PDF page 428, match=text 0.36 -->
<details open>
<summary><b>OCR of the figure image (image #150, PDF page 428)</b></summary>

Consider a target variable $y = f(x) + \epsilon$ that is related to $x$, where $\epsilon$ is a random variable (noise) distributed normally. About 1000 points are sampled from the true function $f(x)$ to form a training set. Suppose that a prediction model $\hat{f}(x)$ is sufficiently complex in that $f(x) \subset \hat{f}(x)$. Then, the statement that the training error is lower bounded by $\sigma^2$ (that is, the variance of the noise) is

</details>

<!-- duplicate/continuation: image #151 (PDF page 429) -> image #150 -->
> _Image #151 (PDF page 429): Exact duplicate of Page 150. — same figure as image #150 above._

[652] Source: 10_BUNDLE 11_paper_1.pdf | Q#19 (ID: 640653614437)

Question 19 : 640653614437
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

<!-- page 429 -->

![image q0652 #1](../images/q0652/q0652_p429_01.png)


<!-- figure: image #152, PDF page 429, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #152, PDF page 429)</b></summary>

Consider a model shown below that learns the distributed vector representation of words by learning to predict the target word $v_w$ given the context word $u_c$. Here, $v_w$ and $u_c$ are the vector representation of target word at index $w$ of the output vocabulary and context word at index $c$ of the input vocabulary, respectively.

```mermaid
flowchart BT
    X["x ∈ ℝ^|V| : [0, 1, 0, ..., 0, 0, 0] ('sat')"] -->|"W_context ∈ ℝ^(k×|V|)"| H["h ∈ ℝ^k"]
    H -->|"W_word ∈ ℝ^(|V|×k)"| Y["P(on|sat), P(chair|sat), ..., P(is|sat)"]
```

In the diagram, $|V|$ denotes the size of the vocabulary, $W_{\text{context}}$ and $W_{\text{word}}$ are learnable parameters. The vector representation of all content [sic: context] words are arranged as columns of $W_{\text{context}}$ and the vector representation for all target words are arranged as row vectors in $W_{\text{word}}$. The parameters are initialized randomly. The input $x$ is one-hot-representation of a word in the input vocabulary. Assume that the size of both input and output vocabulary are equal.

Suppose the input is $x$ (one hot representation of context word) and the corresponding label is $y$ (one hot representation of target word).
The quantities $h, u_c, \hat{y}$ are computed as follows,

$$h = u_c = W_{\text{context}} x, \quad z = W_{\text{word}} u_c \quad \hat{y} = \text{softmax}(z)$$

Choose the expression that the model has to minimize using cross entropy loss (Assume natural logarithm where required).

</details>

[653] Source: 10_BUNDLE 11_paper_1.pdf | Q#20 (ID: 640653614438)

Question 20 : 640653614438
Total Mark : 5.00 | Type : MCQ
OPTIONS :

![image q0653 #1](../images/q0653/q0653_p429_01.png)

![image q0653 #2](../images/q0653/q0653_p429_02.png)

[654] Source: 10_BUNDLE 11_paper_1.pdf | Q#21 (ID: 640653614439)

Question 21 : 640653614439
Total Mark : 5.00 | Type : MSQ
OPTIONS :

<!-- page 430 -->

![image q0654 #1](../images/q0654/q0654_p430_01.png)

![image q0654 #2](../images/q0654/q0654_p430_02.png)


<!-- figure: image #153, PDF page 430, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #153, PDF page 430)</b></summary>

Suppose we compute the gradients and update the representations with $\eta = 1$. Choose the correct statement(s)

Suppose the model predicts target word $v_w$ with probability score of 1 (that is, $\hat{y}_w = 1$). Then no elements in $v_w$ will get modified after one iteration (i.e, parameter update).

</details>

<!-- duplicate/continuation: image #156 (PDF page 437) -> image #153 -->
> _Image #156 (PDF page 437): Top portion of Page 153 ("Suppose we compute the gradients..."). — same figure as image #153 above._

<!-- duplicate/continuation: image #157 (PDF page 438) -> image #153 -->
> _Image #157 (PDF page 438): Bottom portion of Page 153 ("Suppose the model predicts target word $v_w$..."). — same figure as image #153 above._

[655] Source: 10_BUNDLE 11_paper_2.pdf | Q#1 (ID: 640653614051)

Question 1 : 640653614051
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE YOU
HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE WRITTEN. (IF
IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE SUBJECTS
REGISTERED BY YOU)
OPTIONS :
YES
NO

[656] Source: 10_BUNDLE 11_paper_2.pdf | Q#2 (ID: 640653614052)

Question 2 : 640653614052
Total Mark : 2.00 | Type : MCQ
OPTIONS :
0
-6
6
7
-7

[657] Source: 10_BUNDLE 11_paper_2.pdf | Q#4 (ID: 640653614053)

Question 4 : 640653614053
Total Mark : 3.00 | Type : MSQ
OPTIONS :

<!-- page 431 -->

![image q0657 #1](../images/q0657/q0657_p431_01.png)

[658] Source: 10_BUNDLE 11_paper_2.pdf | Q#6 (ID: 640653614054)

Question 6 : 640653614054
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.024 to 0.029

![image q0658 #1](../images/q0658/q0658_p431_01.png)

![image q0658 #2](../images/q0658/q0658_p431_02.png)

[659] Source: 10_BUNDLE 11_paper_2.pdf | Q#7 (ID: 640653614059)

Question 7 : 640653614059
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.19 to 0.23

<!-- page 432 -->

![image q0659 #1](../images/q0659/q0659_p432_01.png)

![image q0659 #2](../images/q0659/q0659_p432_02.png)

[660] Source: 10_BUNDLE 11_paper_2.pdf | Q#8 (ID: 640653614063)

Question 8 : 640653614063
Total Mark : 3.00 | Type : SA

Answer (Numeric):
Answer
Accepted Answer : 11648

![image q0660 #1](../images/q0660/q0660_p432_01.png)

![image q0660 #2](../images/q0660/q0660_p432_02.png)

[661] Source: 10_BUNDLE 11_paper_2.pdf | Q#10 (ID: 640653614055)

<!-- page 433 -->

Question 10 : 640653614055
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0661 #1](../images/q0661/q0661_p433_01.png)

![image q0661 #2](../images/q0661/q0661_p433_02.png)

[662] Source: 10_BUNDLE 11_paper_2.pdf | Q#11 (ID: 640653614056)

Question 11 : 640653614056
Total Mark : 2.00 | Type : SA
How many neurons are there in the network. Every neuron in the network has bias associated with it? Note: A neuron
is a
computation unit that takes in some inputs and produce an output.
Answer (Numeric):
Answer
Accepted Answer : 263

![image q0662 #1](../images/q0662/q0662_p433_01.png)

[663] Source: 10_BUNDLE 11_paper_2.pdf | Q#14 (ID: 640653614064)

Question 14 : 640653614064
Total Mark : 0.00 | Type : COMPREHENSION
Consider a sentence inside the quote “I may be wrong, and you may be right, and by an effort, we may get nearer to
the truth”
Based on the above data, answer the given subquestions.

<!-- page 434 -->

![image q0663 #1](../images/q0663/q0663_p434_01.png)

[664] Source: 10_BUNDLE 11_paper_2.pdf | Q#15 (ID: 640653614065)

Question 15 : 640653614065
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 16

![image q0664 #1](../images/q0664/q0664_p434_01.png)

![image q0664 #2](../images/q0664/q0664_p434_02.png)

[665] Source: 10_BUNDLE 11_paper_2.pdf | Q#16 (ID: 640653614066)

Question 16 : 640653614066
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 16

<!-- page 435 -->

![image q0665 #1](../images/q0665/q0665_p435_01.png)

![image q0665 #2](../images/q0665/q0665_p435_02.png)

[666] Source: 10_BUNDLE 11_paper_2.pdf | Q#17 (ID: 640653614060)

Question 17 : 640653614060
Total Mark : 5.00 | Type : MCQ
OPTIONS :

![image q0666 #1](../images/q0666/q0666_p435_01.png)

<!-- page 436 -->

![image q0666 #2](../images/q0666/q0666_p436_02.png)

[667] Source: 10_BUNDLE 11_paper_2.pdf | Q#18 (ID: 640653614061)

Question 18 : 640653614061
Total Mark : 3.00 | Type : MCQ
OPTIONS :
True, due to the presence of noise in the target
True, due to the high variance of the prediction model
False, due to the high variance of the prediction model
False, due to zero mean of the noise added to the target

![image q0667 #1](../images/q0667/q0667_p436_01.png)

[668] Source: 10_BUNDLE 11_paper_2.pdf | Q#19 (ID: 640653614067)

Question 19 : 640653614067
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0668 #1](../images/q0668/q0668_p436_01.png)

[669] Source: 10_BUNDLE 11_paper_2.pdf | Q#20 (ID: 640653614068)

Question 20 : 640653614068
Total Mark : 5.00 | Type : MCQ
OPTIONS :

<!-- page 437 -->

![image q0669 #1](../images/q0669/q0669_p437_01.png)

![image q0669 #2](../images/q0669/q0669_p437_02.png)

[670] Source: 10_BUNDLE 11_paper_2.pdf | Q#21 (ID: 640653614069)

Question 21 : 640653614069
Total Mark : 5.00 | Type : MSQ
OPTIONS :

![image q0670 #1](../images/q0670/q0670_p437_01.png)

<!-- page 438 -->

![image q0670 #2](../images/q0670/q0670_p438_02.png)

[671] Source: 11_BUNDLE 22_paper_1.pdf | Q#1 (ID: 640653565061)

Question 1 : 640653565061
Total Mark : 0.00 | Type : MCQ
THIS IS QUESTION PAPER FOR THE SUBJECT "DEGREE LEVEL : DEEP LEARNING (COMPUTER BASED
EXAM)" ARE YOU SURE
YOU HAVE TO WRITE EXAM FOR THIS SUBJECT? CROSS CHECK YOUR HALL TICKET TO CONFIRM THE
SUBJECTS TO BE
WRITTEN. (IF IT IS NOT THE CORRECT SUBJECT, PLS CHECK THE SECTION AT THE TOP FOR THE
SUBJECTS REGISTERED BY
YOU)
OPTIONS :
YES
NO

[672] Source: 11_BUNDLE 22_paper_1.pdf | Q#2 (ID: 640653565062)

Question 2 : 640653565062
Total Mark : 3.00 | Type : MCQ
Suppose that we implement a three input Boolean function using the Mc-Culloch Pitts (MP) neuron. The graph below
shows the
Number of Correctly Classified (NCC) data points for various values of threshold θ. The threshold θ is incremented by
1 from 0 to 5.
Assume that the neuron does not have any inhibitory input. This graph represents which of the following Boolean
functions?
Suppose that we implement a three input Boolean function using the Mc-Culloch Pitts (MP) neuron. The graph below
shows the
Number of Correctly Classified (NCC) data points for various values of threshold θ. The threshold θ is incremented by
1 from 0 to 5.
Assume that the neuron does not have any inhibitory input. This graph represents which of the following Boolean
functions?
OPTIONS :
NOR
AND
OR
NAND
None of these

[673] Source: 11_BUNDLE 22_paper_1.pdf | Q#3 (ID: 640653565073)

Question 3 : 640653565073
Total Mark : 3.00 | Type : MCQ
Consider the following two sentences • A man was sitting at the bank of the river and gazing at stars in the sky • A
man went to the
bank to check his current balance Suppose we get the word representation for the word bank in both sentences using
CBOW

<!-- page 439 -->

model which was trained as shown in the image below. The model was trained by building a vocabulary that contains
unique words
in the sentences. Then the statement that the word representation for the word bank will be different based on its
context is
Consider the following two sentences • A man was sitting at the bank of the river and gazing at stars in the sky • A
man went to the
bank to check his current balance Suppose we get the word representation for the word bank in both sentences using
CBOW
model which was trained as shown in the image below. The model was trained by building a vocabulary that contains
unique words
in the sentences. Then the statement that the word representation for the word bank will be different based on its
context is

OPTIONS :
TRUE
FALSE
Insufficient information

![image q0673 #1](../images/q0673/q0673_p439_01.png)

<!-- page 440 -->

![image q0673 #2](../images/q0673/q0673_p440_02.png)


<!-- figure: image #158, PDF page 439, match=page-order 0.064 -->
<details open>
<summary><b>OCR of the figure image (image #158, PDF page 439)</b></summary>

$$\hat{y} = \begin{cases} 1, & \text{if } \sum x_i \geq \theta \\ 0, & \text{otherwise} \end{cases}$$

*(Step plot of $\text{NCC}$ vs $\theta$ for $\theta \in [0, 5]$: $\text{NCC}=1$ on $[0,1)$, $8$ on $[1,2)$, $5$ on $[2,3)$, $2$ on $[3,4)$, $1$ on $[4,5]$.)*

### Animated Graph: $\text{NCC}$ vs Threshold $\theta$

<div id="anim-p158" style="border:1px solid #ccc; padding:10px; border-radius:8px; max-width:480px; background:#fff;">
  <canvas id="canvas-p158" width="420" height="280" style="width:100%; height:auto;"></canvas>
  <div style="margin-top:6px; font-family:sans-serif; font-size:13px;">
    <button onclick="resetP158()">Replay Threshold Sweep</button>
    <span id="info-p158" style="margin-left:10px;"></span>
  </div>
</div>
<script>
(function(){
  const canvas = document.getElementById('canvas-p158');
  const ctx = canvas.getContext('2d');
  const info = document.getElementById('info-p158');
  const steps = [[0,1,1],[1,2,8],[2,3,5],[3,4,2],[4,5,1]];
  let thetaMax = 0;
  window.resetP158 = function(){ thetaMax = 0; };

  function toX(th){ return 60 + (th / 5) * 330; }
  function toY(ncc){ return 240 - (ncc / 9) * 200; }

  function draw(){
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    // Grid
    ctx.strokeStyle = '#eee'; ctx.lineWidth = 1;
    [1,2,3,4,5].forEach(x => { ctx.beginPath(); ctx.moveTo(toX(x),25); ctx.lineTo(toX(x),240); ctx.stroke(); });
    [2,4,6,8].forEach(y => { ctx.beginPath(); ctx.moveTo(60,toY(y)); ctx.lineTo(390,toY(y)); ctx.stroke(); });
    // Axes
    ctx.strokeStyle = '#333'; ctx.lineWidth = 1.4;
    ctx.beginPath(); ctx.moveTo(45, 240); ctx.lineTo(400, 240); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(60, 20); ctx.lineTo(60, 250); ctx.stroke();

    ctx.fillStyle = '#333'; ctx.font = '11px sans-serif';
    [0,1,2,3,4,5].forEach(x => ctx.fillText(x, toX(x)-3, 256));
    [2,4,6,8].forEach(y => ctx.fillText(y, 40, toY(y)+4));
    ctx.fillText('NCC', 8, 130); ctx.fillText('θ', 225, 272);

    ctx.strokeStyle = '#111'; ctx.lineWidth = 2.2; ctx.beginPath();
    let started = false, curNCC = 1;
    for(let i=0; i<steps.length; i++){
      const [a, b, val] = steps[i];
      if(thetaMax < a) break;
      const end = Math.min(b, thetaMax);
      if(!started){ ctx.moveTo(toX(a), toY(val)); started = true; }
      else { ctx.lineTo(toX(a), toY(val)); }
      ctx.lineTo(toX(end), toY(val));
      curNCC = val;
    }
    ctx.stroke();

    info.textContent = `θ = ${thetaMax.toFixed(2)} | NCC = ${curNCC}`;
    if(thetaMax < 5) thetaMax = Math.min(5, thetaMax + 0.03);
    requestAnimationFrame(draw);
  }
  requestAnimationFrame(draw);
})();
</script>

</details>

<!-- figure: image #159, PDF page 440, match=page-order 0.0 -->
<details open>
<summary><b>OCR of the figure image (image #159, PDF page 440)</b></summary>

```mermaid
flowchart BT
    X["x ∈ ℝ^(2|V|) : [bank | to]"] -->|"[W_context, W_context] ∈ ℝ^(k×2|V|)"| H["h ∈ ℝ^k"]
    H -->|"W_word ∈ ℝ^(k×|V|)"| Out["P(balance|bank,to), ..., P(river|bank,to)"]
```

</details>

[674] Source: 11_BUNDLE 22_paper_1.pdf | Q#4 (ID: 640653565063)

Question 4 : 640653565063
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.68 to 0.72

![image q0674 #1](../images/q0674/q0674_p440_01.png)

![image q0674 #2](../images/q0674/q0674_p440_02.png)


<!-- figure: image #160, PDF page 440, part 1/2, match=page-order 0.073 -->
<details open>
<summary><b>OCR of the figure image (image #160, PDF page 440)</b></summary>

Consider a sigmoid neuron shown below. The input to the neuron is a real number. Suppose that input $x = 10$, output $y = 1$ and the parameters, $w = 0.1, b = 0.1$. Update the parameters once using GD with $\eta = 1$. Enter the sum of updated parameter values. The loss function is $L = \frac{1}{2}(y - \hat{y})^2$.

```mermaid
flowchart LR
    X["x"] -->|w| N(("σ(·)"))
    One["1"] -->|b| N
    N --> Y["ŷ"]
```

</details>

<!-- duplicate/continuation: image #161 (PDF page 441) -> image #160 -->
> _Image #161 (PDF page 441): Exact duplicate of Page 160. — same figure as image #160 above._

<!-- duplicate/continuation: image #162 (PDF page 441) -> image #160 -->
> _Image #162 (PDF page 441): Top portion of Page 160 (sigmoid neuron problem & diagram). — same figure as image #160 above._

<!-- duplicate/continuation: image #163 (PDF page 442) -> image #160 -->
> _Image #163 (PDF page 442): Bottom portion of Page 160 (CNN model parameter count). — same figure as image #160 above._

[675] Source: 11_BUNDLE 22_paper_1.pdf | Q#5 (ID: 640653565074)

Question 5 : 640653565074
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 15320

<!-- page 441 -->

![image q0675 #1](../images/q0675/q0675_p441_01.png)

![image q0675 #2](../images/q0675/q0675_p441_02.png)


<!-- figure: image #160, PDF page 440, part 2/2, match=page-order 0.028 -->
<details open>
<summary><b>OCR of the figure image (image #160, PDF page 440)</b></summary>

A CNN model takes an input image of size $100 \times 100$. The first convolution layer uses 30 kernels(filters) each of size $3 \times 3$, the output from the first convolution layer is passed as an input to the second convolution layer. The second convolution layer uses 20 kernels each of size $5 \times 5$. How many parameters (including bias) are there in the network? Assume stride=1, padding=0 if required.

</details>

[676] Source: 11_BUNDLE 22_paper_1.pdf | Q#6 (ID: 640653565075)

Question 6 : 640653565075
Total Mark : 3.00 | Type : SA
Consider a skip-gram model shown below. Each word in the vocabulary is represented as one-hot vector of size
100×1. The
embedding dimension h is 5×1. Enter the number of parameters (exclude bias) in the entire network

Consider a skip-gram model shown below. Each word in the vocabulary is represented as one-hot vector of size
100×1. The
embedding dimension h is 5×1. Enter the number of parameters (exclude bias) in the entire network
Answer (Numeric):
Answer
Accepted Answer : 2500

![image q0676 #1](../images/q0676/q0676_p441_01.png)

<!-- page 442 -->

![image q0676 #2](../images/q0676/q0676_p442_02.png)

[677] Source: 11_BUNDLE 22_paper_1.pdf | Q#7 (ID: 640653565064)

Question 7 : 640653565064
Total Mark : 0.00 | Type : COMPREHENSION
Based on the above data, answer the given subquestions.

![image q0677 #1](../images/q0677/q0677_p442_01.png)

![image q0677 #2](../images/q0677/q0677_p442_02.png)

[678] Source: 11_BUNDLE 22_paper_1.pdf | Q#8 (ID: 640653565065)

Question 8 : 640653565065
Total Mark : 3.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 9670

<!-- page 443 -->

![image q0678 #1](../images/q0678/q0678_p443_01.png)

![image q0678 #2](../images/q0678/q0678_p443_02.png)

[679] Source: 11_BUNDLE 22_paper_1.pdf | Q#11 (ID: 640653565068)

Question 11 : 640653565068
Total Mark : 3.00 | Type : MSQ
The plot below shows contours of a function f(w, b). Choose the correct statements
The plot below shows contours of a function f(w, b). Choose the correct statements
OPTIONS :
There might be two flat minima
There might be two flat maxima
There is one flat maxima
There is one flat minima

<!-- page 444 -->

![image q0679 #1](../images/q0679/q0679_p444_01.png)

[680] Source: 11_BUNDLE 22_paper_1.pdf | Q#14 (ID: 640653565070)

Question 14 : 640653565070
Total Mark : 0.00 | Type : COMPREHENSION
A text corpus contained the following two sentences. • In science if you know what you are doing you should not be
doing it • In
engineering if you do not know what you are doing you should not be doing it Based on the above data, answer the
given
subquestions.

[681] Source: 11_BUNDLE 22_paper_1.pdf | Q#15 (ID: 640653565071)

Question 15 : 640653565071
Total Mark : 2.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 14

[682] Source: 11_BUNDLE 22_paper_1.pdf | Q#16 (ID: 640653565072)

Question 16 : 640653565072
Total Mark : 3.00 | Type : MSQ
Suppose we build a co-occurrence matrix of size m × n, where each row corresponds to a word in the vocabulary and
the columns
corresponds to the context of the word. Which of the following could be a valid size of the co-occurrence matrix
(select all correct
answers)?
OPTIONS :
32 × 32
32 × 14
14 × 32
14 × 14
14 × 13
13 × 14
14 × 7
7 × 14

<!-- page 445 -->

![image q0682 #1](../images/q0682/q0682_p445_01.png)


<!-- figure: image #164, PDF page 445, match=page-order 0.097 -->
<details open>
<summary><b>OCR of the figure image (image #164, PDF page 445)</b></summary>

*(Same RNN diagram as Page 147, larger)*

```mermaid
flowchart LR
    S0["s₀ = [0, 0]ᵀ"] -->|W| S1["s₁"]
    X1["x₁ = [1, 0]ᵀ"] -->|U| S1
    S1 -->|W| S2["s₂"]
    X2["x₂ = [0, 1]ᵀ"] -->|U| S2
    S2 -->|V| Out["y = [0, 1]ᵀ"]
```

Suppose the weight matrices $U, V, W$ are initialized as follows

$$W = U = V = \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$$

*(Note: low-resolution matrix signs; in Page 147 & Page 172 the signs appear as $\begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix}$.)*

The state vector $s_t$ is computed as follows

$$s_t = \tanh(U x_t + W s_{t-1})$$

Note: In all your calculations, consider only the first two decimal places of any number (such as inputs, intermediate results...). That is, if the number is -1.0234, take it as -1.02.

</details>

[683] Source: 11_BUNDLE 22_paper_1.pdf | Q#19 (ID: 640653565078)

Question 19 : 640653565078
Total Mark : 5.00 | Type : SA
Answer (Numeric):
Answer
Accepted Answer : 0.80 to 0.92

![image q0683 #1](../images/q0683/q0683_p445_01.png)

