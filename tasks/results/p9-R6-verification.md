# R6 缺失标的核验第二批

核验日：2026-10-10。结论：【推断】AAON 入 C57 拿租候选表；MACOM 入 C30 直接器件候选表、C34 模拟前端外围观察行；GlaSSEM 仅建议 C14 材料层外围观察，不建档。本轮入表是补齐业务与载体覆盖，不证明短缺、持续收费权或超额利润，也不改变阶段。

口径：业务归属、上市载体／章程准入、一手证据分别判定；收入分母为上市公司合并收入。产品发布、演示、合同和量产验收分别记录。一手来源是公司披露，不等于第三方独立验证。日期优先使用披露日；动态产品／股票页注明核验日。“未披露”限于本次所读材料；未取得证据的当前状态写“未核实”。

覆盖检索在编辑前执行，并在编辑后复核：

```sh
rg -n -i 'aaon|basx|mtsi|macom|gla[s]*sem|住友化学|sumitomo chemical|三星电机|samsung electro|dongwoo|东友|동우|글라스|글래스' constraints signals reviews docs watchlist.md companies
```

以下“四处有无”按编辑前状态记录；母公司其他业务出现不等于目标业务已覆盖。原始仓库定位以文件与节名为准，避免后续排版改变行号。额外范围 watchlist.md、companies/ 未检出这些标的及指定别名；三星电子 Samsung Electronics 的检索命中已排除，不是三星电机。

## AAON

- **公司**：AAON, Inc.；直接经营主体包括其全资子公司 BASX。
- **代码／市场**：【事实】AAON／美国 Nasdaq，本地普通股；年报封面与股票章节可核对普通股及上市市场（来源：https://investors.aaon.com/hubfs/Documents/IR%20Documents/SEC%20Filings/10K/AAON%2010-K%202025.pdf，2026-10-10 核验；实绩／一手）；近期公司业绩稿仍标示 Nasdaq: AAON（来源：https://www.sec.gov/Archives/edgar/data/824142/000082414226000052/liveaaonpressreleaseexs.htm，2026-08-10；实绩／一手）。

### 条件逐项判定

| 条件 | 结论 | 一手证据与边界 |
|---|---|---|
| 业务是否直接属于卡点 | 是，C57 CDU；设施冷机另属 C60 | 【事实／实绩／一手】公司项目公告原文：“designed and manufactured a customized free cooling chiller system”，用于 Applied Digital 的 AI 数据中心；公告称正在部署，不是客户验收证明（来源：https://investors.aaon.com/investor-news/basx-powers-advanced-cooling-innovation-for-applied-digitals-purpose-built-ai-data-center-campus，2025-06-30）。年报说明 CDU 连接设施水系统与服务器冷板循环、另有自然冷却冷机（来源：https://investors.aaon.com/hubfs/Documents/IR%20Documents/SEC%20Filings/10K/AAON%2010-K%202025.pdf，2026-10-10 核验；实绩／一手，产品披露）。【推断】本轮选 C57 的 CDU 产品落表；设施冷源另属 C60，不重复归算。 |
| 美股本地载体或章程可投市场 | 是 | 【事实】上市母公司 AAON 普通股；BASX 不另作上市股票。按 docs/MARKETS.md 的“美”，Nasdaq 准入已确认；流动性未核实。 |
| 是否有一手来源 | 是 | 公司年报、SEC 收录公司业绩稿、公司具名项目公告均已打开核对；SEC 收录不构成对管理层主张的独立背书。 |

### 业务相关性与暴露纯度

【事实】当季 BASX 液冷设备销售额为 **1.266 亿美元**，AAON 合并销售额为 **6.270 亿美元**（来源：https://www.sec.gov/Archives/edgar/data/824142/000082414226000052/liveaaonpressreleaseexs.htm，2026-08-10；实绩／一手，期间为 2026Q2，分别见 AAON Coil Products 与集团业绩）。【推断／据实绩计算】二者相除约为 **20.2%**（来源：https://www.sec.gov/Archives/edgar/data/824142/000082414226000052/liveaaonpressreleaseexs.htm，2026-08-10；实绩／一手输入，本次计算）。这是数据中心散热中已单列的液冷设备销售口径，不包含全部风侧散热，亦不表示全部是 C57 的 CDU／机柜侧液冷。

【事实】同季 BASX **品牌**收入约 **3.45 亿美元**（来源：https://www.sec.gov/Archives/edgar/data/824142/000082414226000052/liveaaonpressreleaseexs.htm，2026-08-10；实绩／一手）。【推断／据实绩计算】约占合并收入 **55.0%**（来源：https://www.sec.gov/Archives/edgar/data/824142/000082414226000052/liveaaonpressreleaseexs.htm，2026-08-10；实绩／一手输入，本次按公告舍入值计算）；品牌还覆盖洁净室、定制暖通等用途，不能把该占比写成数据中心散热或冷机纯度。品牌与 BASX 报告分部不相同；品牌收入也不能再与 Coil Products 的液冷收入相加。

【推断】CDU 产品直接，C57 独立纯度未定。数据中心冷机、CDU 各自占集团收入和利润的比例，以及全部数据中心散热收入占比，所读资料未披露可直接使用的独立拆分。未采用集团 HVAC 或 BASX 分部替代。

### 美股载体与准入

载体：本地 AAON／Nasdaq 普通股（BASX 为经营子公司）；币种：USD；流动性：未核实；准入：已确认（docs/MARKETS.md，“美”，章程可投市场）。

### 四处有无

| 位置 | 编辑前有无 | 定位与本次状态 |
|---|---|---|
| 档案拿租者表 | 无 | C60、C57 均无 AAON／BASX；本轮 C57 新增 CDU 候选行，C60 最终无改动。 |
| constraints/_register.md 拿租者列 | 无 | 未检出 AAON／BASX；本轮不改。 |
| signals/_scan-list.md 指标行 | 无 | 未检出 AAON／BASX；本轮不改。 |
| reviews/ 与 docs/ | 有 | reviews/2026-10-10-semiconstocks-candidates.md §3“未核标的”、docs/2026-10-10-semiconstocks-benchmark.md §2 及任务波次已提名；是待核线索，不是完成核验。 |

- **建议：入表**。已写 C57，备注首句说明 CDU 定制集成与液路适配的候选租源；保持供需与阶段判断。反证：公司近期披露部分交期改善、扩产转化加快，不能由收入增长推出冷机紧缺（来源：https://www.sec.gov/Archives/edgar/data/824142/000082414226000052/liveaaonpressreleaseexs.htm，2026-08-10；实绩／一手，管理层陈述）。后续核实 CDU 单独收入、客户验收、净报价、同规格交期及利润；冷机数据留待 C60 跟踪。
- **未核实的网站说法**：【共识／转述／未核实】本次读取 https://semiconstocks.com/ 的可提取正文并搜索 AAON／BASX，未定位到可逐字核对的公司条目（核验日 2026-10-10）。不将仓库“缺失标的”提名反写为网站原话；网站可能涉及的份额、订单、售罄或估值说法均只记不采。上列数字来自公司披露。

## MACOM Technology Solutions

- **公司**：MACOM Technology Solutions Holdings, Inc.，产品披露主体为其经营公司 MACOM Technology Solutions Inc.
- **代码／市场**：【事实】MTSI／美国 Nasdaq Global Select Market，本地普通股；以季报封面为准（来源：https://www.sec.gov/Archives/edgar/data/1493594/000149359426000038/mtsi-20260703.htm，2026-08-06；实绩／一手）。

### 条件逐项判定

| 条件 | 结论 | 一手证据与边界 |
|---|---|---|
| 业务是否直接属于卡点 | C30 是；C34 为邻接模拟前端，不据此认定光 DSP 拿租 | 【事实／实绩／一手】公司最新公告称“a front end chipset solution”，组件为 TIA、光电二极管及驱动器（来源：https://www.macom.com/updates/news/2026/macom-introduces-3-2t-chipset-solution-for-high-speed-optical-co，2026-09-17；实绩／一手，产品发布）。【事实】公司激光器目录明确用于高速光模块，包含 DFB 与 CW 光源（来源：https://www.macom.com/products/optical/lasers，2026-10-10 核验；实绩／一手，产品目录）。【推断】C30 定义含直接关键器件，因此有直接业务归属；C34 仅保留外围链路适配与替代观察。 |
| 美股本地载体或章程可投市场 | 是 | 【事实】MTSI 普通股于 Nasdaq Global Select 上市，见所引季报；按 docs/MARKETS.md 的“美”，准入已确认，流动性未核实。 |
| 是否有一手来源 | 是 | SEC 季报与公司产品公告、激光器目录已核对；产品存在不等于已具备短缺定价权。 |

### 业务相关性与暴露纯度

【事实】截至 **2026-07-03** 的财季，Data Center 收入 **1.37584 亿美元**、合并收入 **3.42237 亿美元**、公司披露该市场占比 **40.2%**（来源：https://www.sec.gov/Archives/edgar/data/1493594/000149359426000038/mtsi-20260703.htm，2026-08-06；实绩／一手）。同一季报把 Data Center 定义为数据中心内部及 DCI 等应用、覆盖模拟 IC 与光子器件。

【推断】这只能说明宽口径业务重要性，不能充当 C30 高速可插拔器件、C34 光 DSP，或 TIA／驱动器／激光器各自纯度。上述卡点及器件独立收入、利润占比均**未披露**；光模块专属份额、价格、当前交期与超额利润**未核实**。入表不设置无依据的纯度区间。

【事实】既有互操作公告将 MACOM 的 TIA、VCSEL 驱动器与 **Broadcom 的 DSP** 区分（来源：https://www.macom.com/updates/news/2022/macom-to-demonstrate-tia-and-las，2022-03-07；计划／一手，展会演示）；近期公告仍为前端器件发布（来源：https://www.macom.com/updates/news/2026/macom-introduces-3-2t-chipset-solution-for-high-speed-optical-co，2026-09-17；实绩／一手）。【推断】不能把激光驱动器名称中的信号处理功能或与 DSP 配套，转写为 MACOM 已获取光 DSP 核心算法租金。

### 美股载体与准入

载体：本地 MTSI／Nasdaq Global Select 普通股；币种：USD；流动性：未核实；准入：已确认（docs/MARKETS.md，“美”，章程可投市场）。

### 四处有无

| 位置 | 编辑前有无 | 定位与本次状态 |
|---|---|---|
| 档案拿租者表 | 无 | 全库未检出 MACOM／MTSI 拿租记录；本轮 C30 新增直接器件候选行，C34 新增明确标注的模拟前端外围观察行。 |
| constraints/_register.md 拿租者列 | 无 | 未检出 MACOM／MTSI；本轮不改。 |
| signals/_scan-list.md 指标行 | 无 | 未检出 MACOM／MTSI；文档要求跟踪的 IQE 供应协议尚不是已落地指标行，本轮不改。 |
| reviews/ 与 docs/ | 有 | candidates.md §1 的 InP 外延片评估及 §3“未核标的／二阶环节”，benchmark.md §2 的外延片处置与 R6 提名；既有 IQE 线索不等于 C30／C34 已覆盖。 |

- **建议：入表**。C30 为直接器件拿租候选；C34 为**外围观察行**，不是已证实光 DSP 拿租者。产品及载体条件满足，持续收费权仍需按器件验证。C30 原有列表记录转入统一拿租表，保留原公司、收入估算、证据、备注和准入，避免解析器因新增表格而忽略旧列表。
- **C31 后续任务交接（本次不改 C31）**：【事实】MACOM 目录包含面向数据中心／硅光模块的 CW、DFB 激光器（来源：https://www.macom.com/products/optical/lasers，2026-10-10 核验；实绩／一手）；OFC 公告列出 CW 光源模块演示（来源：https://www.macom.com/updates/news/2026/macom-to-showcase-innovative-connectivity-solutions-at-ofc-2026，2026-03-11；计划／一手，演示安排）。建议后续 C31 写“MACOM（MTSI，Nasdaq）：CW／DFB 光源候选；外售与自用、激光器收入占比、交期及净价未核实”。驱动器不是激光器，目录和演示不是 EML 紧缺证据；不能将全部激光器销售计入高速可插拔模块。
- **未核实的网站说法**：【共识／转述／未核实】本次 https://semiconstocks.com/ 可提取正文及 MACOM／MTSI 搜索未定位到可逐字核验的条目（核验日 2026-10-10），不补写其份额、售罄或 DSP 主导地位说法。仓库外延片评估中的交易线索与站方观点分别处理，本轮仅采用上列已核对公司来源。

## GlaSSEM

- **公司**：GlaSSEM（公告暂定名）。签约方是 Samsung Electro-Mechanics／三星电机与 Dongwoo Fine-Chem／东友精细化工；后者为住友化学的全资韩国子公司，不应简写成已独立上市的“住友化学×三星”股票。
- **代码／市场**：GlaSSEM 无已核实独立上市代码；按**未上市／不作载体**处理。关联上市公司为三星电机 009150.KS／韩国 KRX 与住友化学 4005.T／日本东京证券交易所，均为间接、受集团其他业务稀释的暴露。代码一手核对见各公司股票页（来源：https://samsungsem.com/global/about-us/investor-relations/stock.do，2026-10-10 核验；实绩／一手；https://www.sumitomo-chem.co.jp/english/ir/stocks/information/，2026-10-10 核验；实绩／一手）。

### 条件逐项判定

| 条件 | 结论 | 一手证据与边界 |
|---|---|---|
| 业务是否直接属于卡点 | 是，C14 材料层的新路线观察；尚非已证实卡点租金 | 【事实／合同／一手】住友化学公告业务原文：“Development, manufacturing, and sales of glass core substrates for advanced semiconductor packages”（来源：https://www.sumitomo-chem.co.jp/english/news/detail/20260702e_2.html，2026-07-02）。【推断】这是封装用玻璃芯材料／基板，不是玻璃加工设备；产品路线相关性成立，但不证明短缺、量产验收或超额租金。 |
| 美股本地载体或章程可投市场 | 自身不满足独立载体；关联母公司满足章程市场范围 | 合资公司独立美股普通股或 ADR 未核实，不作载体；三星电机韩国本地股、住友化学日本本地股均按 docs/MARKETS.md 准入已确认，流动性未核实。母公司可投不等于合资公司可直接交易。 |
| 是否有一手来源 | 是 | 住友化学合资公告及三星电机 IR 公共披露已核对；后者为上市公司发布的英文披露，页面注明 KRX 未审查其英译文本，不冒称交易所独立核验。 |

### 业务相关性与暴露纯度

【事实／合同／一手】三星电机 IR 披露拟收购后持股 **66.2%**、计划缴资日 **2026-09-01**（来源：https://samsungsem.com/global/about-us/investor-relations/disclosure/view.do?id=332，2026-07-02）。【事实／计划／一手】住友化学公告拟于 **2026 年**完成设立，仍取决于必要手续与批准；目标在 **FY2027 下半年**建立供货体系（来源：https://www.sumitomo-chem.co.jp/english/news/detail/20260702e_2.html，2026-07-02）。不把计划缴资日或已签约自动升级为交割完成，不把日本财年措辞擅自改成日历年量产验收。

【推断】合资企业拟定业务直接聚焦玻璃芯，但尚无收入证据，不能标为已经实现的高收入纯度；三星电机与住友化学集团的玻璃芯业务收入／利润占比均**未披露**。三星电机该项披露的被投资公司收入等财务栏为空，公告解释为新设公司（来源：https://samsungsem.com/global/about-us/investor-relations/disclosure/view.do?id=332，2026-07-02；实绩／一手，披露状态）。持股比例不是集团收入占比，也不能将股权投入当营业收入。

### 美股载体与准入

- 载体：GlaSSEM 未上市，无已核实独立美股载体；币种：不适用（非上市证券）；流动性：不适用；准入：不作载体。
- 载体：间接母公司三星电机本地 009150.KS／KRX；币种：KRW；流动性：未核实；准入：已确认（docs/MARKETS.md，“韩”，章程可投市场）。
- 载体：间接母公司住友化学本地 4005.T／东京证券交易所；币种：JPY；流动性：未核实；准入：已确认（docs/MARKETS.md，“日”，章程可投市场）。不假定其美国 OTC／ADR 可用；若另行找到 OTC 载体，仍按“待确认”处理。

### 四处有无

| 位置 | 编辑前有无 | 定位与本次状态 |
|---|---|---|
| 档案拿租者表 | GlaSSEM／玻璃芯材料层无；母公司其他业务有 | 三星电机已在 C45 MLCC 拿租表，不能算 GlaSSEM 已覆盖；本轮不改任何 GlaSSEM 相关档案。 |
| constraints/_register.md 拿租者列 | GlaSSEM 无；母公司有 | C14 已列 Samsung Electro-Mechanics（009150.KS），C45 亦有母公司；未写 GlaSSEM、东友或住友化学玻璃芯材料层。本轮不改登记表。 |
| signals/_scan-list.md 指标行 | GlaSSEM 无；母公司其他业务有 | C45-4 为三星电机 Component／MLCC 的收入与菲律宾厂指标，非 GlaSSEM 玻璃芯设立、验证、量产指标。本轮不改。 |
| reviews/ 与 docs/ | 有 | candidates.md §3 的缺失标的提名、benchmark.md §2 的 R6 任务提名；另有三星电机玻璃基板设备计划的讨论，不等于合资材料层已核验。 |

- **建议：外围观察行**。仅在本结果文件交接 C14 材料层写法，不改档案／登记表。应跟踪设立与出资完成、设备到厂、客户验证、首批合格商业交付及分拆收入；没有这些证据不提升 C14 阶段。
- **供后续任务写入 C14“子行与观察”的短文本**：`材料层：GlaSSEM（未上市；玻璃芯，新路线观察）`。可链接本结果文件本节；不要把它作为新增已证实拿租者。补充载体注释：“三星电机（009150.KS，KRX）／住友化学（4005.T，东京）为间接关联母公司，集团纯度未披露”。业务来源：https://www.sumitomo-chem.co.jp/english/news/detail/20260702e_2.html（2026-07-02；合同／一手）；设立与收购计划来源：https://samsungsem.com/global/about-us/investor-relations/disclosure/view.do?id=332（2026-07-02；计划／一手）。
- **未核实的网站说法**：【共识／转述／未核实】本次 https://semiconstocks.com/ 可提取正文及 GlaSSEM 搜索未定位到可逐字核验条目（核验日 2026-10-10）。不采纳未经一手材料证实的“已量产／已垄断供货／可直接美股投资”等假定说法，也不把这些假定归为站方原话；合资计划与真实交付分别记录。

## 落地与验证

- 本轮仅创建本文件，修改 C57、C30、C34；新增业务行各一行。C34 新增的是明确标注的外围观察行。C60、C31、登记表、signals、docs 均未改，未执行 git。
- C30 原有拿租记录转换为同列数表格以保持现有解析器完整读取；C34 为承载新记录新增“载体与准入”列，旧记录原本缺失的格保持为空，不在本任务虚构准入。
- 各改动档案追加日期变更日志；新增记录备注首句不超过模板字数上限，载体固定四段。
- 首次 `npm test`：通过 87 项、失败 1 项，原因为 T7 对 C60 美股代码固定快照不包含新增 AAON，并非解析错误。AAON 改按已核实的 CDU 业务落在任务允许的 C57，C60 撤回本轮改动。
- 最终 `cd site && npm test`：88 项全部通过，失败 0，退出码 0。另用现有 parseRent 校验：C57 记录 14→15、C30 记录 4→5、C34 记录 3→4；既有记录的代码、评级、备注与准入逐项保持，收入字段保留原文并补入原列表的收入依据。三张表每行均为 6 格，新增备注首句均不超 40 字、准入均为固定四段；C60 与本任务开始内容逐字一致。
- 本轮用户限定只写指定文件，故不运行会生成 site/dist 等文件的 build，也不刷新运行服务。

