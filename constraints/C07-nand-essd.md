# C07 NAND 与企业级 SSD

## 摘要（5 行以内，委托人每周只读这里）
- 阶段与一句依据：S2（假设）：AI 存储需求已进入供应商扩产叙事，但现价重估与短缺持续性未核实。
- 距缓解时间：未核实；需区分晶圆投入、良率及企业级认证后的可交付容量。
- 拿租者与纯度：简档阶段未填，升级为 A 级时补。
- 关键分歧（市场 vs 我们）：简档阶段未填，升级为 A 级时补。
- 下一个要看的数据：企业盘交期、合同价与库存方向：交期绝对值未核实；跟踪客户采购披露及供应商季度更新（来源：https://investors.micron.com/，2026-10-09）。

| 字段 | 值 |
|---|---|
| 类型 | 产能短缺候选；企业级认证可能形成切换壁垒（推断） |
| 阶段 | S2（假设，2026-10-09）：AI 存储需求已进入供应商扩产叙事，但现价重估与短缺持续性未核实 |
| 对象属性 | 主：物理短缺（候选）——据「机制：为什么卡」，通用 NAND 增供未必解除认证后高容量企业盘的供给约束，实际短缺仍待证实（推断）；次：技术-生态收费权——据同节，企业盘需 NAND、主控、固件与客户认证共同匹配，可能形成切换壁垒（推断）。 |
| 供需状态 | 未证实；2026-10-09（据档内已有证据回填）；范围：NAND 与认证后的高容量企业级 SSD，地区及客户差异未核实；据「机制：为什么卡」，实际月产能、企业盘交期及售罄期限均未核实，产品规格与投产信息不能证明全球短缺。 |
| 优势状态 | 验证中；2026-10-09（据档内已有证据回填）；租金来源：短缺、认证（候选）；据「机制：为什么卡」与「投资结论」，认证可能限制替换，但短缺位置及合同价能否覆盖扩产折旧仍待验证（推断）。 |
| 定价与证据状态 | 未评估 |
| 所属环节 | map/02-存储.md |
| 共识程度 | 未核实；主题曝光不等于短缺共识 |
| 距缓解时间 | 未核实；需区分晶圆投入、良率及企业级认证后的可交付容量 |
| 持久性评分 | 未核实；暂不打分 |

## 机制：为什么卡

- 推断：企业级 SSD 需要 NAND、主控、固件与客户认证共同匹配；通用 NAND 供给增加未必立即解除高容量企业盘的供给约束。
- 事实：Solidigm（未单独上市；母公司见下表）企业盘 D5-P5336 的最高用户容量为 122.88 TB（来源：https://www.solidigm.com/content/dam/solidigm/en/site/products/data-center/d5/p5336/documents/chinese/d5-p5336-product-brief-cs.pdf，2026-10-09）；这是单盘规格，不是工厂产能。
- 事实：下表日美合资厂 K2 公告披露可生产 218 层（来源：https://www.kioxia.com/en-jp/about/news/2025/20250930-1.html，英文正文日期 2025-09-29；核验 2026-10-24）闪存；随后公告已启动新代际生产（来源：https://www.kioxia.com/en-jp/about/news/2026/20260703-2.html，2026-07-03）。
- 边界：实际月产能、企业盘交期及售罄期限均未核实；以上规格与投产信息不能独立证明全球 NAND 短缺。
- 【日期校正｜2026-10-24】上述K2英文页面的URL含`20250930`，正文联合公告日期却明确为2025-09-29；本档机制、阶段历程及观察窗均按正文日期引用。此前机制中的09-30源于页面路径日期，现予纠正；没有核实另一修订版本或发布时间区，不能将路径差异推定为第二次公告（来源同上，发行人联合一手、非独立）。

## 需求驱动

### R8 合同口径（2026-10-10）

- 【事实｜合同／指引】SanDisk（SNDK，Nasdaq）披露 NBM 长约覆盖 FY2027 约一半、FY2028 约三分之二的公司位元量（来源：https://investor.sandisk.com/static-files/9023ed3e-9baf-44f1-944d-dbe81121ea31，2026-08-13，非独立：公司一手披露）。分母是公司 NAND 位元，不是企业 SSD 单独位元，也不是已出货量。
- 【事实｜合同】定价同时含固定与浮动部分，浮动部分设底价和上限；截至当年八月初已签协议按底价计算的全期限总合同额为 939 亿美元（来源：https://investor.sandisk.com/static-files/9023ed3e-9baf-44f1-944d-dbe81121ea31，2026-08-13，非独立：公司一手披露）。未披露可比企业 SSD 每 GB 底价，不将合同额当作当期收入或实际回款。
- 【推断｜需求边界】Akamai 的关键零部件预购公告未拆 NAND、DRAM 或企业 SSD，不能分摊为本档需求量；仅在 [R8 结果](../tasks/results/p9-R8-leads.md) 保留原始公司计划和建议 D 指标落点。

简档阶段未填，升级为 A 级时补。

### 观察段（2026-10-10）
【推断｜方法】据候选评估，沿用本档短缺未证实口径；补查「型号—认证—配额—净价—到货链」，不升级 B 级简档。（来源：https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm，2026-09-30）
【事实｜实绩】据候选评估，Micron（MU，美国 Nasdaq）企业 SSD 7600（来源：https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm，2026-09-30）与 9650（同上）正向头部客户出货；原话“now shipping to market-leading customers for KV-cache applications”。
【事实｜预测】据候选评估，Kioxia 投资者日称“expected to remain tight throughout CY2027”（来源：https://www.kioxia-holdings.com/content/dam/kioxia-hd/en-jp/ir/library/event/asset/Kioxia_Investor_Day_2026_en_script.pdf，2026-06-02）；为公司转述 TechInsights 行业预测，非独立客户配给证据。
【事实｜实绩】据候选评估，SanDisk 当季数据中心收入 29.77 亿美元（来源：https://www.sec.gov/Archives/edgar/data/2023554/000162828026053346/sndkq4-26ex991xpressrelease.htm，2026-08-05）；含数量、价格与组合，不等于企业 SSD 同规格涨价。
【事实｜指引】据候选评估，Samsung“despite limited capacity”覆盖 HBM、服务器 DRAM、企业 SSD 组合，非单一 SSD 配额。（来源：https://news.samsung.com/global/samsung-electronics-announces-second-quarter-2026-results，2026-07-30）
【事实｜合同/指引】据候选评估，SK hynix“additional supply requests continue to mount”为高附加值产品组合口径，非企业 SSD 独立交期。（来源：https://news.skhynix.com/en/q2-2026-business-results/，2026-07-29）
【共识｜预测｜公开摘要】据候选评估，TrendForce 预计末季 NAND 合约价上涨 15% 到 20%（来源：https://www.trendforce.com/presscenter/news/20260930-13258.html，2026-09-30）；非本期已成交净价。
【事实｜报价】据候选评估，Everpure（原 Pure Storage；当前 P，美国 NYSE；2026-03 调价时历史代码 PSTG，切换安排见下文）多数产品 ASP 调升约 40%（来源：https://www.everpuredata.com/company/newsroom/letters/everpure-statement-pricing-increase.html，2026-03-30），Evergreen//One 约 10%（同上）；为系统级调价。
【推断｜方法】据候选评估，同容量、耐久度、认证版本的净合约价与实际到货交期未核实；须补产品级配额和合格交付，不满足升级条件。（来源：https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm，2026-09-30）

## 供给响应与距缓解时间

简档阶段未填，升级为 A 级时补。

**SLC NAND 观察**：【共识｜预测】TrendForce 对 1H26 SLC NAND 合约价累计涨幅的估计为 +130–150%（来源：https://www.trendforce.com.tw/presscenter/news/20260616-13100.html，2026-06-16，独立），原文为上半年尚未结束时的预测，非已实现成交净价，不外推企业级 SSD、不设子阶段。

### 阶段历程

【说明】阶段起点为回溯推断（标注 2026-10-10），以可溯源的公开事件锚定，不是当时的实时判断；S 标签只表示周期位置。

| 阶段 | 起点 | 终点 | 锚定事件（一句） | 主张性质 | 来源 |
|---|---|---|---|---|---|
| S2 确认（假设） | 2025Q3 | 至今 | 事实：K2 启用公告将分阶段增产与 AI 存储需求相连；推断：据此回溯扩产主题下的 S2 假设，短缺持续性与重估仍未核实 | 实绩；计划 | https://www.kioxia.com/en-jp/about/news/2025/20250930-1.html，2025-09-29 |

### 下一阶段观察窗

| 项目 | 值 |
|---|---|
| 当前阶段 | S2（假设，标注 2026-10-09） |
| 预计下一阶段 | S3 |
| 观察窗 | 未知（无缓解节点表或距缓解区间；晶圆投产排期不能推出企业盘认证后供给与共识顶时点） |
| 触发条件 | 研究触发：在位者与新进入者扩产公告密集，且可核验估值处于周期高位，才复核 S3；若转向 S4，须新产能进入排期、同规格价格企稳或回落、交期缩短三个信号同时出现。 |
| 反向路径 | 若认证后供给增长且同规格价格回落、交期缩短，则复核是否转向 S4，并重审短缺假设。 |
| 依据 | 「机制」与顶部距缓解时间仍缺企业盘交期及认证后容量；K2 公告仅给晶圆分阶段爬坡安排，不能确定 S3 观察窗（来源：https://www.kioxia.com/en-jp/about/news/2025/20250930-1.html，2025-09-29）。 |
| 主张性质 | 假设（研究观察窗，不是预测，不写概率）；公司公告为一手来源，阶段映射为推断。 |

## 谁拿租

| 公司 | ticker / 市场 | 相关业务占收入比 | 暴露纯度 | 备注 | 载体与准入 |
|---|---|---|---|---|---|
| Samsung Electronics | 005930.KS（来源：https://www.samsung.com/global/ir/stock-information/listing-Info/，2026-10-09）；韩国 KRX 普通股 | 未核实 | 低（推断） | NAND 与企业盘候选；集团其他业务稀释暴露 | 载体：本地 005930／KRX（韩国）（ADR：未核实）；币种：KRW；流动性：未核实；准入：已确认（章程可投市场） |
| SK Hynix / Solidigm | 000660.KS（来源：https://www.skhynix.com/ir/UI-FR-IR03/，2026-10-09）；韩国 KRX | 未核实 | 中（推断） | Solidigm 为旗下企业盘业务，非独立股票（来源：https://www.solidigm.com/support/faqs.html，2026-10-09） | 载体：本地 000660／KRX（韩国）（ADR SKHY／Nasdaq（来源：https://depositaryreceipts.citi.com/adr/guides/pgm_d.aspx?cusip=78392B206&pageId=15&subpageid=105，2026-10-10））；币种：KRW（本地）、USD（ADR）；流动性：未核实；准入：本地：已确认（章程可投市场），ADR：已确认（章程可投市场） |
| Kioxia Holdings | 285A.T（来源：https://www.kioxia.com/en-jp/about/news/2026/20260703-2.html，2026-07-03）；日本东京证券交易所 | 未核实 | NAND 较高、企业盘未核实 | 候选经济租来自成本与客户认证；非全部收入均为企业盘 | 载体：本地 285A／东京证券交易所（ADR KXIAY／OTC（来源：https://depositaryreceipts.citi.com/adr/guides/pgm_d.aspx?cusip=49726J108&pageId=15&subpageID=105&typeDisplay=C，2026-10-10））；币种：JPY（本地）、USD（ADR）；流动性：未核实；准入：日股 285A 已确认（章程可投市场）；OTC ADR KXIAY 待确认（docs/MARKETS.md） |
| Micron | MU / 美国 Nasdaq（来源：https://www.nasdaq.com/articles/global-indexes/inside-the-index/mu，2026-10-09） | 未核实 | 中（推断） | 同时有 DRAM 暴露，需拆分 NAND 与企业盘利润 | 载体：本地 MU／Nasdaq；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |
| SanDisk | SNDK / 美国 Nasdaq（来源：https://www.kioxia.com/en-jp/about/news/2026/20260703-2.html，2026-07-03） | 未核实 | NAND 较高、企业盘未核实 | 与 Kioxia 共享合资产能；产业供给统计应避免重复计算 | 载体：本地 SNDK／Nasdaq；币种：USD；流动性：未核实；准入：已确认（章程可投市场） |

## 技术替代风险

推断：更高堆叠与 QLC 提升单位晶圆的可售比特数，可能缓解短缺并压低价格；冷热数据分层、HDD 与压缩技术可降低部分 SSD 需求。替代速度取决于写入寿命、时延和客户认证，当前商业进度未核实。

## 领先指标

- 企业盘交期、合同价与库存方向：交期绝对值未核实；跟踪客户采购披露及供应商季度更新（来源：https://investors.micron.com/，2026-10-09）。
- 新厂良率与可售比特增长：以 K2 后续投产公告对照已公布节点，勿将设备进场视为可交付供给（来源：https://www.kioxia.com/en-jp/about/news/2026/20260703-2.html，2026-07-03）。
- 高容量盘认证与产品组合：区分样品、量产和大客户采购（来源：https://www.solidigmtechnology.com/products/data-center/d5/p5336.html，2026-10-09）。

## 估值与共识对照

简档阶段未填，升级为 A 级时补。

## 投资结论

- 论点：简档阶段未填，升级为 A 级时补。
- 反证：简档阶段未填，升级为 A 级时补。
- 阶段含义：简档阶段未填，升级为 A 级时补。
- 待验证：短缺究竟发生在 NAND 晶圆还是认证后的企业盘；合同价能否覆盖扩产折旧；各候选公司的企业盘收入、利润占比及当前估值隐含供需持续期。

## 2026-10-15 存储交付与现金补核

### 存储平台调价与现金流

【事实／代码沿革；2026-10-24专项核验】Everpure的[2026-04-07公告](https://www.everpuredata.com/company/newsroom/press-releases/everpure-to-change-ticker-symbol.html)安排自2026-04-17由NYSE代码PSTG切换为P，CUSIP不变；下列2026-08-26财报已使用NYSE: P。因此本档当前标识统一为P，2026年3月调价事件中的PSTG仅保留为当时历史代码，不把两者识别为两家公司。

【事实／厂商调价·一手】Everpure（P，美国NYSE）3月25日公告、3月30日更新确认调价已实施：多数产品组合ASP约增加40%，Evergreen//One较长期合同约增加10%。这是组合口径调价，不是同客户同配置的实现净价。来源：[ever-pricing](https://www.everpuredata.com/company/newsroom/letters/everpure-statement-pricing-increase.html)（2026-03-30；核验2026-10-15）。

【事实／财报·一手】FY27Q2截至2026年8月2日，收入1,185.898百万美元，产品GAAP毛利率65.3%（上年同期66.3%）；经营现金流−136.348百万美元、购置固定资产及资本化软件101.254百万美元，自由现金流−237.602百万美元。计算：−136.348−101.254＝−237.602。来源：[ever-q2](https://investor.everpuredata.com/news-and-events/press-releases/press-release-details/2026/Everpure-Announces-Second-Quarter-Fiscal-2027-Financial-Results/default.aspx)（2026-08-26；核验2026-10-15）；[ever-q2-slides](https://s21.q4cdn.com/687136699/files/doc_financials/2027/q2/Q2FY27-Earnings-Slides.pdf)（2026-08-26；核验2026-10-15）第27页已目视核对。现金流表预付及其他资产变动−577.229百万美元，不在没有附注支持时全归为NAND预付款。

【推断与缺口】已实施调价不证明客户无损接受，也不证明产品资本回报提升；单季负现金流不证明客户流失。所查财报、产品材料未提供所需的同客户续约净价、迁移耗时及产品投入回报，C07-3保持部分读数。后续按同配置客户群核续约/回款，并拆营运资金和维持性资本支出。

### 企业级控制器的认证边界

【事实／产品规格与实绩·一手】Silicon Motion（SIMO，美国NASDAQ ADR）产品页介绍称SM8366与SM8308已具生产准备条件，但下方产品标题列SM8366与SM8388；保留原文差异，不擅自将型号统一。网页规格和可定制固件未给具名客户、固件版本、耐久等级与量产续单。来源：[simo-product](https://www.siliconmotion.com/products/enterprise/detail)（动态产品页，无统一发布日期；核验2026-10-15）。

7月30日披露的2026Q2总收入451.0百万美元；SSD控制器收入环比增加5%—10%、同比增加50%—55%，范围包含企业与边缘应用，不能拆出企业级合格交付量。来源：[simo-q2](https://www.sec.gov/Archives/edgar/data/1329394/000119312526324391/d114913dex991.htm)（2026-07-30；核验2026-10-15）。同耐久等级/固件版本的客户认证、复购及每颗净价仍未取得，C07-4保持本周未取；产品就绪或设计导入不升级为客户量产。

## 变更日志

- 2026-10-09：按登记簿建立 B 级简档；保留 S2 假设，轻量核验上市身份与产品数字，产能和交期缺口标为未核实；动态网页日期为核验日，公告日期为发布日。
- 2026-10-09：据覆盖面复核整改，新增对象属性、供需状态、优势状态字段；定价与证据状态未评估；未改阶段与数字。
- 2026-10-10：【推断｜方法】据候选评估，补入企业 SSD 型号至到货链观察，区分出货、组合口径、系统调价与行业预测；维持 B 级，不升级；阶段、既有数字、顶部字段、拿租者与估值未改。（来源：https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm，2026-09-30）
- 2026-10-10：新增阶段历程与下一阶段观察窗（回溯推断，不改阶段与既有数字）；历程 1 行，最早起点 2025Q3；预计下一阶段 S3，观察窗 未知（缺企业盘认证后供给与阶段转移排期）；S0、S1 未能锚定，不补写。
- 2026-10-10：R8 一手核验。核验 SanDisk NBM 位元覆盖和底价机制，明确集团 NAND 与企业 SSD 分母差异；Akamai 预购未拆存储品类，不计入企业 SSD 需求。阶段、供需、优势状态不变。
- 2026-10-10：拿租者表补载体与准入列（B2）
- 2026-10-10：载体与准入列补齐或按 docs/MARKETS.md 改写（B4）
- 2026-10-10：R5 补 SLC NAND 合约价观察一句，明确 TrendForce 为预测、非企业盘实绩；阶段与供需不变。
- 2026-10-10：双重上市格准入按载体分写（B4fix）

- 2026-10-15：补存储容量/现金、产品认证或研究结构证据；记录原图与产品级缺口，未改阶段/评级。
- 2026-10-24：完成C07退回项：按当前P／历史PSTG区分证券标识，核对4月切换安排及8月财报；K2日期统一按英文正文2025-09-29，保留URL中09-30差异解释。只重验本次引用，其他原观测期、控制器型号差异及产品现金缺口保留，阶段与级别不变。
