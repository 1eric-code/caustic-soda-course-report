# -*- coding: utf-8 -*-
"""W12 AI in Chemistry I — part A: ML basics, deep learning, FNN, training."""

BLOCKS = [
    ("h2", "三、人工智能在化学中 I（Week 12）"),

    ("h3", "3.1  什么是机器学习：从标准算法到特征工程 / Machine Learning Basics"),
    ("p", "**标准算法（standard algorithms）**解决定义明确的问题，输出确定性的答案：求矩阵本征值、数组排序、统计含字母 e 的词数——我们**完全知道“e”是什么**。"),
    ("p", "**机器学习（ML）**擅长**模糊问题**，输出以概率形式可靠：垃圾邮件识别、人脸辨认、“汤姆追杰瑞”图像生成、自动驾驶——我们**几乎无法精确定义“人脸”**。两大任务类型：**分类（classification）**（如按收入/储蓄识别高/低风险客户）与**回归（regression）**（如按品牌/年份/排量/里程预测车价；最小二乘法 1860 年即出现，支持向量机 1995 年）。"),
    ("p", "**前深度学习时代的经典方法**（小数据上依然非常有用）：线性/岭/Lasso/逻辑回归、朴素贝叶斯、k 近邻 k-NN、决策树、随机森林、Extra-Trees、GBM/XGBoost/AdaBoost、LDA/QDA 判别分析、SVM 与核 SVM（RBF/多项式/sigmoid）、k-Means 与层次聚类 HAC、PCA/ICA 降维。"),
    ("p", "**传统 ML 的局限：**①不同任务要用不同模型，彼此难协同；②复杂任务（如**从序列预测蛋白质结构**：相互作用复杂、含长程作用）简单模型抓不住全部重要特征（手写数字识别只需圆、线等少量特征，SVM 即可）。③核心难题是**特征工程（feature engineering）**与**信用分配问题（Credit Assignment Problem, CAP）**：从原始数据提取特征（圆、线、转折…）后，**哪部分特征对预测更重要？**传统 ML 靠人手工设计特征，CAP 解决不好。"),
    ("p", "**深度学习（deep learning）的解法：自动学习特征。**多层特征提取（低层 → 中层 → 高层特征）让模型自己决定各部分的重要性，CAP 被多层结构自然缓解。由此开创了人工智能的新纪元：大量优雅模型（多基于人工神经网络）被提出，各模型学习能力不同、可任意组合，组合后参数量巨大、能学大数据——DeepSeek-V4 Pro、AlphaFold2（Nature 2021, 596, 583）等都是代表。"),
    ("en", "Standard algorithms solve well-defined problems deterministically; machine learning excels at ambiguous problems (spam detection, face recognition, image generation) with probabilistically reliable answers. The two core tasks are classification and regression. Classical methods — linear/ridge/lasso/logistic regression, naïve Bayes, k-NN, decision trees, random forests, GBM/XGBoost, SVM, clustering, PCA — remain useful for small data, but they need task-specific models and, crucially, hand-crafted features. This creates the Credit Assignment Problem: which extracted features matter for the prediction? Deep learning solves it by learning features automatically through hierarchical levels (low → mid → high), enabling models like AlphaFold2 and modern LLMs to capture complex, long-range interactions that classical ML cannot."),

    ("h3", "3.2  深度学习基础：模型、损失与过拟合 / Deep Learning Basics"),
    ("p", "**模型就是函数：**深度学习是找一个函数 f(x; θ)，θ 是模型参数。如 f(x;θ)=xθ（θ=2 时 f(6)=36）；图像 → “cat”/“dog”；**数据集** D = {(x₁,y₁), (x₂,y₂), …}，x 是输入、y 是标签；**训练**就是调整 θ 让模型给出我们要的输出；按有标签数据学习叫**监督学习（supervised learning）**。"),
    ("p", "**经验风险最小化（Empirical Risk Minimization, ERM）：**训练 = 最小化损失函数 min_θ L(y, f(x;θ))。**训练集**用来优化 θ；**测试集**绝不参与优化，只检验泛化能力。"),
    ("f", "损失函数：回归用**二次损失（quadratic loss）** L = Σᵢ (yᵢ − f(xᵢ;θ))²；分类用**交叉熵损失（cross-entropy）** L = −Σᵢ log f_{yᵢ}(xᵢ;θ)（f_y(x;θ) 是模型给正确标签 y 的概率，概率越接近 1 损失越小）。"),
    ("p", "**拟合三态：欠拟合（underfitting）**——连训练集都差；**好好拟合**——训练集与测试集都好；**过拟合（overfitting）**——训练集很好、测试集差（把噪声当规律背下来了）。"),
    ("f", "**正则化（regularization）：**经验风险最小化 → **结构风险最小化（Structural Risk Minimization）**：min_θ [L(y, f(x;θ)) + λ·l_p(θ)]，l₁(θ)=Σ|θᵢ|、l₂(θ)=Σθᵢ²。正则项让 θ 平滑变化、降低模型复杂度——“让模型别太倔（not stubborn）”，是治过拟合的第一味药。"),
    ("en", "A deep learning model is a parametrized function f(x; θ) fitted to a labelled dataset D = {(xᵢ, yᵢ)} by supervised learning. Training minimizes a loss via empirical risk minimization, min_θ L(y, f(x; θ)), using quadratic loss for regression and cross-entropy for classification; the test set is never used for optimization. Models can underfit, fit well, or overfit (excellent on training data, poor on test data). Regularization moves from empirical to structural risk minimization, min_θ L + λl_p(θ) with l₁/l₂ norms, keeping parameters smooth and the model less 'stubborn' to combat overfitting."),

    ("h3", "3.3  前馈神经网络 FNN / Feedforward Neural Networks"),
    ("p", "**神经元（neuron）= 线性变换 + 激活函数：**z = f(x) = σ(Wx + b)。W 为权重矩阵、b 为偏置、σ 为激活函数。例：输入 x ∈ ℝ⁴、输出 z ∈ ℝ¹⁰ 的神经元，W ∈ ℝ¹⁰ˣ⁴。"),
    ("f", "常用激活函数：**ReLU(x) = x (x≥0) / 0 (x<0)**（最常用，计算便宜）；**sigmoid(x) = 1/(1+e⁻ˣ)**（压到 0–1，像概率）；**tanh(x) = (eˣ−e⁻ˣ)/(eˣ+e⁻ˣ)**（压到 −1–1）。激活函数引入**非线性**——没有它，多层网络叠加仍是一个线性变换，深度就白费了。"),
    ("p", "**FNN 结构：**神经元连成**全连接前馈网络**：输入层 → 若干隐藏层 → 输出层。逐层计算 z₁ = σ₁(W₁x + b₁)，z₂ = σ₂(W₂z₁ + b₂)，y = σ₃(W₃z₂ + b₃)。例（猫狗分类器）：输入图片 RGB 像素（如 (0,0) 点与 (1024,1024) 点的颜色），输出 [0.998, 0.002] = “猫概率 99.8%、狗概率 0.2%”。"),
    ("p", "**万能逼近定理（Universal Approximation Theorem）：**粗略地说，**任何性质良好的函数都能被 FNN 逼近**（Neural Networks 1989, 2, 359）。理论上我们可确信“什么函数都能拟合”；实践中它没告诉你**怎么**拟合、要多大网络——“理论上什么都有可能，实践上什么都不知道”。"),
    ("en", "A neuron computes z = σ(Wx + b): a linear transformation (weights W, bias b) followed by a nonlinear activation σ (ReLU, sigmoid, tanh) — nonlinearity is what makes depth meaningful. Neurons stack into fully connected feedforward networks (FNN) with input, hidden and output layers; e.g., a cat–dog classifier maps image RGB pixels to cat/dog probabilities (0.998 vs 0.002). The universal approximation theorem states that any well-behaved function can be approximated by an FNN — theoretically reassuring, but practically silent on how to fit it or how large the network must be."),

    ("h3", "3.4  训练神经网络：反向传播与优化器 / Training: Backpropagation and Optimizers"),
    ("p", "**数值优化基础：**最小化 f(x) 沿**负梯度方向 −∇f(x)** 移动（梯度指向上升最快方向，负梯度即下降方向）；∇f = 0 即驻点。**梯度下降（gradient descent）**：反复沿 −∇f 走小步到达极小。"),
    ("p", "**反向传播（backpropagation）：**计算损失对参数梯度 ∂L/∂θ 的算法，本质是链式法则：第 n 层梯度可由第 n+1 层梯度递推得到（从输出层往输入层“反向”传）。"),
    ("f", "训练循环：①用反向传播算 g = ∂L/∂θ；②更新 θ_{t+1} = θ_t − g·s（s 为步长/学习率 learning rate）；③重复直到收敛。"),
    ("p", "**Mini-batch 与 Epoch：**数据集大时不必一次用全部样本算梯度；每次只用一小批（batch size，如 100/10000）更新一次 θ，扫完全部数据叫一个 **epoch**。Mini-batch 的哲学：训练不是单纯优化——每批数据要能代表整体方向；且小批量才能充分利用 GPU 硬件加速。"),
    ("p", "**自适应学习率优化器：****SGD**（随机梯度下降）：随机取批，很快，但学习率固定、可能陷在局部极小；**Adagrad / RMSprop**：自适应调整学习率；**Adam**：引入**动量（momentum）**同时调整方向与学习率。"),
    ("f", "动量更新：θ_{t+1} = θ_t − m_t·s，m_{t+1} = β·m_t + (1−β)·g。动量像“惯性”，帮助冲过小山丘、跳出局部极小（Adam 能跳，SGD 可能被困）。"),
    ("p", "**防过拟合四件套：**①**正则化**（见 3.2）；②**早停（early stopping）**：用验证集监控，泛化能力开始下降时立即停（训练损失还在降、验证损失已回升的交点附近最好）；③**权重衰减（weight decay）**：更新时让权重矩阵先衰减再更新 W_{t+1} = 0.99W_t − (∂L/∂W)s，是一种正则化——生物学类比：**突触修剪（synaptic pruning）**，大脑发育中淘汰弱突触以提高泛化；④**Dropout**：每次更新前随机“禁用”一部分神经元。"),
    ("p", "**Dropout 为什么有效？**训练时：连接变少 ⇒ 网络不能依赖任何单个神经元，“队友丢了，自己必须更强”，对连接变化更鲁棒；测试时：等价于在用了**多个子网络的集成（ensemble）**，投票平均更稳。"),
    ("en", "Training minimizes the loss by gradient descent: backpropagation computes ∂L/∂θ via the chain rule from the output layer backwards, then θ_{t+1} = θ_t − g·s with step size s (learning rate). Large datasets are processed in mini-batches (one full pass = an epoch), which also enables GPU acceleration. Optimizers evolved from plain SGD (fast but fixed-rate, can be trapped) to Adagrad/RMSprop (adaptive rates) to Adam (adaptive rate + momentum, m_{t+1} = βm_t + (1−β)g, which escapes local minima via 'inertia'). Overfitting is countered by regularization, early stopping on a validation set, weight decay (W ← 0.99W − ∂L/∂W·s, analogous to biological synaptic pruning), and dropout — which works because sparse training forces redundancy ('if my partner is lost, I must be strong') and testing effectively averages an ensemble of sub-networks."),
]