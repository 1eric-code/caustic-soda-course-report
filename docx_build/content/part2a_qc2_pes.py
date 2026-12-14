# -*- coding: utf-8 -*-
"""W11 Quantum Chemistry II — part A: PES, geometry opt, frequencies, TS, global opt."""

BLOCKS = [
    ("h2", "二、量子化学 II（Week 11）"),

    ("h3", "2.1  势能面 PES 与驻点分类 / Potential Energy Surface"),
    ("p", "**势能面（Potential Energy Surface, PES）：**在 BO 近似下，电子能量是核坐标 R 的函数 E(R)（电子基态能量 + 核排斥）。**PES 包含了全部化学信息**：分子稳定构型、反应路径、能垒、光谱……可以说“化学就是 PES 上的几何”。"),
    ("p", "**维度：**N 原子分子有 3N 个笛卡尔自由度，减去 3 个平动、2–3 个转动，得内部自由度（振动自由度）：非线性分子 **3N−6**，线性分子 **3N−5**（线性分子的绕键轴转动自由度退化）。PES 就定义在这个维度空间上。"),
    ("p", "**驻点与 Hessian：**梯度 g = ∇f|x₀ = 0 的点叫驻点。Hessian 矩阵 H_ij = ∂²f/∂xᵢ∂xⱼ 在驻点处可对角化 H = PΛP⊤，按本征值 λᵢ 分类："),
    ("b", [
        "全部 λᵢ > 0 ⇒ **极小点（minimum）**——稳定构型（反应物、产物、中间体、催化剂配合物）；",
        "全部 λᵢ < 0 ⇒ **极大点（maximum）**；",
        "恰有一个 λ₁ < 0、其余 > 0 ⇒ **一阶鞍点（first-order saddle point）= 过渡态 TS**：沿 λ₁ 对应方向是极大（反应坐标），沿其余方向是极小。",
    ]),
    ("en", "Within the Born–Oppenheimer approximation, the electronic energy E(R) defines the potential energy surface (PES), which contains all chemical information. For N atoms it has 3N−6 dimensions for non-linear molecules (3N−5 for linear ones). Stationary points have zero gradient; the Hessian's eigenvalues classify them: all positive = minimum (stable species), exactly one negative = first-order saddle point = transition state (maximum along the reaction coordinate, minimum in all other directions)."),

    ("h3", "2.2  几何优化 / Geometry Optimization"),
    ("p", "**几何优化 = 在 PES 上找局部极小点（LM）**，LM 对应分子的稳定构型。**建好分子后第一件事通常就是优化几何**。极小点判据：①梯度为零 ∇E|R₀ = 0；②Hessian 正定（所有本征值 > 0）。"),
    ("p", "**常用能量协议（“//”记号）：**先用便宜方法优化（如 B3LYP/def2-SVP），再用贵方法算单点能（如 CCSD(T)/cc-pVTZ），写作 **CCSD(T)/cc-pVTZ//B3LYP/def2-SVP**。反应物、产物、中间体各自优化后做能量差，才是可靠的反应能。"),
    ("p", "**算法：**泰勒展开 E(R₀+ΔR) = E(R₀) + g⊤ΔR + ½ΔR⊤HΔR + …，下一步取 ΔR = −B⁻¹g，R = R₀ + αΔR；B 是“调节器（conditioner）”：**Newton 法 B = H⁻¹**（需算 Hessian，贵但快）；**BFGS 拟牛顿法**用 g、ΔR 历史迭代更新 B（不用显式 Hessian，最常用）。**线搜索（line search）**决定步长 α（有时直接 α=1）。流程：算 g、B → 线搜索 → 收敛判据检查 → 不收敛则迭代。"),
    ("p", "**实战技巧：**可先用极便宜方法（如 xTB，0.5 s）预优化，再用 DFT 精细优化（如 B3LYP-D3/def2-SVP，17 步收敛）；也可做**约束优化**（固定某些原子、键长、键角、二面角），用于扫描或锁定结构。"),
    ("en", "Geometry optimization locates local minima on the PES; a minimum requires zero gradient and a positive-definite Hessian. The standard protocol optimizes with a cheap method (e.g., B3LYP/def2-SVP) and refines the energy with an expensive one (e.g., CCSD(T)/cc-pVTZ//B3LYP/def2-SVP). Algorithms expand the energy to second order and step ΔR = −B⁻¹g: Newton uses B = H⁻¹, while BFGS updates B from gradient history without the Hessian; a line search fixes the step length α. In practice, pre-optimize with xTB (seconds), then optimize with DFT; constrained optimizations can fix atoms, bonds, angles or dihedrals."),

    ("h3", "2.3  振动频率分析 / Frequency Analysis"),
    ("p", "分子永远在振动（0 K 也不停）。在极小点附近做**简谐近似**：g = 0，能量截断到二阶 E(R₀+ΔR) ≈ E(R₀) + ½ΔR⊤HΔR。核运动按经典力学处理，得**质量加权 Hessian** H_mw = M^{1/2}HM^{1/2}（M 为原子质量对角阵），解本征问题 **H_mw L = LΛ** 得 3N 个运动模式：3 个平动 + 3（线性 2）个转动 + **3N−6（线性 3N−5）个振动**。"),
    ("p", "振动本征值 λᵢ 换算成频率：νᵢ = √λᵢ/(2πc)（等价于幻灯片写法 νᵢ² = λᵢ/(4π²c²)）。频率的解读：**大正频率** = 高频振动（如 O–H 伸缩）；**小正频率** = 低频大振幅运动（如 C–C 扭转）；**虚频（imaginary frequency）** = 沿该模式不是极小而是极大 ⇒ **该结构不是极小点**（若想要极小点，出现虚频说明优化没到位或找的是鞍点）。"),
    ("p", "**例：**H₂O 在 B3LYP/6-31G(d) 下 3×3−6 = 3 个振动：1621.38 cm⁻¹（弯曲）、3821.70 与 3986.23 cm⁻¹（不对称/对称伸缩）。频率可直接用于绘制**红外光谱 IR**；**IR 活性 ∝ (∂μ/∂R)²**（偶极矩变化），**Raman 活性 ∝ (∂α/∂R)²**（极化率变化）。"),
    ("p", "**热力学：**零点能 E_ZPE = Σᵢ ½ℏωᵢ（振动永不停歇的能量）；结合振动配分函数 q_V = Πᵢ [e^{−Θᵢ/2T}/(1−e^{−Θᵢ/T})]（Θᵢ = hνᵢ/k_B）可算熵、内能、自由能等热力学量。**实操铁律：几何优化后必须做频率分析，确认全实频，才能声称找到了极小点。**"),
    ("en", "Molecules vibrate even at 0 K. Near a minimum, the harmonic approximation plus mass-weighted Hessian diagonalization (H_mw L = LΛ) yields 3N modes: 3 translations, 2–3 rotations and 3N−6 (or 3N−5) vibrations. Frequencies follow from the eigenvalues; large positive frequencies are stiff bonds (O–H stretch), small ones floppy motions, and an imaginary frequency proves the structure is not a minimum. H₂O at B3LYP/6-31G(d) shows 1621, 3822 and 3986 cm⁻¹. IR intensities scale with (∂μ/∂R)², Raman with (∂α/∂R)². Zero-point energy E_ZPE = Σ½ℏωᵢ and vibrational partition functions give entropy, internal energy and free energies. Always run a frequency calculation after optimization to confirm a true minimum (all real frequencies)."),

    ("h3", "2.4  过渡态搜索与 IRC / Transition State Optimization"),
    ("p", "**过渡态（Transition State, TS）**又称活化络合物（activated complex）：反应物转化为产物途中的**不稳定构型**，位于反应坐标的“山顶”。计算判据（三条都要满足）：①是驻点（g = 0）；②Hessian **恰有一个负本征值**（一个虚频）；③虚频对应的振动模式**确实包含该反应的键形成/断裂**（例：某 TS 唯一虚频 325.60i cm⁻¹，模式正是 C–Br 断裂与 C–Cl 形成）。"),
    ("p", "**单端算法（single-end）：**只需一个 TS 猜测结构。**P-RFO（partitioned rational function optimization）**：用初始 TS 猜测结构的（近似）Hessian，解增广 Hessian 本征问题 [[H, g],[g⊤, 1]]·[ΔR, 1]⊤ = 2ΔE·[SΔR? 0 1]⊤，其中 S = λI，λ 取“大于 H 最低本征值、小于次低本征值”的常数 ⇒ 保证 H−λI 恰有一个负本征值，把算法引向唯一的“上坡方向”，收敛到一阶鞍点。"),
    ("p", "**双端算法（double-end）：**需要反应物与产物两个猜测结构，通过插值构造 TS 猜测：**NEB（nudged elastic band，弹性带）**、**GSM（growing string）**、**Dimer 法**、**STQN/QST（synchronous transit–guided quasi-Newton）**。例：NEB 给出胺催化 aldol 反应路径，再用 STQN 由两个端点结构精修出 TS。"),
    ("p", "**IRC（intrinsic reaction coordinate，内禀反应坐标）：**从一阶鞍点出发，沿质量加权笛卡尔坐标的**最陡下降路径**（Fukui 最陡下降）走到相邻极小点，用来确认“这个 TS 连接的就是我要的反应物与产物”。"),
    ("p", "**隧穿效应（tunneling）：**量子效应，轻原子（尤其 H）显著。例：某氢转移反应（活化能 > 30 kcal/mol）不考虑隧穿在 298 K 需 75 年，考虑原子隧穿后只需 13 分钟；198 K 时从 2×10¹³ 年降到 1.36 小时。⇒ 含氢转移反应在室温下也能通过隧穿发生。"),
    ("en", "A transition state (TS), or activated complex, is the highest-energy configuration along a reaction path. Computationally it must be a stationary point with exactly one negative Hessian eigenvalue (one imaginary frequency), and that imaginary mode must correspond to the bond forming/breaking of the reaction (e.g., a 325.60i cm⁻¹ mode breaking C–Br while forming C–Cl). Single-ended algorithms such as P-RFO need only a TS guess and use an augmented Hessian with S = λI to climb the single uphill direction; double-ended algorithms (NEB, growing string, Dimer, STQN/QST) interpolate between reactant and product guesses. The IRC (Fukui steepest-descent path in mass-weighted coordinates) confirms which minima a TS connects. Quantum tunneling — dramatic for hydrogen transfer — can turn a 75-year reaction at 298 K into a 13-minute one."),

    ("h3", "2.5  最小能量交叉点 MECP / Minimum Energy Crossing Point"),
    ("p", "光化学中分子可在单重态与三重态间转换（如 CH₂ 单重态 ⇌ 三重态）。每个自旋态有自己的 PES：E_S(R) 与 E_T(R)；两能量简并的子空间维度为 **3N−1**。**MECP = 在该交叉子空间上能量最低的结构**，被认为与不同自旋态间的转换（系间窜越）密切相关。"),
    ("p", "**算法思想：**同时最小化 ΔE(R) = E_T(R) − E_S(R) 的平方与 E_S(R)，把梯度分解为 g⊥（压低能差 ΔE）与 g∥（在保持 ΔE 不变的前提下压低 E_S），合成总梯度后用任意优化算法即可搜索 MECP。例：C₆H₅⁺ 体系 MECP 处 E_S = −231.05311753、E_T = −231.05312475 Hartree，ΔE 仅 7.22×10⁻⁶ Hartree。"),
    ("en", "In photochemistry, molecules switch between singlet and triplet states (e.g., CH₂). Each state has its own PES, and the degeneracy subspace E_T(R) = E_S(R) has 3N−1 dimensions; the minimum-energy crossing point (MECP) is the lowest structure in that subspace and mediates spin-state conversion. The search minimizes ΔE² together with E_S using projected gradients g⊥ (reduce the energy gap) and g∥ (lower E_S at fixed gap), then applies any standard optimizer."),

    ("h3", "2.6  全局优化 / Global Optimization"),
    ("p", "PES 上遍布被能垒隔开的局部极小点；**全局极小（GM）= 能量最低的 LM，即最稳定结构**。普通梯度优化只能从初始猜测滑到最近的 LM，且**没有任何数学判据能判断一个 LM 是不是 GM**。因此需要专门的**启发式（heuristic）全局优化算法**：不逐点扫描 PES，而是让结构从一个极小点盆地跳到另一个（跃迁操作不依赖梯度）："),
    ("b", [
        "**个体算法（individual-based，改单个结构）：**盆地跳跃 Basin Hopping（BH）、模拟退火 Simulated Annealing（SA）、蒙特卡罗极小化 MCM、随机表面行走 Stochastic Surface Walking（SSW）。",
        "**种群算法（population-based，操纵一组结构）：**遗传算法 GA（交叉 mating/crossover + 变异 mutation：重定位或交换）、人工蜂群 ABC、差分进化 DE、Kick 算法、粒子群 PSO——模拟生物进化/群体智能。",
        "**代表软件：**ABCluster、CALYPSO、HNWPEsSe、PDECO、GEGA、Gmin、TGMin、AUTOMATON。应用例：ABCluster 预测质谱中出现的团簇结构、Al₂Mg₂O₅⁺ 气相催化活性中心的结构判定。",
    ]),
    ("en", "The PES is riddled with local minima separated by barriers; the global minimum (GM) is the most stable structure, but no mathematical condition identifies a GM from a single LM. Global optimization is therefore heuristic: algorithms hop between basins using non-gradient moves. Individual-based methods include basin hopping, simulated annealing, Monte-Carlo minimization and stochastic surface walking; population-based methods include genetic algorithms (crossover + mutation), artificial bee colony, differential evolution and particle swarm. Representative programs are ABCluster, CALYPSO, Gmin, TGMin and AUTOMATON, applied e.g. to mass-spectrometry cluster structures and Al₂Mg₂O₅⁺ catalysis."),
]