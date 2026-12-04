# Phase 4 主题候选评估：需求付费与融资质量

核验日：2026-10-09。仅形成候选评估，不改阶段、登记表、扫描清单或公司档案；本主题不建拿租者档案。
口径说明：登记表已收录 D01—D14，部分地图、账本仍称后半组为候选，以登记表为准；两份本日扫描没有名为「本周面板」的段，采用其中需求侧更新及扫描清单的面板分类。
日期说明：引文日期为公告日；未确认刊发日的 SEC 文件及动态定价页统一标核验日，不代表当日发布。金额中的 b 为十亿美元，m 为百万美元；美元为默认币种。
证据说明：【事实】表示原文确有该披露，不表示经济实质已获第三方审计；【共识】为媒体报道；【推断】为本评估判断。「独立来源」按原始披露主体计，同稿转载和交易双方互相转述不重复计数。

## 0. 建议表

| 对象 | 动作 | 一句依据 | 证据等级 | 主属性 |
|---|---|---|---|---|
| C01 GPU/CUDA | 既有档案补算 | 将供应商投资、认股权证及兜底采购从独立客户需求中分列，重算收费权证据链 | 公司级 | 技术-生态收费权 |
| C05 HBM | 既有档案补算 | 将终端付费、可取消订单与实际消耗关联，不把融资支持的 GPU 采购等同 HBM 持续紧缺 | 公司级 | 物理短缺 |
| C52 电力可得性/IPP | 既有档案补算 | 把资金到位、合同电力、通电验收与实际收费算力拆开 | 公司级 | 区域交付权 |
| C63 电气承包/EPC | 既有档案补算 | 增加客户融资关闭、付款担保、取消赔偿和已收工程款字段 | 公司级 | 区域交付权 |
| C66 云厂 Capex 与交付节奏 | 维持观察 | 财务依赖影响交付可信度，尚非产品级拿租证据 | 公司级 | 需求或金融约束 |
| 非关联终端付费 | 维持观察 | 收入与年化收入可以跟踪，穿透资本支持后的独立付款尚不完整 | 公司级 | 需求或金融约束 |
| D11 推理后毛利 | 维持观察 | 产品收入和推理全成本没有匹配披露，只能建立有边界的代理读数 | 公司级 | 需求或金融约束 |
| 融资质量及项目偿付链 | 维持观察 | 借款条款、起租条件和抵押资产可观察，独立租金与投资载体不充分 | 公司级 | 需求或金融约束 |
| 每股现金与估值预期 | 维持观察 | 企业增长不能代替股东现金回报，仍需稀释、租赁与隐含年限桥接 | 公司级 | 需求或金融约束 |
| 融资估值或 ARR 增长直接证明收费权 | 否定 | 不能证明客户切换成本、复购、净价或资本回报 | 行业叙事 | 需求或金融约束 |
| RPO、合同 MW 直接作为上线收入 | 否定 | 履约、交付、验收和收入确认属于不同节点 | 公司级 | 区域交付权 |
| 租赁商高报表毛利就是 D11 | 否定 | GPU 折旧可能列在毛利线下，且租赁服务不等于模型推理 | 公司级 | 需求或金融约束 |
| 客户与供应商有资本关系即全部虚假需求 | 否定 | 资本支持不能自动否定服务交付和外部最终付款，必须逐笔穿透 | 行业叙事 | 需求或金融约束 |

结论：无新编号候选，无升级为 A；因此无拟登记行。表内既有档案的主属性沿用登记，不据本次公司级财务证据重判阶段。

## 1. 解读与边界

覆盖链条：终端用户付款 → 模型净收入 → 云和算力采购 → 已承诺资金 → 满足提款条件 → 项目建设 → 验收、起租及收费 → 股东每股现金。
核心检验是收入能否持续转成独立现金，以及资本开支由谁承担、由谁追索；融资安排同时影响需求质量和交付兑现，不能合并为单一需求分数。
不覆盖：以融资估值建立拿租者档案，以股价判断 S 阶段，以阶段推断估值，或以排队年数推断建设周期。情景只列举，不附概率或买卖指令。
资本关系与会计关联方分别登记：少数股权、供应商认股权证、收入分成、共同控制、项目担保和普通客户合同不能混称「关联收入」。
评级衡量未来扩张对外部资金的依赖，不是信用评级或偿付能力结论；未公开信息保持「未核实」，不能填零。法律追索以签署协议及附属担保为准。

## 2. 仓库核对

- `docs/2026-10-09-phase4-plan.md:5`、`:19` 将主题与 C 编号区分；`docs/2026-10-09-coverage-review-response.md:73`、`:79` 将本主题定位为跨链付费与融资检验。
- `reviews/2026-10-09-candidate-MFC.md:1` 起提供结论先行的先例；本评估采用其建议、证据、共同口径和否定项结构，不复制其产品级结论。
- `constraints/_register.md:120` 是登记列结构；`:122` 的 C63、`:124` 的 C65 为区域交付，`:125` 的 C66 是需求财务观察项；`:136`—`:153` 已登记 D01—D14。
- `constraints/_register.md:188`—`:190` 的资金合同地图索引不能替代项目融资台账；本次不因读数增多而给 C66 赋产业阶段。
- `signals/_delivery-ledger.md:5`—`:15` 已定义从投资到交付的节点，`:25`—`:153` 有云、租赁商及项目样本；`:159`—`:174` 的付费表仍缺非关联拆分。
- `signals/_delivery-ledger.md:183`—`:196` 把已登记的 D07—D14 称为候选，需后续同步；账本缺借款分期、提款条件、担保追索及同一资本链去重键。
- `map/11-模型与应用-需求侧指标.md:7`、`:36`—`:57` 的前后组状态不一致；`:24`—`:32` 已画出需求链，缺净收入/总额法、平台抽成、固定工作负载成本和 D11 不可得边界。
- `map/17-资金合同与交付.md:21`—`:27` 已关联 C52/C63/C65/C66，`:31`—`:49` 有交付链与合同风险，缺可提款验证、租赁起算和抵押资产重复计算检查。
- `signals/_scan-list.md:422`—`:472` 覆盖 D01—D06，`:480`—`:487` 覆盖 D07—D14；`:484` 的 D11 未取数，D05 的月收入放在每股现金面板存在口径错位。
- `signals/2026-10-09-scan-a.md:17`、`:67` 与 `signals/2026-10-09-scan-b.md:15`、`:62` 分别提供需求更新与异常；本评估补来源，不重写已交付扫描。
- C01 的需求/指标/估值段位于 `constraints/C01-gpu-cuda.md:30`、`:89`、`:99`；C05 位于 `constraints/C05-hbm.md:56`、`:95`、`:187`，适合增加付费与订单质量桥接。
- C52 位于 `constraints/C52-power-availability-ipp.md:33`、`:64`、`:125`；C63 位于 `constraints/C63-electrical-contractors.md:32`、`:42`、`:101`，适合增加融资到交付的责任链。

## 3. 证据

### 3.1 付费真实性与资本关系

【事实｜实绩口径披露】OpenAI（非上市）自述年化收入从 2023 年 $2b、2024 年 $6b 增至 2025 年超过 $20b（来源：https://openai.com/index/a-business-that-scales-with-the-value-of-intelligence/，2026-01-18）。这是经营者陈述，非审计收入，年度年化端点不能直接求和。〔发行人原始披露；非独立验证〕
【共识｜实绩报道】媒体称 OpenAI 改为扣除合作伙伴分成后，ARR 约 $50b，旧口径约 $70b（来源：https://www.axios.com/2026/10/08/openai-50-billion-arr-anthropic-revenue-accounting，2026-10-08）。未取得同口径原始财表；不据此判断需求下降。〔媒体报道；独立性未核实〕
【事实｜实绩口径披露/融资】Anthropic（非上市）公告运行收入超过 $47b、完成 $65b 融资（来源：https://www.anthropic.com/news/series-h，2026-05-28）。前者是公司自述年化口径，后者不是客户收入；现金交割及资金受限情况未核实。〔发行人原始披露；非独立验证〕
【共识｜实绩报道】Anthropic 后续约 $65b 年化收入报道（来源：https://www.axios.com/2026/08/17/anthropic-revenue-run-rate-ipo-openai，2026-08-17）追溯至同一媒体线索；不把转载当独立佐证，不用该数替代公司披露。〔媒体报道；独立性未核实〕
【事实｜实绩】Microsoft（MSFT，Nasdaq）披露 AI 业务年化收入超过 $37b、同比增长 123%（来源：https://news.microsoft.com/source/2026/04/29/microsoft-cloud-and-ai-strength-fuels-third-quarter-results，2026-04-29）。AI 业务边界不是 Azure 全部收入，也不是终端客户净付款。〔发行人原始披露；非独立验证〕
【事实｜实绩/合同】Microsoft 后续季度 Azure 增长 43%，商业 RPO 为 $678b（来源：https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4，2026-07-29）。RPO 是商业业务口径，不能称为 AI 收入或全部 Azure backlog。〔发行人原始披露；非独立验证〕
【事实｜实绩口径披露】Microsoft 称全年云收入接近九成来自前沿模型实验室之外（同上）；这不等于排除了所有资本支持或会计关联交易，也不能反推出单一实验室的收入占比。〔发行人原始披露；非独立验证〕
【事实｜合同】Google Cloud（Alphabet，GOOGL/GOOG，Nasdaq）RPO 为 $513.9b（来源：https://www.sec.gov/Archives/edgar/data/1652044/000165204426000071/goog-20260630.htm，2026-10-09）。云业务大客户 RPO 占比及已收款占比未核实，不用合并报表客户集中度代替。〔发行人原始披露；非独立验证〕
【事实｜合同】Amazon（AMZN，Nasdaq）剩余超过一年的履约承诺约 $496b，主要与 AWS 有关，加权剩余期限约 6.4 年（来源：https://www.sec.gov/Archives/edgar/data/1018724/000101872426000026/amzn-20260630.htm，2026-10-09）。其定义与其他云 RPO 不完全相同；AWS 大客户占比未核实。〔发行人原始披露；非独立验证〕
【事实｜合同】Oracle（ORCL，NYSE）RPO 达 $664b（来源：https://investor.oracle.com/investor-news/news-details/2026/Oracle-Announces-Q1-Results-Driven-by-Triple-Digit-Growth-in-Cloud-Infrastructure-Revenues/default.aspx，2026-09-10）。大客户占比、取消保护和现金收取不能由总额推出。〔发行人原始披露；非独立验证〕
【事实｜合同】OpenAI 与 Oracle 公告新增开发 4.5GW 数据中心容量（来源：https://openai.com/index/stargate-advances-with-partnership-with-oracle/，2025-07-22）。这是合同容量，非通电验收；流传的合同美元总额与 Oracle RPO 对应关系未核实。〔发行人原始披露；非独立验证〕
【事实｜计划】NVIDIA（NVDA，Nasdaq）与 OpenAI 原意向为部署 10GW、分期投资最高 $100b（来源：http://nvidianews.nvidia.com/news/openai-and-nvidia-announce-strategic-partnership-to-deploy-10gw-of-nvidia-systems，2025-09-22）。意向上限不计入可提款资金。〔发行人原始披露；非独立验证〕
【事实｜融资公告】OpenAI 后续公布融资 $110b，其中 NVIDIA $30b、Amazon $50b、SoftBank（9984，东京证券交易所）$30b（来源：https://openai.com/index/scaling-ai-for-everyone/，2026-02-27）。不得把 NVIDIA 新轮融资与原意向上限相加；逐笔实缴和用途仍待穿透。〔发行人原始披露；非独立验证〕
【事实｜合同】AMD（AMD，Nasdaq）向 OpenAI 授予最高 160m 股、每股行权价 $0.01 的分期认股权证，与采购部署里程碑挂钩（来源：https://ir.amd.com/financial-information/sec-filings/content/0001193125-25-230895/d28189d8k.htm，2025-10-06）。〔发行人原始披露；非独立验证〕
【事实｜会计政策】AMD 将相关授予价值随对应销售确认为收入减项（来源：https://ir.amd.com/financial-information/sec-filings/content/0000002488-25-000166/amd-20250927.htm，2026-10-09）。研究采购净价须含这类非现金客户激励，不能只看设备目录价。〔发行人原始披露；非独立验证〕
【事实｜合同】新协议下 Microsoft 不再向 OpenAI 支付收入分成，OpenAI 向 Microsoft 的分成延续至 2030 年且设上限（来源：https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/，2026-04-27）。分成率与上限未公开，旧关系图不能继续原样使用。〔发行人原始披露；非独立验证〕
【事实｜合同】CoreWeave（CRWV，Nasdaq）与 NVIDIA 的剩余未售容量安排初始价值 $6.3b，持续至 2032-04-13，附服务交付及终止条件（来源：https://www.sec.gov/Archives/edgar/data/1769628/000176962825000047/crwv-20250909.htm，2025-09-15）。兜底客户不等同独立终端需求。〔发行人原始披露；非独立验证〕
【事实｜融资】NVIDIA 向 CoreWeave 投资 $2b（来源：https://nvidianews.nvidia.com/news/nvidia-and-coreweave-strengthen-collaboration-to-accelerate-buildout-of-ai-factories，2026-01-26）。股东、设备供应商、容量购买者须作为不同交易边登记。〔发行人原始披露；非独立验证〕
【事实｜合同】CoreWeave 公告 OpenAI 累计合同金额最高 $22.4b（来源：https://investors.coreweave.com/news/news-details/2025/CoreWeave-Reports-Strong-Third-Quarter-2025-Results/，2026-10-09）。属于跨期合同；验收及现金到账明细未完整核实，不将合同额当收入。〔发行人原始披露；非独立验证〕
【事实｜合同/股权交付】CoreWeave 向 OpenAI 发行价值 $350m 的股票作为商业协议的一部分（来源：https://www.sec.gov/Archives/edgar/data/1769628/000176962825000014/crwv-20250331.htm，2026-10-09）。这是客户持股关系，不能误计为 OpenAI 同额现金注资。〔发行人原始披露；非独立验证〕
【事实｜合同】Nebius（NBIS，Nasdaq）与 Microsoft 披露多年 AI 基础设施协议（来源：https://nebius.com/newsroom/nebius-announces-multi-billion-dollar-agreement-with-microsoft-for-ai-infrastructure，2025-09-08）。交付及可用性影响履约，金额上限不能替代已上线收入。〔发行人原始披露；非独立验证〕
【事实｜合同】协议基本价值 $17.4b、潜在最高 $19.4b，履约至 2031 年（来源：https://assets.nebius.com/assets/86625727-9e66-46c1-af79-c27d57434e3c/25-25580-1_Nebius%20Group%20N.V._6-K.pdf?cache-buster=2025-09-08T21%3A23%3A09.625Z，2025-09-08）。〔发行人原始披露；非独立验证〕
【事实｜实绩】xAI（原非上市）已纳入 SpaceX（SPCX，Nasdaq）披露范围，其 AI 分部季度收入 $2.561b，其中广告 $0.367b、AI 解决方案及基础设施 $2.194b（来源：https://www.sec.gov/Archives/edgar/data/1181412/000162828026052515/earningsreleaseq22608042.htm，2026-10-09）。不能全部称为 Grok 用户付款。〔发行人原始披露；非独立验证〕
【事实｜关联交易披露】SpaceX 文件列出与 Tesla（TSLA，Nasdaq）等共同控制或管理关系主体的交易（来源：https://www.sec.gov/Archives/edgar/data/1181412/000162828026040874/spacexukfwp.htm，2026-10-09）。应保留广告、算力、设备及关联交易分类；xAI 独立年化净收入未核实。〔发行人原始披露；非独立验证〕
【推断】OpenAI、Anthropic、Microsoft、Alphabet、Amazon、Oracle 的原始披露是不同来源主体，但均为利益相关发行人；资本链内相互公告只能证实安排存在，不能独立证实最终客户支付能力。
【推断】最低拆分应为：无已知资本支持的外部客户／存在资本或采购支持但非会计关联方／会计关联方／无法分类。公开财报暂不足以计算这四类的完整金额；不能默认第一类等于总收入。

### 3.2 Token 单价、折旧与 D11 可得性

【事实｜报价】GPT-4.1 发布价格为每百万 Token 输入 $2、输出 $8、缓存输入 $0.50（来源：https://openai.com/index/gpt-4-1/，2025-04-14）；Batch 折扣 50%（同上）。这是历史锚点，不是所有模型的统一价格。〔发行人原始披露；非独立验证〕
【事实｜报价】当前 GPT-6.1-sol 标准短上下文输入 $2、输出 $10、缓存读取 $0.10；批量输入 $1、输出 $5（来源：https://developers.openai.com/api/docs/pricing，2026-10-09）。均按每百万 Token；独立缓存写入、长上下文等需另列。〔发行人原始披露；非独立验证〕
【推断】以上是同类通用模型跨代报价锚点，不是质量相同的时间序列；不能把旧模型输出价与新模型缓存价比较，亦不能由部分缓存降价得出所有工作负载降价。
【事实｜报价】Claude Sonnet 4.5 发布价每百万 Token 输入 $3、输出 $15（来源：https://www.anthropic.com/news/claude-sonnet-4-5，2025-09-29）。当前 Sonnet 5.5 标准价分别 $2、$10（来源：https://platform.claude.com/docs/en/about-claude/pricing，2026-10-09）。〔发行人原始披露；非独立验证〕
【事实｜报价】Sonnet 5.5 缓存读取 $0.10、短时缓存写入 $2.50、较长缓存写入 $4，批量输入/输出 $1/$5，均按每百万 Token（同上）。缓存存活期及命中率必须进入任务成本。〔发行人原始披露；非独立验证〕
【事实｜产品说明】Anthropic 提示 Sonnet 5 分词器对相同文本可能增加约 30% Token（来源：https://platform.claude.com/docs/en/docs/about-claude/models/whats-new-sonnet-5，2026-10-09）。因此名义 Token 单价变化不能直接变为同文本成本变化。〔发行人原始披露；非独立验证〕
【事实｜报价】Gemini 2.5 的历史隐式缓存折扣为 75%（来源：https://developers.googleblog.com/en/gemini-2-5-models-now-support-implicit-caching/，2025-05-08）。该记录用于缓存政策历史，不替代发布时完整标准价快照。〔发行人原始披露；非独立验证〕
【事实｜报价】当前 Gemini 2.5 Pro 短上下文输入/输出为每百万 Token $1.25/$10、缓存 $0.125，存储每百万 Token 每小时 $4.50（来源：https://ai.google.dev/gemini-api/docs/pricing，2026-10-09）；Batch 输入/输出 $0.625/$5（同上）。长上下文单列。〔发行人原始披露；非独立验证〕
【事实｜报价】Google 曾对短上下文 Gemini 1.5 Pro 的输入、输出及增量缓存价格分别下调 64%、52%、64%（来源：https://developers.googleblog.com/en/updated-gemini-models-reduced-15-pro-pricing-increased-rate-limits-and-more/，2024-09-24），生效日为 2024-10-01（同上）。〔发行人原始披露；非独立验证〕
【推断】Google Pro 系列能确认历史降价事件，但发布时完整价格档案、各厂商全部折扣生效日和大客户实付折扣仍有缺口；上述可支持历史锚点对照，尚不支持「同等级模型单价持续下降」的完整指数。
【事实｜实绩】CoreWeave 季度收入 $2,575m、收入成本 $879m、技术与基础设施费用 $1,507m（来源：https://investors.coreweave.com/news/news-details/2026/CoreWeave-Reports-Strong-Second-Quarter-2026-Results/default.aspx，2026-08-11）。〔发行人原始披露；非独立验证〕
【推断｜复算】由上述披露，收入减收入成本为约 65.9%；再减技术与基础设施费用约为 7.3%（同上）。前者遗漏主要 GPU 折旧，后者包含其他人员和技术成本，两者均不命名为推理后毛利。
【事实｜会计政策】CoreWeave 的技术设备折旧年限为 6 年（来源：https://www.sec.gov/Archives/edgar/data/1769628/000176962826000104/crwv-20251231.htm，2026-10-09）；技术与基础设施费用包含相关折旧（来源：https://www.sec.gov/Archives/edgar/data/1769628/000176962826000366/crwv-20260630.htm，2026-10-09）。〔发行人原始披露；非独立验证〕
【事实｜会计政策】Nebius 本年将服务器及网络设备使用年限由 4 年延至 5 年（来源：https://assets.nebius.com/assets/a6ecfd85-a6cb-4967-8ef7-9a25bd261f9c/SHLQ226.pdf?cache-buster=2026-08-12T11%3A54%3A46.695Z，2026-08-12）。〔发行人原始披露；非独立验证〕
【事实｜实绩】Nebius 季度集团收入 $582.3m、收入成本 $133.6m、折旧摊销 $259.7m（同上）。【推断｜复算】未扣折旧代理约 77.1%，扣全部折旧代理约 32.5%（同上），但集团成本不能当 AI 分部成本，需标为集团代理。〔发行人原始披露；非独立验证〕
【事实｜会计政策】Microsoft 自相应财年将服务器及网络设备折旧由 4 年延至 6 年（来源：https://www.sec.gov/Archives/edgar/data/789019/000095017023035122/msft-20230630.htm，2026-10-09）；这是估计变更，不是即时设备性能提高。〔发行人原始披露；非独立验证〕
【事实｜会计政策】Alphabet 将服务器及部分网络设备年限调整至 6 年（来源：https://www.sec.gov/Archives/edgar/data/1652044/000130817924000614/lgoog2023_ars.pdf，2026-10-09）。〔发行人原始披露；非独立验证〕
【事实｜会计政策】Amazon 先由 5 年延至 6 年，后将部分设备由 6 年缩至 5 年（来源：https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm，2026-10-09）。不能只记录延长而遗漏缩短。〔发行人原始披露；非独立验证〕
【事实｜会计政策】Meta（META，Nasdaq）将部分服务器和网络设备年限调整至 5.5 年（来源：https://www.sec.gov/Archives/edgar/data/1326801/000132680125000014/meta-12312024xexhibit991.htm，2025-01-29）。跨公司比较需统一资产类别、购置批次和残值。〔发行人原始披露；非独立验证〕
【推断】D11 真值需要同一产品净收入，扣推理设备折旧或租金、电力、网络、推理运维及可归属成本；同时披露训练成本是否排除。订阅、API、广告和基础设施销售不得混算。
【推断】目前能取：云/租赁商收入与已披露费用、设备年限、公开请求报价、局部任务成本。不能取：模型产品净实收、完整推理成本分摊、全部返利、质量调整后的已付费 Token、稳定产品级推理毛利。
【推断】建议 D11a「收入－直接服务成本－尚未计入的服务设备折旧」，仅有可分配数据时计算；D11b 保留集团代理并标不等价；D11c 用固定任务的实际 API 账单，属于客户资源成本，不是供应商毛利。
独立性：价格证据来自 OpenAI、Anthropic、Google；成本及年限来自 CoreWeave、Nebius、各云原始财报。多个发行人政策变化可相互比较，但不能彼此验证某家的真实产品成本。

### 3.3 融资质量、现金覆盖及追索链

统一口径：经营现金流为合并现金流量表 OCF；现金资本支出为购建 PP&E，Amazon 同时列毛额和出售/激励后净额；TTM 为最近可得连续期间，不能混用年度指引。分子分母均包含非 AI 业务。
Meta 的 TTM 采用全年加本期半年度减上年半年度；其基期 OCF $115,800m、现金购建 $69,691m（来源：https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Fourth-Quarter-and-Full-Year-2025-Results/，2026-01-28）。
| 主体及期末 | 【事实｜实绩】TTM OCF / 现金 Capex；【推断】覆盖倍数 | 原始来源（发行人；非独立验证） |
|---|---|---|
| Microsoft，六月末 | $182,935m / $115,948m；约 1.58 倍 | （来源：https://www.microsoft.com/en-us/investor/earnings/fy-2026-q4/press-release-webcast，2026-07-29） |
| Alphabet，六月末 | $185,675m / $132,402m；约 1.40 倍 | （来源：https://s206.q4cdn.com/479360582/files/doc_news/2026/Jul/22/attachments/2026q2-alphabet-earnings-release.pdf，2026-07-22） |
| Amazon，六月末 | $161,403m / 毛额 $173,028m；约 0.93 倍；净额 $169,007m 时约 0.96 倍 | （来源：https://www.sec.gov/Archives/edgar/data/1018724/000101872426000026/amzn-20260630.htm，2026-10-09） |
| Meta，六月末 | 由半年度滚动复算 $130,301m / $89,325m；约 1.46 倍 | （来源：https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Second-Quarter-2026-Results/，2026-07-29） |
| Oracle，八月末 | $46,940m / $75,660m；约 0.62 倍 | （来源：https://investor.oracle.com/investor-news/news-details/2026/Oracle-Announces-Q1-Results-Driven-by-Triple-Digit-Growth-in-Cloud-Infrastructure-Revenues/default.aspx，2026-09-10） |
【事实｜实绩】Oracle 最近年度末季及本季分别含带重要融资成分的客户预付款 $4,592m、$11,363m（同上）。【推断｜复算】剔除这两项后的 TTM OCF 约 $30,985m，覆盖约 0.41 倍（同上）；只是本次可识别预付款调整，不称为全部内生现金。〔发行人原始披露；非独立验证〕
【推断】现金覆盖超过成本并不证明 AI 投资回报合格；低于成本也不自动等于资金短缺。需同时看现金存量、债务到期、股票回购、项目预付款及履约义务，不将融资租赁新增资产与现金购建重复相加。
【事实｜融资实绩】Oracle 发行 $25b 债券，固定票息区间 4.55%—6.85%，到期分布 2029—2066 年（来源：https://www.sec.gov/Archives/edgar/data/1341439/000119312526037840/d23732d8k.htm，2026-02-04）。公司债融资不是项目已支出。〔发行人原始披露；非独立验证〕
【事实｜融资实绩】Alphabet 半年度发行美元债 $20b、外币债折美元 $31.8b；美元债到期 2029—2066 年，英镑部分最远至 2126 年（来源：https://www.sec.gov/Archives/edgar/data/1652044/000165204426000071/goog-20260630.htm，2026-10-09）。均需按实际币种及对冲后成本比较。〔发行人原始披露；非独立验证〕
【事实｜融资实绩】Amazon 美元债发行 $37b，到期 2028—2076 年，票息 3.85%—6.05%（来源：https://www.sec.gov/Archives/edgar/data/1018724/000101872426000026/amzn-20260630.htm，2026-10-09）。另有外币债，不能拿美元单项作为全部新增债务。〔发行人原始披露；非独立验证〕
【事实｜合同】Amazon 延迟提款额度 $17.5b 的可提取窗口于 2026-09-30 截止（同上）。本核验日已过窗口，最新提款状态未核实，不能继续列为无条件可用额度。〔发行人原始披露；非独立验证〕
【事实｜融资实绩】Meta 新发债 $25b，到期 2031—2066 年，票息 4.55%—6.45%（来源：https://www.sec.gov/Archives/edgar/data/1326801/000162828026050705/meta-20260630.htm，2026-10-09）。公司债与项目公司债分别登记。〔发行人原始披露；非独立验证〕
【事实｜实绩/披露边界】Microsoft 当年现金流表列偿债 $3b，未列可用于本次比较的新债发行现金项目（来源：https://www.microsoft.com/en-us/investor/earnings/fy-2026-q4/press-release-webcast，2026-07-29）。不据此断言没有任何新增债务安排。〔发行人原始披露；非独立验证〕
【事实｜存量合同】Microsoft 历史债券中有到期 2052—2062 年、票息 2.92%—3.04% 的批次（来源：https://www.microsoft.com/investor/reports/ar25/，2026-10-09）。属于存量期限基线，本年新增债券条款未核实。〔发行人原始披露；非独立验证〕
【事实｜项目计划/合同】Hyperion 合资中 Blue Owl（OWL，NYSE）管理资金与 Meta 分别持股 80%/20%，开发成本预计 $27b（来源：https://investor.atmeta.com/investor-news/press-release-details/2025/Meta-Announces-Joint-Venture-with-Funds-Managed-by-Blue-Owl-Capital-to-Develop-Hyperion-Data-Center/，2025-10-21）。〔发行人原始披露；非独立验证〕
【事实｜合同】项目采用私人债券及租赁支持（同上）；上述开发成本不是已发债规模。PIMCO（非独立上市主体）相关融资的已执行本金、票息和债券到期明细本次未核实，不能用媒体总成本代填。〔发行人原始披露；非独立验证〕
【事实｜合同】Meta 披露 Hyperion 初始租赁承诺 $12.31b、预计 2029 年开始；相关残值担保约 $28b（来源：https://www.sec.gov/Archives/edgar/data/1326801/000162828026050705/meta-20260630.htm，2026-10-09）。担保随时间变化，非同额无条件公司债保证。〔发行人原始披露；非独立验证〕
【事实｜合同】Meta 尚未开始的经营及融资租赁承诺合计 $278.99b（同上）。不能全部标经营租赁或当前负债；已起租经营租赁通常已入表。其余云尚未起租经营租赁的可比金额本次未核实，不能填零。〔发行人原始披露；非独立验证〕
【事实｜合同/提款】CoreWeave DDTL 4.0 承诺 $8.5b，六月末浮息及定息已提款分别 $1.4b、$1.5b；浮息 SOFR 加 2.25%，到期 2032 年三月（来源：https://www.sec.gov/Archives/edgar/data/1769628/000176962826000366/crwv-20260630.htm，2026-10-09）。〔发行人原始披露；非独立验证〕
【事实｜合同】该安排以项目子公司资产担保，除约定例外外不追索母公司；另一 DDTL 5.0 承诺 $3.1b，存在母公司无条件担保（同上）。不能用「GPU 抵押」概括相同追索风险。〔发行人原始披露；非独立验证〕
【事实｜合同/提款】CoreWeave DDTL 5.5 为 $2.6b、SOFR 加 5.50%，到期 2031 年九月，后续已提款 $1.2b（同上）。客户合同短于债务剩余期时应列续约或残值缺口，不假设自动续租。〔发行人原始披露；非独立验证〕
【事实｜合同】公司另公告该贷款安排用于扩大融资灵活性（来源：https://investors.coreweave.com/news/news-details/2026/CoreWeave-Closes-2-6-Billion-Loan-Facility-Expanding-Financing-Flexibility-for-AI-Infrastructure/default.aspx，2026-08-10）。不同客户、担保和期限的利差不直接拼成恶化趋势。〔发行人原始披露；非独立验证〕
【事实｜实绩】CoreWeave 披露债务 $35.6b、设备和软件融资 $5.1b、经营租赁负债 $16.3b（来源：https://www.sec.gov/Archives/edgar/data/1769628/000176962826000366/crwv-20260630.htm，2026-10-09）。分类有潜在包含关系，未经对账不求和为总杠杆。〔发行人原始披露；非独立验证〕
【事实｜合同】Nebius 新增担保贷款 $775m，SOFR 加 2.50%，抵押包括已部署 GPU 与客户合同（来源：https://assets.nebius.com/assets/a6ecfd85-a6cb-4967-8ef7-9a25bd261f9c/SHLQ226.pdf?cache-buster=2026-08-12T11%3A54%3A46.695Z，2026-08-12）。期限及完整追索例外未核实。〔发行人原始披露；非独立验证〕
【事实｜实绩/指引】Nebius 季度 Capex 约 $5.7b，全年预付款预期超过 $9b（同上）。前者为资本投入读数，后者是指引，不记作已到账；收入确认与预付款消耗需逐季桥接。〔发行人原始披露；非独立验证〕
【事实｜合同】Lambda（非上市）新增 $1b 固定利率延迟提款安排，资金释放受建设和调试条件约束（来源：https://lambda.ai/blog/lambda-closes-1-billion-senior-secured-fixed-rate-financing，2026-10-01）。公告目标定价不是最终已执行票息，已提款额未核实。〔发行人原始披露；非独立验证〕
【事实｜合同】Lambda 另有 $926m 贷款，SOFR 加 3%，到期 2030-12-31，GPU 及现金担保（来源：https://lambda.ai/blog/lambda-closes-926-million-senior-secured-term-loan-b-facility，2026-08-27）。母公司追索和资产池重合情况未核实。〔发行人原始披露；非独立验证〕
【事实｜合同】Crusoe（非上市）获 Brookfield（具体出资主体未核实） $750m 信贷，并提及 $15b 开发合资框架（来源：https://crusoe.ai/newsroom/crusoe-secures-usd750-million-credit-facility-from-brookfield-to-accelerate，2026-10-09）。信贷、股权框架和项目总投资不相加；提款、利率及到期未核实。〔发行人原始披露；非独立验证〕
【事实｜合同存在】Macquarie（MQG，澳大利亚证券交易所）原始公告确认向 Fluidstack（非上市）提供资产融资（来源：https://www.macquarie.com/ae/en/about/news/2026/macquarie-appoints-eli-appelbaum-as-head-of-emea-lending-and-asset-finance.html，2026-03-10）。未披露金额与期限，不能推算其全部融资能力。〔贷款方原始披露；非独立验证〕
【事实｜合同】TeraWulf（WULF，Nasdaq）文件中的 Wulf Compute 融资与 Fluidstack 租约、Google 信用支持有关（来源：https://www.sec.gov/Archives/edgar/data/1083301/000110465925099345/tm2528711d1_ex99-1.htm，2026-10-09）。这是出租方项目债；完工、起租和担保生效条件需分开。〔发行人原始披露；非独立验证〕
【事实｜合同检索摘要】xAI 信贷文件允许 GPU 融资子公司安排（来源：https://www.sec.gov/Archives/edgar/data/1181412/000162828026021860/filename16.htm，2026-10-09）。本次仅取得公开检索摘要，未完整复核大型附件；不据此确认项目贷款已交割或无追索。〔发行人摘要；非独立验证〕
【事实｜债权人持仓】一份基金披露列 xAI 贷款利率 SOFR 加 7.25%、到期 2030-06-28（来源：https://www.sec.gov/Archives/edgar/data/2067955/000119312526285694/d161718dex99o.htm，2026-10-09）。仅作私人信贷暴露样本，非 xAI 全部债务，也非前述 GPU 项目债。〔债权基金披露；非独立验证〕
【推断】供应商融资应与应付设备款、融资租赁、认股权证返利分开；私人信贷应记录最终基金、集中度、估值日及资金期限。现有披露不足以测出整个 AI 私贷敞口，不能由几家基金持仓外推总量。

| 主体 | 已承诺 / 可提款 / 已支出识别 | 追索及【推断】外部融资依赖 |
|---|---|---|
| Microsoft | 公司债和租约分列；可用授信另核；现金 Capex 已披露 | 公司现金流承担，低；不能把集团低依赖等同 AI 产品高回报 |
| Alphabet | 债券交割与资本承诺分列；未提款额度另核；现金 Capex 已披露 | 公司债为公司追索，低；长债仍需检查货币与久期风险 |
| Amazon | 新债已发行；过期提款窗口不计可用；现金 Capex 已披露 | 公司债为公司追索，中；净现金投资亦超过同期 OCF |
| Meta | 公司债、合资股权、租赁分别列；项目提款待核；集团现金 Capex 已披露 | 公司债加租约及有限条件残值担保，中；合资总额不代表母公司实付 |
| Oracle | 新债和客户预付款可确认；未来合同非可提款；现金 Capex 已披露 | 公司债及履约义务并存，高；调整客户融资后现金覆盖更低 |
| OpenAI / Anthropic | 融资公告不等于全额实缴；可动用现金及项目支出未核实 | 模型扩张依赖外部资本，高，暂定；集团担保及附加采购约束待核 |
| CoreWeave | 分设施登记承诺和实提；未提额须满足门槛；Capex 与借款用途单独勾稽 | 子公司有限追索与母公司保证并存，高；抵押 GPU 不能重复计算 |
| Nebius | 合同预付款指引不算实收；担保额度与实提分列；已报 Capex | 抵押合同及 GPU，完整追索未知，高，暂定 |
| xAI / SpaceX AI 分部 | 集团财报可见收入和投入；GPU SPV 已交割额、可提额未核实 | 分部扩张外部依赖高，暂定；不外推为 SpaceX 集团评级 |
| Fluidstack | 资产融资存在；可提额与支出未核实；出租方融资单列 | 客户合同、担保生效与完工风险分离，高，暂定 |
| Crusoe | 信贷和合资开发框架存在；实提及实际工程支出未核实 | 公司/项目追索分界未核实，高，暂定 |
| Lambda | 授信承诺已公布；调试提款门槛存在；实提与投产成本待核 | GPU/现金抵押，母公司追索待核，高，暂定 |

评级来源为本节各主体原始披露；未知融资资料只支持「暂定」，不支持偿债违约推断。本节独立来源包括云公司、租赁商、Macquarie、项目出租方及债权基金；同一交易两端不得累加本金。

### 3.4 全库即时复核触发候选

以下门槛均为【假设】研究触发，不是行业事实、自动降阶段规则或交易信号；先复核统计口径，再分流到受影响 C 档的产品级证据。
| 可观察变化 | 频率与复核动作 | 来源 |
|---|---|---|
| 同一非关联付费样本增速连续两个季度低于对应已支出 Capex 增速，并伴利用率下降 | 季度；若非关联拆分不可得则标不可触发，核 C01/C05/C66 | https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4 |
| 相同抵押、客户信用、久期和追索的新增贷款连续两笔利差扩大至少一百基点 | 每笔融资；检查再融资与资产残值，不比较不同 DDTL 原始利差 | https://www.sec.gov/Archives/edgar/data/1769628/000176962826000366/crwv-20260630.htm |
| 主要客户取消/缩减合同、未按期预付，或担保撤回 | 公告即查、季度对账；连接项目与受影响 C 档 | https://nebius.com/newsroom/nebius-announces-multi-billion-dollar-agreement-with-microsoft-for-ai-infrastructure |
| 再延长 GPU/服务器年限，或残值假设上调且无技术寿命证据 | 每份财报；同年限重算利润和现金回收期 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm |
| 同 GPU、区域、SLA 的实付现货租金连续四周低于现金运行成本；另列低于折旧及资本成本情景 | 周度；前者影响开机，后者影响新增投资，未获真实成本时不可触发 | https://lambda.ai/pricing |
| 受限资金剔除后的现金加已满足条件授信，低于未来一年不可取消净现金义务 | 季度及融资事件；扣已含 OCF 的租金，避免重复支出 | https://www.sec.gov/Archives/edgar/data/1326801/000162828026050705/meta-20260630.htm |
| 收入总额/净额法、业务合并范围或预付款现金流分类变化 | 公告即查；重建历史基线，暂停同比阶段解释 | https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/ |
租金公开页只能提供报价预警；本期缺真实成交、可比电力成本及合同折扣，不能声称已满足租金触发。触发来源分属 Microsoft、Nebius、Amazon、Meta 等，不以同一媒体报告互证。

### 3.5 决策、账本与地图待补内容

建议后续新建 `signals/_funding-quality.md`，与交付账本共享主体键、项目键、合同键和资产池键；本次仅提出结构，不创建该文件。交付账本保留工程状态，资金账本记录可兑现资金及追索。
| 分表 | 必备字段 | 样本 |
|---|---|---|
| 主体现金 | 合并范围、期末、OCF、融资性预付款、现金 Capex、租赁本金、受限现金、未来到期、定性依赖及依据 | 五家云、CoreWeave、Nebius、OpenAI、Anthropic、SpaceX AI |
| 融资设施 | 借款人/出资人、项目、币种、承诺/提款窗口/满足条件可提/累计实提/可归属实支、票息与利差、到期、摊销、抵押、母公司保证、例外追索 | 各 DDTL、Nebius 抵押贷、Lambda、Crusoe、xAI GPU SPV |
| 客户与资本链 | 付款人与最终客户、会计关联性质、投资/采购/分成/权证、净收入、实收、抵销方式、取消权、预付退还义务、是否穿透 | NVIDIA—OpenAI—Oracle；AMD—OpenAI；Microsoft—OpenAI/Nebius；CoreWeave—NVIDIA/OpenAI |
| 租赁及保证 | 起租日、已起租负债、未起租承诺、经营/融资分类、付款日程、最低量、残值保证、生效条件、项目债重复标记 | Hyperion、Fluidstack/Wulf Compute、各云数据中心 |
| 证据控制 | 完整 URL、文件日期、核验日、原始主体、主张性质、是否独立、未核实项、下一次更新、跨表去重键 | 保留交付账本既有样本，新增融资样本不挤掉工程样本 |
样本优先顺序：先补已上市发行人及公开合同，再补私营模型公司、项目借款人与基金持仓；Abilene、Colossus 等项目以项目键关联，避免再与母公司投入相加。
`map/11` 待补：「需求读数按独立终端付款、资本支持付款、关联付款、未知分层；ARR、净收入、实收与 Token 用量各自成列。固定任务账单只能说明客户成本，不能代替供应商推理后毛利。」
`map/17` 待补：「资金承诺依次经过交割、满足提款条件、实际提款、实际工程支出、验收起租；每步记录责任主体。合同电力非已上线算力，项目债非母公司无条件保证，未起租承诺非当前收入。」
本节结构由 Microsoft 分成公告、Meta 租赁及担保披露、CoreWeave 分设施债务披露共同约束；跨来源可设计统一字段，不能填补任何单一主体未公开的现金或条款。

## 4. 共同口径或比较单位

以下为可转入扫描清单的候选行，拆子项不新增 D 编号；所有价格留存访问日快照。除直接披露值外，比较、阈值与代理公式均属【推断】，缺失值不补零。
| 指标及调整 | 定义/比较单位 | 来源（完整 URL） | 频率 | 面板类别 |
|---|---|---|---|---|
| D01a 指引与实投分离 | 同财年同币种；指引、现金购建及新增租赁各列，模型采购不作自建投资 | https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4 | 季度、事件 | 实际资本投入与租赁 |
| D01b 模型资源承诺 | 项目、MW、目标日期、已签/已交割/已验收；不累加厂商和客户重复容量 | https://openai.com/index/stargate-advances-with-partnership-with-oracle/ | 周查公告 | 合同与资金兑现 |
| D02a 用量 | 固定模型篮子，输入/输出/缓存/免费/付费分列；平台样本不外推全市场 | https://openrouter.ai/rankings | 周 | 终端付费与推理后毛利 |
| D02b 任务单价 | 同质量门槛、文本、上下文、同步/批量及缓存率；美元/成功任务，不只美元/Token | https://developers.openai.com/api/docs/pricing；https://platform.claude.com/docs/en/about-claude/pricing；https://ai.google.dev/gemini-api/docs/pricing | 周、调价即查 | 固定负载资源成本 |
| D03 报价与成交拆分 | 同 GPU/显存/互联/地区/SLA 的美元/GPU 小时；挂牌、实付、保留容量分列 | https://lambda.ai/pricing | 周 | 同规格价格与交期 |
| D04 主权订单 | 预算→授标→付款→验收；项目编号去重，GPU/MW 不由投资额换算 | https://www.eurohpc-ju.europa.eu/ai-factories_en | 周查公告 | 合同与资金兑现 |
| D05 月营收移出每股面板 | 同公司本币月收入、滚动季度、汇率/并购/非 AI 业务调整；非订单替代值 | https://investor.tsmc.com/english/monthly-revenue/2026；https://mops.twse.com.tw/ | 月度、周查新值 | 新增订单质量 |
| D06 金额与数量拆分 | 固定 HS、出口金额/数量/工作日均额；不把美元额当存储 bit | https://www.tradedata.go.kr/cts/index_eng.do | 月度、周查新值 | 新增订单质量 |
| D07 合同与送电拆分 | 同站址 IT/设施/进线 MW、可靠性及限电；送电不当 GPU 利用率 | https://investors.coreweave.com/financials/quarterly-results/ | 季度、事件 | 区域电力与调试 |
| D08a 现金资产桥 | 现金 PP&E 毛/净额、新增租赁、租赁本金、供应商融资；资产取得与还本不重复 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000026/amzn-20260630.htm | 季度 | 实际资本投入与租赁 |
| D08b 内生资金覆盖 | TTM OCF/现金购建；另列剔除可识别融资性预付款版，同期同合并范围 | https://investor.oracle.com/financial-reporting/quarterly-reports/default.aspx | 季度 | 合同与资金兑现 |
| D09 合同质量分层 | RPO、可取消承诺、预计兑现期间、主要客户占比、担保；采购义务非销售订单 | https://www.sec.gov/Archives/edgar/data/1652044/000165204426000071/goog-20260630.htm | 季度、事件 | 合同与资金兑现 |
| D10 付费分层 | 同群客户数、净收入、实收及留存；资本支持与会计关联分别标记，未知单列 | https://www.anthropic.com/news/series-h；https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4 | 季度、事件 | 终端付费与推理后毛利 |
| D11a 产品真值 | 同产品净收入减推理交付全成本；训练成本分摊另列，无法匹配记未核实 | https://nebius.com/investor-hub；https://www.anthropic.com/news | 季度 | 终端付费与推理后毛利 |
| D11b 租赁商代理 | 收入减直接服务成本及尚未包含的服务设备折旧；无分部成本仅报集团代理 | https://www.sec.gov/Archives/edgar/data/1769628/000176962826000366/crwv-20260630.htm；https://nebius.com/investor-hub | 季度 | 终端付费与推理后毛利 |
| D12 承诺到实支 | 每设施承诺、满足条件可提、已到账、已支出；利差/抵押/期限/追索另列 | https://lambda.ai/blog/lambda-closes-1-billion-senior-secured-fixed-rate-financing；https://investors.coreweave.com/financials/quarterly-results/ | 每笔融资、季度 | 合同与资金兑现 |
| D13 验收与利用率 | 同批次可计费 GPU 时数/可服务时数；验收、开票、实际开机分开 | https://nebius.com/investor-hub | 季度、事件 | 可收费算力与实际利用率 |
| D14 收入到回款 | 同合同收入、应收账龄、实收、递延及退款；融资性预收不当已赚收入 | https://investor.oracle.com/financial-reporting/quarterly-reports/default.aspx | 季度 | 合同与资金兑现 |
| 跨 D08/D14 股东现金补行 | OCF减现金购建及融资租赁本金，再除稀释股数；租金已入 OCF 不再扣，SBC/回购另桥接 | https://www.microsoft.com/en-us/investor/earnings/fy-2026-q4/press-release-webcast | 季度 | 公司每股现金与估值预期 |
| 估值预期独立补行 | 在公司既有估值框架中反推 N，仅称市场隐含高增长年限；现金流、股数、净债务及报价日一致 | https://www.microsoft.com/en-us/investor/earnings/fy-2026-q4/press-release-webcast | 季度、估值复核时 | 公司每股现金与估值预期 |
面板补全：终端付费类用公司收入/付费客户及租赁商成本附注；合同资金类用 SEC 债务、租约、预付款附注；每股现金类用现金流表、稀释股数及股份支付桥，不再用供应链月营收顶替。
估值补行的财报来源只支持现金流基线；市场报价与折现参数本期未取，不输出 N 数值。反向 DCF 的资本开支、营运资本和终值假设必须显式列出，不把年限称为护城河寿命。

## 5. 对既有档案的补算建议

| 既有档案 | 应新增段及补算 | 数据来源 |
|---|---|---|
| C01 GPU/CUDA | 「客户资本支持与净收费权」：投资/权证/兜底容量分边；产品净价、复购、切换成本另取；融资不代替产品证据 | https://ir.amd.com/financial-information/sec-filings/content/0000002488-25-000166/amd-20250927.htm；https://openai.com/index/scaling-ai-for-everyone/ |
| C05 HBM | 「终端付费到不可取消需求」：GPU 客户合同、已投入设备、实际消耗与 HBM 订单去重；仍须同规格净价/交期/合格产出 | https://www.sec.gov/Archives/edgar/data/1769628/000176962826000366/crwv-20260630.htm；https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4 |
| C52 电力可得性/IPP | 「项目资金与电力兑现」：租约担保、节点送电、可靠性和实际收费 MW；合同上限不作运行负载 | https://openai.com/index/stargate-advances-with-partnership-with-oracle/；https://www.sec.gov/Archives/edgar/data/1326801/000162828026050705/meta-20260630.htm |
| C63 电气承包/EPC | 「工程款保障与取消暴露」：融资关闭、客户验收、预付款、里程碑收款及完工担保；条件变更时重排交付可信度 | https://www.sec.gov/Archives/edgar/data/1083301/000110465925099345/tm2528711d1_ex99-1.htm；https://lambda.ai/blog/lambda-closes-1-billion-senior-secured-fixed-rate-financing |
以上来源支持跨链校验，不能替代各产品/工程供应商的原始价格和成本。C66 只保留跨表索引与复核触发，不建立公司拿租档案；地图补段见前节。

## 6. 被否定的候选与假说

- 否定「融资估值或 ARR 增长即可新编号/升 A」：资本提供者对未来的判断不是客户重复购买或资本回报；先观察非关联净实收与产品级租金。
- 否定「RPO、合同电力等于已交付收入」：存在履约、取消、送电、验收和起租条件；先观察对应项目已验收及回款，不把合同额乘出当年收入。
- 否定「租赁商报表高毛利等于模型推理后毛利」：成本位置、折旧年限、集团范围和产品结构均不匹配；保留透明代理，不填造 D11 真值。
- 否定「任何资本关系都等于虚假循环」：融资来源有交叉不等于没有外部消费；也不能反向假定全部独立。逐笔核验现金、收入净额和资产交付才可缩小未知项。
这些否定是排除不成立的研究捷径，不是否定 AI 最终需求、区域交付约束或已验收资产的存在；后续出现产品级证据时重新检验具体假说。

## 7. 来源清单

发布日期与核验日期分列；媒体仅作线索，扫描入口仅定位后续取数。公司公告即使刊于 SEC，仍不构成独立客户付款验证；本次无付费报告数字。

- 原始来源：https://developers.googleblog.com/en/updated-gemini-models-reduced-15-pro-pricing-increased-rate-limits-and-more/（发布 2024-09-24）。
- 原始来源：https://openai.com/index/a-business-that-scales-with-the-value-of-intelligence/（发布 2026-01-18）。 媒体线索：https://www.axios.com/2026/10/08/openai-50-billion-arr-anthropic-revenue-accounting（发布 2026-10-08）。 原始来源：https://www.anthropic.com/news/series-h（发布 2026-05-28）。
- 媒体线索：https://www.axios.com/2026/08/17/anthropic-revenue-run-rate-ipo-openai（发布 2026-08-17）。 原始来源：https://news.microsoft.com/source/2026/04/29/microsoft-cloud-and-ai-strength-fuels-third-quarter-results（发布 2026-04-29）。
- 原始来源：https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4（发布 2026-07-29）。 原始来源：https://www.sec.gov/Archives/edgar/data/1652044/000165204426000071/goog-20260630.htm（核验 2026-10-09）。
- 原始来源：https://www.sec.gov/Archives/edgar/data/1018724/000101872426000026/amzn-20260630.htm（核验 2026-10-09）。
- 原始来源：https://investor.oracle.com/investor-news/news-details/2026/Oracle-Announces-Q1-Results-Driven-by-Triple-Digit-Growth-in-Cloud-Infrastructure-Revenues/default.aspx（发布 2026-09-10）。 原始来源：https://openai.com/index/stargate-advances-with-partnership-with-oracle/（发布 2025-07-22）。
- 原始来源：http://nvidianews.nvidia.com/news/openai-and-nvidia-announce-strategic-partnership-to-deploy-10gw-of-nvidia-systems（发布 2025-09-22）。 原始来源：https://openai.com/index/scaling-ai-for-everyone/（发布 2026-02-27）。
- 原始来源：https://ir.amd.com/financial-information/sec-filings/content/0001193125-25-230895/d28189d8k.htm（发布 2025-10-06）。 原始来源：https://ir.amd.com/financial-information/sec-filings/content/0000002488-25-000166/amd-20250927.htm（核验 2026-10-09）。
- 原始来源：https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/（发布 2026-04-27）。 原始来源：https://www.sec.gov/Archives/edgar/data/1769628/000176962825000047/crwv-20250909.htm（发布 2025-09-15）。
- 原始来源：https://nvidianews.nvidia.com/news/nvidia-and-coreweave-strengthen-collaboration-to-accelerate-buildout-of-ai-factories（发布 2026-01-26）。 原始来源：https://investors.coreweave.com/news/news-details/2025/CoreWeave-Reports-Strong-Third-Quarter-2025-Results/（核验 2026-10-09）。
- 原始来源：https://www.sec.gov/Archives/edgar/data/1769628/000176962825000014/crwv-20250331.htm（核验 2026-10-09）。 原始来源：https://nebius.com/newsroom/nebius-announces-multi-billion-dollar-agreement-with-microsoft-for-ai-infrastructure（发布 2025-09-08）。
- 原始来源：https://assets.nebius.com/assets/86625727-9e66-46c1-af79-c27d57434e3c/25-25580-1_Nebius%20Group%20N.V._6-K.pdf?cache-buster=2025-09-08T21%3A23%3A09.625Z（发布 2025-09-08）。
- 原始来源：https://www.sec.gov/Archives/edgar/data/1181412/000162828026052515/earningsreleaseq22608042.htm（核验 2026-10-09）。 原始来源：https://www.sec.gov/Archives/edgar/data/1181412/000162828026040874/spacexukfwp.htm（核验 2026-10-09）。 原始来源：https://openai.com/index/gpt-4-1/（发布 2025-04-14）。
- 原始来源：https://developers.openai.com/api/docs/pricing（核验 2026-10-09）。 原始来源：https://www.anthropic.com/news/claude-sonnet-4-5（发布 2025-09-29）。 原始来源：https://platform.claude.com/docs/en/about-claude/pricing（核验 2026-10-09）。
- 原始来源：https://platform.claude.com/docs/en/docs/about-claude/models/whats-new-sonnet-5（核验 2026-10-09）。 原始来源：https://developers.googleblog.com/en/gemini-2-5-models-now-support-implicit-caching/（发布 2025-05-08）。 原始来源：https://ai.google.dev/gemini-api/docs/pricing（核验 2026-10-09）。
- 原始来源：https://investors.coreweave.com/news/news-details/2026/CoreWeave-Reports-Strong-Second-Quarter-2026-Results/default.aspx（发布 2026-08-11）。 原始来源：https://www.sec.gov/Archives/edgar/data/1769628/000176962826000104/crwv-20251231.htm（核验 2026-10-09）。
- 原始来源：https://www.sec.gov/Archives/edgar/data/1769628/000176962826000366/crwv-20260630.htm（核验 2026-10-09）。 原始来源：https://assets.nebius.com/assets/a6ecfd85-a6cb-4967-8ef7-9a25bd261f9c/SHLQ226.pdf?cache-buster=2026-08-12T11%3A54%3A46.695Z（发布 2026-08-12）。
- 原始来源：https://www.sec.gov/Archives/edgar/data/789019/000095017023035122/msft-20230630.htm（核验 2026-10-09）。 原始来源：https://www.sec.gov/Archives/edgar/data/1652044/000130817924000614/lgoog2023_ars.pdf（核验 2026-10-09）。
- 原始来源：https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm（核验 2026-10-09）。 原始来源：https://www.sec.gov/Archives/edgar/data/1326801/000132680125000014/meta-12312024xexhibit991.htm（发布 2025-01-29）。
- 原始来源：https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Fourth-Quarter-and-Full-Year-2025-Results/（发布 2026-01-28）。 原始来源：https://www.microsoft.com/en-us/investor/earnings/fy-2026-q4/press-release-webcast（发布 2026-07-29）。
- 原始来源：https://s206.q4cdn.com/479360582/files/doc_news/2026/Jul/22/attachments/2026q2-alphabet-earnings-release.pdf（发布 2026-07-22）。 原始来源：https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Second-Quarter-2026-Results/（发布 2026-07-29）。
- 原始来源：https://www.sec.gov/Archives/edgar/data/1341439/000119312526037840/d23732d8k.htm（发布 2026-02-04）。 原始来源：https://www.sec.gov/Archives/edgar/data/1326801/000162828026050705/meta-20260630.htm（核验 2026-10-09）。 原始来源：https://www.microsoft.com/investor/reports/ar25/（核验 2026-10-09）。
- 原始来源：https://investor.atmeta.com/investor-news/press-release-details/2025/Meta-Announces-Joint-Venture-with-Funds-Managed-by-Blue-Owl-Capital-to-Develop-Hyperion-Data-Center/（发布 2025-10-21）。
- 原始来源：https://investors.coreweave.com/news/news-details/2026/CoreWeave-Closes-2-6-Billion-Loan-Facility-Expanding-Financing-Flexibility-for-AI-Infrastructure/default.aspx（发布 2026-08-10）。
- 原始来源：https://lambda.ai/blog/lambda-closes-1-billion-senior-secured-fixed-rate-financing（发布 2026-10-01）。 原始来源：https://lambda.ai/blog/lambda-closes-926-million-senior-secured-term-loan-b-facility（发布 2026-08-27）。
- 原始来源：https://crusoe.ai/newsroom/crusoe-secures-usd750-million-credit-facility-from-brookfield-to-accelerate（核验 2026-10-09）。 原始来源：https://www.macquarie.com/ae/en/about/news/2026/macquarie-appoints-eli-appelbaum-as-head-of-emea-lending-and-asset-finance.html（发布 2026-03-10）。
- 原始来源：https://www.sec.gov/Archives/edgar/data/1083301/000110465925099345/tm2528711d1_ex99-1.htm（核验 2026-10-09）。 原始来源：https://www.sec.gov/Archives/edgar/data/1181412/000162828026021860/filename16.htm（核验 2026-10-09）。
- 原始来源：https://www.sec.gov/Archives/edgar/data/2067955/000119312526285694/d161718dex99o.htm（核验 2026-10-09）。 后续扫描入口：https://lambda.ai/pricing（纳入 2026-10-09；非新增读数）。 后续扫描入口：https://openrouter.ai/rankings（纳入 2026-10-09；非新增读数）。
- 后续扫描入口：https://www.eurohpc-ju.europa.eu/ai-factories_en（纳入 2026-10-09；非新增读数）。 后续扫描入口：https://investor.tsmc.com/english/monthly-revenue/2026（纳入 2026-10-09；非新增读数）。 后续扫描入口：https://mops.twse.com.tw/（纳入 2026-10-09；非新增读数）。
- 后续扫描入口：https://www.tradedata.go.kr/cts/index_eng.do（纳入 2026-10-09；非新增读数）。 后续扫描入口：https://investors.coreweave.com/financials/quarterly-results/（纳入 2026-10-09；非新增读数）。 后续扫描入口：https://investor.oracle.com/financial-reporting/quarterly-reports/default.aspx（纳入 2026-10-09；非新增读数）。
- 后续扫描入口：https://nebius.com/investor-hub（纳入 2026-10-09；非新增读数）。 后续扫描入口：https://www.anthropic.com/news（纳入 2026-10-09；非新增读数）。
