# P13 第三十五批：CPU量价、Arm商用与KV遥测

2026-10-16。第三十五批补CPU量价与分部利润、Arm商用区域及KV/主机遥测边界；6行应取人工复核回写。累计213行（应取202、主动补核11），234项应取仍32项待审；当前47有读数/215部分/42未取/3待发布。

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

### predicted与observed：KV命中率不能跨口径拼接

【事实／技术定义·一手】[SGLang HiCache设计文档](https://docs.sglang.io/docs/advanced_features/hicache_design)（2026-10-16访问，动态文档发布日期未标）将L1设为单实例GPU、L2为该实例本机CPU内存、L3为存储后端；L2不跨实例共享，即使两实例位于同机。L3只有指向同一共享命名空间及配置时才形成跨实例复用；默认本地file目录不自动变为分布式缓存。增大L2容量不代表全机群共享缓存增大。

[Dynamo v1.5.1指标目录](https://docs.nvidia.com/dynamo/v1.5.1/reference/observability/metrics-catalog.md)区分路由时预测的`dynamo_component_router_kv_hit_rate`与响应usage中实际报告的`dynamo_epp_cached_tokens`；后者流式请求需携带usage，否则不记录，缺序列不是零命中。另有tokenizer L1前缀缓存计数，反映文本编码复用，不是模型KV命中，不与HBM/KV节省相加。

[引擎指标对照](https://docs.nvidia.com/dynamo/v1.5.1/reference/observability/metrics-comparison.md)分别列vLLM前缀查询/命中计数、SGLang按来源cached tokens及其他引擎hit-rate字段；同名“命中率”不保证同分母。C05-9的目标仍是实际可复用输入Token命中/符合缓存资格输入Token，同模型、版本、缓存层与时间窗配对；请求命中率、字节命中率、预测重叠和tokenizer命中率分别保留。此批没有客户遥测或符合条件的生产分母，不运行示例制造实测，状态仍未取。

### 主机资源与KV驻留：进程指标不是每任务用量

【事实／工具定义·一手】[Dynamo v1.5.1本地资源监控](https://docs.nvidia.com/dynamo/v1.5.1/reference/observability/local-resource-monitor-local.md)是主机侧工具，不属于Kubernetes部署；提供进程显存GiB、按进程名称分组CPU占用等。CPU占用百分比没有任务边界、统计间隔和核数归一化便不能换成每任务核秒；进程总显存还含权重和其他缓冲，不当每任务KV峰值。

[Forward Pass追踪定义](https://docs.nvidia.com/dynamo/v1.5.1/reference/observability/forward-pass-metrics-traces.md)包含worker、dp_rank、counter_id和排队/调度Token等；默认sampled只留变更的最新记录，full模式亦可能因有界队列而丢记录。counter_id跳号可能来自采样、队列压力、上游丢包或崩溃，不能直接解释为缓存淘汰或任务失败。文档JSON为示例，不是客户运行序列。

【推断／取数要求】C03-7需固定任务、模型、输出质量及完成条件，记录进程CPU累计时间差、工具调用与DPU卸载前后对应资源；C05-10还需任务与共享KV块映射、Token/字节换算参数、驻留时间积分、淘汰及重计算事件，并说明共享前缀如何分摊。块数×块大小须先核单位，不能把Token块当字节。现有方法文档不能回答每有效任务的生产用量；两行继续未取。本批不改变C03/C05阶段、供需、优势、评分、准入或估值方向。
