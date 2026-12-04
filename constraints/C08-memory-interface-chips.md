# C08 存储接口与配套芯片

## 摘要（5 行以内，委托人每周只读这里）
- 阶段与一句依据：S2（假设）：高速服务器内存模组已有明确配套芯片产品，但实际供给紧张与估值重估未核实。
- 距缓解时间：未核实；取决于新供应商认证和平台切换。
- 拿租者与纯度：简档阶段未填，升级为 A 级时补。
- 关键分歧（市场 vs 我们）：简档阶段未填，升级为 A 级时补。
- 下一个要看的数据：服务器模组新规格的送样、认证和量产状态：按客户平台核对，避免把最高速率当出货占比（来源：https://www.rambus.com/memory-interface-chips/ddr5-dimm-chipset/，2026-10-09）。

| 字段 | 值 |
|---|---|
| 类型 | 技术寡头候选；需按 RCD、MRCD/MDB、SPD 等子市场拆分 |
| 阶段 | S2（假设，2026-10-09）：高速服务器内存模组已有明确配套芯片产品，但实际供给紧张与估值重估未核实 |
| 对象属性 | 主：技术-生态收费权——据「机制：为什么卡」，高速信号完整性、平台联合验证与可靠性认证限制替换速度，收费能力须按接口与配套芯片子市场验证（推断）。 |
| 供需状态 | 未证实；2026-10-09（据档内已有证据回填）；范围：服务器内存模组 RCD、MRCD/MDB、SPD 等子市场，按客户平台区分，地区差异未核实；据「机制：为什么卡」，代工配额、封测产能及实际交期未核实，技术规格与单模组颗数不能证明缺货。 |
| 优势状态 | 验证中；2026-10-09（据档内已有证据回填）；租金来源：认证、生态（候选）；据「机制：为什么卡」与「投资结论」，平台联合验证可能形成切换成本，但各子市场认证周期、ASP 与议价能力尚待验证（推断）。 |
| 定价与证据状态 | 未评估 |
| 所属环节 | map/02-存储.md |
| 共识程度 | 未核实；产品路线清晰不等于市场定价充分 |
| 距缓解时间 | 未核实；取决于新供应商认证和平台切换 |
| 持久性评分 | 未核实；暂不打分 |

## 机制：为什么卡

- 推断：高速信号完整性、平台联合验证和可靠性认证限制替换速度；核心接口与配套芯片的价值量、竞争者及议价能力不能合并计算。
- 事实：Rambus（RMBS / 美国 Nasdaq）MRDIMM 配套 MRCD/MDB 支持最高 12,800 MT/s（来源：https://www.rambus.com/memory-interface-chips/ddr5-dimm-chipset/ddr5-mrcd-and-mdb/，2026-10-09）。
- 事实：该规格每条模组需要 10 颗 MDB（来源：https://www.rambus.com/memory-interface-chips/ddr5-dimm-chipset/ddr5-mrcd-and-mdb/，2026-10-09），另配 MRCD；模组渗透率上升可能增加配套芯片需求（推断）。
- 边界：晶圆代工配额、封测产能与实际交期未核实；技术规格和单模组颗数不能证明缺货。

## 需求驱动

简档阶段未填，升级为 A 级时补。

### 观察段（2026-10-10）
【推断｜方法】据候选评估，沿用本档接口芯片子市场拆分口径；DDR 模组与 LPDDR/SOCAMM 的接口 BOM 须按内存控制器、拓扑、模组形态及平台认证分别核对，不能将主机内存容量增长乘同一接口芯片含量。（来源：https://www.rambus.com/memory-interface-chips/ddr5-dimm-chipset/ddr5-mrcd-and-mdb/，2026-10-09）
【事实｜方法】本档已有 Rambus MRDIMM 的 MRCD/MDB 产品配置，属于指定模组的配套关系，不能直接套用于 LPDDR/SOCAMM。（来源：https://www.rambus.com/memory-interface-chips/ddr5-dimm-chipset/ddr5-mrcd-and-mdb/，2026-10-09）
【事实｜实绩】据候选评估，Rambus 披露内存接口收入，未给指定接口芯片对应推理负载的净价、合格供给与复购序列；这些产品读数未核实。（来源：https://www.rambus.com/second-quarter-2026-financial-results/，2026-10-09）
【推断｜方法】据候选评估，收入增长不等于指定接口芯片稀缺；按平台记录 BOM、认证版本、合格产出与缺货证据，维持 B 级简档，不升级。（来源：https://www.rambus.com/second-quarter-2026-financial-results/，2026-10-09）

## 供给响应与距缓解时间

简档阶段未填，升级为 A 级时补。

### 阶段历程

【说明】阶段起点为回溯推断（标注 2026-10-10），以可溯源的公开事件锚定，不是当时的实时判断；S 标签只表示周期位置。

| 阶段 | 起点 | 终点 | 锚定事件（一句） | 主张性质 | 来源 |
|---|---|---|---|---|---|
| S2 确认（假设） | 2025Q1 | 至今 | 事实：公告 MRDIMM 机构专题会；推断：主题锚定 S2，重估未核实 | 计划 | https://investor.rambus.com/press-releases/press-release-details/2025/Rambus-to-Present-at-Loop-Capital-Expert-Call-and-Morgan-Stanley-Technology-Media--Telecom-Conference/default.aspx，2025-02-10 |

### 下一阶段观察窗

| 项目 | 值 |
|---|---|
| 当前阶段 | S2（假设，标注 2026-10-09） |
| 预计下一阶段 | 待定 |
| 观察窗 | 未知（无缓解节点表或距缓解区间；新供应商认证与平台切换排期未核实） |
| 触发条件 | 研究触发：主题成形与可核验重估支持复核 S2；持续认证壁垒、复购与净价支持检验长期停留；扩产公告密集且估值处于周期高位才复核 S3。 |
| 反向路径 | 若平台切换绕开现有接口芯片且客户替代方案正式量产，则复核是否转向 S5，并重审认证收费权。 |
| 依据 | 顶部距缓解时间及「机制」未核实认证、代工配额与实际交期；产品页只说明配套关系，不能推导阶段转移季度（来源：https://www.rambus.com/memory-interface-chips/ddr5-dimm-chipset/ddr5-mrcd-and-mdb/，2026-10-10 核验）。 |
| 主张性质 | 假设（研究观察窗，不是预测，不写概率）；公司公告为一手来源，专题会安排不等于独立共识或已发生重估。 |

## 谁拿租

| 公司 | ticker / 市场 | 相关业务占收入比 | 暴露纯度 | 备注 | 载体与准入 |
|---|---|---|---|---|---|
| 澜起 Montage | 688008.SS（来源：https://www.sse.com.cn/star/en/marketdata/snapshot/c/5535986.shtml，2026-10-09）；中国上交所科创板 | 未核实 | 较高（推断） | 接口芯片候选；应拆分互连业务与其他产品 | 载体：本地 688008／上交所科创板、6809.HK／港交所主板（来源：https://www.montage-tech.com/cn/uploads/files/202608/688008_2026_H1_20260829.pdf，2026-10-10）（ADR：未核实）；币种：CNY（A股）、HKD（港股）；流动性：未核实；准入：A股 688008 已确认（章程可投市场）；港股 6809.HK 待确认（docs/MARKETS.md） |
| Rambus | RMBS / 美国 Nasdaq（来源：https://investor.rambus.com/press-releases/press-release-details/2026/Rambus-Reports-Second-Quarter-2026-Financial-Results/default.aspx，2026-10-09） | 未核实 | 中（推断） | 实物芯片与 IP 授权并存，需分别看利润来源 | 载体：本地 RMBS／Nasdaq；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |
| 聚辰 Giantec | 688123.SS（来源：https://www.sse.com.cn/star/en/marketdata/snapshot/c/5534901.shtml，2026-10-09）；中国上交所科创板 | 未核实 | 配套芯片中等（推断） | SPD 相关暴露，不能直接等同于 RCD 寡头；业务说明见 https://en.giantec-semi.com/Corporate-Profile | 载体：本地 688123／上交所科创板（ADR：未核实）；币种：CNY；流动性：未核实；准入：已确认（章程可投市场） |

## 技术替代风险

推断：内存封装与模组形态变化、控制器集成、CXL 内存池化可能改变单系统接口芯片的品类和数量；亦可能创造新配套需求。新架构是否绕开现有 RCD/MDB 需逐平台验证，不能把带宽提升直接推导为永久经济租。

## 领先指标

- 服务器模组新规格的送样、认证和量产状态：按客户平台核对，避免把最高速率当出货占比（来源：https://www.rambus.com/memory-interface-chips/ddr5-dimm-chipset/，2026-10-09）。
- 澜起芯片代际、产品结构及配套渗透：对照产品目录与财报（来源：https://www.montage-tech.com/sites/default/files/2025-02/MB%20Products%20Selection%20Guide_0.pdf，2026-10-09）。
- Rambus 产品收入、库存与供应交期说明：实际交期数字未核实（来源：https://investor.rambus.com/press-releases/press-release-details/2026/Rambus-Reports-Second-Quarter-2026-Financial-Results/default.aspx，2026-10-09）。

## 估值与共识对照

简档阶段未填，升级为 A 级时补。

## 投资结论

- 论点：简档阶段未填，升级为 A 级时补。
- 反证：简档阶段未填，升级为 A 级时补。
- 阶段含义：简档阶段未填，升级为 A 级时补。
- 待验证：各子市场的竞争格局、认证周期和 ASP；需求增长是否伴随涨价；聚辰配套业务与核心接口芯片的经济租差异；收入利润纯度及估值隐含渗透速度。

## 2026-10-15 存储交付与现金补核

### MRDIMM接口物料与合格供给

【事实／规格·一手】Rambus（RMBS，美国NASDAQ）MRDIMM 12800产品页列每条模组使用1颗MRCD与10颗MDB，型号分别为D5MRCD2Gxx、D5MDB2XGxx；12800MT/s为设计规格。来源：[rambus-mrdimm](https://www.rambus.com/memory-interface-chips/ddr5-dimm-chipset/ddr5-mrcd-and-mdb/)（动态产品页，无统一发布日期；核验2026-10-15）。该物料关系不外推到LPDDR或SOCAMM，未取得指定主机平台认证版本、客户合格产出与缺货量。

【事实／实绩·一手】2026Q2集团收入207.4百万美元、产品收入99.2百万美元，经营现金流61.2百万美元、资本支出12.2百万美元。来源：[rambus-q2](https://www.rambus.com/second-quarter-2026-financial-results/)（2026-07-27；核验2026-10-15）。集团产品收入不等于MRDIMM专属收入或数量，更不能证明该型号短缺。C08-1改为部分读数；后续需要具体平台/版本的合格交付与缺货记录，阶段与供需判断保持不变。

## 变更日志

- 2026-10-09：建立 B 级简档，保留 S2 假设；核验上市身份与模组规格，产能和交期未核实；动态网页日期为核验日。
- 2026-10-09：据覆盖面复核整改，新增对象属性、供需状态、优势状态字段；定价与证据状态未评估；未改阶段与数字。
- 2026-10-10：【推断｜方法】据候选评估，补入 DDR 与 LPDDR/SOCAMM 接口 BOM 观察，禁止以容量统一外推芯片含量；维持 B 级，不升级；阶段、既有数字、顶部字段、拿租者与估值未改。（来源：https://www.rambus.com/second-quarter-2026-financial-results/，2026-10-09）
- 2026-10-10：新增阶段历程与下一阶段观察窗（回溯推断，不改阶段与既有数字）；历程 1 行，最早起点 2025Q1；预计下一阶段 待定，观察窗 未知（认证与平台切换排期未核实）；S0、S1 未能锚定，不补写。
- 2026-10-10：拿租者表补载体与准入列（B2）
- 2026-10-10：载体与准入列补齐或按 docs/MARKETS.md 改写（B4）
- 2026-10-10：双重上市格准入按载体分写（B4fix）

- 2026-10-15：补存储容量/现金、产品认证或研究结构证据；记录原图与产品级缺口，未改阶段/评级。
