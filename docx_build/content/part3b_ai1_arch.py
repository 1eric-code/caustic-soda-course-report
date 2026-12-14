# -*- coding: utf-8 -*-
"""W12 AI in Chemistry I — part B: CNN, attention/Transformer, generative models."""

BLOCKS = [
    ("h3", "3.5  卷积神经网络 CNN / Convolutional Neural Networks"),
    ("p", "**FNN 对图像太“奢侈”：**全连接参数量爆炸；且图像中某些区域远比其他区域重要，大量连接是“无用”的。**关键观察：同样模式的特征可以共享同一套参数。**"),
    ("f", "CNN 用**卷积（convolution）替换全连接**：FNN 全连接、每条连接参数不同，z = σ(Wx+b)；CNN 局部连接、同色（共享）连接参数相同，**z = σ(w ⊗ x + b)**，w 是**滤波器（filter）**。一维卷积 (w⊗x)_t = Σ_{k=0}^{t−1} w_k·x_{t−k}；二维 (w⊗x)_{tu} = Σ_{k,l} w_{kl}·x_{t−k,u−l}。"),
    ("p", "**滤波器 = 特征提取器：**滤波器在输入上滑动，每个位置做一次“局部加权求和”，得到**特征图（feature map）**；不同滤波器提取不同特征（边缘、纹理、形状…）。**步长（stride）**= 滤波器滑动间隔（stride=1 逐点滑、stride=2 隔点滑，输出更小）；**填充（padding）**= 在边界补零，保持尺寸。"),
    ("p", "**池化（pooling）/下采样：**在不改变本质特征的前提下减少参数量。**最大池化（max pooling）**：在每个局部区域取最大值（如 2×2 区域取最大），尺寸减半、信息保留。"),
    ("p", "**典型 CNN 架构：**[卷积 → ReLU → 池化] 重复若干次做**特征提取**，末端接 FNN 完成分类等任务。里程碑：**LeNet-5**（1998，手写数字极其成功，曾用于美国银行支票识别）；**AlexNet**（2012，第一个现代深度 CNN，分类性能突破）；**VGG**（很深的分类 CNN；其衍生应用**风格迁移 style transfer**：用 VGG 分别提取“风格”与“内容”特征再重组，2015 年的惊艳工作）。"),
    ("en", "Fully connected networks are wasteful for images: parameters explode and most pixels are irrelevant, while the same local pattern deserves the same detector everywhere. CNNs replace full connection with convolution, z = σ(w ⊗ x + b): filters slide over the input (with stride and optional zero padding) to produce feature maps, each filter extracting a different feature. Pooling (e.g., 2×2 max pooling) subsamples feature maps, cutting parameters without losing essential structure. The canonical stack repeats convolution → ReLU → pooling for feature extraction, then attaches an FNN head for classification. Milestones: LeNet-5 (handwritten digits, US bank checks), AlexNet (2012, first modern deep CNN), VGG (very deep; also powers 2015 style transfer by separating style and content features)."),

    ("h3", "3.6  注意力机制与 Transformer / Attention and Transformer"),
    ("p", "**鸡尾酒会效应（cocktail party effect）：**人能在嘈杂背景对话中锁定一路对话——选择性听觉注意。这一机制可推广到语言理解：对输入序列**分配注意力**。"),
    ("f", "注意力三要素：给定向量序列 X = (x₁,…,xₙ) 与查询向量 q（query）：①**打分函数** s(xᵢ,q) 衡量重要性——点积 s = xᵢ⊤q、加性 s = v⊤tanh(Wxᵢ+Uq)、**缩放点积 s = xᵢ⊤q/√d**（最常用，√d 防点积过大）；②**softmax 归一化** αᵢ = exp(s(xᵢ,q))/Σⱼ exp(s(xⱼ,q))（权重和为 1）；③**加权求和** att(X,q) = Σᵢ αᵢxᵢ。硬注意力则直接取 j = argmaxᵢ αᵢ（只选一个）。"),
    ("p", "**Key-Value 注意力：**把“被查询的键 K=(k₁,…,kₙ)”与“被收集的值 V=(v₁,…,vₙ)”分开：att(K,V,q) = Σᵢ softmax(s(kᵢ,q))·vᵢ——像字典查询：用 query 匹配 key，取出对应的 value。"),
    ("p", "**变体：****多头注意力（multi-head attention）**：用多个查询向量 Q=(q₁,…,qₘ) 同时查询再拼接 att(K,V,Q) = att(K,V,q₁)⊕⋯⊕att(K,V,qₘ)，能同时学习不同类型关系、捕获更多特征；**自注意力（self-attention）**：对同一序列 X 用可学习矩阵生成 Q=W_Q X、K=W_K X、V=W_V X，H = att(K,V,Q)——序列自己注意自己。"),
    ("p", "**Transformer：**现代 AI 的基石（Attention is All You Need, 2017）。多层堆叠 **注意力 + FNN + 归一化（Norm）**，能捕获**长程相互作用与长程记忆**；昂贵但强大。DeepSeek-V4 Pro 等大模型均建立其上。"),
    ("en", "Inspired by the cocktail-party effect (selective auditory attention), the attention mechanism lets a model weigh what matters: a query q scores each input via s(xᵢ,q) — dot product, additive, or the popular scaled dot product xᵢ⊤q/√d — normalizes scores with softmax (αᵢ), and returns the weighted sum Σαᵢxᵢ (hard attention instead takes the argmax). Key-value attention separates keys (matched against the query) from values (collected). Multi-head attention queries with many vectors at once and concatenates, learning several relationship types in parallel; self-attention builds Q, K, V from the same sequence via learned W_Q, W_K, W_V. The Transformer stacks attention + FNN + normalization layers to capture long-range interactions and long memory — expensive yet powerful, and the cornerstone of modern AI."),

    ("h3", "3.7  生成模型 / Generative Models"),
    ("p", "**预测 vs 生成：****预测模型**拟合一个函数（x → y）；**生成模型**拟合一个**概率**（学习 p(x) 本身，然后从中采样新样本）。文本、语音、图像都服从某种未知的真实概率 p(x)。例：“I am going to [ ]”——填 “university” 的概率远高于 “under”。"),
    ("f", "概率基础：**边缘概率** p(x)；**联合概率** p(x,y) = p(x)·p(y|x)；**条件概率** p(x|y)；**贝叶斯公式** p(x|y) = p(y|x)p(x)/p(y)——“由结果找原因”（先验 prior → 后验 posterior）。"),
    ("p", "**潜变量（latent variable）思路：**直接建模 p_θ(x) 很难，于是引入潜变量 z：先拟合简单的 p_θ(z)，再学一个深度网络映射 f: z → x = f(z)，使 f(z) 的分布跟随 p(x)；联合分布 p(x,z) = p(z)·p(x|z)。"),
    ("p", "**四大生成模型家族：**VAE、GAN、Flow、Diffusion。"),
    ("b", [
        "**VAE（变分自编码器）：**编码器-解码器结构：encoder 试图“理解”输入 x → 潜变量 z（学 p(z|x)），decoder 试图“生成”输入 z → x̂（学 p(x|z)）。化学应用：把**化学结构图像直接翻译成 SMILES 码**（Complex Intell. Syst. 2024）。",
        "**Encoder-Only：**只理解不生成——BERT、DeBERTa；应用：文本分类、情感分析（“University is a nice place!” → 情感标签 Happy）。",
        "**Decoder-Only：**只生成不（主要）理解——GPT-1/2/3/4、ChatGPT、LLaMA；应用：自由聊天、文本续写、vibe coding；“用 AI 学 AI”。",
        "**GAN（生成对抗网络）：**生成器 G（“我生成的图！”）与判别器 D（“G 造的全是假的！！！”）对抗训练：D 学辨真假，G 学骗过 D，从“100% 是 G 造的”练到“50%？不知道”，最终 G 以假乱真。**DCGAN** = 深度卷积版 GAN。",
        "**Diffusion Model（扩散模型）：**物理类比：分子从高浓度向低浓度扩散直至平衡。**多步生成**：前向**加噪（noising）**把样本 x₀ 一步步变成纯噪声 x_T（q(x_t|x_{t−1}) = N(√(1−β_t)x_{t−1}, β_t I)，即 x_t = √(1−β_t)x_{t−1} + √β_t·z_t, z_t~N(0,I)）；反向**去噪（denoising）**用神经网络学 p_θ(x_{t−1}|x_t) = N(μ_θ(x_t,t), β_t I)，从噪声一步步雕回样本（x_{t−1} = μ_θ(x_t,t) + β_t z_t）。代表：**DDPM**；应用：文生图（Flux.2、GPTimage）、文生视频。",
    ]),
    ("en", "Predictive models fit functions; generative models fit probabilities — they learn the real data distribution p(x) and sample new texts, images or videos from it. Since directly modeling p_θ(x) is hard, latent-variable models fit a simple p_θ(z) and learn a network map f: z → x. The four families: VAEs (encoder understands x → latent z; decoder generates z → x; e.g., translating chemical-structure images into SMILES); encoder-only models (BERT, DeBERTa — understanding tasks like text classification and sentiment analysis); decoder-only models (GPT series, ChatGPT, LLaMA — free chat, continuation, vibe coding); GANs (generator vs discriminator adversarial training, from '100% fake' to 'indistinguishable'; DCGAN for images); and diffusion models (DDPM), which corrupt data stepwise into Gaussian noise, q(x_t|x_{t−1}) = N(√(1−β_t)x_{t−1}, β_tI), then learn a neural denoiser p_θ(x_{t−1}|x_t) = N(μ_θ, β_tI) to sculpt samples back out of noise — powering text-to-image (Flux.2, GPTimage) and text-to-video systems."),
    ("tip", "一句话串起 W12：特征工程之痛（CAP）→ 深度学习自动学特征 → FNN 万能但参数爆炸 → CNN 局部共享 → 注意力/Transformer 抓长程 → 生成模型从拟合函数到拟合概率（VAE/GAN/扩散）→ 化学里的对应物：图像→SMILES、结构预测、分子生成。"),
]