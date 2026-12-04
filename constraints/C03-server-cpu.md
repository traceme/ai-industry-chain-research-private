# 服务器 CPU

## 摘要（5 行以内，委托人每周只读这里）
- 阶段与一句依据：【推断】S2；配给、提价、长期采购承诺与盈利重估已形成主题。
- 距缓解时间：【推断】【假设】4—5 个季度，窗口为 2027 年下半年；新增供给先追赶需求，再消化积压。
- 拿租者与纯度：【推断】Intel（INTC，美国 Nasdaq）、AMD（AMD，美国 Nasdaq）中；NVIDIA（NVDA，美国 Nasdaq）、Amazon（AMZN，美国 Nasdaq）低。
- 关键分歧（市场 vs 我们）：【推断】Agent 需求增长成立，CPU 配比不能统一外推，涨价租金不能按永久垄断定价。
- 下一个要看的数据：【推断】同款 Xeon／EPYC 的交期、成交溢价，以及季度出货量与产品组合调整后的均价。

| 字段 | 值 |
|---|---|
| 类型 | 【推断】产能短缺；架构、软件兼容与平台认证形成进入壁垒，稀缺性落在可交付的合格处理器。 |
| 阶段 | 【推断】S2；标注日期 2026-10-09。推翻登记表 S1：提价、配给与长期订单已被公开报道，财报确认量价上升；依据见下文。 |
| 对象属性 | 【推断】主：物理短缺——「供给响应与距缓解时间」记录中国部分 Intel／AMD CPU 的等待期、涨价与锁量采购承诺，「机制：为什么卡」的监管披露亦确认服务器需求超过内部供给。 |
| 供需状态 | 【推断】局部紧张；规格：部分 Xeon／EPYC 服务器 CPU，最新同款净价待核；地区：中国客户采访及 Intel 供给披露覆盖范围，全球均值未知；客户：报道所涉服务器采购客户；日期：2026-10-09；依据：「供给响应与距缓解时间」的长交期、锁量与涨价证据不外推为全球所有型号短缺。 |
| 优势状态 | 【推断】稳定；租金来源：短缺、认证；范围：Xeon／EPYC、中国受配额约束采购客户及既有企业软件客户，其他地区未核实；日期：2026-10-09；依据：「需求驱动」的量价改善与「技术替代风险」的软件认证迁移障碍支持既有优势，CPU 独立超额利润仍未核实。 |
| 定价与证据状态 | 未评估 |
| 所属环节 | 【事实】[01 算力芯片](../map/01-算力芯片.md)。 |
| 共识程度 | 【推断】高；行业机构已专门讨论 Agent CPU 配比，厂商法说反复强调短缺，估值已计入持续增长。 |
| 距缓解时间 | 【推断】【假设】4—5 个季度；供需比模型与设备投入依据见「供给响应」。不把新品发布等同产能到位。；明细见缓解节点表 |
| 持久性评分 | 【推断】【假设】3/5；制造与认证限制短期弹性，云厂自研、Arm 商用和软件卸载限制长期租金。 |

## 机制：为什么卡
【推断】约束是平台认证后的 CPU 有效供给，需同时满足单线程性能、内存带宽、可靠性与软件兼容；晶圆、封装、基板任一不足都会妨碍交付。
【事实】Intel 的季度监管文件明确服务器需求超过内部供给，并预计行业配套短缺延续到次年；客户端下半年改善的表述不适用于全部服务器产品。（来源：https://www.sec.gov/Archives/edgar/data/50863/000005086326000157/intc-20260627.htm，2026-07-24）
【推断】主机调度、检索、数据库和 Agent 沙箱不能全部交给 GPU；但内存或基板短缺造成的交期，不应全部归为 CPU 设计公司的经济租。
【推断】S2 而非 S3：已有扩产和高估值，但尚未核实全行业扩产规模与周期估值峰值；也未出现同款价格、交期持续回落的 S4 证据。

## 需求驱动
【共识】TrendForce 预计 Agent 场景 CPU:GPU 从 1:4—1:8（来源：https://insights.trendforce.com/p/agentic-ai-cpu-gpu，2026-04-14）转向 1:1—1:2（同上）；这是部署预测，不是全行业已实现配比。
【事实】Intel 披露第二季度服务器 ASP 同比增加 48%（来源：https://www.sec.gov/Archives/edgar/data/50863/000005086326000157/intc-20260627.htm，2026-07-24），销量增加 9%（同上）；公司称均价提升主要来自高端产品组合，提价贡献次之。
【事实】AMD 季度总收入 115.36 亿美元（来源：https://ir.amd.com/news-events/press-releases/detail/1295/amd-reports-second-quarter-2026-financial-results，2026-08-04），数据中心收入 67.18 亿美元（同上），同比增长 107%（同上）；分部同时包含 CPU、GPU 和网络等产品。
【共识】TrendForce 最新已打开的报告采用全年服务器出货增长 17%（来源：https://www.trendforce.com/presscenter/news/20260730-13158.html，2026-07-30）的预测基准；不能视为已完成全年实绩，更不能等同 CPU 颗数增长。
【推断】需求分解应为服务器台数×插槽数×单颗价值；高核数整合降低插槽需求，Agent 活跃度与 CPU 时间决定增量，云资本开支不能直接转换为 CPU 销量。

### 智能体编排、检索与数据搬运的 CPU 净增量

【推断｜方法】据候选评估，沿用本档按任务核算、配比预测不统一外推的口径：固定模型修订、任务质量、输入输出分布、并发与服务等级，对照 DPU/RDMA 卸载前后的主机核秒、内存占用及工具调用，测 CPU 净增量；不沿用恒定 CPU:GPU 比例。（来源：https://docs.nvidia.com/dynamo/，2026-10-09）
【事实｜方法】据候选评估，Dell（DELL，美国 NYSE）描述 RDMA 路径绕过 CPU 搬运。（来源：https://www.dell.com/en-us/blog/dell-and-nvidia-expand-the-horizons-of-ai-inference/，2026-01-05）
【推断｜方法】据候选评估，智能体编排、检索与工具执行增加 CPU 需求，可与数据面搬运开销下降同时发生；须合并计算任务总核秒，不能仅凭工具调用量推算 CPU 颗数。（来源：https://www.dell.com/en-us/blog/dell-and-nvidia-expand-the-horizons-of-ai-inference/，2026-01-05）
【事实｜方法】据候选评估，vLLM 将 TTFT 定义为请求至首输出时间；TPOT 为首 Token 后平均每输出 Token 耗时，ITL 测流式块间隔，推测解码时不能直接互换；来源日期为候选核验日。（来源：https://docs.vllm.ai/en/stable/cli/bench/serve/，2026-10-09）

## 供给响应与距缓解时间
- 【事实】现有产能代理：Intel 法说称 Intel 18A 晶圆产出环比增加超过 50%（来源：https://www.roic.ai/quote/INTC/transcripts/2026-year/2-quarter，2026-07-23）。这是全节点产出，包含客户端；CPU 专属月投片、良率及月产颗数未核实，不能据此上调服务器供给同样幅度。
- 【指引／2026-10-16更正】Intel 2026年资本投入预计超过200亿美元、2027年显著增加；官方7月23日准备讲稿已取得（来源：https://d1io3yog0oux5.cloudfront.net/_88b01b330621eb4afbd070d5caa4f035/intel/db/887/9266/prepared_remarks/Q2+2026+Prepared+Remarks.pdf）。旧“设备投入同比增长40%”来自问答的全年tooling计划，不能当已实现投入；该问答仍为转录性质。详见下方2026-10-16补核，保留原阶段。
- 【事实】直接关联 Xeon 的爱尔兰扩产投资为 50 亿欧元（来源：https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/intel-invests-5-billion-euro-to-expand-manufacturing-in-europe.html，2026-07-13），当年已启动，利用既有洁净室增装设备；公告未给新增月投片或全部投产日期。
- 【事实】管理层预计服务器供给增量偏向当年第三季度末及第四季度（来源：https://www.roic.ai/quote/INTC/transcripts/2026-year/2-quarter，2026-07-23）；扩产已发生，但尚不足以证明积压清空。
- 【事实】AMD 已发布 EPYC 9006，最高 256 核（来源：https://newsroom.amd.com/news/aai-2026-6th-gen-epyc/，2026-07-23）；该公告未披露专属晶圆配额和月出货，发布不等于供给解除。
- 【事实】交期历史锚：路透报道中国部分 Intel 产品最长 6 个月（来源：https://uk.marketscreener.com/news/intel-amd-notify-customers-in-china-of-lengthy-waits-for-cpus-ce7e5ad8de8bf126，2026-02-06），部分 AMD 产品为 8—10 周（同上）。这是特定地区、型号的采访数据，当前全球均值未核实。
- 【事实】后续价格锚：路透报道中国部分 CPU 年内累计涨幅超过 40%（来源：https://www.investing.com/news/stock-market-news/exclusiveintel-amd-sign-longterm-server-cpu-deals-with-chinese-clients-as-prices-surge-sources-say-4807453?ampMode=1，2026-07-23）。报道依据匿名客户，非厂家统一报价。
- 【事实】上述报道的多数采购承诺覆盖约 1 年（同上），锁量不锁价；两家公司未回应置评。它证明配额竞争，不证明不可取消订单或全球售罄。
- 【推断】【假设】以标注日有效供给指数 100、需求 120 起算；此后供给季度增长 10%、需求增长 5%。差距闭合需 ceil[ln(1.20)/ln(1.10/1.05)]=4 个季度，再留 0—1 个季度消化积压。
- 【推断】【假设】据此缓解窗口为 2027Q3—Q4，距标注日 4—5 个季度；设备扩张和产出爬坡支持方向，增速与缺口是模型参数，未用资本开支金额直接换算产能。
- 【推断】【假设】压力情景：供给、需求都增长 5%/季，缺口不闭合，窗口延至 2028 年以后；验证条件为同款交期低于 8 周、溢价连续 2 季下降。配套内存短缺可令整机继续受限。
- 【共识】种子快照称季度涨价 10—20%：未核实统一执行范围及幅度；原始说法见[未核验共识快照](../signals/2026-10-09-seed-zhihu-consensus.md)。同款采购价、全球专属产能与扩产满产日期仍待验证。

### 缓解节点表

【口径】按下列产品或项目分别记录；已发生不代表整个卡点解除，排期不代表已验收。未取得直接证据的节点记未知。

| 节点 | 状态（已发生 / 排期 / 未知） | 日期或预计 | 主张性质（实绩 / 指引 / 计划 / 合同 / 验收） | 来源 |
|---|---|---|---|---|
| 设备到厂 | 未知 | 未知 | 未知 | 「供给响应与距缓解时间」确认爱尔兰扩产启动、拟增装设备，未提供到厂或验收记录。 |
| 合格量产 | 已发生 | 2026-08-26 披露 Vera Rubin 全面生产；2026-09-30 披露 CoreWeave 已运行客户负载 | 实绩 | 「技术替代风险」；来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26；https://blogs.nvidia.com/blog/coreweave-agentic-ai-vera-rubin/，2026-09-30（均为 NVIDIA 披露，非独立来源；属替代平台，不证明 Xeon／EPYC 缺口解除）。 |
| 客户认证 | 未知 | 未知 | 未知 | 「技术替代风险」未给 Xeon／EPYC 新增产线逐客户认证日期；替代平台运行不等于认证全表。 |
| 同规格交期或价格松动 | 未知 | 未知 | 未知 | 「供给响应与距缓解时间」为历史交期及涨价报道，未取得同款连续松动证据。 |
| 供应商利润兑现 | 未知 | 未知 | 未知 | 「谁拿租」未披露独立 CPU 利润，销量和 ASP 改善不替代利润兑现。 |
| 市场预期变化 | 未知 | 未知 | 未知 | 「估值与共识对照」为集团估值快照及主题描述，无同口径盈利预期修订。 |

### 阶段历程

【说明】阶段起点为回溯推断（标注 2026-10-10），以可溯源的公开事件锚定，不是当时的实时判断；S 标签只表示周期位置。

| 阶段 | 起点 | 终点 | 锚定事件（一句） | 主张性质 | 来源 |
|---|---|---|---|---|---|
| S1 显现 | 2026Q1 | 2026Q2 | 【事实】路透首次报道中国部分 Xeon 配给与交期拉长、部分 EPYC 供给受限，仅锚定所涉地区与型号。 | 实绩 | https://uk.marketscreener.com/news/intel-amd-notify-customers-in-china-of-lengthy-waits-for-cpus-ce7e5ad8de8bf126，2026-02-06 |
| S2 确认 | 2026Q2 | 至今 | 【共识】TrendForce 发布 Agent CPU 配比与短缺主题报告，讨论部分产品提价；【推断】据主题成形回溯确认，不把配比预测视作实绩。 | 共识；预测 | https://insights.trendforce.com/p/agentic-ai-cpu-gpu，2026-04-14 |

### 下一阶段观察窗

| 项目 | 值 |
|---|---|
| 当前阶段 | S2（标注 2026-10-09） |
| 预计下一阶段 | S3 |
| 观察窗 | 未知（现有排期指向供给增量，不能推出全行业扩产公告密集且估值处于周期高位的季度） |
| 触发条件 | 【推断】在位者与新进入者的服务器 CPU 扩产公告密集，并以同口径、正常化盈利或资产估值验证周期高位，联合触发 S3 复核。 |
| 反向路径 | 若新增合格供给进入排期、同规格价格企稳或回落且交期缩短同时出现，则直接启动 S4 复核。 |
| 依据 | 「供给响应」爱尔兰扩产公告未给全部投产日期；顶部距缓解区间用于供给追赶模型，不能作为 S3 排期（来源：https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/intel-invests-5-billion-euro-to-expand-manufacturing-in-europe.html，2026-07-13）。 |
| 主张性质 | 推断（研究观察窗，不是预测，不写概率） |

## 谁拿租
【推断】【假设】纯度按集团收入中服务器 CPU 的直接或归属收入衡量：高为超过 50%，中为 20%—50%，低为低于 20%；云服务与整机的归属额不是独立芯片销售额。

| 公司 | ticker / 市场 | 相关业务占收入比 | 暴露纯度 | 备注 | 载体与准入 |
|---|---|---|---|---|---|
| Intel | 【事实】INTC / 美国 Nasdaq（来源：https://www.sec.gov/Archives/edgar/data/50863/000005086326000157/intc-20260627.htm，2026-07-24） | 【推断】约 33.0%（同上）；服务器口径估算 | 【推断】中 | 【推断】Xeon 直接拿租；集团受代工亏损与资本开支稀释。 | 本地普通股：INTC／美国，币种：美元；流动性：未核实；准入：已确认（章程可投市场）。 |
| AMD | 【事实】AMD / 美国 Nasdaq（来源：https://ir.amd.com/news-events/press-releases/detail/1295/amd-reports-second-quarter-2026-financial-results，2026-08-04） | 【推断】【假设】26%—35% | 【推断】中 | 【推断】EPYC 直接拿租；不能把数据中心分部全算 CPU。 | 本地普通股：AMD／美国，币种：美元；流动性：未核实；准入：已确认（章程可投市场）。 |
| NVIDIA | 【事实】NVDA / 美国 Nasdaq（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26） | 【推断】【假设】1%—4% | 【推断】低 | 【推断】Grace／Vera 吸收主机价值，主要租金仍在加速平台。 | 本地普通股：NVDA／美国，币种：美元；流动性：未核实；准入：已确认（章程可投市场）。 |
| Amazon / AWS | 【事实】AMZN / 美国 Nasdaq（来源：https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Second-Quarter-Results/default.aspx?mode=light，2026-07-30） | 【推断】【假设】归属服务收入 2%—4% | 【推断】低 | 【推断】Graviton 通过云服务留存成本优势；不是外售 CPU 涨价受益者。 | 本地普通股：AMZN／美国，币种：美元；流动性：未核实；准入：已确认（章程可投市场）。 |
| Arm | ARM／Nasdaq ADS（美国存托股） | 【事实｜实绩】FY26 合并收入 49.2 亿美元，AGI CPU 未产生重大收入影响，专属收入占比未披露（来源：https://www.sec.gov/Archives/edgar/data/1973239/000197323926000097/arm-20260331.htm，2026-05-26，独立） | 【推断】低（AGI CPU 自有芯片口径） | AGI CPU 自有芯片，产能锁定型新供给，与 C69 授权版税性质不同。【推断】晶圆、封装采购承诺及库存风险来自芯片销售模式；锁产与客户兑现仍需逐笔验证。 | 载体：ADS ARM／Nasdaq；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |

【推断】收入暴露采用各公司最近已披露季度：Intel、AMD、Amazon 为自然年第二季度，NVIDIA 为截至七月的财季；均非全年收入预测。
【事实】Intel DCAI 收入为 62.62 亿美元（来源：https://www.sec.gov/Archives/edgar/data/50863/000005086326000157/intc-20260627.htm，2026-07-24），其中其他 DCAI 收入为 9.51 亿美元（同上）；相减得到服务器口径收入。
【事实】Intel 集团季度收入约 161 亿美元（来源：https://www.intc.com/news-events/press-releases/detail/1776/intel-reports-second-quarter-2026-financial-results，2026-07-23）；【推断】表中比例以扣除其他 DCAI 后的收入除集团收入，非披露的 CPU 分部。
【推断】【假设】AMD 按 EPYC 占数据中心收入 45%—60%，乘以上文已核验的分部／集团收入比例得到区间；CPU 单独收入及利润未披露，分配假设尚未实证。
【事实】NVIDIA 季度总收入为 962.21 亿美元（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26）；CPU 收入未单列。【推断】【假设】表中按集团收入分配 CPU 价值，不把整机收入都算 CPU。
【事实】Amazon 集团收入为 2006 亿美元（来源：https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Second-Quarter-Results/default.aspx?mode=light，2026-07-30），AWS 收入为 422 亿美元（同上）。
【推断】【假设】Amazon 按 Graviton 归属服务占 AWS 收入 10%—20%建模，乘以上述分部占比并取整；这是暴露敏感性范围，不是公开披露的收入拆分。
【推断】这些公司均非服务器 CPU 高纯度标的；相关利润不能直接按收入份额分摊。A 股整机或分销代理缺少芯片定价权，不能替代直接拿租者。

## 技术替代风险
【事实｜计划】Arm 自有商用 AGI CPU 已发布；20-F 将其与传统授权业务分开，并预计进入生产（来源：https://www.sec.gov/Archives/edgar/data/1973239/000197323926000097/arm-20260331.htm，2026-05-26，独立）。【推断】这是 x86 外购服务器 CPU 的新增替代方；实际商业交付、软件迁移和客户验收仍待验证，不能以发布或锁产计划推定新增合格供给已兑现。
【事实】NVIDIA 的 Grace 机架参考配置含 36 颗 CPU（来源：https://developer.nvidia.com/blog/powering-ai-factories-with-nvidia-enterprise-reference-architectures/，2026-04-29）与 72 颗 GPU（同上）；已提供不同于种子快照的配比实例。
【事实】NVIDIA 宣布 Vera Rubin 已全面生产（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26）；CoreWeave 已接收生产机架并运行客户负载，独立 Vera CPU 服务仍列为将提供。（来源：https://blogs.nvidia.com/blog/coreweave-agentic-ai-vera-rubin/，2026-09-30）
【事实】AWS 已将 Graviton5 实例商用，单颗 192 核（来源：https://www.aboutamazon.com/news/aws/aws-graviton-5-cpu-amazon-ec2，2026-06-10），Graviton 全系列客户超过 12 万（同上）；客户数不等于装机份额。
【推断】Arm 云实例、Grace／Vera 直接绕过 x86 外购 CPU；仍依赖晶圆、封装和内存，只会迁移制造卡点。已有二进制与商业软件认证会拖慢企业迁移。
【事实】AWS Nitro 将虚拟化、存储、网络功能卸载至专用硬件（来源：https://www.aboutamazon.com/news/aws/aws-graviton-5-cpu-amazon-ec2，2026-06-10）。【推断】DPU／SmartNIC、异步批处理和更高核数 CPU 降低每次任务的主机占用，能部分绕过总量瓶颈。

## 领先指标
【推断】以下是采集规范；阈值是研究触发器，不代表已观测事实。必须保留地区、型号、数量档、渠道、报价时间和缺失值。
- 【推断】每周：固定追踪 Xeon 8592+、EPYC 9654／9755；按同一中国和美国渠道记录承诺交付周数、中位数与最高值、现货价／同款历史价；缺货和未报价分列，不把整机交期算作 CPU 交期。
- 【事实】渠道可读入口含 Fusion Worldwide 的 Genoa／Turin 供货观察（来源：https://info.fusionww.com/blog/amd-server-cpu-availability-tightens-for-2026-planning?hs_amp=true，2026-02-02）；【推断】每周检查新稿，卖方渠道观点需与其他渠道交叉，旧稿不得滚动当新数据。
- 【推断】每季：从 Intel 10-Q 的服务器 ASP、volume 同比及产品组合说明拆量价，配合 DCAI 利润率；从 AMD 财报抓数据中心收入及 EPYC 独立描述，不以 GPU 增长代替 CPU 增长。
- 【事实】季度采集入口：Intel 财报与法说。（来源：https://www.intc.com/financial-info/financial-results，2026-10-09）
- 【事实】季度采集入口：AMD 财报与法说。（来源：https://ir.amd.com/financial-information/financial-results，2026-10-09）
- 【推断】每季：抓 Intel 设备投入、节点产出、Xeon 交付增量及爱尔兰设备验收；更新供需模型中的有效供给增长率。AMD 晶圆配额未披露时留空，不用总 Capex 代替。
- 【推断】每周：检查 AWS 新实例区域、Vera 独立服务可用性；每季记录 Graviton 客户数与迁移案例、CPU 的工作负载性能／美元；分别统计商用、预览和厂商测试。
- 【推断】每季：采购 Mercury x86 服务器颗数／收入份额原表，和各公司口径对齐；最新原表未核实，本档案不采纳媒体转述份额。份额指标仅反映 x86，不能代表全部 Arm 自研替代。
- 【推断】【假设】若同款交期连续 8 周缩短且溢价下降，启动 S4 复核；若 CPU 单位供给连续 2 季跑赢工作负载需求而库存上升，下调持久性。每周同步更新下节估值快照。

| 指标 | 定义与公开读数状态 | 来源 URL 与日期 | 频率 | 面板类别 |
|---|---|---|---|---|
| 共用 TTFT | 【推断｜方法】据候选评估，请求发出至首输出，含排队；记录中位及尾延迟；统一生产读数未核实 | （来源：https://docs.vllm.ai/en/stable/cli/bench/serve/，2026-10-09） | 引擎更新/周 | 固定负载资源成本 |
| 并发与批大小 | 【推断｜方法】据候选评估，分别记活跃请求、排队、到达率和调度 Token 批量；持续批处理下并发不等于批大小 | （来源：https://docs.sglang.io/docs/developer_guide/bench_serving，2026-10-09） | 引擎更新/周 | 可收费算力与实际利用率 |
| 主机核秒 | 【推断｜方法】据候选评估，同任务比较卸载前后核秒、内存占用与工具调用；生产值未核实 | （来源：https://docs.nvidia.com/dynamo/，2026-10-09） | 月/平台更新 | 固定负载资源成本 |
| 每成功任务成本 | 【推断｜方法】据候选评估，全链路含失败重试成本/成功任务；含检索、工具、缓存、存储、CPU/网络及空闲摊销，API 与自建分账；公开可比生产值未核实 | （来源：https://mlcommons.org/2026/09/mlperf-inference-v6-1-results/，2026-10-09） | 月/季度 | 固定负载资源成本 |

## 估值与共识对照
【事实】快照对应美国市场 2026-10-08 收盘，动态页面访问日为 2026-10-09；市值为美元，倍数为集团口径。Forward PE 沿用数据商预测口径，不与 GAAP TTM 当作同一盈利序列。

| 公司 | 最新市值 | PE 或 EV/EBITDA | 市场隐含假设与我们的分歧 |
|---|---|---|---|
| Intel | 【事实】5626.5 亿美元（来源：https://stockanalysis.com/stocks/intc/statistics/，2026-10-09） | 【事实】EV/EBITDA TTM 34.63 倍（同上）；预期 PE 63.42 倍（同上）；GAAP TTM PE 不适用 | 【推断】需 CPU 盈利持续扩张与代工改善共同兑现；短缺解除后须重算正常利润。 |
| AMD | 【事实】1.01 万亿美元（来源：https://stockanalysis.com/stocks/amd/statistics/，2026-10-09） | 【事实】PE TTM 158.42 倍（同上）；预期 PE 55.89 倍（同上） | 【推断】需 EPYC 份额提升与 Instinct 放量；单靠 CPU 涨价不足以支撑整家公司预期。 |
| NVIDIA | 【事实】5.57 万亿美元（来源：https://stockanalysis.com/stocks/nvda/statistics/，2026-10-09） | 【事实】PE TTM 29.14 倍（同上）；预期 PE 19.06 倍（同上） | 【推断】市场计入整个平台盈利增长；较低倍数并不意味着 CPU 租金低估，CPU 归属价值很小。 |

【共识】市场主题是 Agent 将 CPU 由配套部件升级为增量计算中心；TrendForce 已给出配比迁移预测。（来源：https://insights.trendforce.com/p/agentic-ai-cpu-gpu，2026-04-14）
【推断】表中隐含假设是估值解释，不是可唯一反解的市场预期；缺乏独立 CPU 利润和正常化资本开支，不能给出 CPU 业务的可验证内在价值或安全边际。
【推断】核心分歧在持续时间：软件兼容保护客户黏性，制造扩产和自研仍能稀释短缺溢价；应对正常化利润估值，不能把产品组合升级全算作提价。

## 投资结论
- 论点：【推断】服务器 CPU 短缺已确认，主要直接租金落在 Xeon 与 EPYC；投资映射应区分 CPU 收入、GPU 平台收入和云服务成本优势。
- 反证：【推断】同款价格和交期回落、高核数整合减少插槽、Arm 迁移扩大或机房部署受电力限制；任何一项都能削弱收入增速向持久经济租的转换。
- 阶段含义：【推断】S2 已跨过早期识别，不能沿用登记表 S1 的信息优势假设；扩产公告与高估值要求持续复核 S3，产出增加尚不等同 S4 的租金压缩。
- 待验证：【推断】全球同款净价、服务器专属月产能与积压订单、AMD 独立 CPU 收入和利润、Arm 单位出货、扩产验收；更新这些数据后重算缓解窗口与纯度。

## 2026-10-16 CPU量价与部署补核

### 服务器ASP：产品组合与同款净价分开

【事实／监管财报·一手】[Intel Q2 10-Q（2026-07-24）](https://www.sec.gov/Archives/edgar/data/50863/000005086326000157/intc-20260627.htm)列，截至6月27日季度，服务器ASP同比+48%、销量+9%；公司说明均价增长主要来自高端产品组合，需求驱动的调价贡献较小且部分用于抵消投入成本。DCAI收入6,262百万美元、分部经营利润2,474百万美元，利润率披露为40%，按表内金额复算39.5081%。H1累计11,314/4,016减Q2得到Q1收入5,052、利润1,542、利润率30.5226%；2025Q2比较期为3,939/633、16.0701%。三个比较期并非三个连续季度。

DCAI含CPU、加速器、NIC、IPU和ASIC；Other DCAI当季951百万美元。分部口径含内部交易，不能把DCAI利润率称为独立Xeon净利润率，也不能将ASP+48%全当同规格提价。[AMD Q2公告（2026-08-04）](https://ir.amd.com/news-events/press-releases/detail/1295/amd-reports-second-quarter-2026-financial-results)的Data Center收入6,718百万美元、分部经营利润2,103百万美元，复算31.3040%；Q1为5,775/1,599、27.6883%，2025Q2为3,240/−155、−4.7840%。官方增长归因同时包括EPYC和Instinct，未提供独立EPYC收入与利润。2025Q2还含MI308出口限制相关800百万美元库存及相关费用，比较期亏损不直接证明CPU租金跃升；不自行剔除全部费用生成EPYC调整利润。

C03-2保持有读数仅针对既定分部/量价代理与独立CPU描述边界，未表示CPU净利润已取得；仍需同型号净价、配给和客户回款。两份财报是各自发行人一手披露，不互相证明对方ASP或利润。

### 设备投入40%：全年计划不能记成已实现

【事实／原始讲稿·一手】[Intel 7月23日Q2准备讲稿第4—5页](https://d1io3yog0oux5.cloudfront.net/_88b01b330621eb4afbd070d5caa4f035/intel/db/887/9266/prepared_remarks/Q2+2026+Prepared+Remarks.pdf)已取得原PDF并目视核对。18A产出环比增长超过50%、高于内部目标约25%；同期发布首款18A服务器产品Xeon 6+（Clearwater Forest）。全节点产出含客户端产品，发布也不等于服务器专属合格月产量或客户验收。

【指引】讲稿称2026年资本投入预计超过200亿美元、2027年显著高于2026年。旧引用[同场第三方问答转录](https://www.roic.ai/quote/INTC/transcripts/2026-year/2-quarter)所述tooling同比增加40%，原句为“will increase”，是2026年相对2025年的全年计划；本次未取得对应官方完整问答，保留转述性质。此前“设备投入同比增长40%”未注明未来计划，本批更正，不将其当Q2实绩。

10-Q的H1现金流表列购建固定资产现金6,192百万美元，上年8,733百万；另有融资活动中的延付资本支出1,423百万美元，与全年tooling计划口径不同，不能用一项证明另一项已经兑现。爱尔兰SCIP 4月8日以142亿美元收回49%权益是所有权与现金交易，不是设备验收；AMD晶圆配额与Xeon专属新增产出仍未披露。C03-3由有读数改部分，保留已有18A节点代理，撤销对完整设备/验收口径的暗示。

### Graviton5商用区域与独立Vera服务

【事实／公司商用公告·一手】AWS于[2026-06-10](https://aws.amazon.com/about-aws/whats-new/2026/06/ec2-m9g-m9gd-instances-graviton5-processors-available/)宣布M9g/M9gd在US East（N. Virginia、Ohio）、US West（Oregon）、Europe（Frankfurt）商用；[9月3日](https://aws.amazon.com/about-aws/whats-new/2026/09/ec2-m9g-m9gd-four-regions/)增加Europe（Ireland）及Asia Pacific（Singapore、Sydney、Tokyo）。两份公告合计覆盖八个具名区域，是截至各公告的可用区域集合，不是10月全部区域或实际利用率。[Graviton5介绍](https://www.aboutamazon.com/news/aws/aws-graviton-5-cpu-amazon-ec2)的192核/颗是规格；超过12万客户涵盖Graviton全系列，不作为Graviton5出货量或迁移完成数。厂商“最高”性能提升不当固定区域同任务性能/美元实绩。

NVIDIA的[3月16日](https://nvidianews.nvidia.com/news/nvidia-launches-vera-cpu-purpose-built-for-agentic-ai)和[5月31日Vera公告](https://nvidianews.nvidia.com/news/nvidia-unveils-vera-the-cpu-for-agents)分别包含下半年、秋季合作伙伴供货计划；[9月30日CoreWeave报道](https://blogs.nvidia.com/blog/coreweave-agentic-ai-vera-rubin/)确认Vera Rubin NVL72生产机架和客户负载，但独立Vera CPU仍写将提供。平台主机CPU随GPU机架交付不能证明独立CPU云实例已经普遍商用。未取得同区域独立Vera实例SKU、价格、客户迁移及SLA配对，C03-4维持部分，不以合作伙伴名单填补。

## 2026-10-16 估值与盈利口径补核

【事实／数据商快照】本批23个上市载体页面均标示10月15日报价，访问为2026年10月16日；来源为Stock Analysis公开页面的转述数据，同一供应商的不同页面不算独立证据。美股“收盘价”与其后盘后时间同时存在，市值/倍数更新时钟未明确，因此只称页面展示值，不声称所有字段锁定收盘。欧亚市场按页面当地时钟原样记录（包括CET标签），不是同一UTC时点。B为十亿、T为万亿、M为百万、K为千；每行按自己的币种，不直接比较市值大小。

【口径】TTM为过去十二个月；财务截止期来自同站财务表，不等于行情日。展示forward PE分母未与公开FY预测EPS勾稽，不能直接命名为FY2026或未来十二个月。下表另用明确财年的调整后预测EPS计算“报价÷FY EPS”，与展示forward PE分别保留；预测并非实绩，低预测倍数不证明便宜。完整EV、正常化自由现金流及产品级经济租未通过验收。

### C03-6 行情与盈利口径

| 公司／载体 | 币种；报价 | 页面市值／EV | 展示TTM／forward PE | 财务表TTM截至 | 报价时间（原标签） |
|---|---|---|---|---|---|
| [英特尔 INTC](https://stockanalysis.com/stocks/intc/statistics/) | USD；95.37 | 501.23B／521.79B | n/a／57.89 | [Jun 27, 2026](https://stockanalysis.com/stocks/intc/financials/) | At close: Oct 15, 2026, 4:00 PM EDT；Oct 15, 2026, 4:24 PM EDT |
| [AMD AMD](https://stockanalysis.com/stocks/amd/statistics/) | USD；562.23 | 918.32B／909.48B | 145.70／51.32 | [Jun 27, 2026](https://stockanalysis.com/stocks/amd/financials/) | At close: Oct 15, 2026, 4:00 PM EDT；Oct 15, 2026, 4:22 PM EDT |

| 载体／预测来源 | 预测EPS币种 | 财年及EPS（页面值） | 报价÷对应FY EPS（计算） |
|---|---|---|---|
| [INTC](https://stockanalysis.com/stocks/intc/forecast/) | USD | FY2026：1.53；FY2027：2.10 | 62.33／45.41 |
| [AMD](https://stockanalysis.com/stocks/amd/forecast/) | USD | FY2026：7.59；FY2027：15.76 | 74.08／35.67 |

【限制／下一次验证】Intel财务表TTM净利润为-11,289百万美元，历史PE不适用；正数预测EPS与亏损TTM不是同一分母。CPU量价及扩产实际边界见第三十五批，预测修订未齐，不据股价或倍数单独改阶段。 全部仅为当前快照；未取得两次同口径预测EPS，预测修订保持未知。


## 变更日志
- 2026-10-09：建档。【事实】核验来源数字共 36 项（含公开预测，不含日期、代际、推算值及自设假设）：量价、收入、交期、扩产、节点产出、配置、估值；代码与市场已核验。未核实关键数字：CPU 专属月产能、全球同款涨价及 CPU 独立利润。
- 【事实】未核实：全球统一涨价、当前全球平均交期、CPU 专属月产能／满产日期、最新 Mercury 原表与独立 CPU 利润；Intel 原始讲稿未能下载，产出及设备增幅采用法说转录。暴露分配及缓解模型均标【假设】。
- 【推断】阶段由登记假设 S1 调整为 S2；配给、涨价、长期采购承诺及财报确认是依据。种子配比保留为场景共识，种子涨价幅度保留为未核实线索。

- 2026-10-09：据覆盖面复核整改，新增对象属性、供需状态、优势状态、定价与证据状态字段、缓解节点表与载体与准入列；未改阶段与数字。保留正文既有 S2 与登记 S1 的差异，本次未调整。
- 2026-10-10：【推断｜方法】据候选评估，补入智能体 CPU 净增量及固定负载指标；沿用任务口径，不外推配比；阶段、既有数字、顶部字段、拿租者与估值未改。（来源：https://docs.nvidia.com/dynamo/，2026-10-09）
- 2026-10-10：新增阶段历程与下一阶段观察窗（回溯推断，不改阶段与既有数字）；历程 2 行，最早起点 2026Q1；预计下一阶段 S3，观察窗 未知（缺少扩产共识与周期高估值的排期依据）；S0 未能锚定。
- 2026-10-10：R5 拿租者表新增 Arm（低纯度自有 CPU 新供给）及四段载体；补 x86 替代观察，核验 FY26 收入与业务边界；阶段与供需不变。

- 2026-10-16：补分部利润与Arm具名商用区域，取得Intel原始讲稿并更正设备投入40%为全年计划；节点产出与Xeon验收分开，未改阶段、评分、准入与估值方向。

- 2026-10-16：第三十八批补行情、盈利截止期与明确财年预测；ADS/数据商差异保留，单次快照不当修订序列。阶段、评级、供需、准入及估值方向不变。
