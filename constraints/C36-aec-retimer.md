# C36｜AEC 有源铜缆与 Retimer

## 摘要（5 行以内，委托人每周只读这里）
- 阶段与一句依据：S2（假设）：产品已进入 AI 互联平台并形成供应商布局，持续缺货、涨价与市场重估仍待核验。
- 距缓解时间：未核实；缺少按型号拆分的交期与合格产能。
- 拿租者与纯度：Credo（CRDO／美国 Nasdaq）与 Astera Labs（ALAB／美国 Nasdaq）为较高暴露候选，另含光 DSP、IP 或交换芯片；Marvell（MRVL／美国 Nasdaq）多业务稀释，相关收入占比均未核实。
- 关键分歧（市场 vs 我们）：简档阶段未填，升级为 A 级时补
- 下一个要看的数据：按协议和型号跟踪量产状态、客户认证及备用供应商；来源：https://www.asteralabs.com/products/pcie-cxl-smart-dsp-retimers/ 。

| 字段 | 值 |
|---|---|
| 类型 | 技术垄断（寡头候选，兼有供给约束） |
| 阶段 | S2（假设；2026-10-09）；产品已进入 AI 互联平台并形成供应商布局，但持续缺货、涨价与市场重估仍待核验。 |
| 对象属性 | 主：技术-生态收费权。【推断】依据「机制：为什么卡」及「投资结论」，互操作验证与客户认证可能使芯片和系统验证能力获得租金，持续定价权仍待验证。 |
| 供需状态 | 未证实；2026-10-09；范围：以太网 AEC 与 PCIe/CXL Retimer 分别判断，地区及客户分布未核实；依据「机制：为什么卡」，当前产能与交期均未核实，传输规格不代表供需。 |
| 优势状态 | 验证中；2026-10-09；租金来源：认证、生态（候选）；依据「持久性评分」及「投资结论」，设计导入能否转为持续定价权、利润来自性能差异还是短缺仍待核验。 |
| 定价与证据状态 | 未评估 |
| 所属环节 | map/05-互联与网络.md |
| 共识程度 | 未核实；产品布局公开，市场定价与拥挤度未核验 |
| 距缓解时间 | 未核实；缺少按型号拆分的交期与合格产能 |
| 持久性评分 | 未核实；需验证设计导入能否转化为持续定价权 |

研究口径：B 级简档；来源日期为核验日，历史资料不视为当前供需实绩。

## 机制：为什么卡
- 事实：Credo（CRDO / 美国 Nasdaq）年报披露 HiWire AEC 最长覆盖 7 米（来源：https://www.sec.gov/Archives/edgar/data/1807794/000162828025033813/crdo-20250503.htm，2026-10-09）；属于公司产品能力口径，不代表全部速率均可达到该距离。
- 事实：Astera Labs（ALAB / 美国 Nasdaq）的 Aries 产品简报列示最高每通道 64 GT/s（来源：https://www.asteralabs.com/wp-content/uploads/2024/03/2402_Astera_Labs-Aries_Smart_DSP_Retimer_Family-Product_Brief.pdf，2026-10-09）；这是传输规格，不是产能。
- 推断：铜链路损耗、误码与功耗限制提高 SerDes、重定时及互操作验证门槛；经济租可能落在芯片与系统验证能力，而非普通线缆装配。
- 边界：以太网 AEC 与 PCIe/CXL Retimer 的协议、客户和认证不同，不合并计算份额；当前产能、交期均未核实。

## 需求驱动
简档阶段未填，升级为 A 级时补

### 观察段（2026-10-10）
【推断｜方法】据候选评估，口径差异：本档既有范围含以太网 AEC 与 PCIe/CXL Retimer，原口径保留；本次新增仅记以太网 AEC，PCIe Switch/Retimer 重叠记录归 C47 去重，不在本档新增其销量或租金。（来源：https://ir.asteralabs.com/static-files/ef91a4ca-5865-4a09-9d2c-a69c4c202722，2026-08-05）
【事实｜实绩】据候选评估，Credo 财报未单列「推理 AEC」销量与单价，该产品读数未核实；公司业务增长或毛利不能代替 AEC 产品租金。（来源：https://www.sec.gov/Archives/edgar/data/1807794/000162828026059795/credoq12027ex-991.htm，2026-09-01）
【事实｜实绩】据候选评估，Astera 季报把 ASP 改善关联到模组与 Scorpio 组合变化；仅作跨档去重边界，不证明原有 Retimer 提价。（来源：https://ir.asteralabs.com/static-files/ef91a4ca-5865-4a09-9d2c-a69c4c202722，2026-08-05）
【推断｜方法】据候选评估，以太网 AEC 按协议、长度、速率和客户追踪验收、有效吞吐、错误重传、链路净价与复购，检验认证迁移成本及替代；维持 B 级简档，不升级。（来源：https://www.sec.gov/Archives/edgar/data/1807794/000162828026059795/credoq12027ex-991.htm，2026-09-01）

## 供给响应与距缓解时间
简档阶段未填，升级为 A 级时补

### 阶段历程

【说明】阶段起点为回溯推断（标注 2026-10-10），以可溯源的公开事件锚定，不是当时的实时判断；S 标签只表示周期位置。

| 阶段 | 起点 | 终点 | 锚定事件（一句） | 主张性质 | 来源 |
|---|---|---|---|---|---|
| S2 确认（假设） | 2024Q1 | 至今 | 【事实】Credo 发布 AI 后端 AEC，并称连接规格演进快于客户规划；仅锚定 S2 假设，重估待核。 | 实绩 | https://investors.credosemi.com/news-events/news/news-details/2024/Credo-Introduces-HiWire-AECs-to-Support-400G-AIML-Backend-Networks-03-19-2024/default.aspx，2024-03-19 |

### 下一阶段观察窗

| 项目 | 值 |
|---|---|
| 当前阶段 | S2（假设；标注 2026-10-09） |
| 预计下一阶段 | S3 |
| 观察窗 | 未知（无缓解节点表或距缓解区间，缺少按协议、型号拆分的合格产能与交期排期） |
| 触发条件 | 分开核验以太网 AEC 与 Retimer 的量产、收费权及主题重估；扩产公告密集且估值处于周期高位时复核 S3，不以股价推断阶段。 |
| 反向路径 | 若光互联或被动铜缆替代加快且客户认证不再形成持续收费权，则复核直接进入 S5 的路径。 |
| 依据 | 「谁拿租」所引 AEC 公告仅给出当时量产计划，不能证明当前供需，也不覆盖 Retimer；顶部距缓解时间仍未核实（来源：https://investors.credosemi.com/news-events/news/news-details/2024/Credo-Introduces-HiWire-AECs-to-Support-400G-AIML-Backend-Networks-03-19-2024/default.aspx，2024-03-19）。 |
| 主张性质 | 假设（研究观察窗，不是预测，不写概率） |

## 谁拿租
以下为候选拿租者；纯度与租金归属是推断，代码及市场按所列来源核验。

| 公司 | ticker / 市场 | 相关业务占收入比 | 暴露纯度 | 备注 | 载体与准入 |
|---|---|---|---|---|---|
| Credo | CRDO / 美国 Nasdaq | 未核实 | 推断：较高，另有光 DSP 与 IP | AEC 整体方案及芯片；代码核验（来源：https://investors.credosemi.com/news-events/news/news-details/2024/Credo-Introduces-HiWire-AECs-to-Support-400G-AIML-Backend-Networks-03-19-2024/default.aspx，2026-10-09） | 载体：本地 CRDO／Nasdaq 普通股；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |
| Astera Labs | ALAB / 美国 Nasdaq | 未核实 | 推断：较高，但含交换芯片 | Aries / Taurus；不能把全部收入归为 Retimer（来源：https://ir.asteralabs.com/news-releases/news-release-details/astera-labs-reports-second-quarter-2026-financial-results，2026-10-09） | 载体：本地 ALAB／Nasdaq；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |
| Marvell | MRVL / 美国 Nasdaq | 未核实 | 推断：中低，多业务稀释 | Alaska A 为 AEC DSP；代码与产品核验（来源：https://investor.marvell.com/news-events/press-releases/detail/136/marvell-extends-connectivity-leadership-with-industrys-first-1-6t-pam4-dsp-for-active-electrical-cables，2026-10-09） | 载体：本地 MRVL／Nasdaq；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |

## 技术替代风险
推断：短距离被动铜缆、低功耗 Redriver、缩短板级走线可减少重定时需求；光互联与共封装光学可能替代更长距离铜链路。替代需同时比较距离、功耗、可靠性和总成本，不能由光路线发布直接推定 AEC 消失；替代渗透率未核实。

## 领先指标
- 按协议和型号跟踪量产状态、客户认证及备用供应商；来源：https://www.asteralabs.com/products/pcie-cxl-smart-dsp-retimers/ 。
- 跟踪 AEC 订单、客户集中度、毛利与代工/装配排期；来源：https://www.sec.gov/Archives/edgar/data/1807794/000162828025033813/crdo-20250503.htm 。
- 跟踪标准交期、加急溢价与扩产兑现；当前基线未核实，不采用无型号的渠道缺货叙述。

## 估值与共识对照
简档阶段未填，升级为 A 级时补

## 投资结论
- 论点：简档阶段未填，升级为 A 级时补
- 反证：简档阶段未填，升级为 A 级时补
- 阶段含义：简档阶段未填，升级为 A 级时补
- 待验证：分开核验 AEC 与 Retimer 的供需、认证周期、相关收入利润占比及客户议价权；判断利润来自性能差异还是短缺，并补估值隐含增长。

## 2026-10-15 光纤与PCB产能现金复核

### AEC型号、历史部署与推理用途

- 【规格·公司一手】Credo（CRDO，Nasdaq）当前ZeroFlap目录包含不同速率与结构；800G CLOS OSFP对OSFP型号标1—3米、主机/线路每通道112G，面向机架内DDC背板替代。不能把一款CLOS参数套到全部800G或最长距离型号。来源：https://credosemi.com/products/zeroflapaec/，发布日期未单列核实，核验2026-10-15；https://credosemi.com/products/zeroflapaec/800g-clos-osfp-to-osfp/，发布日期未单列核实，核验2026-10-15。
- 【历史部署披露】2024年10月10日800G HiWire ZeroFlap发布介绍最长7米及RDMA后端网络用途，同时说HiWire整个AEC家族已有数百万根部署于头部云厂商。这个累计数不是800G新产品、不是当前季度、更不是推理独立出货。原文引述协助xAI的X网络工程师对HiWire稳定性的评价；未给特定速率/长度的验收台账和复购数量，不把引述当独立客户验收证明。来源：https://investors.credosemi.com/news-events/news/news-details/2024/Credo-Introduces-800G-HiWire-ZeroFlap-AECs-to-Support-AI-Backend-Networks-10-10-2024/default.aspx，2024-10-10，核验2026-10-15。
- 【集团财报边界】截至8月1日FY27Q1收入4.790亿美元、GAAP毛利率64.5%，是全集团光/铜等产品混合口径；该业绩公告没有补齐AEC按协议、长度、客户拆分的收入/验收/复购。来源：https://www.sec.gov/Archives/edgar/data/1807794/000162828026059795/credoq12027ex-991.htm，2026-09-01，核验2026-10-15。不据集团利润率推算推理AEC租金。
- 【处置】C36-1的目标客户交付序列仍未取；已补产品口径与旧部署边界。后续需同一客户/型号的测试通过、订单兑现和重复采购日期，且训练/推理用途分开。

## 变更日志
- 2026-10-09：依据登记表建立 B 级简档，阶段暂设 S2；轻量核验上市信息与关键规格，产能和交期未核实，未作阶段升级。
- 2026-10-09：据覆盖面复核整改，新增对象属性、供需状态、优势状态字段；定价与证据状态未评估；未改阶段与数字。
- 2026-10-10：【推断｜方法】据候选评估，补入以太网 AEC 观察及与 PCIe 产品去重边界；保留既有研究范围，维持 B 级，不升级；阶段、既有数字、顶部字段、拿租者与估值未改。（来源：https://www.sec.gov/Archives/edgar/data/1807794/000162828026059795/credoq12027ex-991.htm，2026-09-01）
- 2026-10-10：新增阶段历程与下一阶段观察窗（回溯推断，不改阶段与既有数字）；历程 1 行，最早起点 2024Q1；预计下一阶段 S3，观察窗 未知（无缓解节点表或距缓解区间，缺少按协议、型号拆分的合格产能与交期排期）；S0、S1 未能锚定。
- 2026-10-10：拿租者表补载体与准入列（B2）

- 2026-10-15：补光纤与PCB工厂/型号口径和沪电原始现金桥；投资、客户认证和合格交付分列，不将单项条件当复合触发；阶段、评级和准入保留。
