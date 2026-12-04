# 免费来源核验：HBM 与 DRAM 库存
核验日：2026-10-10；范围：C05-3、C06-3。仅建议改写，不改扫描清单或卡点档案。
## 0. 结论表

| 指标行 | 推荐主源 URL | 备用源 | 口径降级一句 | 首个读数与数据期 | 建议状态 | 可替代程度 |
|---|---|---|---|---|---|---|
| C05-3 | https://www.samsung.com/global/ir/ | https://english.motir.go.kr/eng/article/EATCLdfa319ada/2743/view（仅行业背景） | 产品/产能声明作方向观察，同代供需表不可还原 | 二季度扩大 HBM 销售（首读 H01；2026Q2） | 部分读数 | 部分 |
| C06-3 | https://doc.irasia.com/listco/hk/lenovo/interim/2027/int1q.pdf（2026-08-13） | https://www.sec.gov/Archives/edgar/data/723125/000072312526000015/mu-20260528.htm | 集团/OEM 存货天数代理，CSP 未知 | Lenovo 63.69 天（同主源）；截至2026-06-30；公式 I07 | 部分读数 | 部分 |

【推断】当前证据不能确认原规则已触发；没有同代供需与价格配对，也没有完整客户/原厂连续库存序列。
【事实｜取数边界】正文已打开的资料才列首读；搜索摘要只作定位。未取得的字段不补估计数，抓取日不充当发布日期。
【权限边界】“公开可读”与“允许商业研究引用/网站转载”分列；权限受限样本只作本次核验记录，不推荐自动采集或转载。
【独立性】Samsung、SK hynix、Micron、韩国政府为不同发布者；SEC 托管各公司文件不改变发布者身份。TrendForce 与 DRAMeXchange 同源。
【公司识别】Samsung Electronics（005930，韩国）、SK hynix（000660，韩国）、Micron（MU，美国纳斯达克）；以下均为公司自身披露，非独立审计背书。
## 1. 指标行核验
### C05-3｜HBM 产出、供需与价格
#### 步骤一：从判读反推最少字段
原规则：同代供给不低于需求且 ASP 下降，才形成供给响应阶段复核候选。
必需：同一代际、堆叠/容量、期间的合格位元供给和需求；同规格净 ASP 的可比前后值；供需比的分子分母及实绩/预测标签。
辅助：TSV 名义产能、投片、集团资本开支、HBM/DRAM 收入比、出口额。收入比受价格及产品结构影响，不能反推位元份额。
免费规则的最少字段改为：发行人、明确限定 HBM 的前售覆盖/可售增量/取消订单原话、数据期及前期同口径声明；占比仅在同分母披露时跟踪。
#### 步骤二：候选、可达性与引用条件

| 发布者/候选 | 完整 URL | 形式与频率/滞后 | 获取与字段核验 | 研究引用条件 |
|---|---|---|---|---|
| SK hynix 新闻站 | https://news.skhynix.com/en/q2-2026-business-results/ | HTML；季；次月 | 直接访问；有出货/扩产声明，无 HBM 收入比、精确 TSV、售罄期限或资本开支金额 | 新闻站限非商业用途；不作商业扫描主源 |
| SK hynix IR | https://www.skhynix.com/ir/UI-FR-IR06/?os=v | HTML/PDF；季；次月 | 直接访问；目录可读，演示链接解析成 webundefined，未取得文件 | 未取得有效演示，引用许可未核实 |
| Samsung IR | https://www.samsung.com/global/ir/ | HTML/PDF；季；次月业绩、财报较晚 | 直接访问；已打开演示及财报；有 HBM 定性，无收入占比 | IR 声明用于一般信息；仅短引/事实记录，未授予全文再发布 |
| Samsung 新闻站 | https://news.samsung.com/global/samsung-electronics-announces-second-quarter-2026-results | HTML；季；次月 | 直接访问；DS 原话与 IR 演示相符 | 条款限个人/信息/非商业使用，改用 IR，不作为额外独立证据 |
| Micron/SEC | https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/mu-20260930.htm | HTML 及附件；季；期末后约一月 | 直接访问；新闻稿可读，未见 HBM 收入/占比和分客户库存原话 | 公开监管披露，可研究事实并短引；发行人版权仍保留 |
| 韩国关税厅 | https://tradedata.go.kr/ | HTML 动态查询；月；实际滞后未核实 | 入口可开，未取到 HS 854232 月金额；免费注册是否必需未核实，未注册 | 未取得具体表/许可；不把门户可达当读数 |
| 韩国产业部门 MOTIR | https://english.motir.go.kr/eng/article/EATCLdfa319ada/2743/view | HTML/PDF；月；次月初 | 直接访问；取得半导体出口，未见存储器分项 | 政府公开新闻稿，短引注明出处；未确认整稿再发布许可 |
| KOSIS | https://kosis.kr/eng/ | HTML、可下载统计表；月；约次月底 | 直接访问；更新目录可读，未取半导体生产/库存指数单元格 | 公共数据政策允许含营利用途，第三方权利除外 |
| TrendForce | https://www.trendforce.com/presscenter/news/20260929-13255.html | HTML；不定期；前瞻预测 | 直接访问；有混合 ASP 预测，无分代成交表 | 公开摘要；署名指南可见，但总条款限制商业/转载，权限待明确 |

权限原文依据：https://news.skhynix.com/en/terms-of-use/；https://news.samsung.com/global/terms（均核验 2026-10-10）。
TrendForce 署名指南不能自动消除总条款限制；本次只记录可访问与字段样本，不将其作为已获商业许可的数据源。
#### 步骤三：实际打开与首读数
H01【事实｜实绩】Samsung：已扩大 HBM4 销售（来源：https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_2Q_conference_eng.pdf，2026-07-30）；数据期为当年第二季度，发布日同来源日期；演示 Memory 页。
原文：“Scaled up HBM4 sales with industry-leading performance”。同页下半年供给约束为【指引】，不是已实现供需比；HBM/DRAM 收入比未取。
H02【事实｜实绩；权限受限样本】SK hynix：第二季度开始 HBM4 批量出货（来源：https://news.skhynix.com/en/q2-2026-business-results/，2026-07-29）；发布日同来源日期。
原文：“The company began mass shipments of HBM4 in the second quarter and will ramp up production in the second half of the year.”
后半句属【计划】；未披露合格位元数量，不能等同产能解除。该稿全部存储 LTA 不当作 HBM 售罄声明；占比、售罄期限与资本开支金额均未取。
H03【事实｜实绩，集团代理】Micron 财年末季净资本开支为 107.7 亿美元（来源：https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm，2026-09-30）。
数据期：截至 2026-09-03 的财政季度；发布日 2026-09-30。原文表述：“Investments in capital expenditures, net”。这是非 GAAP 净额，非 HBM 专项或 TSV 产能。
Micron 最新已核验 10-Q 中未取得 HBM 独立收入；CMBU 含其他云端存储产品，不用该分部收入/集团 DRAM 收入凑 HBM 占比。
H04【公开摘要｜预测；权限待明确】TrendForce 预计下一年 HBM 混合 ASP 同比增 121%（来源：https://www.trendforce.com/presscenter/news/20260929-13255.html，2026-09-29）。
数据期：2027 年；发布日 2026-09-29。原文：“Blended ASP is now projected to jump 121% YoY.” 混合结构含代际变化，不是同代 ASP 或合同成交实绩。
H05【公开摘要｜预测；权限待明确】HBM 位元占总 DRAM 供给约 9%（来源：https://www.trendforce.com/presscenter/news/20260602-13074.html，2026-06-02）；为当年末预测，非位元绝对产量。
原文：“Meanwhile, HBM bit supply is expected to represent approximately 8%, 9%, and 13% of total DRAM bit supply during the same period.”（同上）；不用于计算供需比。
H06【事实｜实绩，行业金额代理】韩国半导体出口 603 亿美元（来源：https://english.motir.go.kr/eng/article/EATCLdfa319ada/2743/view，2026-10-01），同比增 262.8%（同上）。
数据期：2026-09；发布日 2026-10-01。原文短引：“semiconductor exports rose 262.8 percent to $60.30 billion”；不是 HS 存储器分项，更不是 HBM 位元或本土生产。
KOSIS 更新目录显示数据期至 2026-08、更新日 2026-09-30（来源：https://kosis.kr/serviceInfo/newContrainDataDetail.do?boardIdx=1970002&boardOrgId=101，2026-10-10 核验）。
这只是可用性元数据；具体半导体生产指数、库存指数、季调方式、修订版本均未取，不列首读数。
派生收入占比公式应为同季 HBM 收入 ÷ 同范围 DRAM 收入；此次三家均缺可配对输入，不计算。资本开支不换算 TSV 产能。
#### 步骤四：口径降级与新判读
| 原付费口径 | 替代口径 | 丢失字段/处置 |
|---|---|---|
| 分代位元产出与 TSV 产能 | 原厂明确产品出货、扩产节点；资本开支仅辅助 | 合格位元绝对量与 TSV 产能不可替代：继续记未取 |
| 同代供需比与分代 ASP | HBM 可售/前售/取消的原话；公开摘要预测作背景 | 同代供给、需求与净成交价不可替代：继续记未取 |
| 分代/供应商收入份额 | 原厂披露的 HBM/DRAM 收入比，未来有分子分母才计算 | 当前未取；公司内部结构占比不等于全球市场份额 |

【推断｜改写】任一原厂明确披露 HBM 前售覆盖缩短、出现未售增量或客户取消，即触发供给缓解复核；需产品级原话，不能凭售罄措辞消失触发。
同范围 HBM/DRAM 收入比连续下降仅触发结构归因研究；不得直接判 S4。出口、集团开支及混合 ASP 均不能单独确认供需解除。
#### 步骤五：新扫描清单行

| 指标 ID | 卡点 | 指标口径 | 来源 URL | 频率 | 判读规则 | 最近读数 | 读数日期 | 面板类别 | 状态 |
|---|---|---|---|---|---|---|---|---|---|
| C05-3 | C05 | 免费替代：HBM 前售/可售/取消原话；收入比与开支为代理；分代量价、TSV、供需比未取 | https://www.samsung.com/global/ir/ | 季 | 明确前售缩短、未售增量或取消→缓解复核 | 实绩：扩大 HBM4 销售（来源：https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_2Q_conference_eng.pdf，2026-07-30） | 2026Q2；发布07-30 | 合格产能 | 部分读数 |

来源列为可续取入口；本次具体演示、SEC 与统计直链见首读及来源清单。季为读数频率，周扫描只检查新披露。
#### 步骤六：否定候选与原因
N01｜SK hynix 新闻站：商业使用限制；已打开只作核验。替换 IR 演示链接失败；改查 SEC 同发行人披露，未取得所需 HBM 分项。
N02｜Samsung 新闻站：非商业条款，改用官方 IR 演示；不是因字段错误而否定，也不重复计为独立证据。
N03｜SK hynix IR 演示：实际链接为无效文件；移动 IR 同样。SEC 初步业绩可读但无库存/营业成本；半年文件超过读取器大小上限，所需值未取。
N04｜关税厅动态查询：未取得 HS 月度表，注册要求未核实；换 MOTIR 半导体出口公告，存储器出口额仍未取。
N05｜KOSIS 首页/更新目录：可达但无所需统计单元格，目录链接返回首页；不能以全制造业指数代替半导体指数，继续未取。
N06｜TrendForce 公开摘要：可取预测，否定其作为同代实绩/完整表及已获商业引用许可的替代；没有访问付费全文。

### C06-3｜原厂、OEM、CSP、模组商库存
#### 步骤一：从判读反推最少字段
原规则：客户库存增加，而原厂库存仍低，触发重复下单研究。
必需：同类客户与原厂的可比库存覆盖、期间、成本/消耗分母，至少前后两期；“低”必须有同口径历史基准，不能跨公司直接比较绝对天数。
免费最少字段：期末存货、当季营业成本、季度起止日；客户库存定性必须有终端类别及时间。新增价格方向用于交叉核验。
辅助：模组月营收及同比、现货价格、合约价预测、半导体库存指数。月营收不等于库存，价格上涨也可能抬高账面存货。
#### 步骤二：候选、可达性与引用条件

| 发布者/候选 | 完整 URL | 形式与频率/滞后 | 获取/取到的字段 | 研究引用条件 |
|---|---|---|---|---|
| Samsung IR 财报 | https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_con_quarter02_all.pdf | PDF；季；次季中 | 直接访问；存货和单季营业成本 | 同前述 IR 条件；仅事实、公式与短引 |
| SK hynix/DART | https://dart.fss.or.kr/ | HTML/PDF；季；滞后未核实 | 韩/英文入口不可达；IR 与 SEC 备用结果见 N03 | 未取得可用表，条款未核实 |
| Micron/SEC | https://www.sec.gov/Archives/edgar/data/723125/000072312526000015/mu-20260528.htm | HTML；季；期末后约一月 | 直接访问；存货、单季成本、季度长度；另取最新业绩附件 | 公开监管披露，事实与必要短引，不视为全文开放版权 |
| Dell（DELL，纽交所） | https://www.sec.gov/Archives/edgar/data/1571996/000157199626000046/dell-20260731.htm | HTML；季；期末后次月余 | 直接访问；期末库存、当季成本 | 同上；整机集团代理，含服务器 |
| HP（HPQ，纽交所） | https://www.sec.gov/Archives/edgar/data/47217/000004721726000051/hpq-20260731.htm | HTML；季；次月 | 直接访问；库存与成本 | 同上；含打印及服务，不是纯 PC |
| Apple（AAPL，纳斯达克） | https://www.sec.gov/Archives/edgar/data/320193/000032019326000020/aapl-20260627.htm | HTML；季；次月 | 直接访问；库存与成本 | 同上；整机集团代理，非手机 DRAM |
| Lenovo（0992，港交所） | https://doc.irasia.com/listco/hk/lenovo/interim/2027/int1q.pdf | PDF；季；次季中 | 官方 IR 的公告链接直接访问；非任意第三方转载；库存与成本齐 | 法定公告事实/短引；本次未确认额外商业转载许可 |
| TWSE/MOPS 上市月营收 | https://mopsov.twse.com.tw/nas/t21/sii/t21sc03_115_9_0.html | HTML；月；次月上旬，实际日未取 | 直接访问失败；涵盖创见、十铨、宇瞻的目标表 | 未取得正文/条款，不认定已获许可 |
| TPEx/MOPS 上柜月营收 | https://mopsov.twse.com.tw/nas/t21/otc/t21sc03_115_9_0.html | HTML；月；次月上旬，实际日未取 | 直接访问失败；威刚目标表；交易所 API 也不可达 | 同上；没有注册或输入支付信息 |
| MOPS 财报 | https://mopsov.twse.com.tw/mops/web/t164sb03 | HTML/XBRL；季；实际滞后未核实 | 直接访问到查询表单，四家库存值未取 | 仅入口可用，具体财报许可未核实 |
| 十铨（4967，台湾上市） | https://www.teamgroupinc.com/tw/news-detail/2026-10-07/ | HTML；月；次月上旬 | 直接访问；月营收与同比；不取其转述行业预测作独立证据 | 财务新闻事实短引；页面未给明确商业转载授权 |
| 宇瞻（8271，台湾上市） | https://www.apacer.com/zh-tw/html/monthly-sales-revenue | HTML；月；发布日期未显示 | 直接访问；有九月数，但年份/金额单位未显示 | 法律声明链接读取失败，权限未核实 |
| DRAMeXchange | https://www.dramexchange.com/ | HTML；交易日更新；当日 | 直接访问；DDR5/DDR4 品项、均价、变动及更新时间可见 | 允许访问；条款禁止未授权再分发及特定投机用途，不能认定商业引用许可 |
| TrendForce | https://www.trendforce.com/presscenter/news/20260930-13258.html | HTML；季度展望、不定期 | 直接访问；合约价季度涨幅预测 | 公开摘要，权限限制同 C05；与现货页不独立 |

威刚（3260，台湾上柜）官网月报正文未加载；创见（2451，台湾上市）地区官网均读取失败。搜索索引中的数字不升级为已打开首读。
#### 步骤三：首读数与公式
统一公式：期末存货 ÷ 当季营业成本 × 当季实际天数；这不是平均库存法。金额分子分母统一币种/单位，不用半年或全年成本作单季分母。
以下 I01–I07 为【实绩输入的派生读数】，不是公司直接公布的 DRAM 库存天数；原文短引优先保留报表项目标签。
I01｜Samsung：存货 71,389,118 百万韩元（来源：https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_con_quarter02_all.pdf，2026-10-10 核验），当季成本 52,198,759 百万韩元（同上）。
公式：71,389,118 ÷ 52,198,759 × 91 = 124.46 天（同上）；天数由当年四月至六月起止日计算（同上）。集团含 NAND、手机、家电等。
数据期：2026-04-01 至 06-30；原文标签：“Inventories”“Cost of sales”；PDF 财务状况及损益表。审阅报告日 2026-08-13；网站实际上线日未核实。
I02｜Micron 最近 10-Q：存货 8,567 百万美元（来源：https://www.sec.gov/Archives/edgar/data/723125/000072312526000015/mu-20260528.htm，2026-06-25），当季成本 6,400 百万美元（同上）。
公式：8,567 ÷ 6,400 × 91 = 121.81 天（同上）；季度起止为 2026-02-27 至 05-28（同上），日数由日期差加首日计算。含 NAND。
数据期截至 2026-05-28；10-Q 申报日 2026-06-25（签署日为前一日）。原文标签：“Inventories”“Cost of goods sold”；不是最新已披露财政季度。
I03｜Micron 更新补点：期末存货 10,372 百万美元（来源：https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm，2026-09-30），当季成本 7,182 百万美元（同上）。
公式：10,372 ÷ 7,182 × 98 = 141.53 天（同上）；实际期为 2026-05-29 至 09-03（同上），由相邻期末日相减取天数，不能机械乘普通季度天数。
原文标签：“Inventories”“Cost of goods sold”；发布日 2026-09-30。相比前季上升，但价格/结构、扩产在制品变化也可影响集团库存，不能称 DRAM 客户重复下单。
I04｜Dell：存货 21,290 百万美元（来源：https://www.sec.gov/Archives/edgar/data/1571996/000157199626000046/dell-20260731.htm，2026-09-08），当季成本 37,141 百万美元（同上）。
公式：21,290 ÷ 37,141 × 91 = 52.16 天（同上）；数据期 2026-05-02 至 07-31（同上）；申报日 2026-09-08。原文标签：“Total inventories”“Total cost of net revenue”。
I05｜HP：存货 10,322 百万美元（来源：https://www.sec.gov/Archives/edgar/data/47217/000004721726000051/hpq-20260731.htm，2026-08-27），当季成本 12,732 百万美元（同上）。
公式：10,322 ÷ 12,732 × 92 = 74.59 天（同上）；数据期 2026-05-01 至 07-31（同上）；申报日 2026-08-27。原文标签：“Inventory”“Total cost of net revenue”。
HP 自报 DIO 使用固定季度日数，故不与本式混接；本次始终用实际当季天数，前后期也须重算一致。
I06｜Apple：存货 11,092 百万美元（来源：https://www.sec.gov/Archives/edgar/data/320193/000032019326000020/aapl-20260627.htm，2026-07-31），当季总成本 54,647 百万美元（同上）。
公式：11,092 ÷ 54,647 × 91 = 18.47 天（同上）；数据期 2026-03-29 至 06-27（同上）；申报日 2026-07-31。原文标签：“Total inventories”“Total cost of sales”；分母包含服务成本。
I07｜Lenovo：存货 15,741,947 千美元（来源：https://doc.irasia.com/listco/hk/lenovo/interim/2027/int1q.pdf，2026-08-13），当季成本 22,490,797 千美元（同上）。
公式：15,741,947 ÷ 22,490,797 × 91 = 63.69 天（同上）；数据期 2026-04-01 至 06-30（同上）；发布日 2026-08-13。原文标签：“Inventories”“Cost of sales”；集团整机代理。
SK hynix 存货、单季营业成本、库存天数：未取。未来取得仍按集团口径，含 NAND；不能把 Samsung/Micron 的水平填入其空格。
I08【实绩｜营收代理】十铨九月营收 40.81 亿新台币（来源：https://www.teamgroupinc.com/tw/news-detail/2026-10-07/，2026-10-07），同比增 109.69%（同上）。
数据期：2026-09；发布日 2026-10-07。原文短引：“較去年同期成長 109.69%”；公司金额为直接披露，不是按同比倒算；营收包含 NAND，不能说明 DRAM 库存方向。
宇瞻页面九月行同比 157.71%（来源：https://www.apacer.com/zh-tw/html/monthly-sales-revenue，2026-10-10 核验）；原文表头“年度增（減）比例”；年份/金额单位及发布日期未核实，暂不算有效首读。
威刚、创见最新月营收及同比：未取；模组商季报存货全部未取。十铨新闻引用 TrendForce 为【转述】，不算独立行业证据。
I09【报价｜权限受限样本】DDR5 16Gb (2Gx8) 4800/5600 Session Average 58.900（来源：https://www.dramexchange.com/，2026-10-09），Session Change +0.40%（同上）。
数据期/更新时间：2026-10-09 18:10（GMT+8）；抓取日 2026-10-10。原文品项：“DDR5 16Gb (2Gx8) 4800/5600”。首页未显示币种/计价单位，保留原始价格数，不擅自补美元/片。
I10【报价｜权限受限样本】DDR4 16Gb (2Gx8) 3200 Session Average 83.640（来源：https://www.dramexchange.com/，2026-10-09），Session Change 0.00%（同上）。
数据期/更新时间及抓取日同 I09。原文品项：“DDR4 16Gb (2Gx8) 3200”；它与 DDR5 是不同品项，不能作二者价差方向或合约价替代；非零售 SSD 价。
I11【公开摘要｜预测；权限待明确】TrendForce 预计常规 DRAM 合约价季增 10–15%（来源：https://www.trendforce.com/presscenter/news/20260930-13258.html，2026-09-30）。
数据期：2026Q4；发布日 2026-09-30。原文：“Conventional DRAM contract prices are projected to grow 10–15% QoQ in 4Q26”；不是已结算合约价格。
Micron 最新 EDGAR 新闻稿与附件目录未提供 PC、手机、数据中心客户库存的分别原话，均记未取；未把产品出货消息替换为客户库存评论。
CSP 库存：未知，不可替代；不以云厂商资本开支、订单或采购量代替库存周数。KOSIS 指数状态同 C05。
#### 步骤四：降级与新规则
原付费四类 DRAM 库存周数 → 原厂集团/OEM 整机库存天数 + 模组营收旁证 + 价格方向。缺 DRAM 品类分拆、客户实物消耗、CSP、模组库存及周频连续序列。
原厂库存低位需同口径历史基线；OEM 与原厂报告期应尽量匹配，并排除成本涨价、业务组合和季节性影响；当前单点不足以判“仍低”。
【推断｜改写】同一 OEM 库存天数连续两季升、同期原厂同口径天数不升且仍处自身历史低位，触发重复下单复核；先检查成本、结构与季节性。
以上窗口为研究规则，不是行业事实；当前没有齐备序列，不触发。客户库存原话可另开核验，不以公司未谈库存推断正常。
#### 步骤五：新扫描清单行

| 指标 ID | 卡点 | 指标口径 | 来源 URL | 频率 | 判读规则 | 最近读数 | 读数日期 | 面板类别 | 状态 |
|---|---|---|---|---|---|---|---|---|---|
| C06-3 | C06 | 免费替代：集团/OEM 库存天数代理，模组营收及价格旁证；CSP 未知 | https://investor.lenovo.com/ | 季 | OEM 连续两季升、原厂不升且低位→重复下单复核，先排成本/结构变化 | 实绩派生：Lenovo 63.69 天（来源：https://doc.irasia.com/listco/hk/lenovo/interim/2027/int1q.pdf，2026-08-13）；详见 I07 | 2026Q1财季；截至06-30 | 新增订单质量 | 部分读数 |

频率改季：库存覆盖来自财报；月营收月更、现货交易日更，执行时仍可每周查新；来源列主入口以外的独立交叉来源见 I01–I06。
#### 步骤六：否定候选与原因
N07｜MOPS 上市/上柜月营收静态表：主域、旧域均不可达（2026-10-10）；官方 TWSE/TPEx API 也失败，改用公司官网。按一组分发渠道计，不按重试次数计。
N08｜MOPS 季报：只能取得输入表单，无公司数值；未取得四家存货及成本，月营收不能冒充库存。DART 不可达归 N03 同一原厂财报缺口。
N09｜威刚月报：英/中文页仅导航，default 路径失败；创见月营收及新闻页地区端点读取失败。两家公司分别未取；同列为“公司动态月报”渠道组。
N10｜宇瞻月营收：金额有值但解析正文缺单位/年份，且发布日期未显示；同比仅留核验样本，不当已确认最新读数。
N11｜DRAMeXchange 现货：否定其替代库存/合约价；原始价格单位及商业引用权限未确认，不纳入建议主扫描。零售 SSD 区域完全排除。
N12｜Micron 最新新闻稿：取数成功但缺客户库存原话/HBM 分项；这是无字段而非数据为零，CMBU 不能代替 CSP 库存。
补充排除（沿用 N06）｜TrendForce 及模组公司转述：前者预测不当库存实绩且商业许可未确认；后者不增加独立证据。TrendForce 同发布者权限问题沿用 N06，不重复计来源组。
## 2. 来源清单
以下均为 2026-10-10 实际访问或尝试日期；发布时间见正文。成功只表示对应正文已读，不代表所有字段或商业转载权齐备。

- SK 新闻成功/权限受限：https://news.skhynix.com/en/q2-2026-business-results/；条款：https://news.skhynix.com/en/terms-of-use/（2026-10-10）。
- SK IR 入口失败：https://www.skhynix.com/ir/；可读目录：https://www.skhynix.com/ir/UI-FR-IR06/?os=v；https://m.skhynix.com/ir/UI-FR-IR06/（2026-10-10）。
- SK 演示实际失效链接：https://mis-prod-koce-homepage-cdn-01-blob-ep.azureedge.net/webundefined（2026-10-10；不是有效财报 URL）。
- SK SEC 初步业绩成功：https://www.sec.gov/Archives/edgar/data/2120882/000119312526321989/d115239d6k.htm（2026-10-10；无目标分项）。
- SK SEC 半年文件不可达：https://www.sec.gov/Archives/edgar/data/2120882/000119312526354777/d147827d6k.htm（2026-10-10；读取器大小限制，非付费墙）。
- Samsung IR 成功：https://www.samsung.com/global/ir/；https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_2Q_conference_eng.pdf（2026-10-10）。
- Samsung 财报成功：https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_con_quarter02_all.pdf（2026-10-10）。
- Samsung 新闻/条款成功：https://news.samsung.com/global/samsung-electronics-announces-second-quarter-2026-results；https://news.samsung.com/global/terms（2026-10-10）。
- Samsung IR 声明成功：https://www.samsung.com/global/ir/ir-resources/legal-disclaimer/（2026-10-10；非版权开放许可）。
- Micron SEC 列表不可达：https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000723125&type=8-K；https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000723125&type=10-Q（2026-10-10；转文件直链）。
- Micron 季报成功：https://www.sec.gov/Archives/edgar/data/723125/000072312526000015/mu-20260528.htm；申报索引：https://www.sec.gov/Archives/edgar/data/723125/000072312526000015/0000723125-26-000015-index.htm（2026-10-10）。
- Micron 最新业绩附件成功：https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/a2026q4ex991-pressrelease.htm；目录：https://www.sec.gov/Archives/edgar/data/723125/000072312526000018/（2026-10-10）。
- Dell 季报成功：https://www.sec.gov/Archives/edgar/data/1571996/000157199626000046/dell-20260731.htm（2026-10-10）。
- HP 季报成功：https://www.sec.gov/Archives/edgar/data/47217/000004721726000051/hpq-20260731.htm（2026-10-10）。
- Apple 季报成功：https://www.sec.gov/Archives/edgar/data/320193/000032019326000020/aapl-20260627.htm（2026-10-10）。
- Lenovo 官方 IR 及其链接公告成功：https://investor.lenovo.com/；https://doc.irasia.com/listco/hk/lenovo/interim/2027/int1q.pdf（2026-10-10）。
- DART 不可达：https://dart.fss.or.kr/；https://englishdart.fss.or.kr/（2026-10-10）。
- 韩国关税厅入口成功但未取表：https://tradedata.go.kr/；政府出口稿成功：https://english.motir.go.kr/eng/article/EATCLdfa319ada/2743/view（2026-10-10）。
- KOSIS 入口/更新目录成功：https://kosis.kr/eng/；https://kosis.kr/serviceInfo/newContrainDataDetail.do?boardIdx=1970002&boardOrgId=101（2026-10-10）。
- KOSIS 许可成功：https://kosis.kr/eng/aboutKosis/policyPublicData.do（2026-10-10）；明确允许公共数据含营利用途，未取得的统计值仍不补。
- TrendForce 摘要成功：https://www.trendforce.com/presscenter/news/20260929-13255.html；https://www.trendforce.com/presscenter/news/20260602-13074.html；https://www.trendforce.com/presscenter/news/20260930-13258.html（2026-10-10）。
- TrendForce 条款/指南成功：https://www.trendforce.com/about/terms；https://www.trendforce.com/presscenter/attribution.html（2026-10-10）。
- 免费现货及条款成功：https://www.dramexchange.com/；https://www.dramexchange.com/About/TermsOfUse（2026-10-10）。
- MOPS 月报失败：https://mopsov.twse.com.tw/nas/t21/sii/t21sc03_115_9_0.html；https://mopsov.twse.com.tw/nas/t21/otc/t21sc03_115_9_0.html（2026-10-10）。
- MOPS 旧域失败：https://mops.twse.com.tw/nas/t21/sii/t21sc03_115_9_0.html；https://mops.twse.com.tw/nas/t21/otc/t21sc03_115_9_0.html（2026-10-10）。
- 交易所 API 失败：https://openapi.twse.com.tw/v1/opendata/t187ap05_L；https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap05_O（2026-10-10）。
- MOPS 表单可达但未取值：https://mopsov.twse.com.tw/mops/web/t164sb03；https://mopsov.twse.com.tw/mops/web/t164sb04（2026-10-10）。
- 十铨成功：https://www.teamgroupinc.com/tw/news-detail/2026-10-07/；https://www.teamgroupinc.com/tw/investors/finance-month/（2026-10-10）。
- 宇瞻页面成功但口径待补：https://www.apacer.com/zh-tw/html/monthly-sales-revenue（2026-10-10）。
- 威刚无正文/失败：https://www.adata.com/en/news/1340/；https://www.adata.com/tw/news/1340/；https://www.adata.com/default/news/1340/（2026-10-10）。
- 创见读取失败：https://us.transcend-info.com/about/month_sales；https://hk.transcend-info.com/about/month_sales；https://tw.transcend-info.com/About/press（2026-10-10）。
- SEC 访问政策成功：https://www.sec.gov/about/privacy-information（2026-10-10）；允许公众阅读，自动访问受限；不据此宣称发行人全文无版权。
【计数】首读编号 H01–H06、I01–I11，共 17 组（含权限受限核验样本）；否定候选按 N01–N12 共 12 个渠道/字段组计，重试与同源转述不重复计。
【异常】Exa 免费检索限额后改用其他联网检索；本机部分 DNS 失败；未安装替代工具、未付费注册；失效/缺字段按上述分别标识。
