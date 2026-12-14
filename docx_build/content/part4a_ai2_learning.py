# -*- coding: utf-8 -*-
"""W13 AI in Chemistry II — part A: learning strategies, reinforcement learning."""

BLOCKS = [
    ("h2", "四、人工智能在化学中 II（Week 13）"),

    ("h3", "4.1  高效学习策略 / Independent Learning Ways"),
    ("p", "**从零学习（learning from zero）：**参数完全随机初始化开始训练；如今大数据集上这非常昂贵——能不从零就不从零。"),
    ("p", "**迁移学习（transfer learning）：**任务 A 数据不足、相关任务 B 数据充足时，先在 B 上训练，把学到的模型当 A 的**初始猜测**再训练 A。例：用 10000 张猫狗图训好的分类器，迁移到只有 100 张老虎/狼图的老虎-狼分类器。"),
    ("p", "**集成学习（ensemble learning）：**让多个独立模型一起决策（投票）。**定理：**对独立模型 f_k(x)（k=1,…,M），各自误差 ε_k，投票模型 F(x) = Σ_k f_k(x) 的误差 Ε 满足"),
    ("f", "(1/M²)·Σ_k ε_k² ≤ Ε ≤ (1/M)·Σ_k ε_k　——**集成模型的误差不超过平均误差，通常显著更小**（“三个臭皮匠顶个诸葛亮”的数学版）。"),
    ("p", "**半监督学习（semi-supervised learning）：**监督学习只用有标签数据；半监督 = 一部分有标签 + 大量无标签。流程：①用有标签数据训练；②预测无标签数据；③把**高置信度**（如 90% 把握是猫、60% 把握是狗但相对可靠）的预测放回训练集；④再训练（伪标签迭代，f(x;θ) → f(x;θ*) → f(x;θ**)）。"),
    ("p", "**多任务学习（multi-task learning）：**让网络同时干多份工作，是一种**归纳式迁移学习**。共享结构：**硬共享（hard-share）**（底层完全共享）、**软共享（soft-share）**、**层次共享（hierarchical share）**、**私有-共享（private-share）**（每任务私有塔 + 共享底座）。好处：多标签相当于数据增强；所有任务互相“盯着”，防止过拟合；任务间可隐式借用彼此特征，**泛化能力往往更好**。训练：优化组合损失 L(θ) = α₁L₁(θ) + α₂L₂(θ) + ⋯ + α_M L_M(θ)。"),
    ("p", "**元学习（meta learning）：learning to learn**——迁移的不是参数，而是**优化器**：在大量任务上训练“如何快速学好新任务”（如学出好的 θ_{t+1} = θ_t − g·s 更新规则），新任务来了很快适应。"),
    ("p", "**综合案例 CCPCGM（细胞穿膜肽预测）：**①**迁移学习**：基础模型来自 BERT/ProtBERT（在 >10⁸ 条序列上预训练），下游 CCPCGM 只有 ~2000 条细胞穿膜肽（CPP）数据（TAT：RKKRRQRRR；聚精氨酸 Rₙ n=8–12；(KFF)₃K 等）；②**集成学习**：多个模型投票，误差小于平均。体现“大数据预训练 + 小数据微调 + 集成”的现代范式。"),
    ("en", "Training from random initialization is expensive, so modern practice reuses knowledge. Transfer learning first trains on data-rich task B, then uses that model as the initial guess for data-poor task A (cat–dog classifier → tiger–wolf classifier with 100 images). Ensemble learning lets independent models vote: for errors ε_k, the voting error Ε satisfies (1/M²)Σε_k² ≤ Ε ≤ (1/M)Σε_k — ensembles beat the average member. Semi-supervised learning adds pseudo-labels: predict unlabelled data, feed high-confidence predictions back into training. Multi-task learning trains several jobs at once (hard/soft/hierarchical/private share structures) with a combined loss ΣαᵢLᵢ, acting as data augmentation and regularizer that improves generalization. Meta-learning transfers the optimizer rather than parameters ('learning to learn'). The CCPCGM case combines all ideas: BERT/ProtBERT pretrained on >10⁸ sequences, fine-tuned on ~2000 cell-penetrating peptides, with ensemble voting for the final prediction."),

    ("h3", "4.2  强化学习 / Reinforcement Learning"),
    ("p", "**三种学习方式：**监督学习（有标签数据学答案）、无监督学习（无标签学结构）、**强化学习（RL，由响应/奖惩学习）**。RL 不直接给答案，而是给一套**策略**让模型在与环境交互中自己学会（例：井字棋算法自学怎么赢）。"),
    ("p", "**基本概念：**智能体（**Agent**）感知环境状态与奖励并学习行动；环境（**Environment**）是 Agent 之外的一切，状态受 Agent 作用并反馈奖励。**策略（Policy）** π(a|s)：状态 s 下选择动作 a 的概率。**马尔可夫过程（Markovian process）**：下一时刻状态只取决于当前状态，p(s_{t+1}|s_t, s_{t−1},…,s₀) = p(s_{t+1}|s_t)（“过去不影响未来，给定现在就够了”）。**马尔可夫决策过程 MDP**：下一状态只取决于当前状态与当前动作，p(s_{t+1}|s_t,a_t,…) = p(s_{t+1}|s_t,a_t)。"),
    ("f", "**奖励与回报：**执行动作得奖励 r(s_t, a_t, s_{t+1})；总回报 G = Σ_{t=0}^{T} r(s_t, a_t, s_{t+1})；交互终止的状态叫**终态（terminal state）**（如井字棋平局）。**目标函数** J(θ) = F(G(τ)|θ)：优化策略 π_θ(a|s) 即最大化期望回报。**状态-动作值函数（Q）** Q^π(s,a) = E_{s′}[r(s,a,s′) + γV^π(s′)]（γ 为折扣因子）：在 s 下先做 a、之后按 π 行动的期望总回报；**值函数** V^π(s) = E_τ[r(τ)]：从 s 出发按 π 的期望总回报。"),
    ("p", "**深度强化学习（DRL）：**用深度网络表示策略 π_θ(a|s)（坏策略 50%/50% 犹豫 → 好策略 95%/5% 果断）。"),
    ("p", "**算法谱系：**"),
    ("b", [
        "**动态规划：**策略迭代 / 值迭代（需完整环境模型）。",
        "**蒙特卡洛 Monte Carlo：**靠采样真实交互；权衡**利用（exploitation，用已知好动作）与探索（exploration，试未知动作）**，如 **ε-greedy**：以概率 ε 随机行动、1−ε 按策略行动。",
        "**时序差分 TD（Q-learning）：**动态规划 + 蒙特卡洛的合体：①执行 a 得奖励 r 与新状态 s′；②选 a′ = π(s′)；③更新 Q(s,a) ← Q(s,a) + α[r(s,a,a′) + γQ^π(s′,a′) − Q^π(s,a)]；④更新策略 π(s) = argmax_a Q(s,a)。",
        "**DQN（Deep Q Network）：**用深度网络表示 Q 表，处理高维状态（图像级输入）。",
        "**REINFORCE：**直接估计目标函数梯度 ∂J(θ)/∂θ（策略梯度）。",
        "**Actor-Critic：**TD + REINFORCE 合体：①执行得 r、s′；②选 a′=π(s′)；③估计总回报 G 与值函数 V（Critic 当基准）；④用 REINFORCE 更新策略。",
        "**AlphaGo Zero：**核心算法就是强化学习，策略由神经网络表示，自我对弈从零学起。",
    ]),
    ("en", "Reinforcement learning is 'learning by response': an agent senses environment states, acts, and receives rewards, refining a policy π(a|s) without being told correct answers (e.g., learning tic-tac-toe by playing). In a Markov process the next state depends only on the current one; an MDP adds the current action, p(s_{t+1}|s_t, a_t). Rewards r(s_t,a_t,s_{t+1}) accumulate into total return G; the objective J(θ) = F(G|θ) is maximized by optimizing the policy. The Q function Q^π(s,a) = E[r + γV^π(s′)] measures the expected return of acting a in s, and V^π(s) the value of a state. Algorithms range from dynamic programming and Monte Carlo (ε-greedy balancing exploitation and exploration) to temporal-difference Q-learning (Q ← Q + α[r + γQ(s′,a′) − Q(s,a)]), Deep Q Networks for high-dimensional states, policy-gradient REINFORCE (estimating ∂J/∂θ), and actor-critic hybrids (TD baseline + policy gradient). AlphaGo Zero is built entirely on RL with neural-network policies."),

    ("h3", "4.3  大语言模型 LLM / Large Language Models"),
    ("p", "**Tokenization 与 Embedding：**Transformer 不能直接当 LLM 用。①**分词**：把文本序列切成基本单元（“This is an example.” → [“This”,“is”,“an”,“example”,“.”]）；LLM 常按 token 计费。②**嵌入**：把 token 变成向量，W ∈ ℝ^{V×d}（V 词表大小、d 模型维度），如 W·“This” = [1,2,…,12,9]。**嵌入向量的距离应反映语义相似性**：经典例子 **King − Man = Queen − Woman**（性别/王室关系在向量空间平行）。闭源模型的嵌入是商业机密。"),
    ("p", "**预训练（pretraining）：**用**无标签数据**做无监督学习，得到基础模型。核心任务 **Next-Token Prediction（下一词预测）**：LLM(s_{n+1}|s₁,…,s_n) 输出词表上的条件概率分布 (p₁,…,p_V)（如 “This is a” 后接 “good” 概率 0.95）；解码策略有 greedy、top-K 等。**训练语料**是 LLM 最重要的材料，要求：有效且格式良好的文本、去重（deduplication）、质量打分与过滤、分布与组成要求、事实性/版权/隐私/安全合规。"),
    ("p", "**KV Cache：**生成第 n+1 个 token 时，前 n 个 token 的 Key/Value 若每次重算极其浪费；**把 K、V 存进 GPU 显存避免重复计算**——现代 LLM 工程的关键技术。"),
    ("p", "**现代组件：**mHC res、压缩稀疏注意力（compressed/heavily compressed sparse attention）、**SwiGLU 激活函数**、**RMSNorm/LayerNorm** 等。"),
    ("p", "**基础模型与微调（fine-tuning）：**LLM 训练极贵，多数人**微调**预训练模型干自己的活。两类知识：**参数化知识**（在权重里）与**非参数知识**（Wikipedia、内部文档等外挂）。微调 = 用无标签/有标签样本更新参数，本质是一种**迁移学习**。"),
    ("f", "**对齐（alignment）：从“下一词预测”到“遵循指令”**：基础模型 → 监督微调（SFT）→ 奖励模型（Reward Model，来自人类反馈）→ 强化学习（RLHF）。"),
    ("p", "**LLM 评测：**①静态真值基准（闭集、客观能力）；②人类偏好评测（开放式、对齐质量）；③**LLM-as-a-Judge**（自动偏好代理，当今主流可扩展方法）；④确定性/程序化检查。智能之外还要评：**安全与红队测试（red-teaming）**、效率/推理指标（部署关键）、 advanced 范式的专项评测。"),
    ("p", "**幻觉（hallucination）：**LLM（尤其廉价模型）会编造不存在的东西（例：引用不存在的“Newton《On a new physics》”）。原因：①LLM 基于**统计模式**工作，**流畅性优先于事实正确性**；②训练数据本身含错误；③问题超出所学范围时倾向**编造答案**。"),
    ("p", "**应用术：Grounding（接地/锚定）**——用 LLM **不知道**的领域专属知识补足它：把本地数据库、内部文档接给 LLM（Copilot 模式），让它基于证据回答（如“产品在欧洲的预计销量”查本地库）。**CoT（Chain of Thought，思维链）**——把复杂推理拆成小步慢慢做：P(a|Q) = Σ_{reasoning trace} P(r₁|Q)P(r₂|Q,r₁)⋯P(a|Q,r₁,r₂,…)，逐步推理显著提升复杂题准确率。"),
    ("p", "**其他：**Hugging Face（huggingface.co）是所有模型（不只 LLM）的集中地；**多模态（multimodal）**：现代 LLM 不只读文字，还读图像、语音、视频，既能推理也能生成。"),
    ("en", "An LLM cannot consume raw text: tokenization splits sentences into units (LLMs are often priced per token), and embeddings map tokens to vectors (W ∈ ℝ^{V×d}) whose distances encode semantic similarity — King − Man = Queen − Woman. Pretraining is unsupervised next-token prediction over carefully curated corpora (valid, deduplicated, quality-filtered, distribution-balanced, fact- and safety-compliant); decoding uses greedy or top-K strategies. Engineering keys include the KV cache (storing keys/values in GPU memory to avoid recomputation) and modern components (SwiGLU, RMSNorm/LayerNorm, sparse attention). Since training is enormously expensive, practitioners fine-tune (a form of transfer learning) and align base models via SFT + reward model + RLHF to turn next-token prediction into instruction following. Evaluation combines static benchmarks, human preference, LLM-as-a-Judge, deterministic checks, safety red-teaming and efficiency metrics. Hallucinations arise because LLMs prioritize fluency over factual correctness, inherit dataset errors, and fabricate answers beyond their knowledge. Mitigations: grounding (answering from external databases/documents) and Chain-of-Thought prompting (decomposing reasoning step by step, P(a|Q) = Σ traces Π P(rᵢ|·)). Hugging Face hosts models; multimodal LLMs also read images, speech and video."),
    ("p", "**AI Agent 与 MoE：****MoE（Mixture of Experts，专家混合）**：LLM 由许多擅长不同任务/数据的子模型（experts）组成，每次由**门控网络（gating network）**只激活一部分专家干活——容量大、单次计算省。**AI Agent：LLM 会思考，Agent 会行动**：用 CoT 把任务分解成步骤，每步可**调用工具**（例：12.5−4.12，纯 LLM 心算可能给 8，调计算器得 8.38）；复杂任务多 Agent 协作（“写亚洲销售报告并发给老板” → 销售分析 Agent 查数据库、幻灯片 Agent 生成图表、OA/邮件 Agent 发送）；现代 AI 按 **MCP（Model Context Protocol，模型上下文协议）**互相调用 Agent；外层还有 **AI Harness**（如 DeepSeek Harness、Workbuddy）把模型、工具、流程编排起来。"),
    ("en", "Mixture-of-Experts (MoE) composes an LLM from many sub-models (experts) specialized in different tasks/data; a gating network activates only a subset per query, giving huge capacity at modest per-token cost. An AI Agent turns a thinking LLM into an acting system: CoT decomposes tasks into steps, each step may call tools (12.5 − 4.12 needs a calculator to get 8.38, not the LLM's mental '8'), and complex jobs are split across collaborating agents (sales analysis, slide generation, OA, email) that interoperate via the Model Context Protocol (MCP), orchestrated by an AI harness such as DeepSeek Harness."),
]