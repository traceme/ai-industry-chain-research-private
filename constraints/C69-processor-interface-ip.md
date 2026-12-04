# C69 处理器与接口 IP

## 摘要（5 行以内，委托人每周只读这里）
- 阶段与一句依据：S2（假设；2026-10-09）：先进接口已有可授权产品，性能要求强化验证与生态壁垒，但供应商定价权及不可替代性尚待核实。
- 距缓解时间：未核实；应观察客户自研和替代 IP 的验证进度，不能套工厂扩产周期。
- 拿租者与纯度：【候选；定性推断】Arm 的 IP 暴露高、数据中心暴露待核；Synopsys、Cadence、Rambus、芯原为中等暴露，相关业务收入比均未核实。
- 关键分歧（市场 vs 我们）：简档阶段未填，升级为 A 级时补。
- 下一个要看的数据：授权合同转量产版税的节奏、客户流片与续约；处理器口径先跟踪 Arm，接口口径对照 Synopsys 披露：https://investor.synopsys.com/news/news-details/2026/Synopsys-Posts-Financial-Results-for-Third-Quarter-Fiscal-Year-2026/ 。

| 字段 | 值 |
|---|---|
| 类型 | 技术寡头（技术垄断型框架）；B 级简档 |
| 阶段 | S2（假设；2026-10-09）：先进接口已有可授权产品，性能要求强化验证与生态壁垒，但供应商定价权及不可替代性尚待核实。 |
| 对象属性 | 主：技术-生态收费权。【推断】据「机制：为什么卡」，处理器的软件兼容与生态、接口的工艺适配及硅验证可能支撑授权费和版税，持续提价权与客户替代成本尚待验证。 |
| 供需状态 | 未证实；范围：处理器架构与核、接口控制器与 PHY，按工艺规格、客户设计导入及地区分别核实工程支持和授权到流片交期；2026-10-09；据「机制：为什么卡」，可复制 IP 的带宽规格和可授权状态不构成短缺证据，工程支持及工艺移植交期未核实。 |
| 优势状态 | 验证中；潜在租金来源：生态、认证；2026-10-09；据「机制：为什么卡」及「投资结论」，兼容生态、互操作与硅验证可能降低客户失败成本，但授权费及版税提价持续性和客户自研替代成本尚待核实。 |
| 定价与证据状态 | 未评估 |
| 所属环节 | map/10-EDA与IP.md |
| 共识程度 | 未核实；产品发布不能替代市场份额、估值或共识调查。 |
| 距缓解时间 | 未核实；应观察客户自研和替代 IP 的验证进度，不能套工厂扩产周期。 |
| 持久性评分 | 未核实；暂不评分，架构生态与接口实现的壁垒不同。 |

## 机制：为什么卡
- 【事实】Synopsys（SNPS / Nasdaq）的 PCIe PHY IP 产品页给出的单通道速率为 128 GT/s（来源：https://www.synopsys.com/designware-ip/interface-ip/pci-express/pcie7-phy.html，2026-10-09）；这是产品规格，不是晶圆产能或出货量。
- 【事实】Rambus（RMBS / Nasdaq）HBM4E 控制器 IP 公告给出的每个存储器件吞吐量为 4.1 TB/s（来源：https://www.rambus.com/rambus-sets-new-benchmark-for-ai-memory-performance-with-industry-leading-hbm4e-controller-ip/，2026-10-09），并说明已可授权、可接洽早期设计客户。
- 【推断】处理器 IP 靠软件兼容与生态，接口 IP 靠工艺适配、互操作及硅验证降低失败成本；租主要体现为授权费、版税或配套设计收入，不能由带宽规格直接推出提价权。
- 【边界】通用“产能”不适用于可复制 IP；工程支持、工艺移植及从授权到流片的交期：未核实。上述带宽数字不构成供不应求证据。
- 引用日期均为核验日；处理器核、架构授权、控制器与 PHY 需分别评估。

## 需求驱动
简档阶段未填，升级为 A 级时补。

## 供给响应与距缓解时间
简档阶段未填，升级为 A 级时补。

### 阶段历程

阶段起点为回溯推断（标注 2026-10-10），以可溯源的公开事件锚定，不是当时的实时判断；S 标签只表示周期位置。

| 阶段 | 起点 | 终点 | 锚定事件（一句） | 主张性质 | 来源 |
|---|---|---|---|---|---|
| S2 确认（假设） | 2026Q1 | 至今 | 【事实】Rambus 发布 HBM4E 控制器 IP 并开放授权及早期设计接洽；【推断】以此锚定既有 S2 假设，不证明短缺、提价权或市场共识 | 实绩 | https://www.rambus.com/rambus-sets-new-benchmark-for-ai-memory-performance-with-industry-leading-hbm4e-controller-ip/，2026-03-04（公司一手） |

### 下一阶段观察窗

| 项目 | 值 |
|---|---|
| 当前阶段 | S2（假设；标注 2026-10-09） |
| 预计下一阶段 | 维持 S2（长期停留） |
| 观察窗 | 不适用（技术寡头框架下观察生态与替代验证，不能套用工厂扩产周期；长期停留仅为假设） |
| 触发条件 | 持续复核客户流片、续约、授权转版税与替代验证；S2 确认仍须主题成形及收费权重估证据，不以产品发布或股价代替；若扩张公告密集且估值处于周期高位，则触发 S3 复核。 |
| 反向路径 | 若客户自研或替代 IP 通过验证并持续替代外部授权，则复核长期停留假设及向 S5 技术替代路径演化的证据。 |
| 依据 | 据「机制：为什么卡」的可授权状态及顶部「距缓解时间」：尚无客户自研或替代 IP 验证排期，不能推出解除季度（来源：https://www.rambus.com/rambus-sets-new-benchmark-for-ai-memory-performance-with-industry-leading-hbm4e-controller-ip/，2026-03-04；公司一手）。 |
| 主张性质 | 假设（研究观察窗，不是预测，不写概率） |

## 谁拿租
暴露纯度为定性推断；处理器及接口 IP 不能与全部 EDA、芯片销售或设计服务收入合并计算。

| 公司 | ticker / 市场 | 相关业务占收入比 | 暴露纯度 | 备注 | 载体与准入 |
|---|---|---|---|---|---|
| Arm | ARM / 美国 Nasdaq，ADS（来源：https://indexes.nasdaqomx.com/Index/Weighting/ASOXT，2026-10-09） | 未核实 | IP 高、数据中心待核 | 处理器架构与核授权候选；须核对产品业务扩展对授权经济性的影响。 | 载体：ADR（ADS） ARM／Nasdaq Global Select（来源：https://investors.arm.com/investor-info/faqs，2026-10-10）；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |
| Synopsys | SNPS / 美国 Nasdaq（来源：https://investor.synopsys.com/stock-info/，2026-10-09） | 未核实 | 中 | 接口 IP 与 EDA、仿真业务分开，关注工艺适配和硅验证。 | 载体：本地 SNPS／Nasdaq；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |
| Cadence | CDNS / 美国 Nasdaq（来源：https://www.cadence.com/en_US/home/company/newsroom/press-releases/pr/2023/cadence-to-acquire-rambus-phy-ip-assets.html，2026-10-09） | 未核实 | 中 | 接口与 PHY IP 候选；EDA 并非本卡点全部租源。 | 载体：本地 CDNS／Nasdaq；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |
| Rambus | RMBS / 美国 Nasdaq（来源：https://www.rambus.com/rambus-sets-new-benchmark-for-ai-memory-performance-with-industry-leading-hbm4e-controller-ip/，2026-10-09） | 未核实 | 中 | 控制器及安全 IP 与实体内存接口芯片分开；历史 PHY 资产边界需核对。 | 载体：本地 RMBS／Nasdaq；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |
| 芯原股份 VeriSilicon | 688521（688521.SS）/ 上交所科创板（来源：https://www.sse.com.cn/disclosure/announcement/listing/ipo/c/c_20200817_79003881.shtml，2026-10-09） | 未核实 | 中 | IP 授权与一站式芯片定制服务并存；目标接口及 AI 暴露待核。 | 载体：本地 688521／上交所科创板（ADR：未核实）；币种：CNY；流动性：未核实；准入：已确认（章程可投市场） |

## 技术替代风险
【推断】RISC-V、自研处理器与自研接口可能降低外部授权需求，但开放指令集不自动消除验证、软件生态或高性能接口实现成本；标准开放也不代表商用实现免费。预验证芯粒可能把部分价值转向硬件供应商，IP 供应商扩大芯片业务则可能改变客户关系；替代份额及节奏未核实。

## 领先指标
- 授权合同转量产版税的节奏、客户流片与续约；处理器口径先跟踪 Arm，接口口径对照 Synopsys 披露：https://investor.synopsys.com/news/news-details/2026/Synopsys-Posts-Financial-Results-for-Third-Quarter-Fiscal-Year-2026/ 。
- 新工艺可用性、PHY 与控制器互操作、硅验证和设计导入；产品基准：https://www.synopsys.com/designware-ip/interface-ip/pci-express/pcie7-phy.html 、https://www.rambus.com/interface-ip/hbm/ 。
- 国产 IP 授权与定制服务收入拆分、重复客户及现金回款；来源：https://www.sse.com.cn/assortment/stock/list/info/announcement/index.shtml?productId=688521 。

## 估值与共识对照
简档阶段未填，升级为 A 级时补。

## 投资结论
- 论点：简档阶段未填，升级为 A 级时补。
- 反证：简档阶段未填，升级为 A 级时补。
- 阶段含义：简档阶段未填，升级为 A 级时补。
- 待验证：处理器与接口各自份额；授权费和版税提价是否持续；工程支持是否形成真实交期；客户自研替代成本；芯片销售与 IP 利润拆分。

## 变更日志
- 2026-10-09：据覆盖面复核整改，新增对象属性、供需状态、优势状态字段；定价与证据状态未评估；未改阶段与数字。
- 2026-10-09：按登记表建立 B 级简档；阶段暂设 S2，核验上市市场与接口性能数字；IP 交期未核实，未将规格当作短缺证明。
- 2026-10-10：新增阶段历程与下一阶段观察窗（回溯推断，不改阶段与既有数字）；历程 1 行，最早起点 2026Q1；预计下一阶段 维持 S2（长期停留），观察窗 不适用（技术寡头框架下观察生态与替代验证，不能套用工厂扩产周期；长期停留仅为假设）；S0、S1 未能锚定。
- 2026-10-10：拿租者表补载体与准入列（B2）
