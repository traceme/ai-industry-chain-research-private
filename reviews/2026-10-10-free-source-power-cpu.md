# 免费源核验：变压器与服务器 CPU

## 0. 结论表

| 指标行 | 推荐主源 URL | 备用源 | 口径降级一句 | 首个读数与数据期 | 建议状态 | 可替代程度 |
|---|---|---|---|---|---|---|
| C49-1 | https://fred.stlouisfed.org/data/PCU335311335311 | https://www.census.gov/manufacturing/m3/currentdata.html | 美国行业价格、积压代理，不能恢复同规格报价 | 实绩：2026-08 PPI 475.065（来源：https://fred.stlouisfed.org/series/PCU335311335311，2026-09-10） | 部分读数 | 部分 |
| C03-5 | https://ir.amd.com/financial-information/financial-results | https://www.intc.com/financial-info/financial-results | 两家公司分部收入占比，非全球 x86 颗数或收入份额 | 实绩：2026Q2 AMD DC 6,718百万美元（来源：https://www.sec.gov/Archives/edgar/data/2488/000000248826000123/amd-20260627.htm，2026-08-05） | 部分读数 | 部分 |

【结论】免费来源能维持研究扫描，不能复原两行原付费口径。没有足够证据确认任何原判读触发；不提出阶段变更。
【核验界限】截止 2026-10-10；日期分别列数据期、发布日、访问日。未读到正文的搜索摘要不作为首读数；没有把旧资料改记当期。
【统计口径】正文 R01—R17 为首读数登记项；历史序列、原文复述及重复展示不重复计数。否定候选按 N01—N11 登记，失败 URL 的多次重试不重复计数。

## 1. 指标行核验

### C49-1：变压器与 GSU

#### 步骤一：从判读反推字段

【原规则最低要求】地区、电压、容量、冷却、新造或翻修、订单类型一致的交付周数及可比前值；取消或延期方向。报价方向需要同规格、同币种与调价条件。
【辅助字段】集团营收、扩产计划、订单总额和毛利率不能单独证明交期松动。原规则的取消或延期字段在本次公开材料中仍未取。
【替代规则最低要求】固定 BLS 系列的季度均值、固定 M3 行业的季调积压月数季度均值，以及厂商针对同地区同产品的新订单交期缩短原话。
【代理边界】PPI 是美国制造商价格指数；M3 是美国制造业金额；厂商披露覆盖各自业务。三者不能合并成“全球大型变压器平均交期”。

#### 步骤二：免费候选与获取条件

| 发布者／候选 | 完整 URL | 形式、频率、滞后、获取 | 字段及研究引用条件 |
|---|---|---|---|
| BLS 原 API | https://api.bls.gov/publicAPI/v2/timeseries/data/PCU335311335311 | API；月；次月；直接 | 本次不可达；同源改 FRED，不计新增独立证据 |
| BLS／圣路易斯联储 | https://fred.stlouisfed.org/data/PCU335311335311 | HTML；月；次月；直接 | 当前价格与历史；BLS 公共领域数据，可注明出处引用 |
| BLS 较细子系列 | https://fred.stlouisfed.org/series/PCU3353113353111 | HTML；名义月频；现有序列陈旧；直接 | 电力与配电变压器、不含零件；不可当当前读数 |
| BLS 商品系列 | https://fred.stlouisfed.org/series/WPU1174 | HTML；月；次月；直接 | 变压器和电力调节器，仍非独立大型电力变压器报价 |
| Census M3 | https://www.census.gov/manufacturing/m3/currentdata.html | PDF／XLSX；月；约次次月初；直接 | UO、VS、NO；政府统计事实可溯源引用，不复制网页设计 |
| Census 分类定义 | https://www.census.gov/manufacturing/m3/historical_data/naicshist.pdf | PDF；随分类更新；无固定滞后；直接 | 35S 含家电和零部件，改选更细的 35C 电气设备制造 |
| Census 贸易／USITC | https://dataweb.usitc.gov/ | API／交互导出；月；通常次次月；API 或免费注册 | 进口金额、数量；本次未获数据，注册后条款未核实，不推荐为已接通主源 |
| GE Vernova（GEV，美股） | https://www.sec.gov/Archives/edgar/data/1996810/000199681026000148/gev-20260630.htm | HTML 10-Q；季；季后约一月；直接 | Electrification RPO；仅摘事实及短引，不把 SEC 托管等同版权转让 |
| Siemens Energy（ENR，德国） | https://www.siemens-energy.com/global/en/home/investor-relations.html | 官方季度 PDF；季；季后约一月；直接 | Grid Technologies 积压与 book-to-bill；正文直链见来源表 |
| Hitachi（日立，6501，日本） | https://www.hitachi.com/en/ir/library/fr/ | HTML／PDF；季；季后约一月；直接 | Hitachi Energy 积压；Power Grids 订单保留分部差异 |
| HD 现代电气（267260，韩国） | https://www.hd-hyundaielectric.com/elect/en/IR/IRdata1.jsp | HTML／附件；季；季后约一月；直接 | IR 目录可读、附件未取；同发布者新闻正文取得积压 |
| 效성重工业（298040，韩国） | https://www.hyosungheavyindustries.com/en/company/ir/archive/annual-report | HTML／PDF；季；季后约一月；直接 | 目录可读、附件失败；改用官方合同新闻，不能代积压 |
| LS Electric（010120，韩国） | https://www.ls-electric.com/ko/company/invest/ir/ | HTML／PDF；季；季后约一月；直接 | 改用公司美国站业绩新闻取得集团订单、积压 |
【条款核验】BLS 明示公共领域、请求署名（来源：https://www.bls.gov/bls/linksite.htm，2026-10-10）。FRED 页面给出 BLS 来源与建议引用格式。
【条款边界】上述公司 IR 均保留版权；未取得可供整份材料转载的开放许可。本评审仅登记财务事实、出处及短引；是否明文许可商业研究再发布：未核实，不标作开放数据。
【公开报告候选】DOE HTML 不定期更新，历史样本滞后多年；NREL/NLR HTML 文献页及 PDF 不定期；LBNL HTML／报告不定期；NERC PDF 年度更新。均直接访问，无需注册；具体版本见步骤三。
【基线使用】DOE 政府材料只摘统计事实；实验室及 NERC 本次未核实开放转载许可，仅作短引与链接基线。公开访问不等于独立，DOE 与 NREL 可能共用调研。
【公开摘要候选】Wood Mackenzie 旧评论 HTML 可打开；不定期、样本滞后。已核验使用条款限制另行出版，排除出推荐数据主源，详见 N05。

#### 步骤三：核验与首读数

R01【事实｜实绩】广义变压器 PPI：2026-08 为 475.065（来源：https://fred.stlouisfed.org/series/PCU335311335311，2026-09-10）；非季调，基期为 1981-06＝100（同上）。发布与 FRED 更新日同页可核。
【原文短引】“Aug 2026: 475.065”（来源：https://fred.stlouisfed.org/series/PCU335311335311，2026-09-10）。原 API 失败后由官方统计分发渠道复核，方案预填值未直接充作证据。
【十二个月序列】2025-09：440.550（来源：https://fred.stlouisfed.org/data/PCU335311335311，2026-10-10）；10月：458.356（同上）；11月：455.803（同上）；12月：455.909（同上）。
2026-01：455.931（来源：https://fred.stlouisfed.org/data/PCU335311335311，2026-10-10）；02月：455.996（同上）；03月：455.996（同上）；04月：454.338（同上）。
2026-05：456.602（来源：https://fred.stlouisfed.org/data/PCU335311335311，2026-10-10）；06月：456.602（同上）；07月：474.831（同上）；08月：475.065（同上）。
【计算｜方向】区间首末变动＝（末值÷首值−一）×百分比，约上涨 7.83%（来源：https://fred.stlouisfed.org/data/PCU335311335311，2026-10-10）；输入为上列首末值。总体上行、中间有回落；不是连续季度下降证据。
【细系列核验】PCU3353113353111 存在，但最新可读期为 2023-02，值 333.066（来源：https://fred.stlouisfed.org/series/PCU3353113353111，2023-05-11）；仅旧基线，不推断正式停编。
R02【事实｜实绩】WPU1174：2026-08 为 434.493（来源：https://fred.stlouisfed.org/series/WPU1174，2026-09-10）；非季调、含 power regulators；与 R01 同属 BLS，不作独立交叉证据。
【M3 分类核对】原文“35C Electrical equipment manufacturing”（来源：https://www.census.gov/manufacturing/m3/historical_data/naicshist.pdf，2026-10-10）；剔除大类中家电、照明、电池，但仍含电机与开关设备。
【M3 发布】下列均为 2026-08 初值、季调、百万美元；发布 2026-10-02，日期从完整月报核验（来源：https://www.census.gov/manufacturing/m3/current/index.html，2026-10-02）。
R03【事实｜实绩】35C 未交付订单 UO＝28,460（来源：https://www.census.gov/manufacturing/m3/prel/pdf/table3p.pdf，2026-10-02）；原文表头“Value of Manufacturers' Unfilled Orders”。
R04【事实｜实绩】35C 当月出货 VS＝5,012（来源：https://www.census.gov/manufacturing/m3/prel/pdf/table1p.pdf，2026-10-02）；原文表头“Value of Manufacturers' Shipments”。
R05【事实｜实绩】35C 新订单 NO＝5,123（来源：https://www.census.gov/manufacturing/m3/prel/pdf/table2p.pdf，2026-10-02）；原文表头“Value of Manufacturers' New Orders”。
R06【计算｜实绩代理】积压月数＝同月末 UO÷当月 VS＝R03÷R04＝5.6784 个月（来源：https://www.census.gov/manufacturing/m3/prel/pdf/table3p.pdf；https://www.census.gov/manufacturing/m3/prel/pdf/table1p.pdf，2026-10-02）。
【公式边界】UO 是期末存量、VS 是月流量，币种、行业和季调一致；NO 用于新增需求验证，不进分母。此比值不是厂商承诺交期，不用全年收入或未季调出货混算。
【进口单价】HS 850423，液体介质、容量超过 10,000 kVA；金额、数量与数量单位均未取。一般进口金额 GEN_VAL_MO÷同口径 GEN_QY1_MO；必须核实 UNIT_QY1 为台数后才报美元／台。
【进口限制】Census 查询不可达，USITC 仅空壳页面，未注册。禁止用净重替代台数，也不把不同容量组合的单价变化当同规格报价；本次不计算。
R07【事实｜合同存量】GEV Electrification 截止 2026-06-30 RPO 为 44,563 百万美元（来源：https://www.sec.gov/Archives/edgar/data/1996810/000199681026000148/gev-20260630.htm，2026-07-22）；不是集团燃机积压。
【GEV 原话】“equipment backlog rising above $40 billion.”（来源：https://www.gevernova.com/sites/default/files/gev_webcast_transcript_07222026.pdf，2026-07-22）。属于设备子集，不能与含服务的 RPO 混接。
【GEV 交期】已读季度法说；未取得可比变压器交期缩短原话，继续未取。法说的 SST 样机交付计划不是大型主变交期；Prolec 并表也影响积压同比。
R08【事实｜合同存量】Siemens Energy GT：FY2026Q3、期末 2026-06，积压 €51bn（来源：https://assets.siemens-energy.com/dam/30018eed-275d-4e73-811e-b49d004cdc3d/2026-08-05-Earnings_Release_Q3_FY26_EN-pdf_Original%20file.pdf，2026-08-05）。
R09【事实｜实绩比率】同季 GT book-to-bill 为 1.48（来源：https://assets.siemens-energy.com/dam/30018eed-275d-4e73-811e-b49d004cdc3d/2026-08-05-Earnings_Release_Q3_FY26_EN-pdf_Original%20file.pdf，2026-08-05）；为公司披露值，非本次派生。
【Siemens 原话】“Book-to-bill ratio was 1.48 and the order backlog increased to €51bn.”（同上）；GT 含其他电网产品，不能视为纯变压器。
R10【事实｜合同存量】Hitachi Energy：2026-06-30 积压 63.6bn USD（来源：https://www.hitachi.com/content/dam/hitachi/global/en/press/files/2026/07/260729/2026_1Qpre.pdf，2026-07-29）。
【Hitachi 原文标签】“Order Backlog (as of June 30, 2026)”（同上）；同表 Power Grids 订单并非 Hitachi Energy 纯口径，未将其金额冒充后者新增订单。变压器独立交期未取。
R11【事实｜合同存量】HD 现代电气 2026Q2 积压 84.9 亿美元（来源：https://www.hd-hyundaielectric.com/elect/m/ko/etc/result_news.jsp，2026-07-28）；原文“수주 잔고는 84억 9,000만 달러”。涵盖电气、配电与旋转设备。
【HD 路径】DART 入口不可达；IR 目录明确列季度公告，附件未取；上述为同公司公开新闻的订单余额，不能宣称已核验 DART 季报附注。
R12【事实｜合同存量】LS Electric 2026Q2 集团积压约 7.0 万亿韩元（来源：https://nahpdev-web.ls-electric.com/company/press/3186/ls-electric-posts-best-ever-quarterly-results-riding-the-power-supercycle，2026-07-23）。
【LS 原文短引】“order backlog KRW 7.0 trillion”（同上）；业务包含配电方案及其他产品，不能折算变压器台数或同规格交期。
R13【事实｜合同】效성重工业九月截至新闻日的美国超高压变压器订单约 287 百万美元（来源：https://www.hyosung.com/en/newsroom/view/19333，2026-09-15）；不是季度积压余额。
【效성原文短引】“orders for ultra-high-voltage transformers from major U.S. tech companies”（同上）；季度材料下载与 DART 分发失败，积压继续未取。
【DOE 基线】配电变压器历史交期为 12—30 个月（来源：https://www.energy.gov/oe/supply-chain-and-market-analysis，2026-10-10），数据期 2023，页面原文“the latest available data”；页面确切发布日期未取，不能外推大型主变。
【NREL 基线】已打开现官方 NLR 文献页，报告为《Major Drivers of Long-Term Distribution Transformer Demand》，出版年 2024（来源：https://research-hub.nlr.gov/en/publications/major-drivers-of-long-term-distribution-transformer-demand/，2026-10-10）；不是本季调查。
【LBNL 基线】已读《Beyond the Bottleneck》大负荷接入研究介绍，强调接入程序及措施；未取得同规格变压器交期表，不以并网排队年数代替制造交期。版本与来源见来源清单。
【NERC 基线】已读《2025 Long-Term Reliability Assessment》；有设备供应链延期风险，未取得本指标所需的可比规格交期序列。没有把预测或风险措辞当交付实绩。
【版本限制】以上是本次找到并打开的公开版本；未证实各机构存在更新的专门变压器调查，不能声称已穷尽或取得行业最新交期。

#### 步骤四：口径降级与新触发句

【降级】原付费口径＝同地区、电压、容量、冷却、订单类型的变压器／GSU 报价和交期；替代＝美国 PPI、35C 积压月数及各公司有明确范围的交期原话。
【不可替代】完整规格过滤、成交净价、GSU 独立报价、取消／延期率、可比订单样本：不可替代，继续记未取或未知。公司总积压只能辅助，不能填补交期空格。
【研究触发新句】固定 PPI 季度均值连续两季环比走平或下降，且 35C 积压月数季度均值连续两季下降，且公司同地区同产品新订单交期原话缩短 → 启动供给缓解复核；不是阶段确认。
【执行定义】季度均值只用完整季度的各月；积压先逐月算比值再取均值。修订回溯重算，不混接 PCU 与 WPU。缺交期证据则触发未满足；本次没有构造缺失季度历史。

#### 步骤五：新扫描清单行（建议稿，不落地）

| 指标 ID | 卡点 | 指标口径 | 来源 URL | 频率 | 判读规则 | 最近读数 | 读数日期 | 面板类别 | 状态 |
|---|---|---|---|---|---|---|---|---|---|
| C49-1 | C49 | 免费替代：PPI、35C积压月数代理及交期原话 | https://fred.stlouisfed.org/data/PCU335311335311；https://www.census.gov/manufacturing/m3/currentdata.html | 季／月更 | PPI两季不升、积压月数两季下降且公司交期缩短→研究复核 | PPI 475.065（来源：https://fred.stlouisfed.org/series/PCU335311335311，2026-09-10）；交期未取 | 2026-08 | 同规格价格与交期 | 部分读数 |

#### 步骤六：否定或降为备用的候选

- N01：BLS 直接 API 与较细 API 本次不可达（2026-10-10）；改用 FRED 实际读表，并非否定 BLS 数据质量。
- N02：PCU3353113353111 虽存在，但最新可读观察已陈旧；WPU1174 含调节器，也不能恢复纯大型电力变压器报价。
- N03：原 M3 35S 过宽且 API 重试失败；改 35C 官方发布表。主源问题已解决，不将 API 失败写成“全部 M3 未取”。
- N04：Census 进口 API 不可达；DataWeb 无可读结果、未建立免费账户；金额、台数均未取，不能算单价。
- N05：Wood Mackenzie 公开摘要可读但样本陈旧，且条款仅允许私人使用、限制用于其他出版物；不将摘录直接迁入扫描表（来源：https://www.woodmac.com/conditions-of-use/，2026-10-10）。
- N06：DART 与效성季度附件不可达（2026-10-10）；HD 改官方新闻取得积压，效성改合同新闻但积压仍未取。
- N07：LBNL 接入研究没有制造交期字段；DOE／NREL 配电基线及 NERC 系统风险资料不能替代当期大型主变同规格读数。

### C03-5：x86 服务器 CPU

#### 步骤一：从判读反推字段

【原规则最低要求】同一全球 x86 服务器范围内各供应商出货颗数及总颗数、收入及总收入、可比季度历史；第二供应商颗数份额连续两季增加，还需独立交期下降证据。
【辅助字段】分部利润率、总收入、产品发布和云实例数不能替代颗数。新代理至少要两家公司同季度同币种分部收入、业务构成和 CPU 出货／份额原话。

#### 步骤二：免费候选与获取条件

| 发布者／候选 | 完整 URL | 形式、频率、滞后、获取 | 字段与条款 |
|---|---|---|---|
| AMD（AMD，美股；CIK 2488） | https://www.sec.gov/Archives/edgar/data/2488/000000248826000123/amd-20260627.htm | HTML 10-Q；季；季后约一月；直接 | Data Center 收入；可提取公开财务事实，非原表转载授权 |
| Intel（INTC，美股；CIK 50863） | https://www.sec.gov/Archives/edgar/data/50863/000005086326000157/intc-20260627.htm | HTML 10-Q；季；季后约一月；直接 | DCAI 收入及服务器量价说明；独立发布者 |
| AMD 财报／法说 | https://ir.amd.com/financial-information/financial-results | HTML／PDF；季；业绩日；直接 | PDF 已打开；未发现 Mercury 定量引用，不能补媒体值 |
| Intel 法说 | https://www.intc.com/financial-info/financial-results | PDF；季；业绩日；直接 | Prepared Remarks 正文读取失败；改同公司 10-Q |
【条款】AMD 网页通用条款限制商业／公开复制，不标“自由转载”（来源：https://www.amd.com/en/legal/copyright.html，2026-10-10）。推荐输入改用实际打开的 EDGAR 原申报，仅登记事实和必要短引。
【独立性】两家公司是独立发布者，不是客观份额调查机构；SEC、公司 IR 和新闻稿对同一季度数字均不增加独立证据数。公司版权、尤其法说全文再发布授权未核实。

#### 步骤三：核验与首读数

【报告期核对】两家最新可读 10-Q 均为截至 2026-06-27 的季度；AMD 发布 2026-08-05，Intel 发布 2026-07-24。未将尚未取得的后续季度填入。
R14【事实｜实绩】AMD Data Center 收入 6,718 百万美元（来源：https://www.sec.gov/Archives/edgar/data/2488/000000248826000123/amd-20260627.htm，2026-08-05）；表内原文“Data Center”，数据期 2026Q2。
R15【事实｜实绩】Intel DCAI 收入 6,262 百万美元（来源：https://www.sec.gov/Archives/edgar/data/50863/000005086326000157/intc-20260627.htm，2026-07-24）；表内原文“Revenue”，DCAI 列，数据期 2026Q2。
【公式及输入】分部收入份额代理＝R14÷（R14＋R15）；两输入均为当季百万美元实绩，不把年初至今累计与单季混算，也不扣减估计的 GPU 收入。
R16【计算｜实绩代理】2026Q2 为 51.7565%（来源：https://www.sec.gov/Archives/edgar/data/2488/000000248826000123/amd-20260627.htm，2026-08-05；https://www.sec.gov/Archives/edgar/data/50863/000005086326000157/intc-20260627.htm，2026-07-24）。
【不纯性】AMD Data Center 含 EPYC、Instinct GPU、其他加速及网络产品；Intel DCAI 含 Xeon 与非 CPU 产品，包括 ASIC。收入结构、ASP 和 GPU 增长均可能驱动代理变化。
R17【事实｜实绩】Intel 服务器 volume 同比增加 9%（来源：https://www.sec.gov/Archives/edgar/data/50863/000005086326000157/intc-20260627.htm，2026-07-24）；原文“Server volume increased 9% compared to Q2 2025”，数据期 2026Q2；不是全球颗数份额。
【AMD 原话】“We gained x86 server revenue share year-over-year”（来源：https://d1io3yog0oux5.cloudfront.net/_e6fb18640ea7bfff80a48dc92268a25f/amd/db/841/9237/webcast_transcript/AMD2Q26EarningsCallTranscript.pdf，2026-08-04）；公司对本季实绩的定性陈述。
【转述核验】最新业绩页与法说未取到明确引用 Mercury 的服务器 CPU 份额数字；本项记未取。未来取得时必须标“转述｜来源 Mercury Research，经 AMD 法说”，不算独立证据。
【Intel 法说替代】Prepared Remarks 的官方 CDN 原链接和搜索找到的官方 CDN 变体均不可达（2026-10-10）；搜索摘录不算已开正文。保留 R17 的 10-Q 原话，法说专属原话仍未取。
【Arm 分母】代理分母仅 AMD DC＋Intel DCAI，不含 AWS Graviton、Ampere 等其他供应商收入或颗数；它既不是全服务器分母，也不是剔除了非 CPU 产品的全球 x86 分母，不能用于量化 Arm 渗透。

#### 步骤四：口径降级与新触发句

【降级】Mercury 全球 x86 服务器颗数／收入份额原表 → 两家公司分部收入份额代理＋各自 CPU 原话。原表及全球 x86 颗数分母不可替代：继续记未取或未知。
【研究触发新句】同口径分部收入份额代理连续两季上升，且 AMD 服务器 CPU 原话确认份额或出货改善、Intel 原话显示服务器供给改善或份额承压 → 启动竞争格局复核；分歧时检查 GPU、ASIC 与 ASP 结构。
【触发限制】代理变化不能直接确认颗数份额增加或物理短缺解除；同规格交期保留在其他 CPU 扫描项独立验证。本次只建立当季点，不宣称满足连续季度条件。

#### 步骤五：新扫描清单行（建议稿，不落地）

| 指标 ID | 卡点 | 指标口径 | 来源 URL | 频率 | 判读规则 | 最近读数 | 读数日期 | 面板类别 | 状态 |
|---|---|---|---|---|---|---|---|---|---|
|C03-5|C03|免费替代：两家DC收入占比代理|https://ir.amd.com/financial-information/financial-results；https://www.intc.com/financial-info/financial-results|季|代理两季升且两家CPU原话支持→竞争复核|实绩AMD DC 6,718百万美元（来源：https://www.sec.gov/Archives/edgar/data/2488/000000248826000123/amd-20260627.htm，2026-08-05）；原表未取|2026Q2|合格产能|部分读数|

#### 步骤六：否定或降为备用的候选

- N08：AMD 通用网页不提供商业转载许可；输入改用 EDGAR 事实摘录。公司 GPU 与 EPYC 混合分部收入不能改名为 x86 收入份额。
- N09：AMD 最新法说没有取得 Mercury 定量转述；仅有公司定性“收入份额同比提高”，不能用媒体图表或全 PC 份额补齐服务器原表。
- N10：Intel 法说 PDF 重试仍不可达（2026-10-10）；采用 10-Q 服务器量价说明，不能把搜索结果标成已读法说。
- N11：Mercury 二级媒体转述不满足本任务独立一手证据要求；只作检索线索，不计首读数，不研究其价格、采购及付费文件。

## 2. 来源清单（完整 URL 与日期）

以下均访问或尝试于 2026-10-10；“发布”与“数据期”已在读数处区分。成功打开的数据源按发布者去重，C49 至少包含 BLS、Census、GEV、Siemens、Hitachi、HD、LS、效성；C03 包含 AMD、Intel。
- BLS API，失败：https://api.bls.gov/publicAPI/v2/timeseries/data/PCU335311335311；子系列失败：https://api.bls.gov/publicAPI/v2/timeseries/data/PCU3353113353111
- BLS／FRED 成功，更新 2026-09-10：https://fred.stlouisfed.org/series/PCU335311335311；历史：https://fred.stlouisfed.org/data/PCU335311335311
- 细系列成功、旧数据：https://fred.stlouisfed.org/series/PCU3353113353111；https://fred.stlouisfed.org/data/PCU3353113353111
- 商品系列成功、更新 2026-09-10：https://fred.stlouisfed.org/series/WPU1174；BLS 条款成功：https://www.bls.gov/bls/linksite.htm
- Census M3 入口及发布成功：https://www.census.gov/manufacturing/m3/；https://www.census.gov/manufacturing/m3/current/index.html；https://www.census.gov/manufacturing/m3/currentdata.html
- Census M3 定义成功：https://www.census.gov/manufacturing/m3/historical_data/naicshist.pdf
- M3 API 重试失败：https://api.census.gov/data/timeseries/eits/m3?get=cell_value,time_slot_id,category_code,data_type_code&time=2026&category_code=35S&data_type_code=UO
- M3 出货／新订单／积压表成功，发布 2026-10-02：https://www.census.gov/manufacturing/m3/prel/pdf/table1p.pdf；https://www.census.gov/manufacturing/m3/prel/pdf/table2p.pdf；https://www.census.gov/manufacturing/m3/prel/pdf/table3p.pdf
- 贸易 API 失败：https://api.census.gov/data/timeseries/intltrade/imports/hs?get=GEN_VAL_MO,GEN_QY1_MO,UNIT_QY1&time=2026-08&I_COMMODITY=850423&CTY_CODE=0000；DataWeb 无结果：https://dataweb.usitc.gov/
- GEV 季报成功，发布 2026-07-22：https://www.sec.gov/Archives/edgar/data/1996810/000199681026000148/gev-20260630.htm
- GEV 法说成功，发布 2026-07-22：https://www.gevernova.com/sites/default/files/gev_webcast_transcript_07222026.pdf
- Siemens 季报成功，发布 2026-08-05：https://assets.siemens-energy.com/dam/30018eed-275d-4e73-811e-b49d004cdc3d/2026-08-05-Earnings_Release_Q3_FY26_EN-pdf_Original%20file.pdf
- Hitachi 正确目录成功：https://www.hitachi.com/en/ir/library/fr/；报告成功，发布 2026-07-29：https://www.hitachi.com/content/dam/hitachi/global/en/press/files/2026/07/260729/2026_1Qpre.pdf
- HD 目录及新闻成功，季度新闻发布 2026-07-28：https://www.hd-hyundaielectric.com/elect/en/IR/IRdata1.jsp；https://www.hd-hyundaielectric.com/elect/m/ko/etc/result_news.jsp
- DART 失败：https://dart.fss.or.kr/；效성 DART 公告分发失败：https://englishdart.fss.or.kr/dsbh001/main.do?rcpNo=20260731801257
- 效성目录成功、季度下载失败：https://www.hyosungheavyindustries.com/en/company/ir/archive/annual-report；合同新闻成功，发布 2026-09-15：https://www.hyosung.com/en/newsroom/view/19333
- LS 目录成功：https://www.ls-electric.com/ko/company/invest/ir/；公司新闻成功，发布 2026-07-23：https://nahpdev-web.ls-electric.com/company/press/3186/ls-electric-posts-best-ever-quarterly-results-riding-the-power-supercycle
- DOE 基线成功、确切发布日期未取：https://www.energy.gov/oe/supply-chain-and-market-analysis
- NREL/NLR 官方文献页成功、报告出版 2024：https://research-hub.nlr.gov/en/publications/major-drivers-of-long-term-distribution-transformer-demand/
- LBNL 研究介绍成功、确切发布日期未取：https://emp.lbl.gov/news/beyond-bottleneck-new-report-identifies-solutions-accelerating-large-load-connections
- NERC 年度报告成功、版本 2025、确切发布日期未取：https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf
- Wood Mackenzie 公开摘要成功、旧样本：https://www.woodmac.com/news/opinion/mind-the-gap-tackling-supply-chain-challenges-in-the-electric-td-sector/；条款成功：https://www.woodmac.com/conditions-of-use/
- AMD 10-Q 成功，发布 2026-08-05：https://www.sec.gov/Archives/edgar/data/2488/000000248826000123/amd-20260627.htm
- AMD 业绩新闻成功，发布 2026-08-04：https://ir.amd.com/news-events/press-releases/detail/1295/amd-reports-second-quarter-2026-financial-results
- Intel 10-Q 成功，发布 2026-07-24：https://www.sec.gov/Archives/edgar/data/50863/000005086326000157/intc-20260627.htm
- AMD 法说成功，发布 2026-08-04：https://d1io3yog0oux5.cloudfront.net/_e6fb18640ea7bfff80a48dc92268a25f/amd/db/841/9237/webcast_transcript/AMD2Q26EarningsCallTranscript.pdf
- Intel 法说官方 CDN 变体失败：https://d1io3yog0oux5.cloudfront.net/_c348c7c46c1f6cb83c19e66e1c989d69/intel/db/887/9266/prepared_remarks/Q2+2026+Prepared+Remarks.pdf
- AMD／Intel 季度目录均成功：https://ir.amd.com/financial-information/financial-results；https://www.intc.com/financial-info/financial-results
- AMD 条款成功：https://www.amd.com/en/legal/copyright.html；SEC 访问说明成功：https://www.sec.gov/about/webmaster-frequently-asked-questions

【执行异常】部分 API、DART、附件读取受限；已替换为官方发布表或同公司新闻。CLI 直接联网发生 DNS 失败，Exa 搜索及联网阅读可用。未注册账户、未取付费文件，未执行 git。
