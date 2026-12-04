# GPU 与 CUDA 生态

## 摘要（5 行以内，委托人每周只读这里）
- 阶段与一句依据：【推断】S2 长期停留；供给仍受限，扩产尚未消除软件迁移成本。
- 距缓解时间：【推断】硬件全面缓解窗口为未来 6—10 个季度【假设】；CUDA 租金持续超过 12 个季度【假设】。
- 拿租者与纯度：【推断】NVIDIA（NVDA，美国 Nasdaq）高；AMD（AMD，美国 Nasdaq）中；Broadcom（AVGO，美国 Nasdaq）低、承接替代路线租金。
- 关键分歧（市场 vs 我们）：【推断】市场以持续缺货解释租金；我们把硬件交付改善与 CUDA 定价权分开判断。
- 下一个要看的数据：【推断】优先看 NVIDIA 毛利率、回款与库存，以及 AMD 大客户实际投产，而非扩产公告数量。

| 字段 | 值 |
|---|---|
| 类型 | 【推断】技术垄断为主，叠加产能短缺；CUDA 迁移成本、系统协同和上游配额共同形成租金。 |
| 阶段 | 【推断】S2 长期停留；标注日期 2026-10-09。保留登记假设：需求与高毛利确认租金，供给约束仍在；扩产密集已出现，但同口径周期估值高位尚未证实，暂不足以改标 S3。 |
| 对象属性 | 【推断】主：技术-生态收费权——「机制：为什么卡」将 CUDA 工具库、系统协同与运维迁移成本联系到已披露的高毛利，支持平台收费权判断；次：物理短缺——「供给响应与距缓解时间」记录历史制造长交期及管理层供给瓶颈指引，当前分规格缺口仍待验证。 |
| 供需状态 | 【推断】局部紧张；规格：数据中心 GPU／系统，Rubin 分型号交期未核实；地区：全球供应链，区域差异未知；客户：NVIDIA 数据中心客户，非全部加速器市场；日期：2026-10-09；依据：「供给响应与距缓解时间」的管理层瓶颈指引支持受限判断，但历史制造交期不代表当前客户交期。 |
| 优势状态 | 【推断】稳定；租金来源：生态、认证；范围：CUDA 配套 GPU／系统、全球数据中心客户，客户级迁移成本未核实；日期：2026-10-09；依据：「机制：为什么卡」的系统切换成本与高毛利支持收费权仍在，「技术替代风险」的自研部署限制外推。 |
| 定价与证据状态 | 未评估 |
| 所属环节 | 【事实】[01-算力芯片](../map/01-算力芯片.md)，对应其中“数据中心 GPU 与软件生态”。 |
| 共识程度 | 【推断】高；财报已把加速计算列为核心增长来源，法说会明确讨论长期供给瓶颈。扩产密集构成 S3 警讯，但不足以单独判定共识顶。 |
| 距缓解时间 | 【推断】硬件局部缓解在 2027 年【假设】，全面缓解在 2028H1—2029Q1、距今约 6—10 季【假设】；生态解除无已验证日期。推算见供给节。；明细见缓解节点表 |
| 持久性评分 | 【推断】4/5【假设】；软件与系统迁移成本支持持久性，客户自研芯片、ROCm 和推理专用架构削弱不可替代性。 |

## 机制：为什么卡
【事实】NVIDIA 财报把 CUDA-X 库、网络、整机架与 GPU 作为共同产品体系披露，Rubin 已开始量产爬坡（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26）。
【推断】客户购买的是在目标模型上可稳定运行的集群；算子优化、调试工具、通信库与运维经验形成切换成本。CUDA 的收益主要包含在芯片和系统售价中，不能按独立软件收入衡量。
【事实】NVIDIA 当季 GAAP 毛利率为 75.0%（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26）。
【推断】高毛利支持超额租金存在，但无法拆出软件壁垒和短缺溢价各自贡献。反向压力来自自研替代、客户投资回报不足、上游成本吞噬毛利。
【推断】能力圈覆盖公开财报和供应链排期；客户级迁移成本、真实利用率与模型路线属于待验证边界。GPU 到货后，约束会向 HBM、封装、互联及电力迁移。

## 需求驱动
【事实】NVIDIA FY27Q2 收入 962.21 亿美元（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26），同比增长 106%（同上）。
【事实】同期数据中心收入约 890 亿美元（同上），同比增长 117%（同上）。【推断】训练、推理和代理工作负载共同拉动需求，不能由收入增速反推 GPU 数量增速。
【事实】AP 引述 Amazon（AMZN，美国 Nasdaq）法说会：自然年资本开支上调至 2,200 亿美元（来源：https://apnews.com/article/amazon-second-quarter-earnings-cloud-b4ce02b4666a35b8975823c5c22072ee，2026-07-30）。
【推断】资本开支还含建筑、存储、自研芯片与非云业务，不能全部计为 GPU 需求；四大云资本开支合计尚未完成同口径核验，不作为预测输入。

### 客户资本支持与净收费权

【口径】与档案既有口径无冲突；资本支持只补需求质量，不改变阶段或平台收费权判断。以下「据候选评估」保留原 URL 与日期；发行人披露证明安排存在，不构成独立客户付款验证。公告日、报告期末与候选核验日分别识别。

【推断】【实绩／会计政策口径】需求证据分为：无已知资本支持的外部客户／存在资本或采购支持但非会计关联方／会计关联方／无法分类。资本支持与会计关联分别标记；有投资不自动归入会计关联方，关联性质未核实则列无法分类。
公开财报暂不足以计算四层完整金额；各层同群客户数、净收入、实收与留存均未核实，不能把总收入默认归为无已知资本支持的外部客户（来源：https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4，2026-07-29；据候选评估）。

- 【事实】【计划；据候选评估】NVIDIA 与 OpenAI（非上市）意向部署 10GW（来源：http://nvidianews.nvidia.com/news/openai-and-nvidia-announce-strategic-partnership-to-deploy-10gw-of-nvidia-systems，2025-09-22），分期投资最高 1,000 亿美元（同上）。【推断】这是意向上限，不是已实缴资本、可提款资金或验收需求。
- 【事实】【融资公告；据候选评估】OpenAI 公布融资 1,100 亿美元（来源：https://openai.com/index/scaling-ai-for-everyone/，2026-02-27），其中 NVIDIA 300 亿美元（同上）、Amazon 500 亿美元（同上）、SoftBank（9984，东京证券交易所）300 亿美元（同上）。【推断】NVIDIA 本轮金额不得与原意向上限相加；逐笔实缴及采购用途未核实。
- 【事实】【合同；据候选评估】AMD 向 OpenAI 授予最高 1.6 亿股（来源：https://ir.amd.com/financial-information/sec-filings/content/0001193125-25-230895/d28189d8k.htm，2025-10-06）的分期认股权证，每股行权价 0.01 美元（同上）；归属与采购部署里程碑等条件挂钩。【推断】权证是客户激励，不是独立终端付款证明。
- 【事实】【会计政策；据候选评估，本次复核】AMD 报告期末为 2025-09-27（来源：https://ir.amd.com/financial-information/sec-filings/content/0000002488-25-000166/amd-20250927.htm，2026-10-09）的 10-Q 披露，授予日公允价值将在对应销售确认时计为收入减项；引用日期沿用候选核验日，不是季报发布日期。
  【推断】研究采购净价须含此类非现金客户激励，并配对销售期间；不能用权证股数乘行权价代替激励价值，实际冲减额未核实（同上）。
- 【事实】【合同；据候选评估】CoreWeave（CRWV，Nasdaq）与 NVIDIA 的剩余未售容量安排初始价值为 63 亿美元（来源：https://www.sec.gov/Archives/edgar/data/1769628/000176962825000047/crwv-20250909.htm，2025-09-15），持续至 2032-04-13（同上），附服务交付及终止条件。【推断】单列 NVIDIA 的容量购买者角色，不将兜底容量等同独立终端需求。
- 【事实】【融资公告；据候选评估】NVIDIA 对 CoreWeave 投资 20 亿美元（来源：https://nvidianews.nvidia.com/news/nvidia-and-coreweave-strengthen-collaboration-to-accelerate-buildout-of-ai-factories，2026-01-26）。【推断】单列股东角色；股权投资不是 CoreWeave 销售收入，也不与容量购买合同合并为独立需求。
- 【事实】【计划；据候选评估】NVIDIA 与 CoreWeave 合作公告涉及 NVIDIA 系统的部署（来源：https://nvidianews.nvidia.com/news/nvidia-and-coreweave-strengthen-collaboration-to-accelerate-buildout-of-ai-factories，2026-01-26）。【推断】另列设备供应商角色，与股东、容量购买者形成交易分边；供应采购净额、最终付款穿透及会计关联性质未核实。
- 【事实】【合同；据候选评估，本次复核】Microsoft（MSFT，Nasdaq）不再向 OpenAI 支付收入分成，OpenAI 向 Microsoft 的分成延续至 2030 年（来源：https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/，2026-04-27），比例维持但设总上限。分成率数值及上限金额未核实。【推断】净收入桥须采用新分成关系。
- 【事实】【实绩；据候选评估】Microsoft 披露云收入的前沿模型实验室内外来源（来源：https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4，2026-07-29）。【推断】实验室之外不等于已排除资本支持或会计关联；这一披露不能直接填满付费分层。

【推断】【合同／融资公告的解释边界；据候选评估】融资与资本关系证明安排存在，不证明客户切换成本、复购或资本回报；产品净价、复购、切换成本证据另取（来源：https://openai.com/index/scaling-ai-for-everyone/，2026-02-27）。【共识】本段不新增市场共识读数，不把发行人合作叙事当独立需求共识。

## 供给响应与距缓解时间
- 【事实】NVIDIA 供应与产能承诺由上季 1,190 亿美元（来源：https://investor.nvidia.com/files/doc_financials/2027/NVDA-2027-Q2-10Q-Final-including-exhibits.pdf，2026-08-27）增至 2,790 亿美元（同上）。
- 【推断】上述承诺主要覆盖存储和制造设施，是采购义务而非销售积压订单；部分允许调整，金额不能换算成 GPU 颗数或售罄期限。
- 【事实】NVIDIA 曾披露部分供应制造交期超过 12 个月（来源：https://www.sec.gov/Archives/edgar/data/1045810/000104581026000052/nvda-20260426.htm，2026-05-20）；这是历史与风险披露，不是当前客户下单至交货报价。
- 【事实】管理层预计供给瓶颈至少延续至 FY2028 末（来源：https://investor.nvidia.com/files/content_files/TRANSCRIPT_-NVIDIA-Corp-NVDA-US-Q2-2027-Earnings-Call-26-August-2026-5_00-PM-ET.pdf，2026-08-26）。
- 【推断】按 NVIDIA 财年换算，该期限约为自然年 2028 年初；种子材料的“自然年 2028 年末”误读了财年。已核实的是管理层预测，不是届时缺口的事实。
- 【事实】产能公开基准：Epoch 汇总的 CoWoS 年末月产能区间为 2025 年 6.5—7.5 万片（来源：https://epoch.ai/data/ai-chip-components-documentation/methodology，2026-10-09），2026 年预测 9—11 万片（同上）；该动态模型明确说明台积电未直接披露绝对产能。
- 【推断】沿用上述端点线性插值，季末现有产能代理值约 8.4—10.1 万片/月【假设】，对应 2026Q3【假设】；这是模型值，非实测产能，也不等于合格 GPU 产出。
- 【事实】TrendForce 研究团队预计台积电 CoWoS 到 2027 年扩产超过 60%（来源：https://www.trendforce.com/presscenter/news/20260430-13028.html，2026-04-30），并预计封装紧缺开始缓和；这是机构预测，非完工确认。
- 【共识】另有 CoWoS 月产能 12—14 万片的年内预测（来源：https://www.trendforce.com/news/2026/06/15/news-tsmc-cowos-supply-demand-gap-reportedly-seen-narrowing-from-20-to-10-by-end-2026-as-capacity-expands/，2026-06-15）；原页转引《经济日报》，未核实，不纳入基准。
- 【事实】Micron（MU，美国 Nasdaq）新加坡 HBM 封装项目计划投资约 70 亿美元（来源：https://investors.micron.com/news/press-release/2025/Micron-Breaks-Ground-on-New-HBM-Advanced-Packaging-Facility-in-Singapore-01-08-2025/default.aspx，2025-01-08）。
- 【事实】该项目仍计划于自然年 2027 年形成实质供给贡献（来源：https://investors.micron.com/news/press-release/2026/Micron-Breaks-Ground-on-Advanced-Wafer-Fabrication-Facility-in-Singapore-01-26-2026/default.aspx，2026-01-27）；新增 HBM 位元产能未披露。
- 【推断】缓解推算：新增 HBM 与 CoWoS 于 2027 年底同步可用【假设】，再加系统认证和需求消化 1—5 季【假设】，得到 2028Q1—2029Q1【假设】；从最近完整季度末算约 6—10 季【假设】，下限与管理层供给约束预测相接。
- 【推断】模型成立条件：可用封装面积与 HBM 位元供给增速超过需求，机房按期通电；若芯片封装变大抵消扩产，窗口后移。按季检验，不能把扩产比例直接当 GPU 增量。
- 【推断】CUDA 租金持续超过 12 季【假设】来自应用迁移与跨集群稳定性验证周期；该期限独立于硬件缺货，必须用真实替代部署反证。

### 缓解节点表

【口径】按下列产品或项目分别记录；已发生不代表整个卡点解除，排期不代表已验收。未取得直接证据的节点记未知。

| 节点 | 状态（已发生 / 排期 / 未知） | 日期或预计 | 主张性质（实绩 / 指引 / 计划 / 合同 / 验收） | 来源 |
|---|---|---|---|---|
| 设备到厂 | 未知 | 未知 | 未知 | 「供给响应与距缓解时间」仅列上游投资、产能模型与采购承诺，未记录设备到厂。 |
| 合格量产 | 已发生 | FY27Q2 披露 Rubin 已开始量产爬坡；合格率与规模验收未知 | 实绩 | 「机制：为什么卡」；来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26（公司披露，非独立验收）。 |
| 客户认证 | 未知 | 未知 | 未知 | 「技术替代风险」列合作、部署计划及已运行自研系统，未给本卡点逐客户认证记录。 |
| 同规格交期或价格松动 | 未知 | 未知 | 未知 | 「供给响应与距缓解时间」未取得当前固定 SKU 交期或净价序列；机构缓和预测不记为实绩。 |
| 供应商利润兑现 | 已发生 | FY27Q2；集团毛利已披露，GPU／CUDA 独立利润未知 | 实绩 | 「机制：为什么卡」；来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26（公司财报，非独立分部核验）。 |
| 市场预期变化 | 未知 | 未知 | 未知 | 「估值与共识对照」只有估值快照与解释，未取得同口径预期修订序列。 |

### 阶段历程

【说明】阶段起点为回溯推断（标注 2026-10-10），以可溯源的公开事件锚定，不是当时的实时判断；S 标签只表示周期位置。S0 未能锚定，不补写行；以下为本次可核验的起点，不主张是最早出现约束的季度。

| 阶段 | 起点 | 终点 | 锚定事件（一句） | 主张性质 | 来源 |
|---|---|---|---|---|---|
| S1 显现 | 2022Q3 | 2023Q1 | 【事实】NVIDIA 初步业绩公告称数据中心收入受供应链中断影响而低于内部预期，锚定供给受限。 | 实绩 | https://nvidianews.nvidia.com/news/nvidia-announces-preliminary-financial-resultsfor-second-quarter-fiscal-2023，2022-08-08（公司初步披露，非独立核验） |
| S2 确认 | 2023Q1 | 至今 | 【事实】TrendForce 发布 AIGC 主题报告；【共识】报告将 NVIDIA 列为 GPU 需求受益者；【推断】以机构主题成形锚定 S2。 | 共识；预测 | https://www.trendforce.com.tw/presscenter/news/20230301-11582.html，2023-03-01（机构研究，独立于原厂） |

### 下一阶段观察窗

| 项目 | 值 |
|---|---|
| 当前阶段 | S2 长期停留（标注 2026-10-09） |
| 预计下一阶段 | 维持 S2（长期停留） |
| 观察窗 | 不适用（技术垄断型长期停留；硬件缓解排期不能推出 CUDA 生态收费权解除日期） |
| 触发条件 | 【推断】平台收费权与客户迁移成本持续验证则维持 S2；扩产公告密集且同口径估值处于周期高位才复核 S3；新产能进入排期、同规格价格企稳或回落、交期缩短三项联合出现才复核 S4。 |
| 反向路径 | 若客户主力负载持续迁出 CUDA 且平台收费权被侵蚀，则复核长期停留假设及 S5 技术替代路径。 |
| 依据 | 「机制」及缓解节点表记录平台披露、量产爬坡和集团毛利（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26，公司披露）；「距缓解时间」将硬件窗口与生态解除分列，后者无已验证日期。 |
| 主张性质 | 推断（研究观察窗，不是预测，不写概率） |

## 谁拿租
| 公司 | ticker / 市场 | 相关业务占收入比 | 暴露纯度 | 备注 | 载体与准入 |
|---|---|---|---|---|---|
| NVIDIA | 【事实】NVDA / 美国 Nasdaq；已核验，见本节来源 | 【推断】GPU/CUDA 系统约 75%—90%【假设】 | 【推断】高 | 核心在位者；数据中心含 CPU、网络，不能全算 GPU；CUDA 利润未单列。 | 本地普通股：NVDA／美国，币种：美元；流动性：未核实；准入：已确认（章程可投市场）。 |
| AMD | 【事实】AMD / 美国 Nasdaq；已核验，见本节来源 | 【推断】Instinct 与相关系统约 20%—35%【假设】 | 【推断】中 | 挑战者；CPU 收入须剔除，收入暴露不证明已获同等超额利润。 | 本地普通股：AMD／美国，币种：美元；流动性：未核实；准入：已确认（章程可投市场）。 |
| Broadcom | 【事实】AVGO / 美国 Nasdaq；已核验，见本节来源 | 【推断】替代 ASIC 约 30%—45%【假设】；C01 直接租金不单列 | 【推断】低（C01）；中（替代） | 拿客户绕过 GPU 的设计租金，属于 C02 迁移承接者，不是 CUDA 收费者。 | 本地普通股：AVGO／美国，币种：美元；流动性：未核实；准入：已确认（章程可投市场）。 |

【事实】NVIDIA ticker 与市场见财报首段（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26）。
【推断】数据中心占总收入约 92.5%，按前述同季收入相除（同上）；作为相关业务上限，扣除网络和 CPU 后采用表内分配假设。
【事实】AMD 当季总收入约 115 亿美元（来源：https://ir.amd.com/news-events/press-releases/detail/1295/amd-reports-second-quarter-2026-financial-results，2026-08-04），数据中心约 67 亿美元（同上），同比增长 107%（同上）；该页亦确认 ticker 与市场。
【推断】AMD 数据中心占比约 58%，按前述收入相除（同上）；从中扣除 EPYC 后估算 Instinct 暴露，GPU 收入与利润的精确拆分未核实。
【事实】Broadcom 当季总收入 295.91 亿美元（来源：https://investors.broadcom.com/static-files/9d426ddc-fa55-4fa1-8685-fc64642cbdad，2026-09-02），AI 半导体收入约 167 亿美元（同上）；同页确认 ticker 与市场。
【推断】AI 收入占比约 56.4%，按前述收入相除（同上）；该口径含网络，表内扣除网络后估算定制芯片份额，相关利润未单列。
【推断】纯度按公司收入与本卡点租金的关联判断，不按股价相关性判断。A 股代理缺少 CUDA 平台收费权，不以服务器代工或分销收入替代核心暴露。

## 技术替代风险
- 【事实】AMD 已宣布 Helios 量产，并与 OpenAI 用 Triton、ROCm 优化模型栈（来源：https://ir.amd.com/news-events/press-releases/detail/1294/aai-2026-amd-delivers-full-stack-compute-for-the-agentic-ai-era，2026-07-23）。
- 【事实】AMD—Anthropic 部署计划上限为 2GW（来源：https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus，2026-07-22），首批部署计划在次年上半年开始（同上）。
- 【推断】ROCm 与编译器降低对 CUDA 的依赖；计划容量不能当已投产容量，跨模型兼容、调试成本、规模稳定性仍需客户证明。
- 【事实】AWS 宣布 Rainier 已运行超过 50 万颗 Trainium2（来源：https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Fourth-Quarter-Results/default.aspx，2026-02-05），用于 Anthropic 模型训练（同上）。
- 【推断】云厂自研 ASIC 配套自有编译器，已能绕开部分 CUDA 训练与推理需求；Broadcom 收入是商业化旁证。替代会转移租金，并不同时解除 HBM、封装与供电约束。
- 【事实】AMD 公告与 Cerebras 合作，把低延迟专用计算与 GPU 吞吐计算组合部署（来源：https://ir.amd.com/news-events/press-releases/detail/1294/aai-2026-amd-delivers-full-stack-compute-for-the-agentic-ai-era，2026-07-23）。
- 【推断】晶圆级芯片、片上存储与分离式推理首先绕过部分解码负载；量化、蒸馏则降低单位请求算力消耗。是否侵蚀总需求，取决于成本下降后请求量的增长。

## 领先指标
| 频率 / 指标 | 数据口径与来源 | 阶段含义 |
|---|---|---|
| 【推断】每季：租金与回款 | 抓 GAAP 毛利率、数据中心收入、存货、应收账款、经营现金流；[NVIDIA 季报](https://investor.nvidia.com/financial-info/quarterly-results/default.aspx) | 收入增而毛利、现金转化持续恶化，检验租金外流与融资拉动需求。 |
| 【推断】每季：供应承诺与库存 | 从同季 10-Q 取供应承诺/过去一年营业成本、期末库存/过去一年营业成本；与上季同口径比较 | 承诺和库存增长快于收入且交期缩短，进入 S4 候选复核。 |
| 【推断】每周扫描、每季汇总：替代投产 | [AMD 公告](https://ir.amd.com/news-events/press-releases)：按客户记录宣布、试用、正式生产状态和已上线容量；同项目去重 | 连续大客户生产上线支持护城河收窄；公告 GW 不计入上线 GW。 |
| 【推断】每周扫描、每季更新：上游供给 | [TrendForce 研究](https://www.trendforce.com/presscenter/news/Semiconductors)：月产能区间、封装类别、预测/实绩、HBM 供货起点；保留修订日期 | CoWoS-S/L 与委外工序分开，防重复计数；交期需固定 SKU、地区及订单规模。 |
| 【推断】每季：替代收入与需求兑现 | [Broadcom 财报](https://investors.broadcom.com/financial-information/financial-news-releases)取 AI 收入；[Amazon IR](https://ir.aboutamazon.com/)取资本开支、AWS 增长和现金流 | ASIC 放量而 GPU 增速放缓检验份额转移；总资本开支放缓则检验需求收缩。 |
| 【推断】每周：估值与预期修订 | 抓下节同一行情源的收盘市值、TTM PE、Forward PE，保存交易日；前瞻盈利口径不明时不算隐含增速 | 盈利上修仍伴随估值收缩，复核 S3/S4；单周价格不决定阶段。 |
| 【推断】季度与事件：付费分层 | 【实绩／会计政策口径；据候选评估】同群客户数、净收入、实收与留存；资本支持与会计关联分别标记，未知单列（来源：https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4，2026-07-29） | 终端付费与推理后毛利；完整分层未核实，融资不替代收费权。 |

## 估值与共识对照
【事实】以下为动态页面访问日 2026-10-09、页面所示美东 2026-10-08 收盘快照；币种美元。TTM PE 采用行情商报告口径，前瞻 PE 为其分析师预期口径，不与 TTM 直接相除推算增速。
| 公司 / 租金角色 | 市值 | TTM PE | 前瞻 PE |
|---|---|---|---|
| 【事实】NVIDIA / 核心 | 5.57 万亿美元（来源：https://stockanalysis.com/stocks/nvda/statistics/，2026-10-09） | 29.14 倍（同上） | 19.06 倍（同上） |
| 【事实】AMD / 挑战者 | 1.01 万亿美元（来源：https://stockanalysis.com/stocks/amd/statistics/，2026-10-09） | 158.42 倍（同上） | 55.89 倍（同上） |
| 【事实】Broadcom / 迁移承接 | 1.72 万亿美元（来源：https://stockanalysis.com/stocks/avgo/statistics/，2026-10-09） | 45.97 倍（同上） | 20.78 倍（同上） |

【推断】NVIDIA 定价要求盈利持续扩张且平台利润率保持优势；AMD 要求 GPU 从份额突破兑现为利润；Broadcom 要求定制 ASIC 持续放量且客户集中风险不损害定价权。以上是估值解读，不是可唯一反解的市场增长率。
【事实】NVIDIA 当季 GAAP 利润包含股权投资收益，非 GAAP 调整予以剔除（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26）。
【推断】因此较低的 TTM PE 不能直接认定便宜；还需剔除非经营收益，并检查资本开支、营运资金和供应承诺对应的现金回报。
【共识】种子材料把 NVIDIA TTM PE 写为约 31 倍（原始出处：[共识快照](../signals/2026-10-09-seed-zhihu-consensus.md)，2026-10-09）；原交易日期与盈利口径未核实，不与最新快照混用。
【推断】核心分歧是租金来源：硬件短缺消退后，CUDA 与系统协同仍可保留利润；但专用推理与自研训练已证明替代可行，不能把护城河外推到所有新增负载。

## 投资结论
- 论点：【推断】C01 是软件与系统整合支持的长期租金池，NVIDIA 暴露最直接；硬件交付改善不自动消除平台租金，替代收益可迁移至 AMD 与定制 ASIC。
- 反证：【推断】客户把主力生产模型持续迁出 CUDA，或交期缩短同时平台毛利与现金转化持续下行；若替代总成本已更低，持久性论点需重估。
- 阶段含义：【推断】维持 S2；扩产密集提示检查 S3，尚不把产能公告等同供给兑现。降价、库存和迁移证据共同出现时评估 S4；技术垄断阶段与上游短缺阶段分别跟踪。
- 待验证：【推断】补齐按产品的交期与可用产能、Instinct/ASIC 收入利润拆分、客户迁移总成本，以及剔除投资收益后的估值；验证硬件扩产能否先于 CUDA 租金衰减。

## 2026-10-15：部署与供给模型补核

【事实／公司宣称生产上线·一手】HUMAIN MI355X已服务客户，上线GPU数/MW仍未披露；下一阶段最多250MW从2027启动、目标下半年开始上线，属于至2030最多1GW目标，不能相加。来源：[amd-humain](https://ir.amd.com/news-events/press-releases/detail/1298/amd-cisco-and-humain-expand-saudi-arabias-ai-infrastructure-as-amd-instinct-systems-go-live)（2026-08-31）。【计划·一手】Anthropic最多2GW MI450/Helios、首1GW从2027H1开始；另有既有MI355X使用表述，不可写成Anthropic从未使用AMD，规模仍未知；AMD最多50亿美元未来股权投资不算实付。来源：[amd-anthropic](https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus)（2026-07-22）。10月12日Helion为另一机架蓝图，开发中、计划11月可用，不能当已验收；来源：[amd-helion](https://ir.amd.com/news-events/press-releases/detail/1301/introducing-amd-helion-agentic-ai-compute-at-rack-scale)（2026-10-12）。联合公告同源，暂无本周具名客户生产容量增量。

【模型／二手】Epoch年末CoWoS容量锚点2025年6.5–7.5万、2026年9–11万片/月，援引行业报道再线性插值，非厂商实绩、季度均值或S/L分项；网页未给可核修订日，不能把访问日写来源更新日。来源：[epoch-method](https://epoch.ai/data/ai-chip-components-documentation/methodology)（2026-10-15访问，非披露日期）。【共识／预测】TrendForce 4月稿预计2027略缓、扩产超过60%，未给统一等效有效产能或SKU交期序列；来源：[trendforce-packaging](https://www.trendforce.com/presscenter/news/20260430-13028.html)（2026-04-30）。本轮目录虽有新行业报道，未取得该模型本周修订、同类有效产出和HBM实际供货起点。

【推断／待核】以上为证据补记，来源独立性与缺口见[第八批逐项记录](../tasks/results/p13-eighth-batch-scan-evidence.md)。保持阶段与级别；实际上线增量、固定规格价格/交期和替代路线验收不足时，不认定约束已经迁移或解除。

## 2026-10-16 估值与盈利口径补核

【事实／数据商快照】本批23个上市载体页面均标示10月15日报价，访问为2026年10月16日；来源为Stock Analysis公开页面的转述数据，同一供应商的不同页面不算独立证据。美股“收盘价”与其后盘后时间同时存在，市值/倍数更新时钟未明确，因此只称页面展示值，不声称所有字段锁定收盘。欧亚市场按页面当地时钟原样记录（包括CET标签），不是同一UTC时点。B为十亿、T为万亿、M为百万、K为千；每行按自己的币种，不直接比较市值大小。

【口径】TTM为过去十二个月；财务截止期来自同站财务表，不等于行情日。展示forward PE分母未与公开FY预测EPS勾稽，不能直接命名为FY2026或未来十二个月。下表另用明确财年的调整后预测EPS计算“报价÷FY EPS”，与展示forward PE分别保留；预测并非实绩，低预测倍数不证明便宜。完整EV、正常化自由现金流及产品级经济租未通过验收。

### C01-6 行情与盈利口径

| 公司／载体 | 币种；报价 | 页面市值／EV | 展示TTM／forward PE | 财务表TTM截至 | 报价时间（原标签） |
|---|---|---|---|---|---|
| [英伟达 NVDA](https://stockanalysis.com/stocks/nvda/statistics/) | USD；217.23 | 5.26T／5.23T | 27.53／18.00 | [Jul 26, 2026](https://stockanalysis.com/stocks/nvda/financials/) | At close: Oct 15, 2026, 4:00 PM EDT；Oct 15, 2026, 4:23 PM EDT |
| [AMD AMD](https://stockanalysis.com/stocks/amd/statistics/) | USD；562.23 | 918.32B／909.48B | 145.70／51.32 | [Jun 27, 2026](https://stockanalysis.com/stocks/amd/financials/) | At close: Oct 15, 2026, 4:00 PM EDT；Oct 15, 2026, 4:22 PM EDT |
| [博通 AVGO](https://stockanalysis.com/stocks/avgo/statistics/) | USD；344.33 | 1.64T／1.68T | 44.20／19.97 | [Aug 2, 2026](https://stockanalysis.com/stocks/avgo/financials/) | At close: Oct 15, 2026, 4:00 PM EDT；Oct 15, 2026, 4:21 PM EDT |

| 载体／预测来源 | 预测EPS币种 | 财年及EPS（页面值） | 报价÷对应FY EPS（计算） |
|---|---|---|---|
| [NVDA](https://stockanalysis.com/stocks/nvda/forecast/) | USD | FY2027：9.31；FY2028：15.91 | 23.33／13.65 |
| [AMD](https://stockanalysis.com/stocks/amd/forecast/) | USD | FY2026：7.59；FY2027：15.76 | 74.08／35.67 |
| [AVGO](https://stockanalysis.com/stocks/avgo/forecast/) | USD | FY2026：11.66；FY2027：19.40 | 29.53／17.75 |

【限制／下一次验证】NVDA预测为FY2027/2028，AMD与AVGO为FY2026/2027；不可把“今年”拼成同一日历年。AMD显式FY PE与展示forward PE差异较大。缺同财年EPS历史修订及全篮子同步收盘估值，不能判定盈利上调配合倍数连续下降。 全部仅为当前快照；未取得两次同口径预测EPS，预测修订保持未知。


## 变更日志
- 2026-10-09：建档。【事实】已核验三家公司 ticker/市场及 29 项数值（含已发布预测与行业模型，排除自设假设）：收入、毛利、供应承诺、历史交期、产能基准、扩产投资、替代部署及估值。【共识】未核实：实时产能与 SKU 交期、HBM 缺口/良率、资本开支合计、独立业务利润；预测发布不等于兑现。
- 【推断】保留 S2 并纠正紧缺期限的财年误读。【共识】未核实：种子 CoWoS 现有月产能及年底目标、缺口比例、HBM 缺口与良率、四大云资本开支合计、种子 PE；原始出处为上述共识快照。当前 SKU 交期、GPU/ASIC 独立利润与真实迁移成本未披露或未取得。

- 2026-10-09：据覆盖面复核整改，新增对象属性、供需状态、优势状态、定价与证据状态字段、缓解节点表与载体与准入列；未改阶段与数字。
- 2026-10-10：【事实】【合同／融资公告／会计政策】据候选评估补充「客户资本支持与净收费权」与付费分层指标，拆分意向、融资、权证、容量采购及分成关系（来源：https://openai.com/index/scaling-ai-for-everyone/，2026-02-27；其余来源见新增段）。阶段、顶部字段、既有数字、拿租者表与估值小节未改。
- 2026-10-10：新增阶段历程与下一阶段观察窗（回溯推断，不改阶段与既有数字）；历程 2 行，最早起点 2022Q3；预计下一阶段维持 S2（长期停留），观察窗不适用（生态解除无已验证日期）；S0 未能锚定。

- 2026-10-15：第八批补核部署与供给模型，计划/规格/模型与实际分列，保留客户验收及可比量价缺口；未变更阶段。

- 2026-10-16：第三十八批补行情、盈利截止期与明确财年预测；ADS/数据商差异保留，单次快照不当修订序列。阶段、评级、供需、准入及估值方向不变。
