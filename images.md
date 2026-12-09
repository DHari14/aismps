# PDF OCR & Interactive Diagrams

> **Note on Structure & Visualizations:**
> - All **172 pages** are indexed and transcribed below in order. Exact duplicate pages reference their first occurrence so the document remains concise and readable.
> - **Network & Architecture Diagrams** are rendered using **Mermaid.js** (` ```mermaid `).
> - **Graphs, Loss Contours, Optimization Trajectories, Function Approximations, and Decision Boundaries** include **self-contained HTML5 Canvas + JavaScript animations** (`requestAnimationFrame` with interactive **Replay** controls) embedded directly in Markdown.

---

## Page 1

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

---

## Page 2

If the dimension of the output of the multi-head self attention module is $5 \times x$, enter the value of $x$. Note that this is the final output produced by the entire module.

---

## Page 3

Consider the masked self attention mechanism in the decoder of the transformer architecture during training. The sequence length is 6. Let $M$ be the mask, a $6 \times 6$ matrix. $M_{ij}$ refers to the element in the $i^{th}$ row and $j^{th}$ column. Indices begin from 1.

---

## Page 4

> *Exact duplicate of Page 1.*

---

## Page 5

> *Exact duplicate of Page 2.*

---

## Page 6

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

---

## Page 7

Consider a sigmoid neuron with three inputs and weight vector $w = (-2, 2, 1)$. Ignore the bias. Among all inputs with unit norm, let $x^* = (a, b, c)$ be the unit-norm vector that maximizes the neuron's output. Use L2 norm.

Enter your answer correct to two decimal places for the given sub-questions.

---

## Page 8

> *Exact duplicate of Page 6.*

---

## Page 9

A dataset is given by

$$X = \begin{bmatrix} 1 & 2 & 0 & 5 & 0 \\ 1 & 0 & 3 & 0 & 0 \\ 1 & 1 & 0 & 1 & 1 \\ 1 & -1 & 0 & 0 & 0 \end{bmatrix}, \quad y = \begin{bmatrix} 10 \\ 6 \\ 5 \\ 2 \end{bmatrix}$$

The rows of $X$ represent samples and the columns represent features, with the first column corresponds the bias term. We use a linear regression neuron where the prediction $\hat{y}_i$ for a sample $x_i$ is given by the linear combination $\hat{y}_i = z_i = \sum_{j=0}^{4} w_j x_{ij}$.

The weights are updated using Stochastic Gradient Descent (SGD) for one epoch (i.e., once for each of the 4 samples). The loss function is the Mean Squared Error, $L = (\hat{y} - y)^2$. If all weights are initialized to $w_j = 0.5$, which of the following weights is updated the *fewest* number of times?

---

## Page 10

> *Exact duplicate of Page 7.*

---

## Page 11

If all the parameters (including bias) in the network are initialized to zero, what will be the total loss after 10 time steps (assume that indices start with 1) for the input $[0, 0, 1, 0, 0, 0]^T$? The ground truth ($y \in \mathbb{R}^5$) for each time step is given by the following sequence $[y_0, y_4, y_1, y_2, y_3, y_4, y_4, y_4, y_2, y_3]$. Assume the loss to be cross-entropy at each time step. (Use natural log and write the answer correct up to two decimal places.) each $y$ is one-hot encoder (i.e $y_0 \text{ means } = [1, 0, 0, 0, 0]^T$)

---

## Page 12

Given the following probabilities for a word pair $(w_i, w_j)$:

- $p(w_i, w_j) = 0.02$
- $p(w_i) = 0.2$
- $p(w_j) = 0.3$

Calculate the PMI and PPMI for $(w_i, w_j)$.

---

## Page 13

Consider a neural network with three hidden layers and one output layer. The hidden layers contain 100 neurons each. Suppose we have a square image of size $30 \times 30$ containing either a cat (class-1) or a dog (class-2). The neural network is designed to recognize it by outputting a probability distribution over two classes using softmax activation at the output layer. The input image is flattened into an array of size 900. Assume that all neurons in the network have bias associated with them and use the sigmoid activation function in the hidden layers. How many parameters are there in the network?

---

## Page 14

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

---

## Page 15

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

---

## Page 16

> *Combined page containing the text of **Page 13** (top) and the problem & figure of **Page 14** (bottom).*

---

## Page 17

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

---

## Page 18

Consider a sigmoid function

$$f(x) = \frac{1}{1 + e^{-(wx + b)}}$$

Suppose that $w$ is restricted to take only negative values ($w < 0$). Suppose further that we define the steepness of the curve as absolute value of the slope. Then, select all the correct statements about the function

---

## Page 19

Suppose that we use Dropout scheme to regularize the deep learning model. Assume that the dropout probability $p = 0.75$ for all the layers in the model and the model is trained using a Stochastic Gradient Descent (SGD) optimizer. Choose the correct statements about Dropout regularization.

---

## Page 20

> *Combined page containing **Page 14** (top) and **Page 15** (bottom).*

---

## Page 21

> *Exact duplicate of Page 19.*

---

## Page 22

Which of the following threshold $\theta$ value of MP neuron implements AND Boolean function denoted by $f(\mathbf{x})$? Assume that the number of inputs $x_i$ to the neuron is seven and the neuron does not have any inhibitory inputs.

$$f(\mathbf{x}) = \begin{cases} 1, & \text{if } \sum_{i=0}^{6} x_i > \theta \\ 0, & \text{otherwise} \end{cases}$$

---

## Page 23

```mermaid
flowchart BT
    X["x ∈ ℝ¹⁰⁰ : [0, 1, 0, ..., 0, 0, 0] ('on')"] -->|"W_word ∈ ℝ^(k×|V|)"| H["h ∈ ℝ⁵"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y1["he"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y2["sat"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y3["a"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y4["chair"]
```

A neural network contains an input layer $\mathbf{h_0} = \mathbf{x}$, five hidden layers $(\mathbf{h_1}, \mathbf{h_2}, \cdots, \mathbf{h_5})$ and an output layer $\mathbf{O}$. All the hidden layers use Relu activation and the output layer uses softmax activation.

---

## Page 24

Compute the gradients for the weight matrix, that is $\nabla V$ and enter the sum of its (main) diagonal elements?

---

## Page 25

Assume a Feed-Forward Network (FFN) follows the Multi-Head Attention layer in the encoder. The FFN consists of two linear transformations:

$$\text{FFN}(x) = \max(0, xW_1 + b_1)W_2 + b_2$$

$$\text{where } W_1 \in \mathbb{R}^{d_{\text{model}} \times d_{\text{ff}}}, \quad W_2 \in \mathbb{R}^{d_{\text{ff}} \times d_{\text{model}}}$$

Calculate the total number of parameters in the FFN layer (including bias terms), where $d_{\text{ff}} = 256$ and $d_{\text{model}} = 64$.

$$W = \begin{bmatrix} \text{good} & \text{bad} & \text{ugly} \\ 1 & 0 & -1 \\ -1 & 1 & 0 \end{bmatrix}, \quad C = \begin{bmatrix} \text{good} & \text{bad} & \text{ugly} \\ 1 & -1 & 1 \\ 1 & -1 & -1 \end{bmatrix}$$

---

## Page 26

A sequence of length $T = 3$ has token embeddings arranged as rows of

$$X = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \\ 2 & 0 & 1 \end{bmatrix} \in \mathbb{R}^{T \times d_{\text{model}}}, \quad d_{\text{model}} = 3.$$

A single-head self-attention module computes queries, keys, and values as

$$Q = X W_Q, \quad K = X W_K, \quad V = X W_V,$$

where $W_Q, W_K, W_V \in \mathbb{R}^{d_{\text{model}} \times d_k}$ with $d_k = 2$, so that $Q, K, V \in \mathbb{R}^{T \times d_k}$. The $i$-th row of $Q$ (respectively $K, V$) is the query $q_i$ (respectively key $k_i$, value $v_i$) for token $i$. The parameter matrices are

$$W_Q = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{bmatrix}, \quad W_K = \begin{bmatrix} 1 & 1 \\ 0 & 1 \\ 1 & 0 \end{bmatrix}, \quad W_V = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix}.$$

Scaled dot-product attention computes the output for query $q_i$ as

$$z_i = \sum_{j=1}^{T} \alpha_{ij} v_j, \quad \alpha_{ij} = \frac{\exp(q_i \cdot k_j / \sqrt{d_k})}{\sum_{m=1}^{T} \exp(q_i \cdot k_m / \sqrt{d_k})},$$

with scale factor $\sqrt{d_k} = \sqrt{2}$.

---

## Page 27

Compute the attention output vector $z_1 = \begin{bmatrix} z_{11} \\ z_{12} \end{bmatrix}$ for query $q_1$, and enter the sum of its two components $z_{11} + z_{12}$, correct to two decimal places.

---

## Page 28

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

---

## Page 29

> *Exact duplicate of Page 28.*

---

## Page 30

In an encoder-decoder model with additive attention, the encoder processes a source sequence and produces hidden states $e_1, e_2, \dots, e_n \in \mathbb{R}^d$. At each decoder time step $t$, the decoder's previous hidden state $s_{t-1} \in \mathbb{R}^d$ is used to compute a scalar attention score for each encoder state:

$$e_{jt} = V_{\text{att}}^\top \tanh(U_{\text{att}} s_{t-1} + W_{\text{att}} e_j),$$

where $U_{\text{att}}, W_{\text{att}} \in \mathbb{R}^{d \times d}$ and $V_{\text{att}} \in \mathbb{R}^d$ are learned parameters. The scores are converted to attention weights via softmax,

$$\alpha_{jt} = \frac{\exp(e_{jt})}{\sum_{j'=1}^{n} \exp(e_{j't})},$$

and the context vector at step $t$ is

$$c_t = \sum_{j=1}^{n} \alpha_{jt} e_j.$$

Suppose $d = 2, n = 3, U_{\text{att}} = W_{\text{att}} = I_2$, and $V_{\text{att}} = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$. At decoder step $t$, $s_{t-1} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, and the encoder states are

$$e_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \quad e_2 = \begin{bmatrix} -1 \\ 1 \end{bmatrix}, \quad e_3 = \begin{bmatrix} 2 \\ -1 \end{bmatrix}.$$

Use the following values: $\tanh(1) = 0.7616, \tanh(2) = 0.9640, \tanh(0) = 0$, $\tanh(-1) = -0.7616$; $e^{1.5232} \approx 4.587, e^{0.2024} \approx 1.224, e^{0.9640} \approx 2.622$.

---

## Page 31

Consider a vanilla RNN with hidden state equations

$$a_j = W s_{j-1}, \qquad s_j = \sigma(a_j),$$

where $a_j \in \mathbb{R}^2$ is the pre-activation, $\sigma$ is the logistic sigmoid applied element-wise, $W \in \mathbb{R}^{2 \times 2}$ is the weight matrix, and the hidden state $s_j \in \mathbb{R}^2$. From the BPTT derivation, the Jacobian of $s_j$ with respect to $s_{j-1}$ is

$$\frac{\partial s_j}{\partial s_{j-1}} = \text{diag}(\sigma'(a_j)) W.$$

For the questions given, assume $\sigma'(a_{j,i}) = 0.5$ for every hidden unit $i$ at every time step $j$.

---

## Page 32

> *Exact duplicate of Page 31.*

---

## Page 33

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

---

## Page 34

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

---

## Page 35

| Column I | Column II |
| :--- | :--- |
| (P) Multi-Head Attention (Encoder) | (1) Queries come from decoder representations, while keys and values come from encoder outputs |
| (Q) Masked Multi-Head (Self) Attention | (2) Used in decoder to prevent access to future target tokens during training |
| (R) Multi-Head (Cross) Attention | (3) Used in encoder where each source token can attend to all source tokens |
| (S) Feed Forward Network | (4) Applied position-wise after attention sublayer inside encoder/decoder layer |

---

## Page 36

$$X = \begin{bmatrix} 2 & 1 & 0 & 1 & 2 \\ 3 & 2 & 1 & 0 & 1 \\ 0 & 1 & 2 & 3 & 2 \\ 1 & 0 & 1 & 2 & 1 \\ 2 & 1 & 0 & 1 & 0 \end{bmatrix}, \quad y = 1, \quad W = \begin{bmatrix} 1 & -3 & 0 \\ 0 & 1 & -2 \\ 1 & 0 & 2 \end{bmatrix}.$$

---

## Page 37

> *Exact duplicate of Page 36.*

---

## Page 38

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

---

## Page 39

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

---

## Page 40

$$X = \begin{bmatrix} 1 & -1 & 2 & 0 \\ 0 & 2 & 1 & -1 \\ 1 & 0 & -1 & 2 \\ 2 & 1 & 0 & -2 \end{bmatrix}, \quad K = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{bmatrix}$$

$$W_{\text{in}} = \begin{bmatrix} 0.5 & 1 \\ 1 & 0.5 \\ -1 & -1 \\ 0 & 2 \\ 1.5 & -0.5 \\ 1 & -2 \\ -0.5 & 1 \\ -1 & 1 \end{bmatrix}$$

---

## Page 41

Given the input matrix $X$ and kernel $K$:

$$X = \begin{bmatrix} 2 & 1 & 0 & 1 \\ 0 & 1 & -1 & 0 \\ 3 & 2 & 1 & -1 \\ 1 & 0 & -2 & 2 \end{bmatrix}, \quad K = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$$

- Perform convolution of $K$ over $X$ with stride $= 1$ and no padding to get matrix $A$.
- Apply **average pooling** on all of $A$ to produce scalar $B$.
- Apply the **ReLU activation** on $B$ to obtain final output $\hat{y}$.

If $\frac{\partial L}{\partial \hat{y}} = 2$, compute $\frac{\partial L}{\partial K_{11}}$, where $K_{11}$ is the centre element of the kernel. Submit the final answer correct to two decimal places.

---

## Page 42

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

---

## Page 43

Normalize the attention scores using the softmax function to obtain the attention weights $\alpha_{tj}$. submit $\alpha_{t1}$ (i.e first element of $\alpha$ vector). Submit the final answer correct to two decimal places.

$$\alpha_{tj} = \text{align}(s_{t-1}, h_j) = \frac{\exp(\text{score}(s_{t-1}, h_j))}{\sum_{i=1}^{n} \exp(\text{score}(s_{t-1}, h_i))}$$

---

## Page 44

Calculate the context vector $c_t$

$$c_t = \sum_{j=1}^{n} \alpha_{tj} h_j$$

Provide the sum all the elements of $c_t$. Submit the final answer correct to two decimal places.

---

## Page 45

> *Combined page containing **Page 43** (top) and **Page 44** (bottom).*

---

## Page 46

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

---

## Page 47

Given an input array $X$ and a kernel/filter $K$ as follows:

$$X = \begin{bmatrix} -1 & -1 & 0 & 2 \\ -2 & 1 & 0 & 0 \\ 1 & -1 & -1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

$$K = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{bmatrix}$$

- Convolve the kernel $K$ over the input $X$ with a stride $s = 1$ and no padding to obtain matrix $A$.
- Apply average pooling on $A$ to produce matrix $B$.
- Pass $B$ through the sigmoid (logistic) function to get the final output $\hat{y}$.

Given that $\frac{\partial L}{\partial \hat{y}} = -1$, determine the value of $\frac{\partial L}{\partial K_{00}}$, where $K_{00}$ is the element of $K$ at index $(0, 0)$.

---

## Page 48

```mermaid
flowchart LR
    G["good"] --> C1["CBOW<br/>model"]
    C1 --> W1["word₁"]
    W1 --> C2["CBOW<br/>model"]
    C2 --> W2["word₂"]
    W2 --> C3["CBOW<br/>model"]
    C3 --> W3["word₃"]
```

---

## Page 49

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

---

## Page 50

Find $\frac{\partial L}{\partial w}$.

**Hint:** Expressing $\hat{y}$ as a function of $u, v, w$, and then computing the partial derivative might help.

---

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

---

## Page 51

Find $\frac{\partial f}{\partial w_1}$ and evaluate it at $w_1 = 1, w_2 = -5, x = 1$.

---

## Page 52

> *Exact duplicate of Page 9.*

---

## Page 53

> *Contains **Page 42** (top) followed by:*

Compute the attention score for hidden state $h_1$ using the given function.
Submit the final answer correct to two decimal places.

---

## Page 54

> *Top portion of Page 46 (specifications list up to $W_o \in \mathbb{R}^{d_{\text{model}} \times (h \times d_v)}$).*

---

## Page 55

> *Contains the question from **Page 46** (bottom), followed by:*

Suppose $t = 32, d_{\text{model}} = 64, h = 2$ and $d_v = 16$. What will be the number of parameters in the Multihead Attention ? (ignore the bias)

---

## Page 56

> *Exact duplicate of Page 47.*

---

## Page 57

With what probability does the model output the word "bad" given the word "good" as context? In other words, find $P(\text{bad} \mid \text{good})$. Enter your answer correct to two places after the decimal. \_\_\_\_\_\_\_\_\_\_

---

## Page 58

> *Combined page containing **Page 41** (top) and **Page 42** (bottom).*

---

## Page 59

Consider a feedforward neural network with one hidden layer trained using backpropagation for a binary classification task. The network has the following architecture:

- Input layer with 15 neurons
- Hidden layer with 25 neurons
- Output layer with 1 neuron

During the backpropagation process, the derivative of the sigmoid activation function $\sigma(z)$ with respect to its argument $z$ is given by:

$$\sigma'(z) = \sigma(z) \cdot (1 - \sigma(z))$$

If the loss function used for binary classification is the binary cross-entropy loss, and the activation fuction [sic] at hidden layer and output layer is sigmoid. The output of the neural network is denoted as $\hat{y}$, and the true label is denoted as $y$, what is the expression for $\frac{\partial L}{\partial w_j}$, where $w_j$ represents the weights connecting the $j$th neuron of hidden layer to the output layer? Assume that the output of $j$th neuron of hidden layer is $h_j$ and no biases in the network.

---

## Page 60

Consider a fully connected feed forward neural network with 3 hidden layers. The weight matrix $W_1$ connecting the input layer to the first hidden layer is of shape $20 \times 150$, similarly the shape of other weight matrices are as follows $W_2: 150 \times 100$, $W_3: 100 \times 10$, and the weight $W_4$ connecting the final hidden layer and the output layer is of shape $10 \times 3$. The network solves the multi-class classification problem by using the cross entropy loss function. Moreover, the labels are one hot encoded.

---

## Page 61

> *Exact duplicate of Page 60.*

---

## Page 62

To adapt the learning rate separately for each coordinate, AdaGrad maintains

$$v_x^{(t)} = v_x^{(t-1)} + \left(\frac{\partial f}{\partial x}(x_t, y_t)\right)^2,$$
$$v_y^{(t)} = v_y^{(t-1)} + \left(\frac{\partial f}{\partial y}(x_t, y_t)\right)^2,$$

with $v_x^{(0)} = v_y^{(0)} = 0$. The effective learning rates are

$$\eta_x^{(t)} = \frac{\eta}{\sqrt{v_x^{(t)} + \epsilon}}, \qquad \eta_y^{(t)} = \frac{\eta}{\sqrt{v_y^{(t)} + \epsilon}}.$$

For $\eta = 0.1$ and $\epsilon = 10^{-8}$, compute $\eta_x^{(1)} + \eta_y^{(1)}$.
Enter the answer correct to three decimal places.

---

## Page 63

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

---

## Page 64

> *Top portion of Page 63 (architecture & numerical configuration).*

---

## Page 65

> *Bottom portion of Page 63 ($\frac{\partial y}{\partial w_1}$ question).*

---

## Page 66

> *Exact duplicate of Page 3.*

---

## Page 67

Consider a sigmoid neuron with three inputs and weight vector $w = (1, 2, -2)$. Ignore the bias. Among all inputs with unit norm, let $x^* = (a, b, c)$ be the unit-norm vector that maximizes the neuron's output. use L2 norm. Enter your answer correct to two decimal places for all three given sub-questions.

---

## Page 68

Consider the CBOW model for learning word embeddings with embedding dimension two. The window size is one, that is, we only use the previous word as the context to predict the current word. The vocabulary is made up of the words $\{\text{"one"}, \text{"two"}, \text{"three"}, \text{"four"}\}$. At some point during training, the word and context matrices are given below. The first column in each matrix corresponds to the embedding for "one", the second column is for "two" and so on:

$$W_{\text{word}} = \begin{bmatrix} 1 & 1 & 1 & 1 \\ -1 & 1 & 2 & -2 \end{bmatrix}, \quad W_{\text{context}} = \begin{bmatrix} 0 & 1 & 0 & 1 \\ -1 & 0 & 1 & 1 \end{bmatrix}$$

The sample that has come up now during training is "two three". Note that "three" is to be considered as the true label here. Enter your answer correct to two places after the decimal for both sub-questions.

Using the given sample, perform one update of gradient descent using $\eta = 1$ for the word embedding corresponding to "three". If the updated word embedding of "three" is the vector $(a, b)$, enter $b - a$ as the answer. Note that we are interested in the word embedding of "three" and not its context embedding.

---

## Page 69

Consider an RNN employing the following formulae to compute the state vector and output at time step $t$:

$$s_t = \sigma(U x_t + W s_{t-1} + b)$$
$$\hat{y}_t = O(V s_t + c)$$

Here, $\sigma$ and $O$ denote the sigmoid and softmax functions, respectively.
Assume that $s_t \in \mathbb{R}^2, \hat{y}_t \in \mathbb{R}^5$ and $x_t \in \mathbb{R}^6$

---

## Page 70

> *Exact duplicate of Page 69.*

---

## Page 71

If all the parameters (including the bias) in the network are initialized to zero, what will be the predicted $\hat{y}_2$ at time step 2 (assuming indices start at 1) for the input $[0, 0, 1, 0, 0, 0]^T$?

If all the parameters (including bias) in the network are initialized to zero, what will be the total loss after 10 time steps (assume that indices start with 1) for the input $[0, 0, 1, 0, 0, 0]^T$? The ground truth ($y \in \mathbb{R}^5$) for each time step is given by the following sequence $[y_0, y_4, y_1, y_2, y_3, y_4, y_4, y_4, y_2, y_3]$. Assume the loss to be cross-entropy at each time step. (Use natural log and enter the answer correct up to two decimal places.) Each $y$ is one-hot vector (i.e $y_0$ means $y = [1, 0, 0, 0, 0]^T$, $y_4$ means $y = [0, 0, 0, 0, 1]^T$ and so on).

---

## Page 72

> *Top portion of Page 71 ($\hat{y}_2$ question).*

---

## Page 73

> *Bottom portion of Page 71 (total loss after 10 time steps question).*

---

## Page 74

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

---

## Page 75

Starting with $(x_0, y_0) = (1, 1)$, run 5 iterations of gradient descent with $\eta = \eta_3$ (as identified in the previous question). Enter the value of $x_5$ correct to two places after the decimal. Note that you will obtain the iterates, $(x_1, y_1), \cdots, (x_5, y_5)$, in this process.

---

## Page 76

> *Contains **Page 2** (top) and **Page 64** (bottom).*

---

## Page 77

In the backward pass, find the value of $\frac{\partial y}{\partial w_3}$ evaluated at the given configuration.

---

> *Followed by **Page 3**.*

---

## Page 78

> *Top portion of Page 68 (CBOW setup and matrices).*

---

## Page 79

> *Bottom portion of Page 68 (gradient descent update question).*

---

## Page 80

> *Exact duplicate of Page 3.*

---

## Page 81

> *Exact duplicate of Page 68.*

---

## Page 82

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

---

## Page 83

> *Exact duplicate of Page 69.*

---

## Page 84

> *Exact duplicate of Page 59.*

---

## Page 85

> *Exact duplicate of Page 72.*

---

## Page 86

> *Exact duplicate of Page 73.*

---

## Page 87

> *Exact duplicate of Page 74.*

---

## Page 88

> *Exact duplicate of Page 75.*

---

## Page 89

> *Exact duplicate of Page 68.*

---

## Page 90

If all the parameters (including bias) in the network are initialized to zero, what will be the predicted $\hat{y}_2$ at time step 2 (assume that indices start with 1) for the input $[0, 0, 1, 0, 0]^T$?

---

## Page 91

Which of the following threshold $\theta$ values for an MP neuron implements the AND Boolean function, denoted as $f(\mathbf{x})$? Assume that the number of inputs $x_i$ to the neuron is five and the neuron does not have any inhibitory inputs.

$$f(\mathbf{x}) = \begin{cases} 1, & \text{if } \sum_{i=1}^{5} x_i \geq \theta \\ 0, & \text{otherwise} \end{cases}$$

---

## Page 92

You are given a dataset of $10 \times 10$ *grayscale* images. Your goal is to build a 5-class classifier. You have to adopt one of the following two options:

- **Model A**: the input is flattened into a 100-dimensional vector, followed by a fully-connected layer with 5 neurons without bias
- **Model B**: the input is directly given to a convolutional layer with five $10 \times 10$ filters

Suppose you make your choice on the basis of the number of parameters in the models, $p_A =$ number of parameters in **ModelA**, and similarly let $p_B =$ number of parameters in **ModelB**.

---

## Page 93

Consider a sigmoid neuron that takes in an input vector $\mathbf{x} = \begin{bmatrix} 1 \\ 0.5 \\ 1 \end{bmatrix}$. The weight vector $\mathbf{w}$ is initialized to $\begin{bmatrix} 0.5 \\ 1 \\ 0.5 \end{bmatrix}$ and $\mathbf{b} = 1$. The output from the sigmoid neuron is

$$z = \mathbf{w}^T \mathbf{x} + \mathbf{b}$$
$$\hat{y} = \frac{1}{1 + exp^{-(z)}}$$

Suppose we use the following loss function

$$\mathcal{L} = \frac{1}{2}(y - \hat{y})^2$$

---

## Page 94

> *Exact duplicate of Page 93.*

---

## Page 95

Update the weight vector once by running the vanilla Gradient Descent algorithm with $\eta = 2$. Assume the true label is $\mathbf{y} = \mathbf{0}$. What is the new loss value (that is, the loss computed after updating the weights and biases)? (consider upto two digits after the decimal for all the calculations)

---

## Page 96

An encoder RNN in a sequence-to-sequence model has the following specifications:
Embedding dimension $= 11$
Hidden state dimension $= 7$
Vocabulary size $= 15$
How many parameters does the encoder RNN have? (Assume no biases and assume we already have embeddings of all the input words).

Consider an RNN employing the following formulas to compute the state vector and output at time step $t$:

$$s_t = \sigma(U x_i + W s_{t-1} + b)$$
$$\hat{y}_t = O(V s_t + c)$$

Here, $\sigma$ and $O$ denote the sigmoid and softmax functions, respectively. Assume that $s_t \in \mathbb{R}^2$, $\hat{y}_t \in \mathbb{R}^5$ and $x_i \in \mathbb{R}^6$

---

## Page 97

> *Exact duplicate of Page 72.*

---

## Page 98

> *Exact duplicate of Page 91.*

---

## Page 99

> *Top portion of Page 96 (encoder RNN parameters question).*

---

## Page 100

> *Bottom portion of Page 96 (RNN formulae).*

---

## Page 101

> *Exact duplicate of Page 96.*

---

## Page 102

Given a neuron with three binary inputs $x_1, x_2$, and $x_3$ (all take values either $0$ or $1$). The neuron gives the output as follows:

$$\hat{y} = \begin{cases} 1 & \text{if } x_1 - 2x_2 + 4x_3 > \theta \\ 0 & \text{if } x_1 - 2x_2 + 4x_3 \leq \theta \end{cases}$$

What is the minimum threshold value $\theta$ for which the neuron outputs 0 for all possible input vectors $(x_1, x_2, x_3)$?

---

## Page 103

> *Exact duplicate of Page 102.*

---

## Page 104

An encoder RNN in a sequence-to-sequence model has the following specifications:
Embedding dimension $= 10$
Hidden state dimension $= 8$
Vocabulary size $= 12$
How many parameters does the encoder RNN have? (Assume no biases and assume we already have embeddings of all the input words).

---

## Page 105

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

---

Consider a feedforward neural network with the following structure:
One input layer with 2 nodes
One hidden layer with 2 nodes
One output layer with 1 node
All weights and biases are initialized to zero. The activation function used in the hidden layer is the Rectified Linear Unit (ReLU), and the output layer uses the Sigmoid activation for binary classification. The network is trained with a binary cross-entropy loss function.
Two training examples are given: 1. Input vector: $[2, -3]$, true label: $1$ 2. Input vector: $[-1, 1]$, true label: $0$
What will be the value of the total binary cross-entropy loss given these two training examples?

---

## Page 106

A neural network has the following structure:

- **Input Layer:** $\mathbf{h_0} = \mathbf{x}$, where $\mathbf{x} \in \mathbb{R}^{100}$
- **Hidden Layers:** Two hidden layers ($\mathbf{h_1}$ and $\mathbf{h_2}$), each with 120 neurons, using the sigmoid activation function.
- **Output Layer:** $\mathbf{O}$ with 8 neurons, using the softmax activation function.

Assuming that all weights between layers $\mathbf{h_2}$ and $\mathbf{O}$ are initialized to $0.2$, with no bias associated with any neuron, what would be the computed cross-entropy loss for a given single data point? If the provided information is insufficient, please enter $-1$.

---

## Page 107

In a time series prediction task using a GRU (Gated Recurrent Unit) network, the GRU processes input sequences where each input is represented by a 2-dimensional vector ($x_t \in \mathbb{R}^2$). The GRU uses the following formulas for the hidden state and output at time step $t$:

$$i_t = \sigma(W_i s_{t-1} + U_i x_t + b_i)$$
$$o_t = \sigma(W_o s_{t-1} + U_o x_t + b_o)$$
$$\tilde{s}_t = \tanh(U x_t + W(o_t \odot s_{t-1}) + b)$$
$$s_t = (1 - i_t) \odot s_{t-1} + i_t \odot \tilde{s}_t$$
$$\hat{y}_t = V h_t + c$$

where $\odot$ denotes element-wise multiplication. Assume that $h_t \in \mathbb{R}^3$ and $\hat{y}_t \in \mathbb{R}^2$.

If all parameters (including biases) are initialized to zero, what will be the predicted $\hat{y}_4$ at time step 4 (assuming indices start with 1) for the input vector $[1, 0]^T$?

---

## Page 108

If the GRU is modified such that $\hat{y}_t \in \mathbb{R}^4$, and all parameters are initialized randomly, what will be the dimensionality of the weight matrix $V$?

---

## Page 109

> *Exact duplicate of Page 106.*

---

## Page 110

> *Exact duplicate of Page 107.*

---

## Page 111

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

---

## Page 112

> *Exact duplicate of Page 104.*

---

## Page 113

> *Exact duplicate of Page 107.*

---

## Page 114

Given a scenario where there are 5 possible letters represented as one-hot encoded vectors of length 5, the RNN employs the following formulas for the state vector and output at time step $t$:

$$s_t = \sigma(U x_i + W s_{t-1} + b)$$
$$\hat{y}_t = O(V s_t + c)$$

Here, $\sigma$ and $O$ denote the sigmoid and softmax functions, respectively. Assume that $s_t \in \mathbb{R}^2$ and $y_t \in \mathbb{R}^5$

---

## Page 115

Given a scenario where there are 8 possible letters represented as one-hot encoded vectors of length 8, the RNN employs the following formulas for the state vector and output at time step $t$:

$$s_t = \sigma(U x_i + W s_{t-1} + b)$$
$$\hat{y}_t = O(V s_t + c)$$

Here, $\sigma$ and $O$ denote the sigmoid and softmax functions, respectively. Assume that $s_t \in \mathbb{R}^2$ and $y_t \in \mathbb{R}^8$

---

## Page 116

If all the parameters (including bias) in the network are initialized to zero, what will be the predicted $\hat{y}_2$ at time step 2 (assume that indices start with 1) for the input $[0, 0, 0, 1, 0, 0, 0, 0]^T$?

---

## Page 117

> *Exact duplicate of Page 115.*

---

## Page 118

Which of the following threshold $\theta$ values of MP neuron implements OR Boolean function denoted by $f(\mathbf{x})$? Assume that the number of inputs $x_i$ to the neuron is five and the neuron does not have any inhibitory inputs.

$$f(\mathbf{x}) = \begin{cases} 1, & \text{if } \sum_{i=0}^{4} x_i > \theta \\ 0, & \text{otherwise} \end{cases}$$

---

## Page 119

Consider two data points $\mathbf{x_1} = \begin{bmatrix} a \\ a \end{bmatrix}$ and $\mathbf{x_2} = -1 * \mathbf{x_1}$, where $a > 0$. The data point $\mathbf{x_1}$ belongs to positive class (denoted as 1) and the datapoint $\mathbf{x_2}$ belongs to negative class (denoted by 0). Suppose that the perceptron learning algorithm is used to find the decision boundary that separates these data points with the following rule,

$$f(\mathbf{x}) = \begin{cases} 1, & \text{if } \mathbf{w^T x} \geq 0, \\ 0 & \mathbf{w^T x} < 0 \end{cases}$$

The algorithm checks $\mathbf{x_1}$ in the first iteration and $\mathbf{x_2}$ in the second iteration and so on. How many times the weights get updated until convergence (That is, the algorithm classifies both the points correctly)? The weights do not include bias.
Assume the weights are initialized to zero

---

Consider a sigmoid neuron. Suppose that input $x = 10$, output $y = 1$ and the parameters, $w = 0.1, b = 0.1$. The loss function is $L = \frac{1}{2}(y - \hat{y})^2$. Update the parameters once using GD with $\eta = 1$. Enter the sum of updated parameter values. (that is, if $w = 0.01$ and $b = 0.09$ after updating them, then you need to enter the sum $0.1$)

---

## Page 120

> *Exact duplicate of Page 119.*

---

## Page 121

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

---

## Page 122

Consider an intermediate feature map $H$ obtained after applying convolution operation on the input $X$ using kernel $F$.

$$H = \begin{bmatrix} 1 & 2 & 0 & 0 & -1 & 1 \\ 3 & 0 & 2 & 1 & 3 & 0 \\ 1 & 1 & 0 & 0 & 1 & 0 \\ 1 & -1 & 1 & 2 & 0 & 0 \\ 4 & 0 & 0 & 3 & -2 & 1 \end{bmatrix}$$

Apply the max-pooling operation with stride $s = 2$ and no padding ($p = 0$) and store the resultant output in matrix $H_m$. The prediction $\hat{y}$ is simply the sum of elements in $H_m$. Suppose $\frac{\partial L}{\partial \hat{y}} = 2.5$ (that is, the gradient of loss with respect to the prediction).
What is the gradient $\frac{\partial L}{\partial H_{10}}$ where $H_{10}$ is the element at the 1-st row and 0-th column? If you think the given info is insufficient, enter -1 as the answer.

---

## Page 123

Suppose we use the CBOW (Continuous Bag of words) model shown below to find a distributed vector representation for all the words in the vocabulary. The size of the vocabulary $|V|$ is 150 and all the words in the vocabulary are one hot encoded (as a **column vector**) and fed as input to the network. The output layer uses softmax to produce the probability score for each word given the context. Here, $\mathbf{W_{\text{word}}}$ and $\mathbf{W_{\text{context}}}$ are weight matrices.

```mermaid
flowchart BT
    X["x : [0, 1, 0, ..., 0, 0, 0] ('knows')"] -->|"W_context"| H["h ∈ ℝ⁵"]
    H -->|"W_word"| Out["Softmax Output (|V|=150)"]
```

---

## Page 124

Construct a vocabulary $V$ from the following text corpus

- How much wood could a woodchuck chuck
- If a woodchuck could chuck wood
- as much wood as a woodchuck could chuck

---

## Page 125

Suppose that we need to develop an RNN model for sentiment classification tasks. The input to the model is a **sentence composed of 15 words** and the output is the sentiment (positive or negative). Assume that each word is represented as a vector of length $100 \times 1$ and the output labels are one-hot encoded. Further, the state vector $s_t$ and the prediction $\hat{y}_t$ are computed as follows

$$s_t = \sigma(U x_t + W s_{t-1} + b)$$
$$\hat{y}_t = \mathcal{O}(V s_t + c)$$

The state vector $s_t$ is initialized with all zeros of size $50 \times 1$.

---

## Page 126

> *Exact duplicate of Page 125.*

---

## Page 127

> *Exact duplicate of Page 118.*

---

## Page 128

> *Top portion of Page 119 (Perceptron problem).*

---

## Page 129

> *Bottom portion of Page 119 (Sigmoid neuron GD problem).*

---

## Page 130

> *Exact duplicate of Page 128.*

---

## Page 131

> *Exact duplicate of Page 122.*

---

## Page 132

The diagram below shows a decision boundary of a perceptron. The weight vector $w$ is perpendicular to the decision boundary initially. The current decision boundary misclassifies some data points. After running the perceptron learning algorithm for a few iterations, the weight gets updated and the corresponding decision boundary separates all the data points correctly. Then the angle between the updated weight vector and its corresponding decision boundary

*(Scatter plot with blue circles $A=(1,1), B=(0.5,1), C=(1,0.5)$ and blue crosses $D=(-0.5,-1), E=(-1,-1), F=(-0.25,0.6)$. Initial decision boundary $w_1 + w_2 = 0$ passes through origin with normal vector $w = (0.5, 0.5)$ pointing into the first quadrant; $F$ is misclassified on the positive side.)*

---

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

---

## Page 133

> *Exact duplicate of Page 60.*

---

## Page 134

> *Combined page containing **Page 124** (top) and the RNN sentiment model from **Page 125** (bottom, except sentence length is **10 words** instead of 15 words).*

---

## Page 135

> *Exact duplicate of Page 134.*

---

## Page 136

Consider a skip-gram model shown below. Each word in the vocabulary is represented as one-hot vector of size $100 \times 1$. The embedding dimension $h$ is $5 \times 1$. Enter the number of parameters (exclude bias) in the entire network

```mermaid
flowchart BT
    X["x ∈ ℝ¹⁰⁰ : [0, 1, 0, ..., 0, 0, 0] ('on')"] -->|"W_word ∈ ℝ^(k×|V|)"| H["h ∈ ℝ⁵"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y1["he"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y2["sat"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y3["a"]
    H -->|"W_context ∈ ℝ^(k×|V|)"| Y4["chair"]
```

---

## Page 137

> *Same as **Page 122**, except $\frac{\partial L}{\partial \hat{y}} = 1.5$.*

---

## Page 138

> *Top portion of Page 132 (Perceptron decision boundary problem & scatter plot).*

---

## Page 139

> *Bottom portion of Page 132 (100-tower function approximation problem & graph).*

---

## Page 140

> *Exact duplicate of Page 124.*

---

## Page 141

> *Bottom portion of Page 134 (RNN sentiment model with 10-word sentence).*

---

## Page 142

> *Exact duplicate of Page 22.*

---

## Page 143

The logistic sigmoid function is defined as follows,

$$f(x) = \frac{1}{1 + exp(-(wx + b))}$$

The parameters are initialized to $w = 1 \quad b = 1$. Suppose the loss in [sic] defined as

$$L = \frac{1}{2}(f(x) - y)^2$$

where $y$ is the true value. Compute the gradient of $b$ for the following sample $x = 0.2, y = 0$.

---

Consider a training set that contains 10 samples to train a neural network. Further, mini-batch GD algorithm has been chosen to update the parameters of the network with a batch size of 2. Suppose that we use an exponentially decaying learning rate scheme $\eta_t = 2\exp(-\frac{t}{4})$ and train the model for 2 epochs. What will be the value of the learning rate $\eta_t$ at the end of the training? Assume, $t$ starts from zero.
Enter the answer to 3 decimal points (that is, if your answer is -0.12145, then enter it as -0.121)

---

## Page 144

> *Exact duplicate of Page 143.*

---

## Page 145

> *Top portion of Page 143 (logistic sigmoid gradient of $b$).*

---

## Page 146

> *Bottom portion of Page 143 (mini-batch GD exponentially decaying learning rate).*

---

## Page 147

Consider an input image of size $256 \times 256 \times 3$, where 3 is the number of channels. Suppose we apply a set of convolution kernels on the input image that generates the output feature maps of size $248 \times 248 \times 32$. How many parameters (including bias) do the kernels have? Assume stride ($s = 1$) and padding $p = 1$.

---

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

---

## Page 148

Suppose all words in the vocabulary are represented using one-hot-encoded vector of size $|V|$. Then compute the ordered pair-wise (that is, Cartesian product of $V \times V$) cosine similarity between word representations and enter their sum.

---

The update rule for the ADAM (Adaptive Moments) optimization algorithm is given below,

$$m_t = \beta_1 m_{t-1} + (1 - \beta_1)\nabla w_t$$
$$v_t = \beta_2 v_{t-1} + (1 - \beta_2)(\nabla w_t)^2$$
$$w_{t+1} = w_t - \frac{\eta}{\sqrt{\hat{v}_t + \epsilon}} \hat{m}_t$$

Here, $0 \leq \beta_1 < 1$ and $0 \leq \beta_2 < 1$ and $t$ starts from zero (that is, $t = 0, 1, 2, \cdots$). Both $m_t$ and $v_t$ are initialized to zero. However, the update rule uses the bias corrected version of $m_t$ and $v_t$. Which of the following is the bias corrected version of $m_t$?

**Helper:**

$$m_t = (1 - \beta_1) \sum_{\tau=0}^{t} \beta_1^{t-\tau} \nabla w_\tau$$

and assume that $E[\nabla w_\tau] = E[\nabla w] \quad \forall \tau$, if required.

---

## Page 149

> *Exact duplicate of Page 148.*

---

## Page 150

Consider a target variable $y = f(x) + \epsilon$ that is related to $x$, where $\epsilon$ is a random variable (noise) distributed normally. About 1000 points are sampled from the true function $f(x)$ to form a training set. Suppose that a prediction model $\hat{f}(x)$ is sufficiently complex in that $f(x) \subset \hat{f}(x)$. Then, the statement that the training error is lower bounded by $\sigma^2$ (that is, the variance of the noise) is

---

## Page 151

> *Exact duplicate of Page 150.*

---

## Page 152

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

---

## Page 153

Suppose we compute the gradients and update the representations with $\eta = 1$. Choose the correct statement(s)

Suppose the model predicts target word $v_w$ with probability score of 1 (that is, $\hat{y}_w = 1$). Then no elements in $v_w$ will get modified after one iteration (i.e, parameter update).

---

## Page 154

> *Top portion of Page 148 (one-hot pairwise cosine similarity).*

---

## Page 155

> *Bottom portion of Page 148 (ADAM bias correction).*

---

## Page 156

> *Top portion of Page 153 ("Suppose we compute the gradients...").*

---

## Page 157

> *Bottom portion of Page 153 ("Suppose the model predicts target word $v_w$...").*

---

## Page 158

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

---

## Page 159

```mermaid
flowchart BT
    X["x ∈ ℝ^(2|V|) : [bank | to]"] -->|"[W_context, W_context] ∈ ℝ^(k×2|V|)"| H["h ∈ ℝ^k"]
    H -->|"W_word ∈ ℝ^(k×|V|)"| Out["P(balance|bank,to), ..., P(river|bank,to)"]
```

---

## Page 160

Consider a sigmoid neuron shown below. The input to the neuron is a real number. Suppose that input $x = 10$, output $y = 1$ and the parameters, $w = 0.1, b = 0.1$. Update the parameters once using GD with $\eta = 1$. Enter the sum of updated parameter values. The loss function is $L = \frac{1}{2}(y - \hat{y})^2$.

```mermaid
flowchart LR
    X["x"] -->|w| N(("σ(·)"))
    One["1"] -->|b| N
    N --> Y["ŷ"]
```

---

A CNN model takes an input image of size $100 \times 100$. The first convolution layer uses 30 kernels(filters) each of size $3 \times 3$, the output from the first convolution layer is passed as an input to the second convolution layer. The second convolution layer uses 20 kernels each of size $5 \times 5$. How many parameters (including bias) are there in the network? Assume stride=1, padding=0 if required.

---

## Page 161

> *Exact duplicate of Page 160.*

---

## Page 162

> *Top portion of Page 160 (sigmoid neuron problem & diagram).*

---

## Page 163

> *Bottom portion of Page 160 (CNN model parameter count).*

---

## Page 164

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

---

## Page 165

> *Exact duplicate of Page 35.*

---

## Page 166

> *Exact duplicate of Page 111.*

---

## Page 167

> *Exact duplicate of Page 39.*

---

## Page 168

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

---

## Page 169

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

---

## Page 170

> *Exact duplicate of Page 169.*

---

## Page 171

> *Top portion of Page 147 (convolution parameters on $256 \times 256 \times 3$ input).*

---

## Page 172

> *Bottom portion of Page 147 (RNN diagram, $W = U = V = \begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix}$, cross-entropy loss question, and two-decimal truncation note).*