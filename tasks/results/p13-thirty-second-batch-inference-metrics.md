# P13 第三十二批：推理性能与实际成本边界

2026-10-16。第三十二批补推理性能定义、基准可比范围与成本/软件收费权边界；9行应取人工复核回写。累计199行（应取188、主动补核11），234项应取仍46项待审；当前48有读数/213部分/43未取/3待发布。

### client_queue_time：首Token延迟与客户端排队分开

【事实／工具定义，2026-10-16访问】[vLLM bench serve（页面版本v0.31.0）](https://docs.vllm.ai/en/stable/cli/bench/serve/)可分别输出ttft、tpot、itl、e2el、client_queue_time及e2el_including_client_queue，默认百分位为99；平均值不能代替尾延迟。request-rate控制到达速率，max-concurrency限制同时执行数量，后者可能使实际到达率低于设置值。不能只取ttft字段就宣称已包含客户端并发限流等待。

[SGLang在线基准说明](https://docs.sglang.io/docs/developer_guide/bench_serving)还明确：disable-stream时chat completions的TTFT等于总延迟，不能与流式首Token时间直接拼接。D02-3需固定计时起点、客户端等待、服务端排队及流式状态后再取中位数与尾部；本批只核到定义，没有统一生产样本，保持未取。

### TPOT与ITL：公式、短输出和并发的边界

【事实／工具定义】同一SGLang文档将TPOT写为(latency−ttft)/(tokens−1)，ITL为逐Token间隔；JSONL明细可包含input_lens、output_lens、ttfts、itls、generated_texts和errors。TPOT是单请求首Token后的均摊时间，不能替代逐间隔ITL的尾部。

【研究处理规则】输出长度不超过1时分母无效，应单列数量并排除TPOT计算；失败请求、超时和重试继续留在全链路成本及服务质量分母，不因无法算TPOT就删除整个任务。未取得逐请求生产明细，D02-4保持未取。

【事实／工具定义】SGLang报告的Concurrency为全部请求耗时之和除以墙钟时长；它不等同配置的并发上限，也不等同服务器每轮调度Token批大小。request-rate=inf一次放出请求，有限速率使用Poisson到达；排队长度、到达率、活跃请求、调度批大小须分别取数。D02-5仍未取实际生产状态。

### 历史单轮基准与当前AgentX不能拼成同一序列

【事实／历史基准配置】[InferenceMAX原始方法（2025-10-09发布）](https://inferencex.semianalysis.com/blog/inferencemax-open-source-inference-benchmarking)列三组输入/输出：1024/1024（聊天）、1024/8192（推理）、8192/1024（摘要）。每个请求输入长度随机取设定长度的80%—100%；随机Token序列用于避免前缀缓存，request rate设无限而控制最大并发；文中列并发4/8/16/32/64等。这些是历史实验配置，不能写成2026年生产上下文分布或窗口上限。

[当前官方InferenceX仓库](https://github.com/SemiAnalysisAI/InferenceX)与[当前仪表盘入口](https://inferencex.com/)已展示多轮AgentX路径。[当前Standalone说明](https://github.com/SemiAnalysisAI/InferenceX/blob/main/inferencex-e2e/docs/agentx-standalone.md)固定安装agentx-harness 1.0.10，示例模型Kimi-K3、数据集semianalysis_cc_traces_weka_062126、并发8；preset为一小时采样、每lane十次预热、默认随机种子42，准备/预热/排空时间另留。文档说明每个并发点重启服务器，不在同一运行服务器跨点复用；不清缓存。这里记录的是示例与预设，本批没有执行付费推理或生成实测结果。

【判断】历史随机单轮和新多轮轨迹的缓存行为、上下文成长、调度及质量门槛不同；不把2025年TCO图上的点和当前AgentX点相连后计算性能提升。D02-6补全三类历史配置及新方法边界，保持部分；仍缺实际生产输入/输出/共享前缀分布、固定版本的可比观测。

### 有效吞吐：质量门槛与计费GPU时间不能缺项

【事实／基准规则】[MLPerf Datacenter入口](https://mlcommons.org/benchmarks/inference-datacenter/)及[官方Inference规则（本日master快照）](https://github.com/mlcommons/inference_policies/blob/master/inference_rules.adoc)将Server/Interactive的Poisson到达、指定时延约束和Offline一次送入全体样本分开；Closed要求相同参考模型，Open允许不同模型或重训；Available、Preview和RDI也分开。当前规则DeepSeek-R1的Server TTFT/TPOT为2000/80ms，Interactive为1500/15ms，质量目标为FP16参考的99%（参考exact match 81.9132%）；这些是基准门槛，不是本批测得的响应时间或GPU吞吐。

vLLM goodput接受ttft/tpot/e2el目标，但设置时延目标不会自动完成任务质量评估。D02-7需要“满足质量与时延的有效输出Token／全部分配GPU秒”，输入吞吐另列；目前缺同一次运行的原始成功输出、GPU数量、全部分配时段及质量结果，不能把榜单Token/s或宣称的代际倍数直接填入，保持未取。

### Together GPU Clusters：租价不是每成功任务成本

【事实／挂牌报价，访问2026-10-16，生效日未核】[Together价格页](https://www.together.ai/pricing)及同源浏览器表格显示，不同产品各有价格（美元/GPU/小时）：

| 产品／计费方式 | H100 | B200 |
|---|---:|---:|
| Dedicated Inference，按需 | 5.49 | 8.99 |
| GPU Clusters，按需 | 3.99 | 8.19 |
| GPU Clusters，可抢占 | 1.99 | 4.09 |
| GPU Clusters，预留3—30天 | 3.69 | 7.99 |
| GPU Clusters，预留31—90天 | 3.45 | 7.79 |
| GPU Clusters，预留91—180天 | 3.19 | 6.79 |

这不是同一服务在不同时点降价；可抢占、期限、调度与服务保障不同，不混成一条H100价格序列。PTU计算器明确采用连续24/7配置、约43,800分钟/月，并与所选商业模型挂牌价比较；页面默认输出不是任何客户真实流量或已实现节省。未核定区域、机群数量、CPU/存储/网络总账单、失败重试和同质量SLA，D02-8仅因新增租价代理由未取改部分。

历史InferenceMAX TCO图使用建模成本，文中自有硬件分析采用四年经济寿命，并引用作者模型；不是当前购买发票或租赁现金。不能拿不同来源、日期、负载的吞吐乘倒数GPU租价算真实利润；自有折旧和租赁费用不得重复。

### 每成功任务成本与软件收费权仍缺直接证据

【事实／基准范围】[MLPerf v6.1发布说明（2026-09-16）](https://mlcommons.org/2026/09/mlperf-inference-v6-1-results/)及[E2E-RAG方法](https://mlcommons.org/2026/08/endtoend-inference/)将文档摄入与问答分为两个任务。首版使用Offline，Server留待后续；摄入用文档/秒，问答用任务/秒，不能将两类模型加检索/重排系统简化为单一Token/s。问答有准确度门槛及输出长度合规检查，但这不提供供应商实际收入、云账单或美元/成功任务。

【研究处理规则】D02-9必须以全链路成本（含失败/超时/重试、检索与工具）除以质量达标且按时完成的任务数；现有公开入口没有本库固定样本的同次成本及成功数，保持未取。基准定义的质量阈值不能当生产成功率，也不能把Offline吞吐当在线服务保障。

【事实／商业条款】[Baseten价格页](https://www.baseten.co/pricing/)Basic为每月0美元平台起步费、计算按量；Pro/Enterprise可议量价，Enterprise列自托管和定制SLA。该页说明可用开源打包工具Truss部署；套餐可收费、可自托管不证明客户迁移容易或困难。Together的Serverless、PTU、Dedicated与GPU Clusters是不同产品，挂牌价不能证明供应方实际成本或贡献利润。

D02-16实际毛利仍缺账户实收与模型/基础设施/检索/工具成本；D02-17仍缺同客户续约、扩容、折后成交价、迁移投入和扣算力贡献利润，均保持未取。公开页面只有报价不能标为有读数，企业客户标识及营销表述不作续费证据。

【后续取证】按模型版本、数据集、质量门槛、计时边界、硬件数、服务档位与日期保存原始运行键；再取得对应付款/成本记录。此次九行有来源审阅与判定，但只有资源租价增加数值代理，未完成生产性能、真实任务成本或收费权验证，不改变卡点阶段。
