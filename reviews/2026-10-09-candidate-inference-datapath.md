# Phase 4 主题候选评估：推理数据路径

核验日：2026-10-09。结论：不新增编号、不升级为 A；优先补算既有约束，并为观察对象建立可比负载与产品证据门槛。
口径声明：C47 仅有登记行，未发现独立档案；扫描清单没有 C07、C36 专节。按更完整的登记范围评估，不补造文件或历史读数。
日期声明：动态文档、定价页以访问日标注，不冒充发布日期；Samsung 采用原公告日期；Everpure 采用更新后的正式调价口径。
证据声明：产品出货、性能测试属于产品级证据，但只有直接支持短缺或持续收费权的产品级证据，才可支持新编号或升级。未核实不等于不存在。

## 0. 建议表

| 对象 | 动作 | 一句依据 | 证据等级 | 主属性 |
| --- | --- | --- | --- | --- |
| C03 服务器 CPU | 既有档案补算 | 智能体工具与数据准备增加主机工作，须扣除卸载及重计算减少的影响 | 产品级 | 物理短缺；推理增量待核 |
| C05 HBM | 既有档案补算 | KV 容量、带宽与分层卸载须分别计算，跨代合约不能代替同代净价 | 产品级 | 物理短缺 |
| C35 交换与 Scale-up | 既有档案补算 | 有交换产品出货，尚不能从 AI 网络总量拆出推理互联用量 | 产品级 | 技术-生态收费权 |
| C07 NAND 与企业级 SSD | 维持观察 | 有 KV 用途 SSD 出货及品类配给线索，缺同规格成交、交期和客户配额 | 产品级 | 物理短缺【待证】 |
| C08 内存接口芯片 | 维持观察 | 主机内存扩张未证明指定接口芯片的稀缺或持续产品租金 | 公司级 | 技术-生态收费权【待证】 |
| C36 AEC 与 Retimer | 维持观察 | 公司利润与收入不能识别推理链路产品的净价及复购 | 公司级 | 技术-生态收费权【待证】 |
| C47 PCIe Switch 与 Retimer | 维持观察 | 产品爬坡与组合改善尚缺固定产品客户留存和收费权证据 | 产品级 | 技术-生态收费权【待证】 |
| KV 内存池与分级缓存 | 维持观察 | 已有分层实现和 CXL 产品，未取得独立资源池短缺或租金 | 产品级 | 新路线观察 |
| 高性能存储平台 | 维持观察 | 系统调价与测试存在，推理客户续约、净价及回报未分拆 | 产品级 | 技术-生态收费权【待证】 |
| 推理软件与服务平台 | 维持观察 | 商业主体和价目表存在，持续复购及扣除算力后的利润未核实 | 产品级 | 技术-生态收费权【待证】 |
| 将推理数据路径整体立为卡点 | 否定 | 跨越不同稀缺机制、交付节点和收费主体，会重复登记 | 行业叙事 | 非独立约束 |
| NAND 涨价即可证明企业级 SSD 短缺 | 否定 | 品类预测不能代替指定 SSD 合约与交期 | 行业叙事 | 物理短缺假说 |
| 分离部署必然增加 Scale-up 与 CPU | 否定 | 网络拓扑与卸载可改变甚至降低相关资源强度 | 产品级 | 需求传导假说 |
| SSD 或 CXL 可完全替代 HBM | 否定 | 容量、延迟、带宽和访问热度不可互换 | 产品级 | 替代路线假说 |
| 开源采用或融资证明持续收费权 | 否定 | 使用量、融资和合作名单不能证明客户净支付与资本回报 | 行业叙事 | 收费权假说 |

本期新编号候选为零，不提交拟登记行。补算对象为 C03、C05、C35；维持观察包含既有档案及新增观察议题，均不表示已满足升级条件。

## 1. 解读与边界

- 【推断】主题沿“用户任务→编排与检索→prefill→KV 驻留或转移→decode→计费与回款”追踪资源，不能按供应商名单直接汇总市场空间。
- 【定义】交付链分为芯片合格产出、模组与存储认证、服务器集成、集群验收、满足服务时延的可收费调用、最终客户付费；每个节点独立取证。
- 【推断】长上下文增加潜在 KV 容量；真正驻留量还取决于并发、注意力结构、量化、共享前缀、淘汰策略及重计算，不能用最大窗口乘调用总量。
- 【推断】检索读取原始文档或向量索引，KV 缓存复用模型状态；二者同用 SSD，但读写粒度、耐久度和延迟要求不同，分别立样本。
- 【边界】覆盖 CPU、HBM、主机 DRAM/LPDDR、SOCAMM、CXL、SSD、交换、AEC、PCIe、推理引擎和托管服务；数据授权与治理仅衔接 map/15。
- 【边界】不重新评估训练集群全部 Capex，不将 NIC/DPU 偷换为 C47，不把 CXL 扩容自动写成 C08 接口芯片增量，也不新建电力卡点。
- 【边界】合同电力不是上线算力，backlog/RPO 不是收入；本期没有指定站点调试证据，不作区域交付权结论，也不用并网排队年数推算建设周期。
- 【边界】不以股价判断阶段，不以 S 标签判断估值；若后续做反向 DCF，N 仅称“市场隐含高增长年限”。本期不赋情景概率、不输出交易指令。

## 2. 仓库核对

以下行号为本次读取时的位置；登记优先级与机制阶段分别核对，不以本评估替代档案变更日志。

| 文件与行 | 已覆盖 | 本主题缺口 |
| --- | --- | --- |
| `constraints/_register.md:21`、`:28`、`:30`、`:31` | C03/C05 为 A，C07/C08 为 B | C03 登记与正文阶段表述不一致；本期不调整阶段 |
| `constraints/_register.md:74`、`:75`、`:91` | C35 为 A，C36 为 B，C47 为 C | C47 没有独立档案；PCIe 边界需与 C36 去重 |
| `constraints/C03-server-cpu.md:29`、`:89` | 需求与领先指标已有 CPU:GPU 线索 | 缺同任务主机核秒、工具调用、卸载前后对照 |
| `constraints/C05-hbm.md:55`、`:177`、`:187` | 推理需求、KV 分层、合约和领先指标 | 缺容量/带宽瓶颈拆分及同代 HBM 净价 |
| `constraints/C07-nand-essd.md:23`、`:52` | 大容量 SSD 与 NAND 供给机制 | 产品公告尚未闭环至同规格短缺和可兑现租金 |
| `constraints/C08-memory-interface-chips.md:23`、`:50` | RCD/MRCD/MDB 等产品及领先指标 | 缺对应内存拓扑 BOM、合格供给和客户复购 |
| `constraints/C35-ethernet-switch-scaleup.md:23`、`:94` | 交换与互联边界、出货及指标 | 缺 PD 分离的实际拓扑、有效传输和推理份额 |
| `constraints/C36-aec-retimer.md:25`、`:49` | AEC、Retimer 机制和观察项 | 缺按协议、长度和客户拆分的推理出货与净价 |
| `map/01-算力芯片.md:45`、`map/02-存储.md:48` | prefill/decode、CPU 与存储层次 | 缺固定负载资源向量及替代前后总成本 |
| `map/05-互联与网络.md:29`、`:75` | 既有编号与 NIC/DPU 等缺口 | 不应将所有 KV 转移均计入 Scale-up |
| `map/14-AI运行软件.md:14`、`:54` | 推理软件角色与收费权观察 | 缺商业主体、迁移成本、复购与净价序列 |
| `map/15-数据层.md:18`、`:35` | 数据平台、检索与记忆 | 缺缓存生命周期、耐久度和存储成本比较 |
| `signals/_scan-list.md:54`、`:67`、`:265` | C03/C05/C35 扫描行 | C07/C36 无专节，不能声称本期已完成其常规扫描 |
| `signals/_scan-list.md:436`、`:437` | D02 流量样本和固定模型价格 | 缺缓存写、批量、成功任务成本及付费量拆分 |
| `signals/_delivery-ledger.md:5`、`:162` | 交付节点与终端付费证据 | 缺固定推理任务资源账；不得用签约容量当有效吞吐 |
| `docs/2026-10-09-coverage-review-response.md:73` | 跨环节主题与共同口径问题 | 本文件提供候选指标，不直接改清单或账本 |

## 3. 证据

### 3.1 共同负载：先固定任务，再比较系统

- 【事实｜实绩】截至核验日，MLPerf Inference 最新公布轮次为 v6.1（来源：https://mlcommons.org/2026/09/mlperf-inference-v6-1-results/，2026-09-16）。应区分 Available 与 Preview，训练结果不混入推理比较。
- 【事实｜实绩】该轮新增端到端 RAG 的数据摄取与查询测试；数据中心 Agentic 基准仍待推出，不能把边缘智能体测试当数据中心每成功任务成本（来源：https://mlcommons.org/2026/09/mlperf-inference-v6-1-results/，2026-09-16）。
- 【事实｜方法】InferenceMAX 的公开方法已延续至 InferenceX，初始聊天输入/输出长度均为 1024 Token（来源：https://inferencex.semianalysis.com/blog/inferencemax-open-source-inference-benchmarking，2025-10-09）。
- 【事实｜方法】推理型测试输出为 8192 Token（同上），长输入型反转输入输出长度；随机前缀使缓存复用不成为该测试的优势，不能据此估计生产缓存命中。
- 【事实｜方法】vLLM 定义 TTFT 为请求到首个输出的时间；TPOT 是首 Token 后平均每输出 Token 耗时，ITL 则测流式块间隔，推测解码时二者不能直接互换（来源：https://docs.vllm.ai/en/stable/cli/bench/serve/，2026-10-09）。
- 【事实｜方法】SGLang serving benchmark 可控制并发、请求速率及数据集；HiCache 分别管理 GPU、主机与外部存储层（来源：https://docs.sglang.io/docs/developer_guide/bench_serving，2026-10-09；https://docs.sglang.io/docs/advanced_features/hicache_design，2026-10-09）。
- 【推断】比较键必须含模型修订、tokenizer、精度/KV 类型、任务质量门槛、输入输出分布、前缀重复率、硬件数量、引擎提交、并行策略、地区和服务等级。
- 【定义】并发是活跃请求数，批大小是某次调度同时处理的序列或 Token；持续批处理下二者不恒等。排队长度、到达率及超时失败需另记。
- 【定义】每 GPU 每秒 Token 分输入、输出；有效输出吞吐只计满足质量与时延门槛的成功输出，分母计全部已分配 GPU 墙钟时间，含空闲与预留。
- 【定义】每成功任务成本包括模型调用、重试、检索、工具、缓存读写、存储容量、CPU/网络及空闲摊销；API 采购价与自建资源成本分账，避免重复相加。
- 【未核实】跨供应商统一质量门槛下的生产缓存命中率、任务成功率、GPU 利用率与全成本，目前未取得可公开复算的共同面板；第 4 节仅提供采集口径。

### 3.2 结构变化与产品证据：存储、内存、互联分别核验

- 【推断】长上下文与多轮调用首先放大活跃 KV 的驻留需求；共享前缀能减少重复 prefill，却不保证 HBM 总量下降。容量溢出与持续读取带宽是不同约束。
- 【事实｜实绩】Micron 披露企业 SSD 正向头部客户出货用于 KV cache，原话“now shipping to market-leading customers for KV-cache applications”（来源：https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm，2026-09-30）。
- 【事实｜产品】上述出货对应 Micron 7600 与 9650 系列（同上）；支持 C07 的用途验证，但未公开同容量、耐久度、固件与客户认证版本的配额或交期。
- 【事实｜合同】Micron 称下一日历年大部分 HBM 位元供给已完成价格和数量协议，并称价格提高；未分离同代同规格价格，不能据此计算 HBM 同规格涨幅（来源：https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-FY26-Prepared-Remarks.pdf，2026-09-30）。
- 【事实｜产品送样】Micron SOCAMM2 容量达 256GB（来源：https://investors.micron.com/news/press-release/2026/Micron-Sets-New-Benchmark-With-the-Worlds-First-High-Capacity-256GB-LPDRAM-SOCAMM2-for-Data-Center-Infrastructure-03-03-2026/default.aspx，2026-03-03）。公告为送样，不是客户批量验收。
- 【推断】LPDDR/SOCAMM 可承接主机侧较冷状态，但须核对 CPU 内存控制器、板级互联和软件路径；不能把模组容量直接折算为等额 HBM 替代。
- 【事实｜预测】Kioxia 投资者日原话“expected to remain tight throughout CY2027”；图表引用 TechInsights，属于公司转述行业预测，不算独立客户配给证据（来源：https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia_Investor_Day_2026_en_script.pdf，2026-06-02）。
- 【事实｜产品计划】Kioxia 将 KV cache、高容量及不同性能存储用途分别布局；已核实产品方向，未核实指定型号客户合约、可交付量与等待时间（同上）。
- 【事实｜实绩】SanDisk 当季数据中心收入为 29.77 亿美元（来源：https://www.sec.gov/Archives/edgar/data/2023554/000162828026053346/sndkq4-26ex991xpressrelease.htm，2026-08-05）；原话“established datacenter as a key growth pillar”。收入包含数量、价格和组合变化。
- 【事实｜合同】SanDisk 披露新增及扩展 NBM 协议，但公告未给可匹配的 SSD SKU、净价与交付日期（同上）；与 Kioxia 的共同制造供给不可重复累计。
- 【事实｜指引】Samsung 原话“despite limited capacity”，并预计供给约束延续；覆盖 HBM、服务器 DRAM 与企业 SSD 的组合，不是单一 SSD 的成交或配额（来源：https://news.samsung.com/global/samsung-electronics-announces-second-quarter-2026-results，2026-07-30）。
- 【事实｜合同/指引】SK hynix 原话“additional supply requests continue to mount”，披露长期供货协议与高附加值产品需求；未给企业 SSD 独立的同规格交期（来源：https://news.skhynix.com/en/q2-2026-business-results/，2026-07-29）。
- 【共识｜预测｜公开摘要】TrendForce 预计末季常规 DRAM 合约价环比上涨 10–15%（来源：https://www.trendforce.com/presscenter/news/20260930-13258.html，2026-09-30），NAND 上涨 15–20%（同上）；均不能当本期已成交净价。
- 【共识｜调查判断｜公开摘要】同一摘要称企业 SSD 增量供给多数已获承诺、公开市场余量有限；这是品类级分配线索，尚未公布客户、指定型号和合同配额（同上）。
- 【共识｜预测｜公开摘要】HBM 次年混合 ASP 被预测上涨 121%（来源：https://www.trendforce.com/presscenter/news/20260929-13255.html，2026-09-29）；代际组合未固定，不能据此确认 HBM3E 或 HBM4 同规格涨幅。
- 【未核实】企业 SSD 的同容量/耐久度/认证版本净合约价、已收货交期；常规 DRAM 同颗粒/模组净价；HBM 分代堆叠与客户认证后的净价及合格产出，均未取得完整公开时间序列。
- 【推断】以上提升 C07 核验优先级，但不满足升级：下一步须取得供应商或客户原始文件中的同规格配给、交期延长、净价或合格产出缺口，并排除采购前置和产品组合影响。

- 【事实｜报价】Pure Storage/PSTG 现使用 Everpure 品牌；正式实施调价声明称多数产品组合 ASP 调升约 40%（来源：https://www.everpuredata.com/company/newsroom/letters/everpure-statement-pricing-increase.html，2026-03-30）。
- 【事实｜报价】Evergreen//One 长期合同增幅约 10%（同上）；采用更新版而非初始公告。原话“elevated component costs”解释成本传导，不证明推理专用软件净价上涨。
- 【事实｜实绩】NetApp 当季全闪存阵列收入 13 亿美元（来源：https://investors.netapp.com/news/news-details/2026/NetApp-Reports-First-Quarter-of-Fiscal-Year-2027-Results/default.aspx，2026-09-02）；原话“trust of existing customers”不是量化续约率。
- 【事实｜测试】NetApp 与 SK Telecom 的存储验证属于技术 PoC；未核实推理专用存储复购合同或短缺交期（来源：https://www.netapp.com/newsroom/press-releases/news-rel-20260625-215359/，2026-06-25）。
- 【事实｜计划】VAST 公告将上下文内存与 NVIDIA 平台集成；这是产品集成路径，不是客户验收、独立收入或资本回报（来源：https://www.vastdata.com/press-releases/vast-data-brings-context-memory-to-agentic-ai-bluefield-4，2026-01-05）。
- 【事实｜测试】WEKA 与 OCI 发布推理存储验证；原始客户生产合同、续约率及实现净价未核实，不能把联合发布视为相互独立的证据（来源：https://www.weka.io/news/weka-and-oracle-cloud-infrastructure-validate-10x-throughput-gains，2026-10-09 访问）。
- 【事实｜测试】Dell 的存储卸载测试报告最高 TTFT 改善 13.6 倍（来源：https://www.dell.com/en-us/blog/faster-gpus-and-smaller-caches-raise-the-bar-for-storage/，2026-09-16）。
- 【事实｜测试】同文另一模型吞吐提升最高 7.3 倍（同上），采用 100% 缓存命中（同上）；二者不是同一测试点，不可相乘，也不可外推为客户平均收益。
- 【事实｜验收性质：认证】HPE 存储获 NVIDIA 参考架构认证，并宣布后续集成；认证不等于具名客户生产验收，更不等于 SSD 配给（来源：https://www.hpe.com/us/en/newsroom/press-release/2026/03/hpe-accelerates-secure-scalable-production-ready-ai-through-new-innovations-with-nvidia.html，2026-03-16）。
- 【证据边界】Micron、Kioxia 取得官方投资者材料原话；其余部分为财报公告或产品公告。VAST、WEKA、Dell 存储、HPE 存储的推理专门法说与客户复购原话未核实，不将营销文案标成法说实绩。

- 【推断】PD 分离可增加 KV 跨节点传输，并让 prefill 与 decode 选择不同资源；是否增加 Scale-up 取决于模型并行与物理拓扑，跨节点以太网/RDMA 不自动属于 Scale-up。
- 【事实｜产品机制】Dell 描述 RDMA 路径绕过 CPU 搬运；因此智能体 CPU 工具需求增加与数据面 CPU 开销下降可以同时发生（来源：https://www.dell.com/en-us/blog/dell-and-nvidia-expand-the-horizons-of-ai-inference/，2026-01-05）。
- 【事实｜实绩】Broadcom 公告 Tomahawk Ultra 正在出货，交换容量 51.2Tbps（来源：https://investors.broadcom.com/node/63341/pdf，2025-07-15）；未披露推理客户独立出货量，不能将总出货归给 PD 分离。
- 【事实｜实绩】NVIDIA 披露新平台进入生产及网络系统交付进展；本期财报没有可拆出的推理交换机、NVLink 或缓存网络销量（来源：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027，2026-08-26）。
- 【事实｜实绩/规格】Marvell 表示 Structera X 产品已向超大规模部署出货；同文内存池交换产品规格不能自动视为同样已量产或具名客户验收（来源：https://www.marvell.com/blogs/marvell-structera-cxl-portfolio.html，2026-08-04）。
- 【事实｜实绩】Credo 财报证明公司业务增长，但未单列“推理 AEC”销量、单位价格或客户续购；不能用公司毛利替代该产品租金（来源：https://www.sec.gov/Archives/edgar/data/1807794/000162828026059795/credoq12027ex-991.htm，2026-09-01）。
- 【事实｜实绩/指引】Astera 披露 Aries 业务表现和 Scorpio 产品后续爬坡；将已发生收入与计划量产分列，推理客户的同规格净价仍未核实（来源：https://www.asteralabs.com/news/astera-labs-reports-second-quarter-2026-financial-results/，2026-08-04）。
- 【事实｜实绩】Astera 季报将 ASP 改善关联到模组与 Scorpio 组合变化；这不能证明原有 Retimer 提价（来源：https://ir.asteralabs.com/static-files/ef91a4ca-5865-4a09-9d2c-a69c4c202722，2026-08-05）。
- 【事实｜实绩】Rambus 披露内存接口产品收入表现；尚未取得 C08 特定接口芯片对应推理负载的净价、合格供给及复购序列（来源：https://www.rambus.com/second-quarter-2026-financial-results/，2026-10-09 访问）。
- 【推断】C08、C36、C47 均不升级；已有上市拿租候选并不免除产品租金检验。C36 以以太网 AEC 链路为主，PCIe Switch/Retimer 的重叠记录归 C47 后去重。

### 3.3 软件与平台：收费机制存在，持久收费权未闭环

- 【事实｜产品】Dynamo 支持多种推理引擎与硬件；TensorRT-LLM 提供 NVIDIA 推理优化。开源下载量不等于独立许可收入（来源：https://docs.nvidia.com/dynamo/，2026-10-09；https://github.com/NVIDIA/TensorRT-LLM，2026-10-09）。
- 【事实｜商业模式】NVIDIA AI Enterprise 提供商业软件支持；未核实 Dynamo 或 TensorRT-LLM 独立的净价、续约与投入回报，不能将整套许可收入全部归因于推理引擎（来源：https://www.nvidia.com/en-us/data-center/products/ai-enterprise/，2026-10-09）。
- 【事实｜主体】Inferact 是 vLLM 创始团队参与的商业化实体；RadixArk 团队关联 SGLang。不能因此将全部社区代码或生态收入归其独占（来源：https://inferact.ai/，2026-10-09；https://www.radixark.com/，2026-10-09）。
- 【事实｜报价】Together 与 Fireworks 提供模型 API，Baseten 提供模型 API 与专用部署等收费入口（来源：https://www.together.ai/pricing，2026-10-09；https://docs.fireworks.ai/serverless/pricing，2026-10-09；https://www.baseten.co/pricing/，2026-10-09）。
- 【事实｜报价】Baseten 公布缓存 Token 单独计价；支持缓存的模型与例外须逐项核对，不能将缓存价设为免费（来源：https://www.baseten.co/resources/changelog/cache-token-pricing-for-model-apis/，2026-04-16）。
- 【推断】可能的切换成本来自部署配置、性能调优、路由、监控、安全合规与保留容量；开放接口与自托管降低替换障碍。两方面须用客户迁移工时、退出费及成功迁移案例检验。
- 【未核实】Inferact、RadixArk、Together、Fireworks、Baseten、VAST、WEKA 的可直接交易上市载体，以及推理产品续约率、同客户净价和产品资本回报，均未取得足够公开证据；融资估值不补位。
- 【推断】云厂有上市母公司但推理经济性通常混在平台业务。需要按同模型/地区/服务等级连续保留报价，再核实私有折扣、复购和扣除 GPU、存储、网络后的贡献利润。
- 【判定】以上软件主体归 map/14 观察；缓存存储与检索平台同时链接 map/15。产品价目表证明可收费，不单独证明可持续超额收费。

### 3.4 D02：流量、价格与成本分开

- 【事实｜报价】以下金额均为美元/百万 Token。Anthropic Sonnet 4.6 常规输入为 3（来源：https://platform.claude.com/docs/en/about-claude/pricing，2026-10-09），输出为 15（同上），缓存读为 0.30（同上）。
- 【事实｜报价】该模型短时缓存写为 3.75（同上），长时缓存写为 6（同上）；批量输入为 1.50（同上），批量输出为 7.50（同上）。缓存有效期须随价目表保留，不混成一个“输入价”。
- 【事实｜报价】Fireworks 的 DeepSeek V4.1 Flash Standard 输入为 0.30（来源：https://docs.fireworks.ai/serverless/pricing，2026-10-09），缓存读为 0.006（同上），输出为 1.20（同上）。
- 【事实｜报价】同模型 Priority 输入为 0.375（同上），缓存读为 0.0075（同上），输出为 1.50（同上）；服务等级差异不能解释成同规格涨价。
- 【事实｜报价】Fireworks 批量接口公告输入输出折扣为 50%（来源：https://docs.fireworks.ai/guides/batch-inference，2026-10-09）。通用缓存折扣文字与逐模型缓存价并存，是否叠加须依模型条款或账单核实。
- 【事实｜报价】Google Gemini 2.5 Flash 文本标准输入为 0.30（来源：https://cloud.google.com/vertex-ai/generative-ai/pricing，2026-10-09），缓存输入为 0.03（同上），输出为 2.50（同上）；音频另计。
- 【事实｜报价】同模型 Flex/Batch 文本输入为 0.15（同上），输出为 1.25（同上）；表中没有对应批量缓存价，未核实前不把缓存折扣再次相乘。
- 【事实｜报价】AWS Bedrock 指定模型批量价较按量价低 50%（来源：https://aws.amazon.com/bedrock/pricing/，2026-10-09）；缓存支持与保留吞吐按模型、地区核对，不能复制模型公司的直销计费规则。
- 【事实｜样本边界】OpenRouter 排名统计经其路由的流量；不是全球消耗量，也不等于全部已付费 Token（来源：https://openrouter.ai/rankings，2026-10-09）。
- 【建议】D02 流量子表拆“非缓存输入、输出、缓存读、缓存写”，每项再分在线/批量、付费/免费；不可观测项写未核实，不能从总量按任意比例分摊。
- 【建议】D02 价格子表拆相同类别，附模型修订、提供商、tokenizer、币种、地区、上下文档、服务等级、缓存有效期、折扣资格、生效日与访问日；存量基线不覆盖。
- 【推断】跨模型 Token 不等价；模型升级、分词器变化、输出长度、缓存占比和批量占比均可降低或提高混合单价，不能直接解释成需求强弱。
- 【定义】固定任务 API 支出＝各互斥计费类别 Token 数×对应单价之和＋非 Token 费用；有效单价分子用实际账单，分母保留全部分类，避免缓存写与普通输入重复计费。
- 【未核实】本期动态报价仅形成快照，未取得连续同规格净价，不能宣称推理服务长期涨价或持续降价；成本下降也不自动等于终端客户付费毛利提高。

## 4. 共同口径或比较单位：拟扫描行

本表为建议，未写入扫描清单；数字阈值由具体任务 SLA 提供，不自行设全行业门槛。来源日期统一为核验日，历史公告日期另在证据及清单注明。

| 对象/指标 | 定义与公开读数状态 | 来源（完整 URL） | 频率 | 面板类别 |
| --- | --- | --- | --- | --- |
| 共用 TTFT | 请求发出至首输出，含排队；记录中位和尾延迟；有基准，无统一生产读数 | https://docs.vllm.ai/en/stable/cli/bench/serve/ | 引擎更新/周 | 固定负载资源成本 |
| 共用 TPOT/ITL | 首输出后耗时除剩余输出数；ITL 另列，短输出除零样本排除并计数 | https://docs.vllm.ai/en/stable/benchmarking/cli/ | 引擎更新/周 | 固定负载资源成本 |
| 共用并发/批大小 | 活跃请求、排队、到达率与调度 Token 批量分别记录 | https://docs.sglang.io/docs/developer_guide/bench_serving | 引擎更新/周 | 可收费算力与实际利用率 |
| 共用上下文 | 记录实际输入/输出分布、共享前缀、窗口上限；基准配置可取 | https://github.com/SemiAnalysisAI/InferenceX | 每次运行/月 | 固定负载资源成本 |
| C05/C07 KV 命中 | 可复用输入 Token 命中/符合缓存资格输入 Token；分层及字节命中另列；生产值未核实 | https://docs.sglang.io/docs/advanced_features/hicache_design | 周 | 固定负载资源成本 |
| C05 KV 驻留 | 每有效任务的峰值 GPU KV 字节、占用时间、淘汰与重计算；需客户遥测 | https://docs.nvidia.com/dynamo/ | 周 | 固定负载资源成本 |
| 共用有效输出吞吐 | 满足质量及时延的输出 Token/全部分配 GPU 秒；输入吞吐另列 | https://mlcommons.org/benchmarks/inference-datacenter/ | 每轮/季度 | 可收费算力与实际利用率 |
| 共用资源单位成本 | 同任务质量和 SLA 下 GPU/CPU/存储/网络费用；自有折旧与租赁分开 | https://inferencex.com/ | 月 | 固定负载资源成本 |
| 共用每成功任务成本 | 全链路含失败重试成本/成功任务；公开可比生产值未核实 | https://mlcommons.org/2026/09/mlperf-inference-v6-1-results/ | 月/季度 | 固定负载资源成本 |
| D02 非缓存输入价格 | 固定模型、地区、上下文档与等级，美元/百万 Token | https://platform.claude.com/docs/en/about-claude/pricing | 周/调价时 | 固定负载资源成本 |
| D02 输出价格 | 推理/可见输出按计费规则分列；不把隐藏思考 Token 遗漏 | https://cloud.google.com/vertex-ai/generative-ai/pricing | 周/调价时 | 固定负载资源成本 |
| D02 缓存读写价格 | 写入、命中、有效期和容量时间费分列；折扣适用条件留档 | https://platform.claude.com/docs/en/about-claude/pricing | 周/调价时 | 固定负载资源成本 |
| D02 批量价格 | 异步输入/输出/缓存分类价与完成窗口，不等同在线服务 | https://docs.fireworks.ai/guides/batch-inference | 周/调价时 | 固定负载资源成本 |
| D02 托管/保留容量 | 模型、区域、按量或保留容量、折扣与空闲费用分别记录 | https://aws.amazon.com/bedrock/pricing/ | 周/调价时 | 实际资本投入与租赁 |
| D02 消耗量 | 固定模型样本输入/输出/缓存、批量及付费标记；公开拆分未核实 | https://openrouter.ai/rankings | 周 | 终端付费与推理后毛利 |
| D02 实现毛利 | 实付收入减模型/基础设施/检索/工具成本；原始账单未核实 | https://www.together.ai/pricing | 月/季度 | 终端付费与推理后毛利 |
| C03 主机资源 | 同任务核秒、内存占用、工具调用与 DPU 卸载前后；生产值未核实 | https://docs.nvidia.com/dynamo/ | 月/平台更新 | 固定负载资源成本 |
| C05 HBM 同代价格 | 固定代际、堆叠、容量、带宽及认证客户的净合约价和交期；公开未核实 | https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-FY26-Prepared-Remarks.pdf | 季/月 | 同规格价格与交期 |
| DRAM/SOCAMM 净价 | 固定颗粒、容量、速率、模组与认证；摘要仅品类预测，成交未核实 | https://www.trendforce.com/presscenter/news/20260930-13258.html | 月/季度 | 同规格价格与交期 |
| C07 SSD 净价/交期 | 同容量、TLC/QLC、耐久度、接口及认证的净价、订单至收货日；未核实 | https://www.trendforce.com/presscenter/news/20260930-13258.html | 月/季度 | 同规格价格与交期 |
| C07 SSD 合格供给 | 指定产品合格出货、客户配额与已交付量；总 NAND 位元不替代 | https://investors.micron.com/ | 季度/事件 | 合格产能 |
| C08 接口芯片 | 按内存拓扑记 BOM、认证版本、合格产出及缺货；产品读数未核实 | https://www.rambus.com/second-quarter-2026-financial-results/ | 季度 | 合格产能 |
| C35 KV 传输 | 同任务跨节点字节、尾延迟与有效链路吞吐，Scale-up/out 分开 | https://docs.nvidia.com/dynamo/ | 月/部署变化 | 固定负载资源成本 |
| C36 AEC 链路 | 按协议、长度、速率、客户记验收及复购；推理独立出货未核实 | https://www.sec.gov/Archives/edgar/data/1807794/000162828026059795/credoq12027ex-991.htm | 季度 | 新增订单质量 |
| C47 PCIe 产品 | 同型号净价、客户复购、认证迁移工时；区别公司产品组合 ASP | https://ir.asteralabs.com/static-files/ef91a4ca-5865-4a09-9d2c-a69c4c202722 | 季度 | 新增订单质量 |
| KV 池/分层缓存 | 每成功任务卸载字节、读放大、重计算和总成本；生产读数未核实 | https://www.marvell.com/blogs/marvell-structera-cxl-portfolio.html | 季度/部署变化 | 固定负载资源成本 |
| 存储平台收费权 | 同客户同配置净价、续约、迁移耗时及产品投入回报；未核实 | https://www.everpuredata.com/company/newsroom/letters/everpure-statement-pricing-increase.html | 季度 | 终端付费与推理后毛利 |
| 软件平台收费权 | 同客户续约/扩容、折后价、迁移成本及扣算力贡献利润；未核实 | https://www.baseten.co/pricing/ ; https://www.together.ai/pricing | 季度 | 终端付费与推理后毛利 |

价格与财报来源是监测入口，不保证提供表内全部字段；缺客户合同或遥测时保留“未核实”，不能以市场预测补齐。

## 5. 对既有档案的补算建议

| 对象 | 建议新增段与领先指标接入 | 数据来源与判定条件 |
| --- | --- | --- |
| C03 | “智能体编排、检索与数据搬运 CPU 净增量”；接入 TTFT、并发、主机核秒及每任务成本 | Dynamo、vLLM、Dell RDMA 文档；固定任务比较卸载前后，不沿用恒定 CPU:GPU 比例 |
| C05 | “KV 容量与带宽双约束”；接入上下文、KV 命中/驻留、TPOT、有效吞吐及同代价格 | Micron 法说、SGLang HiCache、MLPerf；权重、KV 与碎片分别计量，保留架构差异 |
| C07 | “企业 SSD 型号—认证—配额—净价—到货链”；接入缓存命中、SSD 吞吐和每任务成本 | Micron 出货、Kioxia 投资者材料、TrendForce 公开摘要；只有产品级短缺闭环才重新审议 A |
| C08 | “DDR 模组与 LPDDR/SOCAMM 的接口 BOM 差异”；接入并发/主机容量与合格产出 | Rambus 产品披露及主机平台规格；不能将所有主机内存容量增长乘同一个接口芯片含量 |
| C35 | “prefill/decode 分离的网络拓扑”；接入 KV 传输字节、TTFT、尾延迟与有效吞吐 | Dynamo、Broadcom 产品公告、NVIDIA 财报；推理用途出货与网络总收入分列 |
| C36 | “以太网 AEC 的部署与替代”；接入有效链路吞吐、错误重传、链路净价和客户复购 | Credo 财报与客户验收材料；需证明认证迁移成本及同产品价格，不能只看公司毛利 |
| C47 | 暂仅提出建档所需字段，不声称已有领先指标段；接入 PCIe 传输、吞吐及复购 | Astera 产品披露和季报；与 C36 重叠产品去重，Switch、Retimer、CXL 控制器分列 |
| map/14、map/15 | 分层缓存与商业化主体观察；接入成功任务成本、迁移成本、续约与贡献利润 | Inferact、RadixArk、VAST、WEKA、云与服务商价目表；无公开载体或租金则维持观察 |
| D02 与交付账本 | 建议增加分类价格/流量及固定任务资源侧表；不改原有交付节点 | Anthropic、Google、AWS、Fireworks 与 OpenRouter；总 Token、总签约容量均不代替付费需求 |

【推断】升级审议需具名产品和客户交易证据，优先取同规格合约净价、履约交期、配额及合格产出；收费权则取迁移代价、复购、实现净价与投入回报。新增议题还需证明没有被现有 C 重复覆盖。

## 6. 被否定的候选与假说

| 否定项 | 理由与停止的无效研究 | 重新打开的证据 |
| --- | --- | --- |
| 推理数据路径整体新编号 | 主题没有单一可交付产品或拿租主体；停止汇总全链路收入当市场空间 | 出现可单独定义、未被既有 C 覆盖的产品约束 |
| NAND 涨价即可升级 C07 | 行业与混合 ASP 不能固定规格；停止重复引用同份市场预测充当多方验证 | 客户/供应商披露同规格 SSD 配给、净价或交期及原因 |
| PD 分离必增 Scale-up 与 CPU | KV 可能经过 Scale-out，DPU/RDMA 可减少 CPU 搬运；停止统一资源倍数外推 | 固定负载、相同服务目标下的拓扑和资源实测 |
| SSD/CXL 完全替代 HBM | 较冷状态下沉不能消除热数据与权重访问的带宽/延迟要求 | 满足相同质量和尾延迟的完整任务复测 |
| 开源采用或融资证明收费权 | 免费使用、社区贡献和估值不能证明续约与超额回报 | 付费客户迁移成本、复购、净价与产品回报序列 |

否定的是证据不足的立项路径或普遍命题，不是否定产品用途；不得据此推导相关公司的股价或买卖结论。

## 7. 来源清单

清单均为原始机构、供应商、开源项目或基准维护者；TrendForce 仅使用公开摘要。动态入口日期为访问日；联合公告不计作双方独立确认，Kioxia 转述 TechInsights 不重复计独立来源。

- MLCommons 最新结果公告：https://mlcommons.org/2026/09/mlperf-inference-v6-1-results/ ，2026-09-16。
- MLCommons 数据中心结果页：https://mlcommons.org/benchmarks/inference-datacenter/ ，2026-10-09 访问。
- InferenceMAX 原始方法：https://inferencex.semianalysis.com/blog/inferencemax-open-source-inference-benchmarking ，2025-10-09。
- InferenceX 代码与面板：https://github.com/SemiAnalysisAI/InferenceX ；https://inferencex.com/ ，2026-10-09 访问。
- vLLM 基准文档：https://docs.vllm.ai/en/stable/benchmarking/cli/ ；https://docs.vllm.ai/en/stable/cli/bench/serve/ ，2026-10-09 访问。
- SGLang 基准与缓存：https://docs.sglang.io/docs/developer_guide/bench_serving ；https://docs.sglang.io/docs/advanced_features/hicache_design ，2026-10-09 访问。
- NVIDIA Dynamo：https://docs.nvidia.com/dynamo/ ，2026-10-09 访问。
- TensorRT-LLM 项目：https://github.com/NVIDIA/TensorRT-LLM ，2026-10-09 访问。
- NVIDIA 商业支持：https://www.nvidia.com/en-us/data-center/products/ai-enterprise/ ，2026-10-09 访问。
- Micron 财报：https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm ，2026-09-30。
- Micron 法说准备稿：https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-FY26-Prepared-Remarks.pdf ，2026-09-30；后续入口 https://investors.micron.com/ ，2026-10-09 访问。
- Micron SOCAMM2 送样：https://investors.micron.com/news/press-release/2026/Micron-Sets-New-Benchmark-With-the-Worlds-First-High-Capacity-256GB-LPDRAM-SOCAMM2-for-Data-Center-Infrastructure-03-03-2026/default.aspx ，2026-03-03。
- Kioxia 投资者日讲稿：https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia_Investor_Day_2026_en_script.pdf ，2026-06-02。
- SanDisk 财报：https://www.sec.gov/Archives/edgar/data/2023554/000162828026053346/sndkq4-26ex991xpressrelease.htm ，2026-08-05。
- Samsung 财报公告：https://news.samsung.com/global/samsung-electronics-announces-second-quarter-2026-results ，2026-07-30。
- SK hynix 财报公告：https://news.skhynix.com/en/q2-2026-business-results/ ，2026-07-29。
- TrendForce 常规内存与 SSD，公开摘要：https://www.trendforce.com/presscenter/news/20260930-13258.html ，2026-09-30。
- TrendForce HBM，公开摘要：https://www.trendforce.com/presscenter/news/20260929-13255.html ，2026-09-29。
- Everpure 正式调价更新：https://www.everpuredata.com/company/newsroom/letters/everpure-statement-pricing-increase.html ，2026-03-30（原发布 2026-03-25）。
- NetApp 财报：https://investors.netapp.com/news/news-details/2026/NetApp-Reports-First-Quarter-of-Fiscal-Year-2027-Results/default.aspx ，2026-09-02。
- NetApp/SK Telecom 验证：https://www.netapp.com/newsroom/press-releases/news-rel-20260625-215359/ ，2026-06-25。
- VAST 上下文内存：https://www.vastdata.com/press-releases/vast-data-brings-context-memory-to-agentic-ai-bluefield-4 ，2026-01-05。
- WEKA/OCI 产品测试：https://www.weka.io/news/weka-and-oracle-cloud-infrastructure-validate-10x-throughput-gains ，2026-10-09 访问；发布时间未核实。
- Dell 最新存储测试：https://www.dell.com/en-us/blog/faster-gpus-and-smaller-caches-raise-the-bar-for-storage/ ，2026-09-16。
- Dell/NVIDIA 数据路径：https://www.dell.com/en-us/blog/dell-and-nvidia-expand-the-horizons-of-ai-inference/ ，2026-01-05。
- HPE 产品认证与计划：https://www.hpe.com/us/en/newsroom/press-release/2026/03/hpe-accelerates-secure-scalable-production-ready-ai-through-new-innovations-with-nvidia.html ，2026-03-16。
- Broadcom 交换芯片出货：https://investors.broadcom.com/node/63341/pdf ，2025-07-15。
- NVIDIA 财报：https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-second-quarter-fiscal-2027 ，2026-08-26。
- Marvell CXL 产品：https://www.marvell.com/blogs/marvell-structera-cxl-portfolio.html ，2026-08-04。
- Credo 财报：https://www.sec.gov/Archives/edgar/data/1807794/000162828026059795/credoq12027ex-991.htm ，2026-09-01。
- Astera 财报：https://www.asteralabs.com/news/astera-labs-reports-second-quarter-2026-financial-results/ ，2026-08-04。
- Astera 季报：https://ir.asteralabs.com/static-files/ef91a4ca-5865-4a09-9d2c-a69c4c202722 ，2026-08-05。
- Rambus 财报：https://www.rambus.com/second-quarter-2026-financial-results/ ，2026-10-09 访问。
- Inferact 官方：https://inferact.ai/ ，2026-10-09 访问。
- RadixArk 官方：https://www.radixark.com/ ，2026-10-09 访问。
- Together 定价：https://www.together.ai/pricing ，2026-10-09 访问。
- Fireworks 定价：https://docs.fireworks.ai/serverless/pricing ，2026-10-09 访问。
- Fireworks 批量计费：https://docs.fireworks.ai/guides/batch-inference ，2026-10-09 访问。
- Baseten 定价：https://www.baseten.co/pricing/ ，2026-10-09 访问。
- Baseten 缓存计费公告：https://www.baseten.co/resources/changelog/cache-token-pricing-for-model-apis/ ，2026-04-16。
- Anthropic 定价：https://platform.claude.com/docs/en/about-claude/pricing ，2026-10-09 访问。
- Google 托管定价：https://cloud.google.com/vertex-ai/generative-ai/pricing ，2026-10-09 访问；现重定向至 https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing 。
- AWS Bedrock 定价：https://aws.amazon.com/bedrock/pricing/ ，2026-10-09 访问。
- OpenRouter 平台样本：https://openrouter.ai/rankings ，2026-10-09 访问。
