# C34 光模块 DSP

## 摘要（5 行以内，委托人每周只读这里）
- 阶段与一句依据：S2（假设）：头部厂商已发布面向 AI 网络的高速光 DSP 产品，短缺、市场重估及共识强度仍待核实。
- 距缓解时间：未核实；缺少 DSP 专用晶圆产能、月出货及当前交期。
- 拿租者与纯度：Marvell（MRVL／美国 Nasdaq）、Broadcom（AVGO／美国 Nasdaq）产品直接但集团稀释；Credo（CRDO／美国 Nasdaq）光侧待拆，光 DSP 独立占比均未核实。
- 关键分歧（市场 vs 我们）：简档阶段未填，升级为 A 级时补。
- 下一个要看的数据：新产品从送样、认证到量产及 ASP 变化：跟踪 [Marvell 光 DSP 产品](https://www.marvell.com/solutions/data-center/optical-dsp.html)，避免将发布当成交付。

| 字段 | 值 |
|---|---|
| 类型 | 技术垄断候选（高速混合信号、算法与客户验证）；产能短缺未核实 |
| 阶段 | S2（假设；2026-10-09）：头部厂商已发布面向 AI 网络的高速光 DSP 产品，但短缺、市场重估及共识强度仍待核实。 |
| 对象属性 | 主：技术-生态收费权。【推断】依据「机制：为什么卡」，模拟前端、算法及固件联合验证使合格 DSP 供应商较难替换，持续收费权仍待验证。 |
| 供需状态 | 未证实；2026-10-09；范围：数据中心可插拔光模块 DSP，地区及客户分布未核实；依据「机制：为什么卡」，专用晶圆产能、月出货及当前交期未核实，产品带宽不能证明短缺。 |
| 优势状态 | 验证中；2026-10-09；租金来源：认证、生态（候选）；依据「机制：为什么卡」及「投资结论」，联合验证可能形成切换成本，但独立 ASP、毛利及客户量产证据待补。 |
| 定价与证据状态 | 未评估 |
| 所属环节 | map/05-互联与网络.md |
| 共识程度 | 未核实；简档阶段未填，升级为 A 级时补 |
| 距缓解时间 | 未核实；简档阶段未填，升级为 A 级时补 |
| 持久性评分 | 简档阶段未填，升级为 A 级时补 |

## 机制：为什么卡
- 【推断】高速电光链路需要信号均衡、时钟恢复与纠错；模拟前端、算法及固件联合验证，使合格 DSP 供应商较难替换。先进制程晶圆及封测也可能限制供应，但须单独核实。
- 【事实】Marvell（MRVL／美国 Nasdaq；上市来源见下表）Ara 光互连平台支持总速率 1.6 Tbps（来源：https://www.marvell.com/company/newsroom/marvell-unveils-industrys-first-3nm-1-6tbps-pam4-interconnect-platform.html，2026-10-09）；这是产品带宽，不是产量或已售罄证明。
- 【事实】公司称该平台结合制程与驱动器集成，可使对应光模块功耗降低超过 20%（来源：https://www.marvell.com/company/newsroom/marvell-unveils-industrys-first-3nm-1-6tbps-pam4-interconnect-platform.html，2026-10-09）；为厂商公告性能口径，不是独立实测或毛利改善幅度。
- 【边界】关键数字为产品参数；DSP 专用晶圆产能、月出货及当前交期未核实。来源日期为核验日期，产品公告不代表全部客户已量产采用。
- 【推断】本档优先观察数据中心可插拔光模块 DSP；相干 DSP、铜缆 AEC 芯片和光 DSP 的市场及收入不得混为一体。

### 二阶输入：TIA／Driver 模拟前端

【观察口径｜2026-10-10】据 [TIA／Driver 候选评估](../reviews/2026-10-10-candidate-tia-driver.md)并入；前端是光模块的直接器件，与 DSP 可配套、集成或部分替代，不笼统视为 DSP 原材料。本子项维持新路线观察，同规格短缺与持续收费权未证实，不承接父档阶段。

- **集成驱动**：【事实｜实绩：产品发布｜一手】Marvell（MRVL，美国 Nasdaq）Ara 在 DSP 中集成驱动，并配套外部 TIA（来源：https://www.marvell.com/company/newsroom/marvell-unveils-industrys-first-3nm-1-6tbps-pam4-interconnect-platform.html，2024-12-03；复核 2026-10-10）。【推断】驱动功能保留不等于独立驱动芯片需求增加，部分价值可能转入平台；同厂配套、同封装和单片集成须分别统计。
- **线性接收**：【事实｜实绩：产品规格｜一手】Ara T 产品图将发射重定时与集成驱动、接收侧线性 TIA 分开（来源：https://www.marvell.com/content/dam/marvell/en/public-collateral/dsp/marvell-ara-t-1-6t-transmit-retimed-pam4-product-brief.pdf，2026-10-10，访问；未标具体发布日期）。【推断】LRO／TRO 的接收链简化不等于全部 DSP 消失；需在相同链路距离、误码与功耗条件下检验前端的线性和互操作要求。
- **独立前端**：【事实｜实绩：可供声明｜一手】MACOM（MTSI，美国 Nasdaq）PURE DRIVE 页面称其 LPO TIA 与驱动器可量产供货，并说明可去掉模块离散 DSP（来源：https://www.macom.com/pure-drive-linear-architecture，2026-10-10，访问；未标发布日期）。【推断】模拟功能保留不保证外售器件净价、份额或利润增加；既有 MACOM 外围观察行继续使用，不另增拿租者。

【证据边界】以上为厂商一手披露，非独立客户验收；Marvell 的两份材料只计一个来源主体。产品存在与可供声明不能证明配给或合格产量。跟踪固定料号的交期、净价、具名客户认证与复购、集成比例及器件利润和资本投入；集成替代、可兼容替换或净价下降是反证，集团数据中心收入不代填前端纯度。

## 需求驱动
简档阶段未填，升级为 A 级时补。

## 供给响应与距缓解时间
简档阶段未填，升级为 A 级时补。

### 阶段历程

【说明】阶段起点为回溯推断（标注 2026-10-10），以可溯源的公开事件锚定，不是当时的实时判断；S 标签只表示周期位置。

| 阶段 | 起点 | 终点 | 锚定事件（一句） | 主张性质 | 来源 |
|---|---|---|---|---|---|
| S2 确认（假设） | 2024Q4 | 至今 | 【事实】Marvell 发布 Ara；【共识】公告引述 LightCounting 对 PAM4 需求的乐观判断，仅锚定 S2 假设，重估未证实。 | 实绩；预测；共识 | https://www.marvell.com/company/newsroom/marvell-unveils-industrys-first-3nm-1-6tbps-pam4-interconnect-platform.html，2024-12-03 |

### 下一阶段观察窗

| 项目 | 值 |
|---|---|
| 当前阶段 | S2（假设；标注 2026-10-09） |
| 预计下一阶段 | S3 |
| 观察窗 | 未知（无缓解节点表、距缓解区间或合格产能与交期排期；送样计划不能替代） |
| 触发条件 | 先核实客户量产与主题重估是否支持 S2；在位者与新进入者扩产公告密集、估值处于周期高位同时出现时复核 S3，不以股价推断阶段。 |
| 反向路径 | 若 LPO 等替代方案量产采用侵蚀 DSP 配置与收费权，则复核直接进入 S5 的路径。 |
| 依据 | 「机制」与「领先指标」区分发布、送样及量产；原公告仅列送样计划，无供给缓解排期，机构观点为厂商转述、非独立来源（来源：https://www.marvell.com/company/newsroom/marvell-unveils-industrys-first-3nm-1-6tbps-pam4-interconnect-platform.html，2024-12-03）。 |
| 主张性质 | 假设（研究观察窗，不是预测，不写概率） |

## 谁拿租
| 公司 | ticker / 市场 | 相关业务占收入比 | 暴露纯度 | 备注 | 载体与准入 |
|---|---|---|---|---|---|
| Marvell Technology | MRVL／美国 Nasdaq（来源：https://www.marvell.com/company/newsroom/marvell-unveils-industrys-first-3nm-1-6tbps-pam4-interconnect-platform.html，2026-10-09） | 光 DSP 独立占比未核实 | 推断：产品直接、集团稀释 | 同时存在定制芯片等业务，不以数据中心收入替代光 DSP | 载体：本地 MRVL／Nasdaq；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |
| Broadcom | AVGO／美国 Nasdaq（来源：https://investors.broadcom.com/news-releases/news-release-details/broadcom-delivers-industry-leading-200glane-dsp-gen-ai，2026-10-09） | 光 DSP 独立占比未核实 | 推断：产品直接、集团稀释 | 光 DSP、交换芯片和软件业务分别判断 | 载体：本地 AVGO／Nasdaq；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |
| Credo Technology | CRDO／美国 Nasdaq（来源：https://credosemi.com/about-credo/，2026-10-09） | 光 DSP 独立占比未核实 | 推断：互连直接、光侧待拆 | 有光 DSP 产品；AEC 增长不能直接证明光 DSP 拿租 | 载体：本地 CRDO／Nasdaq 普通股；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |
| 【事实】MACOM Technology Solutions Holdings（模拟前端外围观察） | MTSI／美国 Nasdaq Global Select，本地普通股（来源：https://www.sec.gov/Archives/edgar/data/1493594/000149359426000038/mtsi-20260703.htm，2026-08-06；实绩／一手） | 光 DSP、TIA／驱动器独立收入占比未披露；不以 Data Center 收入替代 | 【推断】模拟前端直接，DSP 租金未核实 | 【推断】TIA／驱动器靠链路适配形成外围候选。【事实】公司公告将自家 TIA／驱动器与 Broadcom 的 DSP 分列（来源：https://www.macom.com/updates/news/2022/macom-to-demonstrate-tia-and-las，2022-03-07；计划／一手，互操作演示）；最新前端产品为 TIA、光电二极管与驱动器（来源：https://www.macom.com/updates/news/2026/macom-introduces-3-2t-chipset-solution-for-high-speed-optical-co，2026-09-17；实绩／一手，产品发布）。激光器归 C30／C31 业务边界，不计为光 DSP；本行不是已证实的 DSP 拿租者。 | 载体：本地 MTSI／Nasdaq Global Select 普通股；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |

## 技术替代风险
【推断】LPO 可在链路预算允许时取消模块内 DSP，LRO／TRO 则保留部分处理功能，可能压低单模块 DSP 价值量；CPO 改变电光连接距离与集成位置，也可能重分配信号处理价值，但不应假定所有 CPO 均不需要 DSP。需比较功耗、误码、距离和可维护性；客户采用比例未核实。

## 领先指标
- 新产品从送样、认证到量产及 ASP 变化：跟踪 [Marvell 光 DSP 产品](https://www.marvell.com/solutions/data-center/optical-dsp.html)，避免将发布当成交付。
- 各厂商光 DSP 出货、交期及晶圆承诺：跟踪 [Broadcom 光 DSP 公告](https://investors.broadcom.com/news-releases/news-release-details/broadcom-delivers-industry-leading-200glane-dsp-gen-ai)和财报；按产品独立口径核对。
- 线性光方案采用及光／铜收入结构：跟踪 [Credo 光产品展示披露](https://s205.q4cdn.com/511065572/files/doc_news/2024/09/credo-technology-group-to-showcase-optical-solutions-at-cioe-2024.pdf)；同步观察客户是否牺牲链路裕量换功耗。

## 估值与共识对照
简档阶段未填，升级为 A 级时补。

## 投资结论
- 论点：简档阶段未填，升级为 A 级时补。
- 反证：简档阶段未填，升级为 A 级时补。
- 阶段含义：简档阶段未填，升级为 A 级时补。
- 待验证：补齐光 DSP 单独收入、份额、ASP、毛利与当前交期；区分性能领先、设计定点和供不应求。
- 待验证：量化线性光方案及 CPO 对 DSP 配置的影响；复核 S2 假设是否得到客户量产与市场定价证据支持。

## 变更日志
- 2026-10-09：建立 B 级简档，保留 S2 假设；核验上市信息与产品性能数字，专用产能及交期保留未核实。
- 2026-10-09：据覆盖面复核整改，新增对象属性、供需状态、优势状态字段；定价与证据状态未评估；未改阶段与数字。
- 2026-10-10：新增阶段历程与下一阶段观察窗（回溯推断，不改阶段与既有数字）；历程 1 行，最早起点 2024Q4；预计下一阶段 S3，观察窗 未知（无缓解节点表、距缓解区间或合格产能与交期排期；送样计划不能替代）；S0、S1 未能锚定。
- 2026-10-10：R6 缺失标的核验，新增 MACOM（MTSI）TIA／驱动器外围观察行，明确配套模拟前端与光 DSP 租金的边界；补载体列与新行准入四段，既有空值不代填；不改阶段。
- 2026-10-10：拿租者表补载体与准入列（B2）
- 2026-10-10：T2 并入 TIA／Driver 模拟前端观察段，分列集成驱动、线性接收与独立前端价值迁移；保留短缺与收费权待验证边界，不增拿租者、不改阶段与供需。
