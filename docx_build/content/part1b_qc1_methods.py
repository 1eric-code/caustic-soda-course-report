# -*- coding: utf-8 -*-
"""W10 Quantum Chemistry I — part B: ab initio, DFT, semi-empirical."""

BLOCKS = [
    ("h3", "1.5  Ab initio 方法：从变分原理到耦合簇 / Ab Initio Methods"),
    ("p", "**Ab initio（从头算）**：完全从基本物理原理出发求解薛定谔方程，**不用任何经验/唯象参数**（材料科学称 first-principles）。优点：可靠（物理对就对了）、普适（任何体系任何过程）、可系统改进；缺点：**非常贵**。对比：经验公式 vₙ = R_H(1−1/n²) 靠拟合实验；从头算 vₙ = (mₑe⁴/…)(1−1/n²) 直接解出来。"),
    ("p", "**变分原理（variational principle）：**对能量泛函 E[ψ] = ⟨ψ|Ĥ|ψ⟩/⟨ψ|ψ⟩，任意尝试波函数 φ 都有 E[ψ] ≤ E[φ]，即**真实基态能量是能量泛函的下界**；驻点条件 δE[ψ] = 0 等价于薛定谔方程。⇒ 所有波函数方法都通过“优化参数使能量最低”来逼近真解。这是整个量子化学计算的方法论基石。"),
    ("p", "**Hartree–Fock（HF）理论：**尝试波函数取**单个 Slater 行列式**。对 MO 变分 δE[ψ]=0 得 **Fock 方程** F̂φᵢ = εᵢφᵢ（F̂ 为 Fock 算符，εᵢ 为轨道能）。代入基组展开得矩阵形式 **Roothaan–Hall 方程 FC = SCε**：F 为 Fock 矩阵（依赖 C 本身）、C 为 MO 系数矩阵（每列是一套 MO 系数）、S 为重叠矩阵、ε 为轨道能对角阵。"),
    ("p", "**自洽场（SCF）：**F 依赖电子产生的场，电子运动又依赖这个场 ⇒ 必须迭代：猜 C → 建 F → 解本征问题 → 新 C → …直到场与运动自洽。RHF（受限）：α、β 电子共用空间轨道，n 电子分子有 n/2 个占据轨道 + N−n/2 个虚拟轨道；UHF（非受限）：α、β 各自独立优化，各有 nα、nβ 个占据轨道。**HOMO**（最高占据轨道）与 **LUMO**（最低空轨道）之间的能量差 HOMO–LUMO gap 是重要化学指标。注意：**总能量 ≠ 轨道能量之和**（E ≠ Σεᵢ，因为电子排斥被重复计数）。"),
    ("p", "**HF 的局限：**①精度低；②有时给出化学上错误的图像。经典反例：F + F → F₂ 解离极限错误（ΔE = +142.2 kcal/mol，意味着“氟分子不存在”！），因为 HF 在解离时错误地保留 H₂ → H⁺ + H⁻ 式的离子性成分；而 H + F → HF（ΔE = −95.4 kcal/mol）正常。根源：HF 只有**平均场**，没有电子瞬时关联。"),
    ("p", "**电子相关（electron correlation）：**相关能 E_corr = E_exact − E_HF。HF 中电子独立运动，现实中电子会“躲着对方走”。补救：把尝试波函数从单行列式推广到**多行列式**：|ψ⟩ = c₀|HF⟩ + c_S|单激发⟩ + c_D|双激发⟩ + …（激发 = 把占据轨道换成虚拟轨道：i→a 单激发、i→a j→b 双激发、i→a j→b k→c 三激发…）。"),
    ("p", "**FCI 与截断：**包含全部可能激发的 **FCI（全组态相互作用）**理论上给出薛定谔方程精确解，但维数爆炸——例：CH₃CH₂CH₃ 用 23 个基函数，FCI 维数 ≈ (1.3×10¹²)²，512 进程跑 113.6 小时/轮，总耗时 6.6 年。实用方法是**按激发级别截断**："),
    ("b", [
        "**组态相互作用 CI：**CIS = c₀|HF⟩+c_S|S⟩；CISD 加双激发；可升级到 CISDT、CISDTQ…。",
        "**耦合簇 CC：**用指数 Ansatz |ψ⟩ = exp(T̂₁+T̂₂+…) |HF⟩；CCS → CCSD → **CCSD(T)** → CCSDT…。CCSD(T) 中 (T) 表示对 triples 做微扰近似处理，**精度/成本比最佳，被称为“金标准（gold standard）”**。",
        "**Møller–Plesset 微扰 MP：**把 FCI 波函数做微扰展开：MP2 → MP3 → MP4 → MP5…。",
    ]),
    ("p", "所有方法都能**系统改进（systematically improvable）**：沿 HF → CISD/CCD → CISDT/CCSD → CISDTQ/CCSDT → FCI 与 DZ → TZ → QZ → 5Z → 6Z（CBS）两个方向逼近精确解。大量基准测试（如卤键二聚体、固体基准）验证了各方法的精度排序。"),
    ("en", "Ab initio methods solve the Schrödinger equation from first principles without empirical parameters. The variational principle guarantees that any trial wave function gives an energy above the exact ground state, so all methods minimize the energy functional. Hartree–Fock theory uses a single Slater determinant; the Fock equation becomes the Roothaan–Hall matrix equation FC = SCε, solved iteratively (self-consistent field, SCF). RHF shares spatial orbitals between α and β spins; UHF does not. HF misses electron correlation (E_corr = E_exact − E_HF) and can fail qualitatively, e.g., the wrong F₂ dissociation limit. Correlation is recovered by expanding over excited determinants: Full CI is exact but astronomically expensive (a 23-basis-function propyl calculation would take 6.6 years of CPU time), so expansions are truncated as CIS/CISD, coupled cluster CCS/CCSD/CCSD(T), or Møller–Plesset MP2/MP3/…. CCSD(T) is the affordable 'gold standard'. All families converge systematically toward FCI/CBS."),
    ("tip", "记忆钩子：HF = 一个人看平均场；相关 = 大家互相躲；FCI = 全排列（贵到爆）；CCSD(T) = 金标准；“//”记号 = 前面用便宜方法优化、后面用贵方法单点，如 CCSD(T)/cc-pVTZ//B3LYP/def2-SVP。"),

    ("h3", "1.6  密度泛函理论 DFT / Density Functional Theory"),
    ("p", "**动机：**FCI 太贵，连 CCSD(T) 都嫌慢，大体系算不动。**DFT 以接近 HF 的成本给出可接受甚至更好的精度**，是材料科学与计算有机化学的支柱工具。Walter Kohn 因“发展密度泛函理论”获 1998 年诺贝尔化学奖（与 Pople 同年分享）。"),
    ("p", "**电子密度：**ρ(r) = n∫|ψ(x₁,…,xₙ)|² ds₁dx₂⋯dxₙ（对自旋和 n−1 个电子积分），满足 ∫ρ(r)dr = n（电子数），且 ρ(r) ≥ 0。它只有 3 个变量，比 3n 维波函数简单得多。"),
    ("f", "第一 Hohenberg–Kohn 定理：外势 v(r)（可理解为原子几何+核电荷）由基态电子密度 ρ(r) 唯一确定（相差一个平凡常数）。⇒ ρ 决定电子数与几何 ⇒ 决定基态波函数与一切基态性质。因此能量可以写成密度的泛函：E[ψ] → E[ρ]。"),
    ("f", "第二 Hohenberg–Kohn 定理：对任意尝试密度 ρ̃(r)，都有 E[ρ] ≤ E[ρ̃]，真基态密度使能量泛函取最小。⇒ 求基态 = min_ρ E[ρ]（变分原理的密度版）。"),
    ("p", "**能量泛函分解：**E[ρ] = T[ρ]（动能泛函）+ V[ρ]（外势泛函）+ W[ρ]（经典 Coulomb 泛函）。不幸的是 T[ρ] 与 W[ρ] 的精确形式未知。**Kohn–Sham（KS）理论：**引入一个假想的**无相互作用电子体系**（n 个电子各自走 KS 轨道 φᵢ，ρ(r) = Σᵢ|φᵢ(r)|²），令其密度与真实体系相同（由第一 HK 定理，密度相同 ⇒ 能量相同）。于是"),
    ("f", "E[ρ] = T_s[ρ] + V[ρ] + J[ρ] + E_XC[ρ]：T_s 无相互作用动能（可精确算）、V 外势、J 经典库仑项、E_XC 交换-关联泛函——**唯一未知量就是 E_XC[ρ]**。对 δE/δρ = 0 变分并展开基组，得 Kohn–Sham 方程 FC = SCε，其中 F_μν = T_μν + V_μν + J_μν + v^xc_μν，v^xc(r) = δE_XC[ρ]/δρ(r)。形式上与 HF 方程几乎一样，只多一个 v^xc 项，但** formally exact（形式上精确）**。"),
    ("p", "**XC 泛函家族（至少 20 种，按“阶梯”升级）：**"),
    ("t", "表 1-3  交换-关联泛函类型与代表", [
        ["类型", "依赖变量", "代表泛函"],
        ["局域密度近似 LDA", "ρ", "SVWN"],
        ["广义梯度近似 GGA", "ρ, ∇ρ", "BP86, BLYP, BPW91, PBE"],
        ["Meta-GGA", "ρ, ∇ρ, τ(动能密度)", "TPSS, M06, M06-2X"],
        ["杂化 hybrid（掺 HF 交换）", "ρ, ∇ρ (+αE_HF)", "B3LYP, B3PW91, PBE0, TPSS0, M06-HF, O3LYP, X3LYP"],
        ["双杂化 double-hybrid（再掺 MP2 相关）", "ρ, ∇ρ + αE_HF + βE_PT2", "B2PLYP, XYG3"],
    ]),
    ("b", [
        "**选型经验：**一般化学体系 B3LYP、M06-2X “总是不错”；材料体系广泛用 PBE（PBE0 更好但更贵）。",
        "**范围分离杂化（range-separated hybrid）：**含电荷转移（charge-transfer）的体系长程误差大，用 LC-PBE、LC-BLYP、CAM-B3LYP、wB97XD 等把长程交换换成 HF 交换，显著降误差。",
        "**色散缺失问题：**传统 DFT 描述不好色散作用——苯二聚体用 B3LYP/PBE 算不束缚（错误），因为色散能按 R⁻⁶ 衰减而标准 DFT 衰减快得多；深层原因是色散源于电子密度**涨落/跃迁**，而标准 DFT 不含跃迁信息。解决：**DFT-D3/D4 校正**（E_DFT-D = E_DFT + E_D3，含 R⁻⁶、R⁻⁸ 项与阻尼函数），是 DFT 的事实标准；例：某体系 syn/anti 稳定性 B3LYP 给 +4.87 kcal/mol（错），B3LYP-D3 给 −5.19 kcal/mol（与实验一致）。",
        "**基准校准：**最佳做法是用高精度数据（如 CCSD(T)）对体系做基准，挑选最合适的 XC 泛函（例：三体分子间作用力对 CCSD(T) 校准，JCTC 2015）。",
    ]),
    ("en", "DFT replaces the many-electron wave function by the electron density ρ(r), a function of only three coordinates. The two Hohenberg–Kohn theorems prove that ρ determines the external potential (hence the ground state) and that the true ρ minimizes the energy functional. Kohn–Sham theory maps the interacting system onto a fictitious non-interacting one, splitting E[ρ] into non-interacting kinetic energy, external potential, classical Coulomb J[ρ], and the only unknown, the exchange-correlation functional E_XC[ρ]; the resulting KS equations look like HF equations plus v_xc. XC functionals form a Jacob's ladder: LDA (SVWN) → GGA (PBE, BLYP) → meta-GGA (TPSS, M06) → hybrids (B3LYP, PBE0) → double hybrids (B2PLYP, XYG3). B3LYP/M06-2X suit most chemistry; PBE suits materials; range-separated hybrids (CAM-B3LYP, LC-BLYP, ωB97XD) fix charge-transfer errors. Standard DFT misses R⁻⁶ dispersion (benzene dimer unbound), so empirical DFT-D3/D4 corrections are mandatory — they are the de facto standard."),

    ("h3", "1.7  半经验方法 / Semi-Empirical Methods"),
    ("p", "DFT 虽快，对超大体系仍嫌慢。**半经验方法**在 Fock 矩阵中引入**经验参数化**（参数拟合实验数据），比 DFT 快约 100 倍，精度换速度。两大流派："),
    ("b", [
        "**NDDO 家族（Neglect of Diatomic Differential Overlap，忽略双原子微分重叠）：**对 Fock 矩阵中的四中心积分做近似（μν|ρσ ≈ δ_μAνA·δ_ρAσA 形式），剩下积分用经验公式算，参数拟合实验。代表：AM1、PM3、PM6、PM7、OM1、OM2、OM3。覆盖元素 H–Cl，部分参数不全。",
        "**紧束缚 Tight-Binding（TB）家族：**基于紧束缚理论设计 H_μν 公式，能量展开 E = E₀(ρ₀) + E₁(ρ₀,δρ) + E₂(ρ₀,δρ²) + …，参数拟合跨周期表的合理结构、振动频率与非共价作用。代表：DFTB-D3、GFN0-xTB、GFN1-xTB、GFN2-xTB。**xTB 覆盖 H–Rn**，2017 年发明后被广泛应用；基准对比（反应垒、非共价能）显示 **xTB 已比 NDDO 更流行、性能更好**。",
    ]),
    ("tip", "方法选型速记：小体系高精度 → CCSD(T)/CBS；中等体系 → DFT（B3LYP-D3/def2-TZVP 级别）；大体系快速筛选 → xTB 或 DFTB；极粗略预优化 → 半经验（PM6/PM7、GFN2-xTB）。"),
    ("en", "When even DFT is too slow, semi-empirical methods parameterize parts of the Fock matrix against experimental data, buying ~100× speed at the cost of accuracy. The NDDO family (AM1, PM3, PM6, PM7, OM1–OM3) neglects diatomic differential overlap and covers H–Cl. The tight-binding family (DFTB-D3, GFN0/1/2-xTB) expands the energy around a reference density and covers H–Rn; since 2017, xTB methods — especially GFN2-xTB — have become the popular choice thanks to better accuracy for structures, frequencies and non-covalent interactions."),
]