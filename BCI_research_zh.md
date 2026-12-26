---
title: "脑机接口之后"
subtitle: "临床BCI、全脑仿真与逝后数字再现的验证关口与资源需求"
author: |
  吴贤根（Hyeon-Geun Oh）\
  清州大学人文社会学院地籍学科，韩国清州\
  ORCID: 0009-0007-6327-2520
date: "2026年12月26日 · 公开工作论文v0.3 · 中文译本"
documentclass: article
papersize: a4
geometry: margin=23mm
fontsize: 11pt
mainfont: Noto Serif CJK SC
monofont: DejaVu Sans Mono
monofontoptions: Scale=0.85
colorlinks: true
linkcolor: NavyBlue
urlcolor: NavyBlue
linestretch: 1.18
numbersections: true
header-includes: |
  \XeTeXlinebreaklocale "zh"\XeTeXlinebreakskip=0pt plus 0.1em
  \usepackage{xurl}\usepackage{needspace}
  \renewcommand{\arraystretch}{1.15}
  \AtBeginEnvironment{longtable}{\small\setstretch{1.0}}
  \setlength{\LTpre}{2pt}\setlength{\LTpost}{4pt}
---

# 摘要 {-}

**目的。** 用神经信号移动光标、恢复一个人想说的话、以计算方式再现某个人的大脑、判定此人死后意识仍在延续，是四个不同的研究问题。本文将四者分开，逐一说明哪些已得到证实、哪些属于假设。**研究问题。**（1）临床资料显示了哪些功能，从哪一步开始是假设？（2）全脑仿真与死后再现须通过哪些验证关口，为何无法给出日期？（3）检验各关口需要多大规模的预算与人力？**对象与方法。** 本文按证据类型分别研读截至2026年12月26日核查的同行评审论文、临床试验注册资料、公共预算、企业公告与专利公开文本，并进行了公开全部输入的情景计算。**结果。** 言语恢复已达到一名参与者在无研究人员在场的情况下居家使用3,800小时以上的阶段，但其中三篇核心论文的资料来自同一名参与者。在美国，可考虑有限设备控制的较早区间计算为2029–2034年，即在LINK试验预计主要完成年份2028年之上假设1–6年的延迟。中国已于2026年批准一款用于有限手部功能辅助的植入式产品。人类全脑仿真的实现时间无法由现有资料识别。资源模型的基准值为：现行多中心研究5年1.7474亿美元，全脑研究关口8年23.9347亿美元。**意义。** 这些金额与年份不是预测，而是可更换输入重新计算的条件值；本文并以验证标准的差异说明，依据生前记录制作的人格模仿不是意识转移的证据。

**关键词：** 脑机接口；神经假体；全脑仿真；连接组；逝后数字人格；技术前瞻；研究资源模型

# 引言

在有关脑机接口（brain–computer interface，BCI）的讨论中，性质不同的成果很容易被串成一条线。瘫痪患者移动光标的临床结果、果蝇大脑的接线图、模仿逝者语气的聊天机器人，都被介绍为通往“意识上传”的步骤。然而，它们测量的对象不同，判定成功的标准也不同。若不区分标准，一个问题上的进展就会被误当作另一个问题的证据，研究经费与患者的期待也会随之失真。

本文的目的，是以验证标准划清四个问题的界限，对较近的问题给出附有条件的时间区间，对较远的问题说明为何无法给出日期。研究问题有以下三个。

1. 实际临床资料显示了哪些功能，从哪一步开始是假设？
2. 人类全脑仿真与死后再现的验证关口是什么，又是什么使日期无法确定？
3. 检验各关口所需的预算与专业人力规模有多大？

本文的论点如下。临床BCI已进入不仅要看疗效、更须确认可重复性与长期使用的阶段；全脑仿真在讨论成本之前须先建立验证标准；意识的连续性目前缺乏公认的观测标准，因而不是日程与预算的对象。第2节指出既往研究的空白，第3节说明方法，第4、5节讨论临床与专利，第6节讨论全脑仿真与死后再现，第7、8节讨论时间与资源。

# 既往研究

相关研究可分为三支。第一支是**临床神经假体研究**。Willett等（2023）与Metzger等（2023）分别在不同参与者中报告了每分钟62词与78词的语句解码，但在大词汇量下词错误率为23.8%与25%。Card等（2024, 2026）大幅降低了错误率，并展示了长期居家使用。这些研究证明了功能，但未涉及成本与普及时间。

第二支是**全脑仿真的技术路线图**。Sandberg与Bostrom（2008）按分辨率层级分解了所需技术。Zanichelli等（2025）对其加以更新，评估了神经活动记录、接线重建与计算建模三项能力，并指出尚无方法能以单神经元、单脉冲分辨率记录全脑。随报告公开的摘要资料给出的全脑连接组成本门槛为小鼠10亿美元、人类1,000亿美元（Zanichelli等，2025）。该报告涉及成本，但未将全脑仿真与临床BCI或死后再现放在同一框架中比较。

第三支是**逝后数字再现的伦理研究**。Hollanek与Nowaczyk-Basińska（2024）提出，应将留下数据者与使用服务者双方的同意作为设计原则。其关注点在于负责任的服务设计，而区分人格模仿与个人功能再现的验证标准并非其主要议题。

在本次选择性综述中，未找到将三支研究置于同一验证框架、并以相同价格基准的输入比较资源的研究。本文针对的正是这一空白。由于本文并非系统综述，故写作“未找到”，而不写“不存在”。

# 研究方法

本研究是**选择性证据综述与可重复的情景计算**，并非预先注册的系统综述或荟萃分析。资料取自官方研究机构与监管机构、ClinicalTrials.gov、学术期刊及专利公开原文。代表性检索词为‘implantable BCI speech longitudinal’、‘Neuralink PRIME LINK’、‘DARPA N3 NESD’、‘whole brain connectome fly MICrONS human petavoxel’、‘post-mortem BrainEx’与‘Neuralink polymer enclosure robotic electrode’。最后核查日期为2026年12月26日。

证据按表1分类研读。本文未合并不同产品的成功率，也未对不同指标取平均。

\needspace{11\baselineskip}

**表1** 证据类型及其在本文中的用途

| 证据类型 | 可以确认的内容 | 不能确认的内容 |
|:-----------|:-----------------|:-----------------|
| 同行评审论文 | 特定参与者与任务中的表现 | 向其他患者或疾病的推广 |
| 临床试验注册资料 | 研究设计、目标人数、预计日期 | 有效性与安全性结果 |
| 企业公告 | 企业自述的里程碑 | 经独立验证的性能 |
| 专利公开 | 已公开的技术主张 | 是否用于产品、权利的效力 |
| 公共预算 | 拨款额或计划额 | 完成某项技术的全部成本 |

资料来源：作者编制。

本文也区分了测量单位。电极数是物理触点的数量，有效通道数是满足信号质量要求的记录或刺激通路的数量，神经元数是由组织样本得出的估计值。重建了突触，并不等于测量了神经元的动态状态、生化调节或学习规则。因此，本文未将单位不同的数值相除来推算“思维的比例”或上传日程。

时间情景与资源模型的公式见第7、8节，全部算术均可用`verify.py`与`scenarios.csv`重新计算。

# 临床BCI：在性能与商业化之间

## 同行评审研究所证实的性能

**皮层内言语恢复。** Card等（2024）为一名患有肌萎缩侧索硬化（ALS）并伴重度构音障碍的45岁男性植入了256个微电极。第一天在50词词汇量下准确率为99.6%，第二天在12.5万词词汇量下为90.2%，植入后8.4个月内维持在97.5%。参与者以每分钟约32词的速度累计对话超过248小时。词汇量、提示句任务的准确率与自由对话的速度是不同的测量，不应合并读作单一性能。

Card等（2026）对同一参与者进行后续研究，报告了19个月无研究人员在场的居家使用。累计使用超过3,800小时，以平均每分钟56词传达了183,060个句子，提示句任务的词准确率为99.2%。但在实际使用中，参与者评为完全正确的句子占53.3%，大体正确的占26.1%，由其本人修正的占12.9%。也就是说，提示句任务的99%不能读作日常对话的准确率。连接采用穿过皮肤的有线方式，照护者每天需准备约20分钟。

**语音与运动等其他输出。** Wairagkar等（2025）以10毫秒为步长，将尝试发出的言语合成为语音。听者从六个选项中选择时，平均准确率超过94%；不给选项而直接听写时，词错误率中位数为43.75%。Lorach等（2023）的脑–脊髓接口帮助一名慢性四肢瘫痪者站立与行走，其可靠性保持了一年。一种输出上的成功，并不证明它能推广到其他疾病或认知功能。

**同一参与者的局限。** Card等（2024）、Wairagkar等（2025）与Card等（2026）报告的都是BrainGate2临床试验的同一名参与者‘T15’。论文虽有三篇，却不是独立重复。来自其他参与者的证据有Willett等（2023）与Metzger等（2023），但因记录方式与错误率不同，本文未予合并。

**血管内途径。** SWITCH研究入组5人，为其中4人植入设备；在12个月随访中，4人均未出现严重不良事件、血管闭塞或设备移位（Mitchell等，2023）。后续的COMMAND是入组6人的早期可行性研究，注册库中尚无结果（ClinicalTrials.gov, 2026a）。皮层内途径与血管内途径的观测分辨率和临床风险不同，因此本文不把两类研究当作头对头试验来处理。

**非侵入途径。** 基于脑电图的输入可避免手术，但在实际生活中存在噪声、重新校准、使用者差异与电极维护等问题。侵入式BCI的性能数字或电极触点数不能直接移作非侵入产品的目标。

## Neuralink、DARPA与中国的案例

**Neuralink。** 该公司说明，N1植入体在64根柔性细丝上设有1,024个电极（Neuralink, 2024）。这既不是有效单细胞的数量，也不是能长期工作的通道数。已注册的试验见表2。公司于2026年11月25日宣布获美国食品药品监督管理局（FDA）批准启动LINK，并于12月23日宣布完成首位参与者的手术（Neuralink, 2026a, 2026b）。这是开展临床试验的批准，不是上市许可，也不是经验证的疗效。

\needspace{11\baselineskip}

**表2** 植入式BCI临床试验的注册状况（2026年12月26日核查）

| 试验（注册号） | 阶段 | 人数（人） | 主要完成日期 | 状态 |
|:------------|:-------------|:---------|:---------|:---------|
| COMMAND (NCT05035823) | 早期可行性 | 6（实际） | 2024年9月（已完成） | 停止招募，随访中 |
| PRIME (NCT06429735) | 早期可行性 | 15（预计） | 2027年9月（预计） | 停止招募，进行中 |
| VOICE (NCT07224256) | 早期可行性，言语恢复 | 6（预计） | 2028年10月（预计） | 招募中 |
| LINK (NCT07990801) | 关键性（pivotal），ALS | 20（预计） | 2028年12月（预计） | 招募中 |

资料来源：ClinicalTrials.gov（2026a, 2026b, 2026c, 2026d）。四项试验均未公布结果。

LINK的设计有两点值得注意。其一，没有对照组，而是与每位参与者植入前的状态相比较；其二，安全性与有效性的主要评估时点为植入后90天（ClinicalTrials.gov, 2026b）。因此，即使主要结果良好，多年使用情况以及相对于现有辅助设备的获益仍须另行确认。

**DARPA。** 非手术神经技术项目N³提出的目标，是在50毫秒内对16 mm³神经组织中的16个独立通道进行读写（DARPA, n.d.-a）。NESD的目标是读取100万个神经元、写入10万个神经元，并与1千个神经元同时双向交互（DARPA, n.d.-b）。这些是设计目标，不是在人体中经独立验证的成绩；项目结束也不意味着目标已经达成。因此，本文未将其作为时间计算的实测值。

**中国。** 2026年3月，中国国家药品监督管理局批准了博睿康（Neuracle）的“植入式脑机接口手部运动功能代偿系统”注册申请（上海市药品监督管理局，2026；新华网，2026）。该设备帮助颈段脊髓损伤所致四肢瘫患者借助气动手套抓握物体。电极位于硬脑膜外；此前公开的一例患者的预印本报告了使用8个硬膜外电极的居家使用（Liu等，2024）。国家医疗保障局为该产品赋予了医保医用耗材编码（国家医疗保障局，2026），但在上海市自3月24日起执行的医保医用耗材目录中，两个相关条目的支付办法均为“不支付”（上海市医疗保障局、上海市卫生健康委员会，2026）。因此，赋码并不意味着全国统一的报销比例，也不意味着对言语或设备控制的通用许可。作为批准依据的多中心试验，本文未找到同行评审论文。该案例是已经发生的另一条路径，因此第7节的2029–2034年不是对“全球首次上市”的预测。

## 监管与可及性

FDA（2021）的指南涉及从研究性试验到上市申请的非临床与临床考虑事项。据此，研究性试验、上市许可、保险支付与实际功能改善应视为各自独立的关口。比较对象应包括眼动追踪、开关、语音辅助等日常已在使用的设备。事实上，在Card等（2026）的大格网任务中，参与者用神经光标达到每秒1.67比特，用视线控制达到2.59比特。侵入式设备并非在所有任务上都领先。

本文建议分别记录以下项目：12个月以上的居家使用时间、重新校准的负担、错误指令与恢复时间、隐私保护、与设备相关的严重事件、停用与取出及其原因，以及患者与照护者的实际获益。紧急停止、对非本意言语的修改与删除、设备故障时的替代沟通手段，也应纳入设计。

为避免过度解读小样本研究，兹举一个算术例子。在20名独立参与者均随访至相同期限且未发生任何事件的**假想条件**下，事件概率的单侧95%二项上限为$1-0.05^{1/20}=13.91\%$。在相同假设下，要把上限降到1%以下需要299人。该数值既不是LINK的结果，也不是样本量设计，而是忽略了随时间变化的风险、失访、机构内相关与事件严重程度的简单检验。

\needspace{11\baselineskip}

# 公开专利能说明什么

**表3** 所考察的两件专利公开

| 文献与公开日 | 可确认的技术范围 | 不能推断的内容 |
|:-------------|:-----------------|:-----------------|
| WO2020056179A1，2020年3月19日（Neuralink Corp., 2020） | 以计算机视觉定位微电极与针并确认插入的手术系统 | 人体中的精度与长期安全性、商用设备的具体实现 |
| US20230148968A1，2023年5月18日（Neuralink Corp., 2023） | 植入装置的聚合物外壳与导线贯穿部 | 制造良率与寿命、每通道损耗、是否用于产品 |

资料来源：作者根据各专利公开原文整理。

两件文献均按公开号研读。本文未将A1公开解释为有效授权或权利要求的效力，也未将公开文本中的实施方式视为患者结果。专利族的重复、审查阶段与存续状况、自由实施均未考察。专利仅用于了解定位精度、封装可靠性等工程瓶颈所在；对长期前景，本文优先采用包含失败与取出案例的随访资料，而非专利数量。

# 全脑仿真与逝后数字再现

## 结构图谱、动态模型与个人再现是不同的事

成年雌性果蝇的全脑图谱包含139,255个神经元与约5千万个化学突触（Dorkenwald等，2024）。以这一接线与神经递质信息构建的计算模型，预测了进食与梳理回路中哪些神经元会作出反应，部分预测已得到实验证实（Shiu等，2024）。这并不是对全部行为、终生记忆或主观体验作出解释的检验。

在哺乳动物中，进展仍是局部的。MICrONS Consortium（2025）公开了一只小鼠约1 mm³视觉皮层的资料，将20余万个细胞、约5亿个突触与约7.5万个有活动记录的神经元联系起来。2026年12月，覆盖小鼠全脑的回路图谱问世（Mitra等，2026），综合了美国BRAIN计划细胞普查网络的投射图谱与单神经元重建。重建的神经元约2.5万个（Allen Institute, 2026），展示了多只个体的长程连接模式；它并不是掌握了单一个体全部突触与动态状态的功能模型。在人类方面，研究者从约1 mm³颞叶皮层重建了约5.7万个细胞与约1.5亿个突触，得到1.4 PB资料（Shapson-Coe等，2024）。皮层的一部分与全脑、重建的组织与可运行的模型、能解同一任务的模型与同一个人，都必须分别对待。

本文将全脑仿真操作性地定义为：**在建立某一个体特有的脑模型之后，能在构建时未使用的多种任务中预测该个体的行为与神经反应，并由独立团队重复该模型及其置信度与失败案例。** 为检验仅有结构是否足够，应以相同方式划分的数据比较三种模型：（甲）仅输入结构的模型，（乙）结合结构与功能记录的模型，（丙）仅由行为历史训练的模型。比较的对象不是背诵的输出，而是对新任务与安全扰动的反应，并同时考察泛化误差、误认作其他个体的比率以及未测状态的不确定性。如果不同模型无法由数据区分，则仅凭这些观测不能识别大脑的状态。这正是本文不将果蝇的成功外推至人类的原因。

\needspace{11\baselineskip}

## 规模计算：能储存的与必须知道的

**表4** 假设人类全脑的规模计算

| 项目 | 输入（含假设） | 结果 | 未包含的内容 |
|:---------|:-------------------|:-----------|:-------------------|
| 原始图像 | 1.4 PB/mm³ × 100万 mm³ | 1.4 ZB | 组织密度差异、压缩、重拍、副本、校对人力 |
| 图表示 | 860亿个神经元 × 1千–1万条连接 × 16字节 | 1.376–13.76 PB | 索引、重复、重建误差、随时间变化的权重、细胞内状态 |
| 事件式运算 | 上述连接 × 每秒1–10次 × 每事件10–100次运算 | $8.6\times10^{14}$–$8.6\times10^{17}$ 次运算/秒 | 内存传输与同步成本 |

资料来源：作者计算（`verify.py`）。图像资料量取自Shapson-Coe等（2024），神经元数由Azevedo等（2009）的861亿 ± 81亿取整。总体积、连接数、字节数与事件率均为假设。单位采用十进制。

图像外推只是把一小块皮层的数值直接乘到全脑，既不是储存需求的实测值，也不是下限。运算量是简单事件模型的两端，本文未将其换算为标准FLOP/s、GPU采购量或意识所需的运算量。更根本的制约不在于计算能力，而在于可识别性。数据中心可以储存资料并进行模拟，但生前未曾记录、死后也无法恢复的信息，不会因增加设备而得知。若缩小了数据规模，这种压缩是否保留了个人记忆也须另行验证。

## 死后再现须分为三类

**基于记录的数字化身。** 利用生前同意留下的文字、语音与影像再现语气与记录的服务，以现有软件即可制作（Hollanek与Nowaczyk-Basińska, 2024）。应限制其将编造内容当作事实陈述、仿佛出于逝者意愿而代为行动，以及泄露与逝者交往过的在世者的个人信息。本文把标明其为人工智能、生前明示同意与撤回、数据提供者的权利、访问控制与销毁程序视为设计要求。各国的法律要求不在本文判断范围内。

**利用死后组织再现个人功能。** 有研究在死后最长四小时的猪脑中恢复了微循环、部分细胞功能与自发突触活动，但未观察到全脑电活动（Vrselja等，2019）。这既不是人类记忆的恢复，也不是苏醒。如果死前的状态没有另行记录，而在死后用生前记录去拟合模型，就难以避免用训练过的答案来评价模型。必须先在死前确定独立的评估项目与访问权限，并只用研究团队未见过的数据进行比较。组织可以保存，或签有长期保管合同，都不能保证人格的恢复。

**意识或同一人格的连续。** 即使完美模仿了行为，也不能自动得出原来的人仍有意识地继续存在的结论。单凭用同一记录可以同时运行两个模型这一点，就足以看出行为一致与数的同一性是两个问题。由于没有公认的观测标准来加以判定，本文不给出年份、成功概率或所需资金。

\needspace{11\baselineskip}

# 时间情景与更新条件

**表5** 各目标的证据位置与时间解释

| 目标 | 2026年证据的位置 | 时间解释 | 更新条件 |
|:----------------|:-------------------|:-------------------|:-------------------|
| 重度瘫痪者的设备控制 | 早期可行性研究，关键性试验已启动 | 2029–2034年，美国有限适应证审评准备情景 | 多中心结果与安全性资料公开 |
| 有限适应证的实时言语恢复 | 少数参与者的研究，一人居家使用19个月 | 2030年代的检验课题，不推算各产品年份 | 跨机构重复、12个月以上居家使用、相对替代设备的获益 |
| 普通人的认知增强 | 限定输入输出任务的研究 | 未推算 | 另行证明长期风险与净获益 |
| 可验证的哺乳动物全脑功能模型 | 部分脑区的结构与功能图谱 | 2030年代的研究关口，并非完成预测 | 在独立个体中预测扰动反应 |
| 个人全脑模型，由死后组织再现记忆 | 未找到个人层面的验证证据 | 无日期 | 数据充分性、个体区分、独立重复 |
| 基于记录的逝后数字化身 | 软件即可实现 | 现在 | 同意、错误与终止的设计 |
| 意识转移，同一人格的持续 | 尚未确立可加以区分的检验 | 无日期 | 就可观测的判定标准达成共识 |

资料来源：作者编制。

第一行的计算公式如下。

$$t = 2028 + d,\qquad d\in\{1,3,6\}\ \text{（年）}$$

2028年是LINK注册资料中的**预计**主要完成年份，不是销售日程。$d$是对数据成熟、补充证据与审评准备所需时间的假设，不是对监管机构处理时间的测量。预计日期若推迟两年，结果也推迟两年。若确认存在再次手术、停用或长期质量问题，不应只作为延迟处理，而应另设**失败·中止**分支。第二行与第四行的时间是研究目标，并非由该公式得出。也不应将美国的里程碑读作韩国的审批或健康保险适用时间。

\needspace{11\baselineskip}

# 资源模型：以往投资额与自下而上的成本

## 以往投资额不能相加

**表6** 已公开的投资观测值（当时名义金额）

| 观测值 | 确认的金额 | 涵盖范围与解释 |
|:--------------------|:----------------------|:----------------------|
| 美国NIH BRAIN Initiative | 2023财年6.80亿美元，2024财年4.02亿美元，2026财年4.2938亿美元 | 各财年的脑科学拨款（2026年为运营计划）。不是某家BCI企业或成熟技术的成本 |
| 欧盟Human Brain Project | 约10年共6.07亿欧元，其中欧盟4.06亿欧元 | 包含合作机构负担的总额。欧盟份额不再加入总额 |
| Neuralink E轮融资 | 2025年6月6.50亿美元 | 民间投资募集额。不是支出额或一项临床试验的费用 |

资料来源：NIH BRAIN Initiative（2026），NIH（2026b），European Commission（2023），Neuralink（2025）。

BRAIN Initiative预算在2023年至2024年间减少，是因为基础预算维持在2.30亿美元，而《21世纪治愈法案》（21st Century Cures Act）的资金按事先规定由4.50亿美元降至1.72亿美元（NIH BRAIN Initiative, 2026）。不应将其读作因成果不佳而被削减。三项观测值的货币、期间与涵盖范围不同，同一资金也可能被再次拨付，因此本文未将其相加，也未估计单位投资带来的性能增长系数。

## 自下而上模型的公式与输入

价格为以2026年美元计的**计划输入**，设想的是欧美规模的国际联合体。每人每年的负担额（含工资、资助与雇主负担，不含间接费用）设为：教授及课题负责人20万美元，研究生7.5万美元，工程师18万美元，临床、运营与质控人员14.5万美元。

这些输入不是公开资料的平均值，而是留有余量的数值。作为比较，NIH在2026财年对博士生的资助为生活津贴29,364美元、学费最高16,000美元、相关费用4,750美元，合计最高50,114美元（NIH, 2026a）。美国生物工程与生物医学工程师2025年5月的年薪中位数为109,370美元（U.S. Bureau of Labor Statistics, 2026），模型中工程师的负担额约为其1.65倍。若希望降低输入，可修改`scenarios.csv`与单价后重新计算。

$T$为项目年数，$x_j$为职类$j$的年均全时当量（FTE），$w_j$为年负担额，$I$、$D$、$Q$为每年的设备、数据与独立审计费用。$n$为全期入组人数，$k$为每位参与者的外部机构费用（剔除与内部人力的重复），$i$为间接费率，$r$为预备费率。

$$
C=\left[T\left(\sum_j w_j x_j+I+D+Q\right)+nk\right](1+i)(1+r)
$$

\needspace{11\baselineskip}

**表7** 各计划案例的输入

| 计划案例 | 期限（年） | 教授 / 研究生 / 工程师 / 运营 (FTE) | 入组（人） | 设备 / 数据 / 审计（百万美元/年） |
|:----------------------|-----:|:------------------|-----:|:----------------|
| 单中心概念验证 | 3 | 4 / 10 / 12 / 8 | 15 | 1.8 / 0.8 / 0.4 |
| 现行多中心临床研究 | 5 | 8 / 24 / 45 / 25 | 60 | 5 / 2 / 2 |
| 有限适应证推广验证 | 6 | 12 / 40 / 90 / 65 | 220 | 12 / 5 / 6 |
| 全脑研究关口 | 8 | 45 / 180 / 260 / 100 | 不作假设 | 80 / 45 / 8 |

资料来源：作者假设（`scenarios.csv`）。

单中心案例不是过去的实际支出，而是一个反事实计划，即以今天的美元重新组建一支小型示范团队需要多少费用。入组人数15、60、220人是预算输入，不是由检验效能计算得出的样本量。$k$在单中心案例中为5万美元，在两个扩大的临床案例中为10万美元。全脑案例**仅适用于研究关口**，如基于动物与公开资料的功能模型、部分人体资料的结构–功能比较、数据校对与失败分析，不是人类全脑标本或死后上传的费用。

基准值为$i=20\%$、$r=15\%$。低案例为人力费0.80倍、非人力及外部费用0.65倍、间接费15%、预备费10%；高案例分别为1.25倍、1.60倍、30%、25%。该范围不是置信区间，也未反映物价、利率以及因反复失败造成的多年延迟。

\needspace{11\baselineskip}

## 结果

**表8** 各计划案例的成本与人力

| 计划案例 | 成本：低 / 基准 / 高（百万美元） | 教授 / 研究生（人） | 企业团队（单位） | 加权研究时间（万小时） |
|:------------------|:-------------------|:-----------|-------:|---------:|
| 单中心概念验证 | 22.80 / 33.62 / 55.03 | 10 / 14 | 1 | 14.57 |
| 现行多中心临床研究 | 118.47 / 174.74 / 286.21 | 20 / 32 | 3 | 72.03 |
| 有限适应证推广验证 | 319.94 / 477.69 / 794.12 | 30 / 54 | 5 | 171.76 |
| 全脑研究关口 | 1,553.32 / 2,393.47 / 4,128.15 | 113 / 240 | 13 | 682.18 |

资料来源：作者计算（`verify.py`）。

以现行多中心研究为例，人力费每年1,512.5万美元，5年为7,562.5万美元；加上其他直接费用5,100万美元，再计入间接费与预备费，得1.7474亿美元。

人数按教授每人投入0.40 FTE、研究生每人投入0.75 FTE计算并向上取整，是某一时点的人数，而非包含离职与更替的累计人数。企业团队是假设企业承担工程师FTE的60%、每队每年提供12 FTE而向上取整的单位，不是企业数量；因已计入人力费，不再加入预算。加权研究时间以每年1,760小时乘以各职类的研究占比70%、100%、80%、65%（依次为教授、研究生、工程师、运营），并按项目期累计，不代表人才的质量或智力。

全脑研究关口的基准值23.9347亿美元不应读作人类全脑图谱的成本。Zanichelli等（2025）的摘要资料显示，仅人类全脑连接组的成本门槛就达1,000亿美元，约为本文关口预算的42倍。两者对象不同：前者是完成接线图的成本，本文的数值则是检验何种分辨率的测量能预测何种行为的成本。用于韩国时，须分别调整人力费、设备进口、医院合同、电力与汇率；该公式也不评价销售价格或商业可行性。

## 迈向计量分析

观测单位应为**项目×年份**。公共项目可从NIH RePORTER与CORDIS收集批准额、年度拨付额与实际支出，企业则收集公开的融资与投资时点，并分别记录参与者人数与结果、设备利用率、有效数据量与研究人员FTE。投入应换算为不变价格，并剔除再次拨付的资金。结果变量应优先采用有效通道的长期保持、居家使用天数、相对替代设备的获益以及可独立验证的重建体积，而非电极数。中止的研究也应留在样本中，未公开的结果按缺失或右删失处理，而不是记为零。

可选方法包括将各技术的成果与支出、FTE、设施使用量的滞后项相联系的固定效应面板模型，以及到达各关口的生存分析。即使经费或人力较多的项目成果较好，其中也可能混杂优秀项目的筛选、融资环境以及监管与疾病的差异。仅当评审分数门槛附近的分配公开、且能排除操纵与同时冲击时，才使用断点回归；预算冲击的前后比较，须先检查平行趋势与资料缺失。本文没有这样的面板数据，因此**未估计**回归系数或因果效应。

# 结论

对研究问题的回答归纳如下。第一，临床资料显示的最先进功能，是重度瘫痪者的有限设备控制与言语恢复。一名参与者在无研究人员在场的情况下居家使用言语BCI达19个月。但核心论文依赖同一名参与者，因此下一道关口不是更高的准确率，而是在其他机构与其他参与者中的重复。第二，全脑仿真须先验证个体特异模型能否成功预测新任务与扰动。未测量的状态不会因增加计算资源而得以识别，因此无法给出人类的日期。基于记录的数字化身再精细，也不会增加意识转移的证据。第三，基准计划额为现行多中心研究1.7474亿美元、全脑研究关口23.9347亿美元，两者都是随公开输入而变的条件值。

本文的意义在于以验证标准区分四个问题，并以公开输入的计算呈现时间与成本，使其能随新资料的出现而修正。与其承诺完成一个心灵，不如以逐关口的合同执行研究经费，确认何种测量能预测何种行为。

局限也很清楚。由于是选择性综述，可能遗漏了部分研究。临床证据大多来自一人或数人，企业公告与注册资料是计划与里程碑，而非结果。延迟$d$、人力、单价与设备费是假设而非测量值；重复计算代码只能确认算术，不能确认临床疗效或未来能否实现。本稿未经同行评审。

后续课题有四项：（1）核查LINK的日程与公开结果，修正时间情景；（2）以相同指标比较不同机构与参与者的长期言语恢复结果；（3）追踪哺乳动物模型能否预测未公开的任务与扰动；（4）收集数据校对的单价与实际投入人力，以测量值取代模型假设。新证据可能使前景提前，也可能使其推迟或被取消。

# 数据、代码与人工智能使用声明 {-}

**数据与代码。** 计算输入（`scenarios.csv`）、检验代码（`verify.py`）、程序的运行输出（`verification.txt`）以及验证记录（`VERIFICATION_ko.md`）均见公开仓库（<https://github.com/ohhyeongeun/bci-futures-research>），不含患者个人资料。

**人工智能的使用。** 本文准备过程中使用了ChatGPT（OpenAI）、Gemini（Google）、Antigravity（Google）、Muse与Claude（Anthropic）。其中，v0.2与v0.3的文献核对、文字与格式整理以及英文、中文翻译使用了Claude。研究问题、假设的选择与最终内容由作者负责。

**利益冲突与经费。** 作者为清州大学人文社会学院地籍学科在读学生。作者声明不存在利益冲突，本研究未获得任何经费资助。

**版本。** 公开工作论文v0.3（2026年12月26日），未经同行评审，亦未向期刊投稿。本文为中文译本，内容如有出入，以韩文版为准。

**许可。** 文字、表格与输入数据以[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)发布，检验代码以MIT许可发布。

# 参考文献 {-}

国家医疗保障局, “医保‘码’力全开！全球首个脑机接口创新产品获得医保编码”, 《国家医疗保障局》, 2026-03-22, <https://www.nhsa.gov.cn/art/2026/3/22/art_14_19989.html>, 检索日期2026年12月26日。

上海市医疗保障局、上海市卫生健康委员会, “关于新增本市部分医保医用耗材目录的通知（沪医保价采发〔2026〕5号）”, 《上海市医疗保障局》, 2026-03-24, <https://ybj.sh.gov.cn/cmsres/e8/e8c3335f5e664182b78ea4c03ae486e3/d1250198d2bf3326dfff0e594f48441e.pdf>, 检索日期2026年12月26日。

上海市药品监督管理局, “首款侵入式脑机接口医疗器械获批上市”, 《上海市药品监督管理局》, 2026-03-13, <https://yjj.sh.gov.cn/zjyw/20260313/04985a5fbe284e9c806ff5f370cb00b2.html>, 检索日期2026年12月26日。

新华网, “首款侵入式脑机接口医疗器械获批上市”, 《新华网》, 2026-03-16, <https://www.news.cn/health/20260316/51633f2682b04b168c54e976eb4330be/c.html>, 检索日期2026年12月26日。

Allen Institute, “The largest, most detailed 3D wiring diagram of the mouse brain to date reconstructs around 25,000 neurons”, *Allen Institute*, 2026-12-16, <https://alleninstitute.org/news/the-largest-most-detailed-3d-wiring-diagram-of-the-mouse-brain-to-date-reconstructs-around-25-000-neurons>, 检索日期2026年12月26日。

Azevedo, F. A. C., et al., “Equal numbers of neuronal and nonneuronal cells make the human brain an isometrically scaled-up primate brain”, *Journal of Comparative Neurology* 513(5), 2009, 532–541. [PMID 19226510](https://pubmed.ncbi.nlm.nih.gov/19226510/).

Card, N. S., et al., “An Accurate and Rapidly Calibrating Speech Neuroprosthesis”, *New England Journal of Medicine* 391(7), 2024, 609–618. DOI: [10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132).

Card, N. S., et al., “Long-term independent use of an intracortical brain–computer interface for speech and cursor control”, *Nature Medicine* 32(7), 2026, 2504–2510. DOI: [10.1038/s41591-026-04414-6](https://doi.org/10.1038/s41591-026-04414-6).

ClinicalTrials.gov (2026a), “COMMAND Early Feasibility Study, NCT05035823”, *ClinicalTrials.gov*, <https://clinicaltrials.gov/study/NCT05035823>, 检索日期2026年12月26日。

ClinicalTrials.gov (2026b), “LINK Pivotal Study, NCT07990801”, *ClinicalTrials.gov*, <https://clinicaltrials.gov/study/NCT07990801>, 检索日期2026年12月26日。

ClinicalTrials.gov (2026c), “PRIME, NCT06429735”, *ClinicalTrials.gov*, <https://clinicaltrials.gov/study/NCT06429735>, 检索日期2026年12月26日。

ClinicalTrials.gov (2026d), “VOICE, NCT07224256”, *ClinicalTrials.gov*, <https://clinicaltrials.gov/study/NCT07224256>, 检索日期2026年12月26日。

DARPA (n.d.-a), “N3: Next-Generation Nonsurgical Neurotechnology”, *DARPA*, <https://www.darpa.mil/research/programs/next-generation-nonsurgical-neurotechnology>, 检索日期2026年12月26日。

DARPA (n.d.-b), “NESD: Neural Engineering System Design”, *DARPA*, <https://www.darpa.mil/research/programs/neural-engineering-system-design>, 检索日期2026年12月26日。

Dorkenwald, S., et al., “Neuronal wiring diagram of an adult brain”, *Nature* 634, 2024, 124–138. DOI: [10.1038/s41586-024-07558-y](https://doi.org/10.1038/s41586-024-07558-y).

European Commission, “Final Human Brain Project Summit: Achievements and future of digital brain research”, *Shaping Europe’s digital future*, 2023, <https://digital-strategy.ec.europa.eu/en/news/final-human-brain-project-summit-achievements-and-future-digital-brain-research>, 检索日期2026年12月26日。

FDA, “Implanted Brain-Computer Interface (BCI) Devices for Patients with Paralysis or Amputation: Non-clinical Testing and Clinical Considerations”, *U.S. Food and Drug Administration*, 2021-05-20, <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/implanted-brain-computer-interface-bci-devices-patients-paralysis-or-amputation-non-clinical-testing>, 检索日期2026年12月26日。

Hollanek, T., and Nowaczyk-Basińska, K., “Griefbots, Deadbots, Postmortem Avatars: on Responsible Applications of Generative AI in the Digital Afterlife Industry”, *Philosophy & Technology* 37, 2024, 63. DOI: [10.1007/s13347-024-00744-w](https://doi.org/10.1007/s13347-024-00744-w).

Liu, D., et al., “Reclaiming Hand Functions after Complete Spinal Cord Injury with Epidural Brain-Computer Interface (preprint)”, *medRxiv*, 2024, <https://doi.org/10.1101/2024.09.05.24313041>, 检索日期2026年12月26日。

Lorach, H., et al., “Walking naturally after spinal cord injury using a brain–spine interface”, *Nature* 618, 2023, 126–133. DOI: [10.1038/s41586-023-06094-5](https://doi.org/10.1038/s41586-023-06094-5).

Metzger, S. L., et al., “A high-performance neuroprosthesis for speech decoding and avatar control”, *Nature* 620, 2023, 1037–1046. DOI: [10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4).

MICrONS Consortium, “Functional connectomics spanning multiple areas of mouse visual cortex”, *Nature* 640, 2025, 435–447. DOI: [10.1038/s41586-025-08790-w](https://doi.org/10.1038/s41586-025-08790-w).

Mitchell, P., et al., “Assessment of Safety of a Fully Implanted Endovascular Brain-Computer Interface for Severe Paralysis in 4 Patients: The Stentrode With Thought-Controlled Digital Switch (SWITCH) Study”, *JAMA Neurology* 80(3), 2023, 270–278. DOI: [10.1001/jamaneurol.2022.4847](https://doi.org/10.1001/jamaneurol.2022.4847).

Mitra, P. P., et al., “The neuronal circuit architecture of mouse brains”, *Nature* 660, 2026, 785–799. DOI: [10.1038/s41586-026-11381-y](https://doi.org/10.1038/s41586-026-11381-y).

Neuralink (2024), “PRIME Study Progress Update”, *Neuralink*, 2024, <https://neuralink.com/updates/prime-study-progress-update/>, 检索日期2026年12月26日。

Neuralink (2025), “Neuralink raises \$650 million Series E”, *Neuralink*, 2025-06-02, <https://neuralink.com/updates/neuralink-raises-650m-series-e/>, 检索日期2026年12月26日。

Neuralink (2026a), “Neuralink Receives FDA Approval to Launch LINK Pivotal Study”, *Neuralink*, 2026-11-25, <https://neuralink.com/updates/neuralink-receives-fda-approval-to-launch-link-pivotal-study/>, 检索日期2026年12月26日。

Neuralink (2026b), “Neuralink Completes First Surgery of LINK Pivotal Study”, *Neuralink*, 2026-12-23, <https://neuralink.com/updates/neuralink-completes-first-surgery-of-link-pivotal-study/>, 检索日期2026年12月26日。

Neuralink Corp. (2020), “Computer vision techniques, WO2020056179A1”, *Google Patents*, 2020-03-19, <https://patents.google.com/patent/WO2020056179A1/en>, 检索日期2026年12月26日。

Neuralink Corp. (2023), “Polymer enclosure with wire passthrough for implantable device, US20230148968A1”, *Google Patents*, 2023-05-18, <https://patents.google.com/patent/US20230148968A1/en>, 检索日期2026年12月26日。

NIH (2026a), “Ruth L. Kirschstein National Research Service Award (NRSA) Stipends, Tuition/Fees and Other Budgetary Levels Effective for Fiscal Year 2026, NOT-OD-26-044”, *NIH Grants & Funding*, 2026-03-18, <https://grants.nih.gov/grants/guide/notice-files/not-od-26-044.html>, 检索日期2026年12月26日。

NIH (2026b), “FY 2026 NIH Operating Plan, footnote 22”, *NIH Office of Budget*, 2026, <https://officeofbudget.od.nih.gov/pdfs/FY27/FY%202026%20NIH%20Operating%20Plan.pdf>, 检索日期2026年12月26日。

NIH BRAIN Initiative, “Understanding the BRAIN Initiative Budget”, *NIH BRAIN Initiative*, 2026, <https://braininitiative.nih.gov/funding/understanding-brain-initiative-budget>, 检索日期2026年12月26日。

Sandberg, A., and Bostrom, N., “Whole Brain Emulation: A Roadmap (Technical Report #2008-3)”, *Future of Humanity Institute, University of Oxford*, 2008, Oxford University Research Archive, <https://ora.ox.ac.uk/objects/uuid:a6880196-34c7-47a0-80f1-74d32ab98788>, 检索日期2026年12月26日。

Shapson-Coe, A., et al., “A petavoxel fragment of human cerebral cortex reconstructed at nanoscale resolution”, *Science* 384(6696), 2024, eadk4858. DOI: [10.1126/science.adk4858](https://doi.org/10.1126/science.adk4858).

Shiu, P. K., et al., “A Drosophila computational brain model reveals sensorimotor processing”, *Nature* 634, 2024, 210–219. DOI: [10.1038/s41586-024-07763-9](https://doi.org/10.1038/s41586-024-07763-9).

U.S. Bureau of Labor Statistics, “Bioengineers and Biomedical Engineers”, *Occupational Outlook Handbook*, 2026, <https://www.bls.gov/ooh/architecture-and-engineering/biomedical-engineers.htm>, 检索日期2026年12月26日。

Vrselja, Z., et al., “Restoration of brain circulation and cellular functions hours post-mortem”, *Nature* 568, 2019, 336–343. DOI: [10.1038/s41586-019-1099-1](https://doi.org/10.1038/s41586-019-1099-1).

Wairagkar, M., et al., “An instantaneous voice-synthesis neuroprosthesis”, *Nature* 644, 2025, 145–152. DOI: [10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3).

Willett, F. R., et al., “A high-performance speech neuroprosthesis”, *Nature* 620, 2023, 1031–1036. DOI: [10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x).

Zanichelli, N., Schons, M., Freeman, I., Shiu, P., and Arkhipov, A., “State of Brain Emulation Report 2025 (v3; summary: State of Brain Emulation 2025 at a glance)”, *arXiv*, 2025-11-05, <https://arxiv.org/abs/2510.15745v3>, 检索日期2026年12月26日。
