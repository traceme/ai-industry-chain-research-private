# C35 以太网交换芯片与 Scale-up 互联

## 摘要（5 行以内，委托人每周只读这里）
- 阶段与一句依据：【推断】S2；高端交换芯片交期与网络收入增长共同确认卡点，扩产尚未消除技术租。
- 距缓解时间：【推断】交付瓶颈在 2027H2 开始缓解【假设】；协议、软件和客户认证决定技术租的寿命。
- 拿租者与纯度：【推断】Broadcom（AVGO，Nasdaq）、NVIDIA（NVDA，Nasdaq）低；Arista（ANET，NYSE）高；纯度指相关收入占比。
- 关键分歧（市场 vs 我们）：【共识】开放以太网扩大产业空间；【推断】开放协议不等于消灭芯片寡头，整机扩产先压制造租。
- 下一个要看的数据：【推断】Arista 芯片交期、采购承诺与产品递延收入是否背离，Marvell（MRVL，Nasdaq）替代芯片是否进入客户量产。

| 字段 | 值 |
|---|---|
| 类型 | 【推断】技术垄断（寡头），叠加先进芯片和整机交付短缺。 |
| 阶段 | 【推断】S2；标注日期 2026-10-09。保留登记假设：需求兑现、交期紧张；详见机制及供给证据。 |
| 对象属性 | 【推断】主：技术-生态收费权；「机制：为什么卡」说明切换供应商须重做系统验证，「谁拿租」将 Arista 的 EOS 软件黏性与设计认证租分开，「需求驱动」已有整机与软件盈利，支持系统收费权。次：物理短缺；「供给响应与距缓解时间」记录 Arista 上游芯片长交期及后续供应紧张表述，仅覆盖该采购口径。 |
| 供需状态 | 局部紧张；规格：数据中心交换系统上游芯片及配套组件（未单列 Tomahawk 或 Scale-up 型号）；地区：Arista 采购供应链（未分地区）；客户：Arista 及其网络客户；日期：2026-10-09。【推断】「供给响应与距缓解时间」有芯片交期与后续紧张表述，但不能外推全部交换机客户或最新型号。 |
| 优势状态 | 稳定；租金来源：认证、生态；规格：高端交换 ASIC、Scale-up 系统及 EOS 交换平台；地区：所列芯片与系统供应商服务市场（未分地区）；客户：需系统验证及软件适配的数据中心客户；日期：2026-10-09。【推断】「机制：为什么卡」的重新验证成本及「需求驱动」的 Arista 盈利支持现有优势，替代芯片尚缺客户量产验证。 |
| 定价与证据状态 | 未评估 |
| 所属环节 | 【事实】[05 互联与网络](../map/05-互联与网络.md)。 |
| 共识程度 | 【推断】高；公司已把 AI 网络作为增长主线，市场给予明显成长溢价，见需求与估值。 |
| 距缓解时间 | 【推断】交付约 3–6 个季度【假设】，对应 2027Q3—2028Q1【假设】；技术租解除没有已证实日期。；明细见缓解节点表 |
| 持久性评分 | 【推断】4/5【假设】：SerDes、拥塞控制与软件认证难复制；开放互联和客户自研阻止永久垄断。 |

## 机制：为什么卡
【推断】边界：计入数据中心以太网交换 ASIC、配套交换系统及加速器域内 Scale-up 交换；不把 GPU、光模块 DSP、普通网卡或园区网络收入整体计入。Scale-out 与 Scale-up 是不同市场，不能相加份额。
【事实】Broadcom 的 Tomahawk Ultra 已出货，交换时延 250ns（来源：https://investors.broadcom.com/node/63341/pdf，2025-07-15），吞吐 51.2Tbps（同上）；它结合链路重传、信用流控与集合通信功能。
【事实】NVIDIA NVLink 为域内专用互联；Rubin 每 GPU 双向带宽 3.6TB/s（来源：https://developer.nvidia.com/blog/inside-the-nvidia-rubin-platform-six-new-chips-one-ai-supercomputer/，2026-01-05），连接域含 72 个 GPU（同上）。
【推断】客户购买的是可用通信效率：芯片带宽、尾延迟、无损传输、软件调度必须共同合格。更换供应商要重做系统验证，因此开放标准也能形成设计与认证租；制造短缺是放大器。
【推断】阶段维持 S2：下述网络收入增长和芯片交期支持“确认”；新芯片送样与整机扩产是供给响应前兆。尚未核验行业价格回落，也未建立周期估值分位，不能仅凭扩产或高 PE 判 S3/S4。
【事实】结构图中的商用交换 ASIC 集中度仍是未核实估计；本档不把它当市场份额证据（来源：../map/05-互联与网络.md，2026-10-09）。

## 需求驱动
【事实】Broadcom FY2026Q3 总收入 295.91 亿美元（来源：https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-third-quarter-fiscal-year-2026-financial，2026-09-02），AI 半导体收入 167 亿美元（同上），同比增 221%（同上）；该口径同时含定制加速器和网络。
【事实】NVIDIA FY2027Q1 网络收入 148 亿美元（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2027，2026-05-20），同比增 199%（同上）；同期总收入 816.15 亿美元（同上）。
【事实】NVIDIA FY2027Q2 总收入 962.21 亿美元（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26）。最新 CFO 表改按客户市场披露，未单列网络收入（来源：https://www.sec.gov/Archives/edgar/data/1045810/000104581026000073/q2fy27cfocommentary.htm，2026-08-26）。
【事实】Arista 当年第二季度收入 30.36 亿美元（来源：https://www.arista.com/company/news/press-release/24401-pr-20260804，2026-08-04），同比增 37.7%（同上），GAAP 营业利润率 45.4%（同上）；这是整机与软件盈利证据，不能全部归因于芯片短缺。
【事实】Arista CFO 全年 AI fabrics 目标至少 35 亿美元（来源：https://www.fool.com/earnings/call-transcripts/2026/08/11/arista-anet-q2-2026-earnings-call-transcript/，2026-08-11），总收入指引 126 亿美元（同上）；转录对应公司第二季度法说会，目标不是已实现收入。
【推断】专家并行、分离式推理和更大加速器域提高通信需求；本地小模型、通信压缩与减少交换层数构成反向作用。端口需求不能直接套用云资本开支增速。

### prefill 与 decode 分离的网络拓扑

【推断｜方法】据候选评估，沿用本档 Scale-out 与 Scale-up 分列口径：prefill 与 decode 分离可增加 KV 跨节点传输，可走 Scale-out 以太网或 RDMA；是否属于 Scale-up 取决于模型并行与物理拓扑，不能自动归入域内互联。（来源：https://docs.nvidia.com/dynamo/，2026-10-09）
【事实｜实绩】据候选评估，Broadcom Tomahawk Ultra 交换容量为 51.2Tbps（来源：https://investors.broadcom.com/node/63341/pdf，2025-07-15），公告称正在出货；推理客户独立出货量未核实，不能将总出货归因于分离式推理。
【事实｜实绩】据候选评估，NVIDIA 的 2027 财年第二季财报（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26）未给可拆出的推理交换机或 NVLink 销量。
【推断｜方法】据候选评估，推理用途出货与网络总收入分列；保留本档既有网络收入报告期及最新财报未单列网络收入的边界，不以集团增长或平台生产进展填补推理销量。（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26）

## 供给响应与距缓解时间
- 【事实】芯片产品供给：Tomahawk 6 达 102.4Tbps（来源：https://investors.broadcom.com/node/64031/pdf，2026-03-12），公告当日已量产；送样到量产少于 3 个季度（同上）。这是单片性能和认证进度，非工厂产能。
- 【事实】Marvell（MRVL，Nasdaq）Teralynx T100 达 102.4Tbps（来源：https://www.marvell.com/company/newsroom/marvell-announces-102-4-tbps-ai-cloud-data-center-switch.html，2026-06-01）；公告计划当季送样，未披露量产片数。不能将“availability”视为已大批供货。
- 【事实】交期：Arista CTO 报告芯片交期约 52 周（来源：https://www.fool.com/earnings/call-transcripts/2026/05/05/arista-anet-q1-2026-earnings-transcript/，2026-05-05）；这是上游芯片采购周期，非全部交换机客户交期，也非 Tomahawk 专属交期。
- 【事实】Arista 后续表示 PCB、光器件扩产窗口约 12 个月（来源：https://www.fool.com/earnings/call-transcripts/2026/08/11/arista-anet-q2-2026-earnings-call-transcript/，2026-08-11）；已增加制造能力，同时仍称全行业供应紧张。最新量化芯片交期未更新。
- 【事实】同期 Arista 多年采购承诺达 97 亿美元（同上）；【推断】这反映客户提前锁定供给，同时增加未来需求回落时的库存风险，不等于供应商已完成扩产。
- 【事实】Celestica（CLS，NYSE/TSX）现有生产、设计及工程空间约 800 万平方英尺（来源：https://celestica.gcs-web.com/static-files/1c9e65c5-2da9-4aa8-8028-d94577b5ee6a，2026-02-27）；这是集团物理产能代理，含非网络业务。
- 【事实】Celestica 年初规划当年资本支出约 10 亿美元（来源：https://corporate.celestica.com/news-releases/news-release-details/celestica-announces-fourth-quarter-and-fy-2025-financial-results，2026-01-28），新增能力于 2026—2027 年释放（同上）。
- 【事实】Celestica Fort Worth 新园区规划超过 100 万平方英尺（来源：https://www.celestica.com/blog/article/celestica-provides-update-on-new-operations-in-fort-worth-texas，2026-05-13）；公告未给交换机专属占比及完整投产日期。
- 【事实】Celestica 再公告融资 30 亿美元（来源：https://celestica.gcs-web.com/news-releases/news-release-details/celestica-announces-3-billion-equity-offering-accelerate-growth，2026-08-05），用于营运资金和资本投入；融资额不能等同新增设备投资。
- 【事实】智邦 Accton（2345.TW，台湾证交所）年报列扩厂效益：台湾 SMT 产线增至 37 条（来源：https://cdn.financialreports.eu/financialreports/media/filings/52018/2026/RNS/52018_rns_2026-05-20_d03f9e0e-69fd-4cbe-9e62-58237f0810e5.pdf，2026-05-22）；为公司年报镜像、按印行日期，未拆高端交换专线。
- 【推断】物理量缺口：交换 ASIC 月产片数、良率、预订利用率以及整机月产台数均未核实；上列厂房面积不能折算合格交换产量。需要供应商或客户披露，不能拿算力芯片封装产能替代。
- 【推断】基准：组件扩容与新芯片认证并行，参考上述扩产窗口，再留 1–2 个季度系统验证【假设】，从观察日起约 3–6 个季度【假设】后、即 2027Q3—2028Q1【假设】交付压力下降。
- 【推断】快情景：客户削减部署则 1–2 个季度【假设】消化短缺；慢情景：需求继续跑赢合格产出则超过 6 个季度【假设】。缓解须同时看到交期缩短、积压消化和单位带宽价格下降；芯片 IP 租可延续。

### 缓解节点表

【说明】仅登记本档已有证据；已发生节点不代表全行业缓解。来源沿用原文披露日，未知不以研究情景补齐。

| 节点 | 状态（已发生 / 排期 / 未知） | 日期或预计 | 主张性质（实绩 / 指引 / 计划 / 合同 / 验收） | 来源 |
|---|---|---|---|---|
| 设备到厂 | 未知 | 未知 | 未知 | 未知；「供给响应与距缓解时间」的融资、厂房面积及 SMT 线数未给指定设备到厂节点。 |
| 合格量产 | 已发生 | 2026-03-12 | 实绩 | 「供给响应与距缓解时间」：Tomahawk 6 公告当日已量产；不等于可交付数量足以消除短缺。（来源：https://investors.broadcom.com/node/64031/pdf，2026-03-12） |
| 客户认证 | 未知 | 未知 | 未知 | 未知；「供给响应与距缓解时间」未列替代芯片或新增产线的具名客户验收，送样不能替代认证。 |
| 同规格交期或价格松动 | 未知 | 未知 | 未知 | 未知；「供给响应与距缓解时间」未更新量化芯片交期，也未建立同配置净售价序列。 |
| 供应商利润兑现 | 已发生 | 2026 年第二季度；披露日 2026-08-04 | 实绩 | 「需求驱动」：Arista GAAP 营业利润率已披露；为整机与软件口径，非交换 ASIC 单项或新增产能回报。（来源：https://www.arista.com/company/news/press-release/24401-pr-20260804，2026-08-04） |
| 市场预期变化 | 未知 | 未知 | 未知 | 未知；「估值与共识对照」只有估值快照与开放生态叙事，未给可比预期修订序列。 |

### 阶段历程

【说明】阶段起点为回溯推断（标注 2026-10-10），以可溯源的公开事件锚定，不是当时的实时判断；S 标签只表示周期位置。早期锚点限以太网交换系统上游采购，后续以 AI 网络主题和技术生态为主线，不代表各规格持续短缺；S0 未能锚定。

| 阶段 | 起点 | 终点 | 锚定事件（一句） | 主张性质 | 来源 |
|---|---|---|---|---|---|
| S1 显现 | 2021Q2 | 2023Q3 | 【事实】Arista 管理层披露组件交期拉长、供应链受限；【推断】锚定交换系统上游供给紧张显现，不外推为当时 Scale-up 专属短缺。 | 实绩 | https://www.fool.com/earnings/call-transcripts/2021/05/04/arista-networks-anet-q1-2021-earnings-call-transcr/，2021-05-04（管理层转录，非独立验证） |
| S2 确认 | 2023Q3 | 至今 | 【共识】Dell’Oro 发布 AI 服务器以太网交换端口专题预测；【推断】AI 网络形成独立研究主题，以技术生态为后续跟踪主线。 | 预测；共识 | https://www.delloro.com/news/20-percent-of-ethernet-data-center-switch-ports-will-connect-to-ai-servers-by-2027/，2023-07-18（机构原文，独立于厂商） |

### 下一阶段观察窗

| 项目 | 值 |
|---|---|
| 当前阶段 | S2（标注 2026-10-09） |
| 预计下一阶段 | 维持 S2（长期停留） |
| 观察窗 | 不适用（协议、软件与客户认证租未有可核验的解除排期，组件扩容不能给出技术租终点） |
| 触发条件 | 【推断】跟踪替代芯片客户验收及切换成本；S3 复核须同时出现扩产公告密集与估值处于周期高位；物理交付侧 S4 须联合出现新产能进入排期、同规格价格企稳或回落、交期缩短。 |
| 反向路径 | 若替代交换芯片通过客户量产验收并发生实际切换、原平台收费权受侵蚀，则复核长期停留假设及技术替代路径。 |
| 依据 | 顶部与「供给响应与距缓解时间」的 2027Q3—2028Q1【假设】仅对应交付缓解；「技术替代风险」所引 UALink 商业部署计划不等于已规模替代，也未给技术租解除日。（来源：https://ualinkconsortium.org/blog/ualink-roadmap-insights-accelerating-open-scalable-ai-networking-1296/，2026-03-06） |
| 主张性质 | 推断（研究观察窗，不是预测，不写概率）；长期停留为可证伪的研究判断，非永久收费权。 |

## 谁拿租
【推断】下表是相关收入暴露，不是市场份额或投资排序。分母为集团收入，含与卡点共用平台的非 AI 数据中心网络。高≥50%、中15%–49%、低<15%均为分类规则【假设】；比例为估算，利润占比未单列。

| 公司 | ticker / 市场 | 相关业务占收入比 | 暴露纯度 | 备注 | 载体与准入 |
|---|---|---|---|---|---|
| Broadcom | 【事实】AVGO / Nasdaq；财报已核验，见需求 | 【推断】7%–14%【假设】；最新财季估算 | 低【推断】 | 【推断】核心设计、SerDes 与软件认证租；剔除定制加速器和软件。 | 本地 AVGO／Nasdaq，美元；流动性：未核实；准入：已确认（章程可投市场） |
| NVIDIA | 【事实】NVDA / Nasdaq；财报已核验，见需求 | 【推断】9%–14%【假设】；前季网络口径估算 | 低【推断】 | 【推断】NVLink/NVSwitch 与 Spectrum 系统租；剔除 GPU、普通网卡及 InfiniBand。 | 本地 NVDA／Nasdaq，美元；流动性：未核实；准入：已确认（章程可投市场） |
| Marvell | 【事实】MRVL / Nasdaq；产品公告已核验，见供给 | 【推断】3%–10%【假设】；当期组合情景 | 低【推断】 | 【推断】Teralynx、Scale-up 交换；剔除光 DSP、定制算力，尚未证明寡头定价权。 | 本地 MRVL／Nasdaq，美元；流动性：未核实；准入：已确认（章程可投市场） |
| Arista | 【事实】ANET / NYSE；财报已核验，见需求 | 【推断】60%–80%【假设】；全年组合情景 | 高【推断】 | 【推断】整机、EOS 和运维租；AI fabrics 只是其中部分，剔除园区及非相关路由。 | 本地 ANET／NYSE，美元；流动性：未核实；准入：已确认（章程可投市场） |
| Celestica | 【事实】CLS / NYSE、TSX；融资公告已核验，见供给 | 【推断】35%–49%【假设】；年度组合情景 | 中【推断】 | 【推断】平台设计、认证和制造租；不把 CCS 服务器收入计入。 | 本地普通股 CLS／NYSE，美元（另在 TSX 双重上市，非 ADR；本次按 NYSE 载体记录准入）；流动性：未核实；准入：已确认（章程可投市场） |
| 智邦 Accton | 【事实】2345 / 台湾证交所（行情后缀 .TW）；见下列公司简报 | 【推断】55%–75%【假设】；年度组合情景 | 高【推断】 | 【推断】ODM/JDM 及量产认证租；收入集中不等于芯片议价权。 | 本地 2345.TW／台湾，新台币；当前 ADR 载体未核实；流动性：未核实；暂不交易（委托人 2026-10-09 决定；台股仅看 ADR 载体） |

【事实】智邦上市代码与交易所由公司简报核验（来源：https://www.accton.com.tw/wp-content/uploads/2026/05/Asia-AI-Summit-2026-EN.pdf，2026-05-26）；Celestica 双重上市也见融资公告，均非 ADR。
【推断】Broadcom 用已披露 AI/总收入作底，AI 中网络占 25%–35%、其中交换占 50%–70%【假设】；NVIDIA 用前季网络/总收入作底，保留 50%–75%【假设】计入本卡点。均非公司拆分，最新网络利润纯度未核实。
【推断】Arista 假设剔除 20%–40% 园区及非相关业务【假设】；Marvell 尚无交换独立财务口径，采用宽区间并保持低纯度，不能用整个数据中心分部替代。
【事实】Celestica 上年 HPS 收入占集团 41%（来源：https://celestica.gcs-web.com/static-files/1c9e65c5-2da9-4aa8-8028-d94577b5ee6a，2026-02-27），主要增量来自交换项目；【推断】扣除非交换 HPS、加入其他网络代工后形成表中情景。
【事实】智邦上年交换器占收入 35%（来源：https://www.accton.com.tw/shareholder/，2026-07-08），网络应用设备占 62%（同上）；【推断】分别假设其中 70%–90%、50%–70% 属本卡点【假设】，加权得表中区间。
【推断】核心经济租集中在 Broadcom/NVIDIA，整机层以 Arista 的软件黏性最强；Celestica、智邦更多赚设计制造和执行能力回报。各公司本卡点利润占比均未核实，集团利润率不能代替。
【推断】可投性：美股提供芯片与整机暴露；智邦普通台股不自动落入委托人的台股 ADR 权限，仅作产业观察。本次未识别已核验的高纯度 A 股直接替代。

## 技术替代风险
【事实】Google 的 TPU 采用自有芯片互联及可重构光电路交换，已有生产系统，后续架构论文延续该路线（来源：https://arxiv.org/abs/2606.15870，2026-06-14）。【推断】这是绕过通用分组交换 ASIC 的路线；租转向自研互联及光交换，不能外推为所有负载通用替代。
【事实】UALink 联盟规划商业部署窗口为 2026—2027 年（来源：https://ualinkconsortium.org/blog/ualink-roadmap-insights-accelerating-open-scalable-ai-networking-1296/，2026-03-06）；【推断】它绕过专有 NVLink 生态，但仍需交换芯片，首先重分配租而非解除交换需求。
【事实】Astera Labs（ALAB，Nasdaq）预告 Scorpio X-Series 于当年第三季度量产爬坡（来源：https://www.asteralabs.com/news/astera-labs-reports-second-quarter-2026-financial-results/，2026-08-04）。【推断】开放内存语义交换已进入产品兑现窗口；该公告不等于 UALink 已大规模部署。
【事实】Marvell 新交换平台支持开放软件和可编程协议（来源：https://www.marvell.com/company/newsroom/marvell-announces-102-4-tbps-ai-cloud-data-center-switch.html，2026-06-01）；【推断】SONiC/白盒先压品牌整机租，替代芯片通过客户验证后才压芯片租。
【事实】NVIDIA 已公告 Spectrum 支持共封装光学及可插拔方案（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26）。【推断】CPO 绕过部分光模块链路，不绕过交换逻辑；约束会转移到光引擎封装、PCB 与散热。

## 领先指标
【推断】以下为固定抓取口径；周度没有新增披露时保留上次值及观察日期，不把空白记作正常供货。

| 频率 / 指标 | 口径与来源 | 改变判断的信号 |
|---|---|---|
| 每季：交期与订单质量 | 【推断】Arista 法说记录上游芯片周数；从季报取采购承诺、库存、产品递延收入，分别记录环比（来源：https://investors.arista.com/，2026-10-09）。 | 【推断】交期缩短且递延转收入支持缓解；承诺/库存上升而需求指引下调提示重复预订。 |
| 每周：新芯片有效供给 | 【推断】逐产品记公告的送样、量产、具名客户验收状态（来源：https://investors.broadcom.com/，2026-10-09；https://investor.marvell.com/，2026-10-09）。 | 【推断】第二供应商正式商用且客户切换，才下调技术租持久性。 |
| 每季：扩产兑现 | 【推断】Celestica 现金资本支出、PP&E、CCS 利润率与项目投产季度；不以募资代替产能（来源：https://corporate.celestica.com/，2026-10-09）。 | 【推断】扩产兑现而利润率下降，比面积扩张更接近供需反转。 |
| 每周更新月频需求 | 【推断】智邦月收入、同比、滚动季收入；单独记录汇率和非交换业务影响（来源：https://www.accton.com.tw/monthly-merge/，2026-10-09）。 | 【推断】营收放缓须与客户部署和产品组合交叉验证，不能直接判端口量下滑。 |
| 每季：需求与价格 | 【推断】跟踪 Arista AI fabrics 指引/兑现、GAAP 毛利率；NVIDIA 新口径另存，网络旧序列停止外推（来源：https://investor.nvidia.com/，2026-10-09；https://investors.arista.com/，2026-10-09）。 | 【推断】固定配置每单位带宽净售价尚无公开连续数据；毛利变化仅作代理，剔除客户组合。 |
| 每周：替代落地 | 【推断】UALink 更新与供应商具名客户量产公告，记录协议、规模和验收而非联盟成员数（来源：https://ualinkconsortium.org/，2026-10-09）。 | 【推断】跨供应商互操作与正式集群投产共同出现，降低 NVLink 独占判断。 |

| 指标 | 定义与公开读数状态 | 来源 URL 与日期 | 频率 | 面板类别 |
|---|---|---|---|---|
| KV 传输字节与尾延迟 | 【推断｜方法】据候选评估，同任务跨节点 KV 字节与传输尾延迟；按物理拓扑分 Scale-up/out；生产读数未核实 | （来源：https://docs.nvidia.com/dynamo/，2026-10-09） | 月/部署变化 | 固定负载资源成本 |
| 有效链路吞吐 | 【推断｜方法】据候选评估，同任务实际有效 KV 载荷/传输耗时，标记链路范围并分 Scale-up/out；不拿标称速率代替；生产读数未核实 | （来源：https://docs.nvidia.com/dynamo/，2026-10-09） | 月/部署变化 | 固定负载资源成本 |

## 估值与共识对照
【事实】以下为美元口径，行情日期均为美东 2026-10-08 收盘；动态页面访问日期 2026-10-09。TTM PE 为数据商历史口径，Forward PE 为预测口径，不能据两者之比直接推算同口径增长。

| 核心拿租者 | 最新市值 | PE 快照 | 市场隐含假设与我们的判断 |
|---|---|---|---|
| Broadcom | 【事实】1.72 万亿美元（来源：https://stockanalysis.com/stocks/avgo/statistics/，2026-10-09） | 【事实】TTM 45.97 倍（同上）；Forward 20.78 倍（同上） | 【推断】定制算力与网络持续增长；整体估值主要受多业务盈利驱动，不能视为交换 ASIC 单项价格。 |
| NVIDIA | 【事实】5.57 万亿美元（来源：https://stockanalysis.com/stocks/nvda/statistics/，2026-10-09） | 【事实】TTM 29.14 倍（同上）；Forward 19.06 倍（同上） | 【推断】平台利润和生态租延续；倍数较低不代表网络租便宜，必须拆除 GPU 与投资收益影响。 |
| Arista | 【事实】2660.8 亿美元（来源：https://stockanalysis.com/stocks/anet/statistics/，2026-10-09） | 【事实】TTM 66.77 倍（同上）；Forward 45.38 倍（同上） | 【推断】AI 网络份额、软件黏性和高利润持续；高纯度已有溢价，白盒或客户自研会同时冲击增长与倍数。 |

【事实】NVIDIA 最新季度权益投资净收益 78 亿美元（来源：https://www.sec.gov/Archives/edgar/data/1045810/000104581026000073/q2fy27cfocommentary.htm，2026-08-26）；【推断】报告 PE 对可持续经营收益有美化，不能仅凭表中横比判便宜。
【共识】开放以太网会扩大 AI 网络空间、降低客户绑定；该叙事见供应商开放生态产品公告（来源：https://www.marvell.com/company/newsroom/marvell-announces-102-4-tbps-ai-cloud-data-center-switch.html，2026-06-01），不是独立验证的市场份额预测。
【推断】我们的分歧：需求空间扩张不保证每比特利润不降；量产第二来源会先压硬件溢价，已验证的软件与系统租更持久。估值需要用剔除非相关业务后的正常盈利验证，尚未建立可靠分部估值。

## 投资结论
- 论点：【推断】卡点成立在“高带宽、低延迟且可稳定部署”的合格供给；核心芯片生态拿技术租，整机只有软件黏性与独特设计能力能穿越扩产。
- 反证：【推断】客户正式启用替代交换芯片、采购承诺转库存而非收入、同配置价格下行，或自研光电路互联减少交换层数，将削弱论点。
- 阶段含义：【推断】S2 的核心问题是租的持久性及其定价；下游产能释放不自动解除上游技术卡点，高收入纯度也不自动代表高投资回报。
- 待验证：【推断】专属晶圆/封装供给与真实交期，替代芯片验收和净售价，收入及利润拆分，新增面积兑现为合格整机产量的速度。

## 2026-10-15 交换网络与连接器证据复核

### Arista递延收入与采购承诺

【实绩／合同·公司监管一手】Arista（ANET，NYSE）Q1/Q2的10-Q补齐了上游采购承诺及环比基数。下表库存及递延收入单位为百万美元，采购承诺为十亿美元；同列金额不能跨单位直接相加。来源：https://www.sec.gov/Archives/edgar/data/1596532/000159653226000078/anet-20260331.htm，2026-05-06，核验2026-10-15；https://www.sec.gov/Archives/edgar/data/1596532/000159653226000175/anet-20260630.htm，2026-08-05，核验2026-10-15。

| 项目 | 2025年末 | 2026Q1末 | 2026Q2末 | Q2环比 |
|---|---:|---:|---:|---:|
| 库存，百万美元 | 2,247.1 | 2,380.0 | 2,535.3 | +6.53% |
| 递延收入，百万美元 | 5,372.4 | 6,198.7 | 6,865.9 | +10.76% |
| 不可取消采购承诺，十亿美元 | 本批未核 | 8.9 | 9.7 | +8.99% |

- 【口径】采购承诺是Arista对供应商的义务，不是客户订单；Q2其中94亿美元预计一年内收货、3亿美元一年以后，Q1分别76亿和13亿。调整排期须供应商同意；金额包含成品、零件及其他采购，不能等同交换芯片专属采购。来源：https://www.sec.gov/Archives/edgar/data/1596532/000159653226000175/anet-20260630.htm，2026-08-05，核验2026-10-15，附注5；https://www.sec.gov/Archives/edgar/data/1596532/000159653226000078/anet-20260331.htm，2026-05-06，核验2026-10-15，附注5。
- 【口径】68.659亿美元递延收入混合多年售后服务与带验收条款的产品递延，未取得单独产品余额。另列合同负债2.784亿美元，是可取消合同下已收客户预付款，不能与递延收入混称全部为预收现金。其他履约义务13.029亿美元含未开票服务4.278亿和具约束力未来产品8.751亿，也不是已收款。来源：https://www.sec.gov/Archives/edgar/data/1596532/000159653226000175/anet-20260630.htm，2026-08-05，核验2026-10-15，附注3。
- 【推断／反证】库存和采购承诺增加，同时意味着备货与过量采购风险，不能单独证明短缺持续。芯片当前同型号交期、产品递延转收入、客户取消及终端交付仍缺；未满足原指标的缓解或重复预订联合条件，C35-1保持部分读数。

### AI fabrics目标与毛利率口径纠正

- 【指引·公司一手】8月4日Q2材料第16页列全年AI Fabrics收入目标至少35亿美元、总收入指引126亿美元。目标不是已实现AI收入，本批未取得其同口径季度兑现序列。原C35-5引第三方法说日期，改以公司当日原稿为读数依据。来源：https://s21.q4cdn.com/861911615/files/doc_financials/2026/q2/ANET_Earnings_Presentation_Q226.pdf，2026-08-04，核验2026-10-15；发布日佐证：https://www.arista.com/company/news/press-release/24401-pr-20260804，2026-08-04，核验2026-10-15。
- 【实绩】原稿第9页脚注GAAP毛利率由2025Q2的65.2%降至2026Q2的62.9%，同比下降2.3个百分点；非GAAP为65.6%降至63.4%。原稿称超出当季非GAAP毛利率指引与关税退款、客户组合有关，不能把“超指引”写成“同比提高”，也不能在未剔除组合影响时认定产品净价下降。来源同原稿第9页。
- 【分类变更·监管一手】NVIDIA（NVDA，Nasdaq）FY27Q2原10-Q第27页按Data Center（Hyperscale、AI Clouds/Industrial/Enterprise）及Edge Computing列示；脚注称Q1改变平台分类并重述比较期，Q2又将一家公司由ACIE转Hyperscale并重述。旧Networking数字不能与这些客户/市场分类拼接，Compute & Networking分部也不等于纯网络业务。来源：https://investor.nvidia.com/files/doc_financials/2027/NVDA-2027-Q2-10Q-Final-including-exhibits.pdf，发布日期未单列核实，核验2026-10-15，第27页。旧C35-5的FY27Q1网络数字本批不重认。
- 【处置】C35-5由有读数改部分读数：缺AI fabrics实绩及剔除客户组合的毛利率桥；不能据新分类或总收入外推网络收入，也不据此认定需求转弱。

### 交换芯片送样、系列量产与客户验收

- 【送样·公司一手】Broadcom（AVGO，Nasdaq）2025年10月8日Davisson公告正文称出货，但Availability明确限定向早期客户和伙伴送样。原C35-2漏了限定，本批纠正；102.4Tbps为芯片规格，不是客户验收吞吐。来源：https://investors.broadcom.com/news-releases/news-release-details/broadcom-announces-tomahawkr-6-davisson-industrys-first-1024，2025-10-08，核验2026-10-15。
- 【生产披露·公司一手】2026年3月12日公告Tomahawk6系列进入量产出货；没有逐型号说明Davisson CPO的批量客户验收，不把系列级状态下放到所有型号。来源：https://investors.broadcom.com/news-releases/news-release-details/broadcom-now-shipping-worlds-first-1024-tbps-switch-production，2026-03-12，核验2026-10-15。
- 【计划·公司一手】Marvell（MRVL，Nasdaq）6月1日Teralynx T100发布称当季开始送样，不能改写为已规模交付；窗口过去但无后续证据也不证明项目失败。来源：https://www.marvell.com/company/newsroom/marvell-announces-102-4-tbps-ai-cloud-data-center-switch.html，2026-06-01，核验2026-10-15。
- 【架构／演示计划·公司一手】Arista10月7日发布Etherlink SU-144机架级Ethernet架构，列合作方及10月12—15日OCP演示；没有具名客户验收规模。144/1,024 XPU是设计拓扑能力，不是已投产客户数量；ESUN/UEC与UALink属于不同规范，不互相代证。来源：https://www.arista.com/en/company/news/press-release/24818-pr-20261007，2026-10-07，核验2026-10-15。网页抓取头10月8日时间不替代正文公告10月7日。
- 【生产声明／缺口】NVIDIA当前光子产品页有Spectrum-X生产及首批采用者名单，但没有逐客户配置、验收日期和数量；名单不等于所有客户已批量接收。来源：https://www.nvidia.com/en-in/networking/products/silicon-photonics/，发布日期未单列核实，核验2026-10-15。C35-2仍为部分读数。

### 智邦滚动营收与非重叠季度

【实绩／计算·发行人一手】智邦（2345，TWSE）未审计合并月营收以新台币千元列示。9月40,398,562、前九月286,402,145，与交易所10月14日出表的9月申报一致；九个月求和与累计差额为零。交易所及公司入口同源，不计两条独立需求证据。来源：https://www.accton.com.tw/accton-sep-2026-sales-revenue-report/，2026-10-06，核验2026-10-15；https://www.accton.com.tw/monthly-merge/，发布日期未单列核实，核验2026-10-15；https://openapi.twse.com.tw/v1/opendata/t187ap05_L，2026-10-14，核验2026-10-15。

| 三月滚动窗口 | 本年营收，新台币千元 | 上年同窗 | 同比 |
|---|---:|---:|---:|
| 2026年5—7月 | 107,650,030 | 65,813,863 | +63.57% |
| 2026年6—8月 | 119,899,677 | 73,171,485 | +63.86% |
| 2026年7—9月 | 120,743,710 | 72,946,563 | +65.52% |

【计算】另以不重叠季度核对：Q1为70,120,741（同比64.02%）、Q2为95,537,694（57.64%）、Q3为120,743,710（65.52%），单位仍为新台币千元。原始九个月与比较期见本批JSON，季度由月表相加，不冒充经审计季报。滚动窗口相互重叠，不能当作三个独立季度。

【推断／反证】三个滚动同比没有连续两次下降；仅能判定本公司这一项前提，不能据此宣布七条全库触发全部未触发。汇率、非交换业务和产品价格/数量尚未拆分，C35-4仍部分读数。月表网页模板的2024日期不是2026月营收发布日期。

### Celestica扩产现金与资产余额

【实绩·公司一手】Celestica（CLS，NYSE/TSX）2026Q2/H1发布表单位为百万美元；6月末净PP&E为1,026.3，去年末586.0，余额增加440.3不等于现金Capex。来源：https://corporate.celestica.com/news-releases/news-release-details/celestica-announces-second-quarter-2026-financial-results，2026-07-27，核验2026-10-15。

| 现金项目，百万美元 | 2026Q2 | 2026H1 |
|---|---:|---:|
| 经营活动现金净额 | 410.9 | 767.2 |
| PP&E现金购置总额 | 263.8 | 493.3 |
| PP&E处置回收 | 0.0 | 11.1 |
| 净购置现金 | 263.8 | 482.2 |
| 公司自由现金流（经营现金减净购置） | 147.1 | 285.0 |

【计算／边界】H1若扣毛购置而不加处置回收，现金代理为273.9；公司285.0包含11.1处置回收。6月末未付设备购置180.0属于非现金补充信息，不再加进已付Capex。CCS Q2收入3,810、分部利润率8.7%（上年同期8.3%），覆盖混合通信与云业务，不是交换机专属利润率。来源同发布稿财务及现金流表。

【缺口】未拆维护/增长投入，不称正常化所有者收益；未取得逐厂产线的客户资格、合格产出和实际投产季度，不能以PP&E增加代替验收。C35-3保持部分读数，未扩为本轮22家公司完整验收。

### UALink规范与KV传输测量边界

- 【标准发布·标准组织一手】UALink4月7日发布Common2.0、200G DL/PL2.0、Manageability1.0和Chiplet1.0；原文第2页仍称计划推出互操作及合规项目。后续“What's next”网页讨论3.0的400G、光互联等范围规划，不是正式量产或认证名单。来源：https://ualinkconsortium.org/wp-content/uploads/2026/04/UALink-2.0-Specification-PR_FINAL.pdf，2026-04-07，核验2026-10-15，第1—2页；https://ualinkconsortium.org/blog/whats-next-for-ualink-400g-data-rate-optical-interconnects-end-to-end-resiliency-and-richer-management-features-1563/，发布日期未单列核实，核验2026-10-15。没有具名跨供应商集群的协议、规模、验收日期，C35-6保持未取；Ethernet演示不替代UALink验证。
- 【测量定义·软件官方文档】Dynamo固定v1.5.1，TensorRT-LLM后端列KV成功传输计数及每请求字节、延迟秒数、GB/s直方图；事件在decode端获得非零计时后记录。直方图示例值不是实测数据，不将两端事件重复相加。来源：https://docs.nvidia.com/dynamo/v1.5.1/knowledge-base/modular-components/backends/tensor-rt-llm/observability.md，发布日期未单列核实，核验2026-10-15。
- 【实验配方·非实测】Qwen3-32B配方固定两节点16张H200和vLLM；对照8个TP2聚合worker，与6个prefill＋2个decode TP2及KV路由比较，使用固定请求到达时间。该页明确没有数值结果表；负载输入吞吐固定不代表链路实际吞吐。该vLLM配方与TensorRT-LLM指标字段不能默认直接通用。来源：https://docs.nvidia.com/dynamo/v1.5.1/recipes/benchmarks/qwen3-32b-kv-routing.md，发布日期未单列核实，核验2026-10-15。
- 【后续取数定义】同任务至少记录模型/精度、输入输出长度、并发、缓存命中、硬件与互联拓扑、软件版本；分别采集跨节点有效字节、实际传输时间、请求p99及首Token/逐Token延迟。Scale-up与Scale-out分别记录，不能将全端到端延迟当纯链路时间，也不能平均各worker的p99代替总体p99。本次未运行集群测试，没有目标同负载实测序列，C35-7保持未取。

## 变更日志
- 2026-10-09：建档。【事实】核验 40 个数值（不含日期、代码、假设）：交换规格、财报收入、厂房/产线与扩产投入、法说转录交期及采购承诺、最新市值与 PE；上市代码与市场也已核验。专属产能、净售价、利润拆分未核实。
- 【事实】未核实：交换 ASIC 专属产能、整机月产量、最新型号交期与净售价、相关利润占比及替代路线商用规模；上述业务分配比例和缓解时点为【假设】。
- 【事实】种子快照的 NVIDIA 最新总收入与供应承诺可回溯 CFO 原文；但“紧缺至少持续至 2028 年末”未核实（原始出处：../signals/2026-10-09-seed-zhihu-consensus.md，2026-10-09），不外推为交换芯片售罄期限。

- 2026-10-09：据覆盖面复核整改，新增对象属性、供需状态、优势状态、定价与证据状态字段、缓解节点表与载体与准入列；未改阶段与数字。
- 2026-10-09：台湾本地代码准入按委托人决定改为暂不交易，其余不变。
- 2026-10-10：【推断｜方法】据候选评估，补入分离式推理网络拓扑与 KV 传输指标；推理出货与网络总收入分列；阶段、既有数字、顶部字段、拿租者与估值未改。（来源：https://docs.nvidia.com/dynamo/，2026-10-09）
- 2026-10-10：新增阶段历程与下一阶段观察窗（回溯推断，不改阶段与既有数字）；历程 2 行，最早起点 2021Q2；预计下一阶段 维持 S2（长期停留），观察窗 不适用（技术租无解除排期）；S0 未能锚定。
- 2026-10-10：修复拿租者表表头与列数（备注与载体与准入拆回两列），文字内容未改。

- 2026-10-15：补交换网络财报、送样/量产与连接器证据边界；原AI目标有读数及Davisson出货限定已纠正，实测与客户验收缺口保留；不改阶段、评级或准入。
