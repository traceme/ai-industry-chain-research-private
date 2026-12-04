# 高速光模块 TIA／Driver 模拟前端候选评估

评估日：2026-10-10。结论：维持观察；归属 C30 二阶输入，建议后续并入 C34 的「二阶输入与替代」段，不新编号、不上调阶段。
保守口径：主属性「新路线观察」；技术-生态收费权仅待验证，不登记为已成立优势；供需未证实，优势验证中，独立阶段未核实。
证据等级按能否证明短缺或收费权判定：有产品参数不等于具备「产品级卡点证据」；本期最高采用公司级，不能以目录、设计定点或营收增长越级。
日期优先用原披露日；动态目录用核验日，不能据此回溯量产时间。型号、证券代码、章节号及对象速率是标识；实测值、财务数及计划另附来源与性质。
「未披露」限定本次已读材料；拿不到原件或当前兑现证据写「未核实」。原始来源同一公司合并计独立主体，不将 SEC、IR 和转载重复计数。
优迅半年报已找到交易所原文链接但正文获取失败，未采用媒体数字补齐；其他公司宽口径收入与利润不得充当模拟前端收入和资本回报。

## 0. 建议表

| 对象 | 动作 | 一句依据 | 证据等级 | 主属性 |
|---|---|---|---|---|
| TIA／Driver 独立候选 | 维持观察 | 产品与线性路线成立，尚无同规格紧缺及持续收费权闭环 | 公司级 | 新路线观察 |
| C34 光 DSP | 既有档案补算 | 建议并入二阶输入段，分别核对集成驱动、线性接收与独立前端价值迁移 | 公司级 | 技术-生态收费权（沿用既有候选，未新增确认） |
| C30 高速模块 | 既有档案补算 | 在齐套物料与认证中拆前端，不把光源短缺复制到电芯片 | 公司级 | 物理短缺（沿用模块档案，前端未证实） |
| 「去 DSP 必然让独立前端拿租」假说 | 否定 | 功能保留与更高线性要求不等于外售芯片单价、份额和利润同步增加 | 公司级 | 新路线观察 |

【推断】主属性依据：供应商已公开线性前端产品及集成替代，但客户规模采用、同规格交易条件和经济回报仍不足；因此本期不把技术复杂性登记为收费权。
本期未提出新编号，无拟登记行；所有档案和扫描清单变更均只是交接建议，本次仅落本评估及地图。

## 1. 解读与边界

【推断】研究链：主机 SerDes／模块 DSP → 发射驱动 → 激光器或外调制器 → 光纤 → 光电二极管 → TIA → 模块或主机接收处理。
【事实／一手／实绩：产品定义】TIA 将光电流转成电压，激光驱动器提供调制和偏置；优迅官网分别列出这两类功能（来源：https://uxfastic.com/，2026-10-10 核验）。
【推断】本主题覆盖数据中心高速 PAM4 模块的接收前端、VCSEL／EML 驱动及硅光等外调制器驱动；「激光驱动」与「调制器驱动」分项记录。
【推断】不混入相干长途 TIA、接入网突发 TIA、激光器／探测器本体、铜缆 DSP 与整模块加工收入；CPO／NPO 仅用于路线迁移检验。
【推断】模拟前端是模块的直接器件、产业链研究的二阶输入；它与 DSP 可以配套、集成或在部分链路替代，不能笼统称为 DSP 的原材料。
【假设】分析边界内，竞争地位取决于合格链路和客户替换成本；不设市场份额、涨价率或租金期限假设，不做股票估值与交易指令。

## 2. 仓库核对（编辑前，文件与行定位）

执行检索：`rg -n -i 'TIA|跨阻|驱动器|driver|MACOM|MTSI|Semtech|SMTC|MaxLinear|MXL|优迅' constraints signals reviews docs watchlist.md companies`。
另查 Broadcom／Marvell／Credo、C30／C34 与中晟微；排除 initiative 等英文子串误命中，母公司其他业务命中不算本环节覆盖。

| 必查位置 | 有无 | 定位与缺口 |
|---|---|---|
| constraints/ 档案拿租者表 | 部分有 | C30-optical-transceivers.md:126 已有 MACOM 直接器件候选；C34-optical-dsp.md:59–62 有 DSP 厂商与 MACOM 外围行；无前端专项量价矩阵 |
| constraints/_register.md 拿租者列 | 专项无 | :76、:80 有模块及 DSP；无 MACOM、Semtech、MaxLinear、优迅或 TIA／Driver 专项拿租者，不将 Broadcom 等现有 DSP 记录重复算缺失 |
| signals/_scan-list.md 指标行 | 专项无 | :232–238 为 C30 模块指标；无 TIA／Driver 指定料号的交期、净价、认证行，集团与光模块指标不替代 |
| reviews/ 与 docs/ 复盘 | 线索有 | reviews/2026-10-10-semiconstocks-candidates.md:145–146、reviews/_candidates.md:24 与 docs/2026-10-10-semiconstocks-benchmark.md:57 已提名；未完成本主题专项评估 |

watchlist.md、companies/ 无 MACOM／Semtech／MaxLinear／优迅的前端专项覆盖；已有 DSP 公司记录不是前端租金核验。
map/05-互联与网络.md:10–23 原表有模块、光源、DSP，无模拟前端；本次只补该表行及日志。
复用 tasks/results/p9-R6-verification.md:52–86 的归属与准入，:67 的 MACOM 收入读数；本次核对原季报并补集团毛利，不重新发明纯度。
同类先例 reviews/2026-10-10-semiconstocks-candidates.md:55–60（§1.4）：CW／ELS 必须限定器件规格，不凭外售池推断全层短缺；本次同样不把光源约束传递为前端短缺。
C34-optical-dsp.md:24–28、:48–65 已有集成驱动与线性替代；:48 的 S2 假设保持，仅交接新出货证据。
【推断】相对先例的新增：分清离散、DSP 单片集成和光引擎集成；加入国内目录与上市载体，并提供可直接落扫描表的比较口径。

## 3. 证据与研究问题

### 3.1 对象卡在哪里：带宽、噪声、功耗与集成

【事实／一手／实绩：产品目录】MACOM（MTSI／Nasdaq）PURE DRIVE 声明 TIA、Driver 已可量产供货，并明确 LPO 可去掉模块离散 DSP（来源：https://www.macom.com/pure-drive-linear-architecture，2026-10-10 核验）。
【推断】TIA 的输入噪声、带宽平坦性、群时延与线性度决定接收裕量；Driver 的摆幅、线性、均衡和负载适配决定发射质量，不能只比标称速率。
【事实／一手／实绩：产品发布】Semtech（SMTC／Nasdaq）线性家族支持每通道 224 Gbps（来源：https://www.semtech.com/company/press/semtech-launches-224-gbps-ic-family-for-linear-optics-era，2026-03-16），包括可编程均衡、增益与摆幅。
【事实／一手／实绩：产品参数】MaxLinear（MXL／Nasdaq）Washington 每通道 200G（来源：https://investors.maxlinear.com/press-releases/detail/608/maxlinear-announces-availability-of-washington-200g-tia-for，2026-04-30）；采用 SiGe，强调低噪声、平坦频响和群时延。
【事实／一手／实绩：厂商典型值】Washington 四通道典型功耗约 750 mW（来源：https://investors.maxlinear.com/press-releases/detail/608/maxlinear-announces-availability-of-washington-200g-tia-for，2026-04-30）；不是整模块功耗，也不是客户生产环境验收。
【事实／一手／实绩：产品发布】Marvell（MRVL／Nasdaq）Ara 集成高摆幅驱动并配套外部 TIA；公司称模块功耗降低超过 20%（来源：https://www.marvell.com/company/newsroom/marvell-unveils-industrys-first-3nm-1-6tbps-pam4-interconnect-platform.html，2024-12-03），比较条件不是跨厂统一测试。
【事实／一手／实绩：产品发布】Broadcom（AVGO／Nasdaq）BCM85812 为 TIA、驱动和 DSP 单片集成；不能把这种集成写成独立芯片共封装（来源：https://investors.broadcom.com/node/60996/pdf，2023-03-06）。
【事实／一手／实绩：产品参数】Broadcom 声称对应单模模块功耗低于 11 W（来源：https://investors.broadcom.com/node/60996/pdf，2023-03-06），同样不构成跨厂测量或器件利润数据。
【推断】共封装／邻近封装的卡点是寄生、电气接口、散热、测试与良率协同；「同一供应商配套」「同一封装」「同一芯片」要分别记，不能混算外售器件需求。
【事实／一手／实绩：布局参数】Semtech 光引擎前端给出 375 μm 通道间距（来源：https://www.semtech.com/company/press/semtech-sets-bar-for-224g-optical-connectivity，2026-08-25）及与 PIC 并排或堆叠选择，说明新路线改变封装约束。

| 架构 | 前端与 DSP 配置判断 | 对独立 TIA／Driver 的含义 |
|---|---|---|
| 全重定时可插拔 | 【推断】模块保留收发 DSP；驱动／TIA 可分立或集成 | 不能以每模块固定芯片颗数估算市场 |
| LPO | 【推断】去掉模块重定时 DSP，依赖主机及线性光电链路 | 模拟功能保留，线性与主机互操作要求增加；销量、净价上升未证明 |
| LRO／TRO | 【事实／一手】Ara T 产品图为发射重定时、接收线性 TIA（来源：https://www.marvell.com/content/dam/marvell/en/public-collateral/dsp/marvell-ara-t-1-6t-transmit-retimed-pam4-product-brief.pdf，2026-10-10 核验） | 【推断】接收 TIA 保留而发射驱动可集成，不能写成全部 DSP 消失 |
| NPO／CPO | 【推断】前端移近 ASIC／PIC，封装形态与采购主体改变 | 商用离散器件池与集成平台份额须分别测量，不设必然受益结论 |

本问独立一手主体：MACOM、Semtech、MaxLinear、Marvell、Broadcom；全部是厂商自身技术披露，未当作独立性能测试。

### 3.2 供给与集中度：产品存在与紧缺证据分开

【推断】定性为「已有专业前端厂商与 DSP 集成厂商竞争，新进入者增加」；商用分立、平台自用、硅光／VCSEL 和不同单通道速率没有共同分母，集中度数值未核实。
【事实／一手／实绩：发布】MACOM 新前端组合列有 TIA、PD 和 Driver，并称全部器件可供；这是可供声明，未披露同批次交期或合格产量（来源：https://www.macom.com/updates/news/2026/macom-introduces-3-2t-chipset-solution-for-high-speed-optical-co，2026-09-17）。
【事实／一手／实绩与计划】Semtech 的 GN1834L／GN1834DL／GN1887 公告时可供；其他型号当时仍待发布，不能统一算量产验收（来源：https://www.semtech.com/company/press/semtech-launches-224-gbps-ic-family-for-linear-optics-era，2026-03-16）。
【事实／一手／计划】Washington 公告时为送样，量产目标为 2026 年下半年（来源：https://investors.maxlinear.com/press-releases/detail/608/maxlinear-announces-availability-of-washington-200g-tia-for，2026-04-30）；本期未核实其量产目标已兑现。
【事实／一手／实绩：公司陈述】Semtech 演示稿称目标市场主要模块商均有设计定点，但未具名拆出各料号的认证、复购和数量（来源：https://investors.semtech.com/media/document/ef9c8bcb-cd66-4a90-8a67-bc74479f8829/assets/SMTC_Quarterly_Earnings_Presentation_Q227_r2.pdf，2026-08-25）。
【事实／一手／指引】同稿预计财年末FiberEdge 在 1.6T 市场份额超过 50%（来源：https://investors.semtech.com/media/document/ef9c8bcb-cd66-4a90-8a67-bc74479f8829/assets/SMTC_Quarterly_Earnings_Presentation_Q227_r2.pdf，2026-08-25）；为公司目标，分母亦非全部前端市场，不采为已实现集中度。
【事实／一手／实绩：产品目录】Credo（CRDO／Nasdaq）Dove 系列有外置驱动及集成 EML／TFLN／硅光驱动版本（来源：https://credosemi.com/products/optical-dsp/dove-800/，2026-10-10 核验）。
【事实／一手／实绩：历史产品介绍】Credo 另有 Teal TIA；其名称不等于高速单通道规格，本文不外推为新一代 TIA 已量产（来源：https://credosemi.com/blogs/cioe-is-back/，2026-10-10 核验）。
【事实／一手／实绩：目录】优迅股份（688807.SS／上交所科创板）XZ20A52 列 112 GBaud（来源：https://uxfastic.com/products-1.html，2026-10-10 核验）；目录明确包含在研产品。
【事实／一手／实绩：目录】优迅 XZ22A43 列八通道线性 Driver；其 AI 应用页同时列 LPO／CPO 方案，不等于同型号完成客户认证（来源：https://uxfastic.com/products-2.html，2026-10-10 核验）。
【事实／一手／合同披露】金字火腿（002515.SZ／深交所）投资公告披露中晟微（未上市）从事高速 TIA／Driver，已有产品出货；这是交易方披露，客户未具名（来源：https://disc.static.szse.cn/download/disc/disk03/finalpage/2025-10-28/5d547a39-0e35-4440-a84a-53bcd12b9660.PDF，2025-10-28）。
【边界／转述】该公告所引行业市场规模、国产化率属于第三方估计；即使载于交易所文件也不是独立一手行业统计，本期不采用。
【推断】国产候选补充供给，不证明海外产品已可完全替换；优迅目录须逐型号核认证，中晟微旧路线图须核当前兑现。

| 厂商／证据对象 | 同规格交期 | 配给 | 净报价 | 合格产出 | 客户认证 |
|---|---|---|---|---|---|
| MACOM／PURE DRIVE 与新前端 | 未核实 | 未核实 | 未核实 | 公司称可供；数量未披露 | 产品目录，无具名客户验收 |
| Semtech／线性家族 | 未核实 | 未核实 | 未核实 | 可供与设计定点自述，数量未披露 | 有定点陈述；料号与客户对应未核实 |
| MaxLinear／Washington | 未核实 | 未核实 | 未核实 | 送样、量产计划；兑现未核实 | 跨 DSP 兼容声明不是客户验收 |
| Marvell／Ara、Ara T、TIA | 未核实 | 未核实 | 未核实 | Ara 批量出货自述；前端独立产出未披露 | 配套与产品图存在，认证数据未披露 |
| Broadcom／集成 PHY | 未核实 | 未核实 | 未核实 | 历史产品发布，当前合格产量未披露 | 产品符合性声明，不是客户认证清单 |
| Credo／Dove 与 Teal | 未核实 | 未核实 | 未核实 | 目录／历史发布，当前分产品产量未披露 | 未核实 |
| 优迅／XZ 系列 | 未核实 | 未核实 | 未核实 | 在研与现售混列，目标型号量产未核实 | 未核实 |
| 中晟微／交易公告 | 未核实 | 未核实 | 未核实 | 有历史出货陈述；当前分型号数量未披露 | 未具名测试及导入陈述，独立验收未核实 |

矩阵证据来自紧邻各厂商的一手原文；「未核实」表示本次没有拿到可复核读数，不宣称市场不存在紧缺。
本问独立主体超过所需范围；MACOM、Semtech、MaxLinear 的可供／送样口径互不代替，不能合成为同规格合格供给量。

### 3.3 收费权与 MACOM 财务：高毛利不是器件租金

【推断】可能的切换成本是重做 PD／TIA 匹配、驱动摆幅和均衡、封装寄生、主机互通及可靠性认证；需要实际迁移费用、时间与失败案例才能验证。
【事实／一手／实绩：产品声明】Washington 宣称与领先 TIA 焊盘兼容、可配主要 DSP；此为切换壁垒的反证，但仍不等于免认证替换（来源：https://investors.maxlinear.com/press-releases/detail/608/maxlinear-announces-availability-of-washington-200g-tia-for，2026-04-30）。
【事实／一手／实绩：交易方陈述】中晟微公告称客户导入通常超过一年（来源：https://disc.static.szse.cn/download/disc/disk03/finalpage/2025-10-28/5d547a39-0e35-4440-a84a-53bcd12b9660.PDF，2025-10-28）；无客户逐项记录，不外推为所有产品锁定期限。
【事实／一手／实绩：申报口径】MACOM 仅按集团经营分部报告，Data Center 是市场分类；其独立毛利、TIA／Driver 收入及投入资本未披露（来源：https://www.sec.gov/Archives/edgar/data/1493594/000149359426000038/mtsi-20260703.htm，2026-08-06）。
【事实／一手／实绩】MACOM 当季 Data Center 收入 1.37584 亿美元（来源：https://www.sec.gov/Archives/edgar/data/1493594/000149359426000038/mtsi-20260703.htm，2026-08-06），复用 R6 原读数。
【事实／一手／实绩】同期集团收入 3.42237 亿美元（来源：https://www.sec.gov/Archives/edgar/data/1493594/000149359426000038/mtsi-20260703.htm，2026-08-06），Data Center 占比 40.2%（来源：https://www.sec.gov/Archives/edgar/data/1493594/000149359426000038/mtsi-20260703.htm，2026-08-06）。
【事实／一手／实绩】同期集团 GAAP 毛利率 58.3%（来源：https://www.sec.gov/Archives/edgar/data/1493594/000149359426000038/mtsi-20260703.htm，2026-08-06），上年可比季为 55.3%（来源：https://www.sec.gov/Archives/edgar/data/1493594/000149359426000038/mtsi-20260703.htm，2026-08-06）；公司归因含产品组合，不证明同规格提价。
【事实／一手／实绩】Semtech 当季 Signal Integrity 毛利率 65.3%（来源：https://www.sec.gov/Archives/edgar/data/88941/000008894126000034/smtc-20260726.htm，2026-08-26）；该口径含其他信号完整性产品，非光前端专属。
【事实／一手／实绩】Semtech 集团 GAAP 毛利率 53.8%（来源：https://www.sec.gov/Archives/edgar/data/88941/000008894126000034/smtc-20260726.htm，2026-08-26）；分部成本口径与集团调节项须对应，不能直接做厂商前端利润排名。
【事实／一手／实绩】MaxLinear 当季集团 GAAP 毛利率 57.8%（来源：https://investors.maxlinear.com/all-sec-filings/content/0001288469-26-000050/a06302026exhibit991.htm，2026-07-23），营业利润率为 −2.5%（来源：https://investors.maxlinear.com/all-sec-filings/content/0001288469-26-000050/a06302026exhibit991.htm，2026-07-23）；高毛利不等于超额资本回报。
【推断】复购：本期有设计定点、产品收入与平台延续，但无同客户同料号复购率、价格续约或不可撤销采购的公开闭环。
【推断】价格：无返利、账期和数量归一后的净价序列；高代际 ASP 或组合毛利改善不能替代同规格定价权。
【推断】资本回报：模拟前端 NOPAT、资本化研发／并购投入、营运资本与维持投入未拆，器件 ROIC 及所有者收益未核实；不以集团回报代填。
本问独立一手财务主体为 MACOM、Semtech、MaxLinear；它们支持「披露粒度不够」的判断，不能互证对方未披露的器件利润。

### 3.4 谁可能拿租、上市载体与纯度

【推断】候选租源先落在能通过系统验证并维持净价的前端设计商；若功能被 DSP／光引擎集成，价值可能转向平台商。本期没有确认独立前端拿租者。
准入严格沿用 docs/MARKETS.md:9–23：下表美国注册普通股属已确认市场，币种 USD；A 股人民币、准入已确认；所有流动性未核实，不推定 OTC／ADR 权限。

| 公司 | 代码／市场与美股载体 | 相关业务占集团收入比 | 暴露判断／准入 |
|---|---|---|---|
| MACOM | MTSI／Nasdaq；普通股，非 ADR | TIA／Driver 未披露；Data Center 比例见上节，不能当纯度 | 前端直接；USD；准入已确认；流动性未核实 |
| Semtech | SMTC／Nasdaq；普通股，非 ADR | TIA／Driver 未披露；数据中心含光子和铜互连 | 前端直接、集团混合；USD；准入已确认；流动性未核实 |
| MaxLinear | MXL／Nasdaq；普通股，非 ADR | TIA／Driver 未披露；Infrastructure 含 DSP 等 | 前端新供给及集成平台；USD；准入已确认；流动性未核实 |
| Broadcom | AVGO／Nasdaq；普通股，非 ADR | 未披露；半导体及 AI 收入不等于前端 | 集成竞争；USD；准入已确认；流动性未核实 |
| Marvell | MRVL／Nasdaq；普通股，非 ADR | 未披露；数据中心及光互连均过宽 | 独立 TIA 与集成驱动并存；USD；准入已确认；流动性未核实 |
| Credo | CRDO／Nasdaq；注册普通股，非 ADR | 未披露；AEC／PIC／DSP 不混算为前端 | 驱动集成，独立高速 TIA 份额未核实；USD；准入已确认；流动性未核实 |
| 优迅股份 | 688807.SS／上交所科创板；无已核实美股载体 | 所读官网未披露高速前端占比；半年报拆分未核实 | 国内直接候选；人民币；A 股准入已确认；流动性未核实 |
| 中晟微 | 未上市；无已核实美股载体 | 目标速率占比未披露；不设纯度区间 | 不作独立上市载体；金字火腿只是间接投资线索，当前权益及穿透利润未核实 |

【事实／一手／实绩】上市及财报拆分依据：MACOM 季报（来源：https://www.sec.gov/Archives/edgar/data/1493594/000149359426000038/mtsi-20260703.htm，2026-08-06）。
【事实／一手／实绩】Semtech 季报（来源：https://www.sec.gov/Archives/edgar/data/88941/000008894126000034/smtc-20260726.htm，2026-08-26）。
【事实／一手／实绩】MaxLinear 业绩稿（来源：https://investors.maxlinear.com/all-sec-filings/content/0001288469-26-000050/a06302026exhibit991.htm，2026-07-23）。
【事实／一手／实绩】Broadcom 分部为半导体／软件，前端未单列（来源：https://www.sec.gov/Archives/edgar/data/1730168/000173016826000080/avgo-20260802.htm，2026-09-10）；Marvell 单经营分部、前端未单列（来源：https://www.sec.gov/Archives/edgar/data/1835632/000183563226000025/mrvl-20260801.htm，2026-08-28）。
【事实／一手／实绩】Credo 季报为注册普通股、单报告分部，未给前端独立收入桥（来源：https://www.sec.gov/Archives/edgar/data/1807794/000162828026060111/crdo-20260801.htm，2026-09-02）；优迅上市身份见官网（来源：https://uxfastic.com/，2026-10-10 核验）。
【事实／一手／实绩】Semtech IR 数据中心收入约 1 亿美元（来源：https://investors.semtech.com/media/document/ef9c8bcb-cd66-4a90-8a67-bc74479f8829/assets/SMTC_Quarterly_Earnings_Presentation_Q227_r2.pdf，2026-08-25）。
【事实／一手／实绩】Semtech 同期集团收入约 3.419 亿美元（来源：https://investors.semtech.com/media/document/ef9c8bcb-cd66-4a90-8a67-bc74479f8829/assets/SMTC_Quarterly_Earnings_Presentation_Q227_r2.pdf，2026-08-25）。
【推断／一手输入计算】按前述舍入值相除约 29.2%（来源：https://investors.semtech.com/media/document/ef9c8bcb-cd66-4a90-8a67-bc74479f8829/assets/SMTC_Quarterly_Earnings_Presentation_Q227_r2.pdf，2026-08-25），仅为宽口径上层暴露，非 TIA／Driver 纯度。
本问用各自申报或官网核载体，账户准入依仓库决定；产品组合与股票所在市场是不同判断。

### 3.5 与 C30／C34 的关系及阶段影响

【事实／一手／实绩：公司出货陈述】Marvell 新公告已称 Ara 大批量出货；Ara T 等新变体仍是送样口径（来源：https://investor.marvell.com/news-events/press-releases/detail/1013/marvell-ushers-in-the-1-6t-era-with-expanded-optical-dsp-platform-portfolio-redefining-ai-data-center-end-to-end-connectivity，2026-03-12）。
【推断】因此 C34 可以补充 Ara 从发布到出货的证据，不能据此自动上调 S2，也不能把 Ara 量产认作所有 TIA／Driver 通过认证。
【事实／一手／实绩：产品声明】MACOM 的 LPO 供货声明（来源：https://www.macom.com/pure-drive-linear-architecture，2026-10-10 核验）与 Semtech 线性前端可供声明（来源：https://www.semtech.com/company/press/semtech-launches-224-gbps-ic-family-for-linear-optics-era，2026-03-16），共同证明替代路线有器件，不证明客户占比。
【推断】C30：前端会影响齐套、灵敏度、功耗和认证；尚不能证明它已先于光源、测试或模块良率绑定，故不另设物理短缺阶段。
【推断】C34：外置 DSP 功能减少与 DSP 厂商集成模拟器件可以同时发生；按全重定时、发射重定时、全线性分开跟踪净价及已验收端口。
【推断】处置优先为维持观察；后续内容并入 C34 二阶输入段，保留 C30 直接依赖索引。物理功能归属不等于新增卡点编号。
【假设】升级触发：取得指定客户、规格与采购条件下的可比交期／配给／净价／合格产出，或切换成本、重复订单、稳定净价和器件资本回报的联合证据。
【推断】阶段复核触发：线性路线在具名客户生产网络规模采用，并能证明 DSP 配置与利润被侵蚀；产品可供与样机本身不触发 S5。
本问独立一手主体为 Marvell、MACOM、Semtech，Broadcom 单片集成为额外反证；本次不修改 C30／C34。

## 4. 领先指标与共同口径（研究问题：如何落扫描行）

【假设：统计设计】比较键固定为厂商＋料号＋单通道速率＋通道数＋距离／光技术＋封装＋客户认证＋采购量／账期／币种；跨代际和集成方式不得直接串接。
价格单位为每合格通道净价，并同时保留每芯片价格；产出为客户已接受的合格通道，不能将模块数、晶圆数及目录 SKU 相加。
以下为建议新增行，来源全部为一手发布主体；没有报价／验收时状态「未知」，公告更新本身只记实绩事件，不能填入交易数据。

| 指标候选 | 定义／比较单位／本期状态 | 来源 URL | 频率 | 面板类别 |
|---|---|---|---|---|
| 前端同规格交期／净价 | 订单确认至交付周数；返利后每通道净价；配给及可撤单条款。当前未知 | https://www.macom.com/pure-drive-linear-architecture；https://investors.maxlinear.com/press-releases/detail/608/maxlinear-announces-availability-of-washington-200g-tia-for | 周查，取得新订单原件才更新 | 同规格价格与交期 |
| 线性前端认证与产出 | GN 逐料号送样、定点、认证及验收通道量；当前仅可供／定点 | https://www.semtech.com/company/press/semtech-launches-224-gbps-ic-family-for-linear-optics-era；https://investors.semtech.com/media/document/ef9c8bcb-cd66-4a90-8a67-bc74479f8829/assets/SMTC_Quarterly_Earnings_Presentation_Q227_r2.pdf | 周查；季度读数按季 | 合格产能 |
| Washington 量产兑现 | 核公告计划是否转为合格批量交付及复购；当前兑现未核实 | https://investors.maxlinear.com/press-releases/detail/608/maxlinear-announces-availability-of-washington-200g-tia-for | 月查／财报季 | 合格产能 |
| 国产第二来源 | 优迅 XZ 逐型号认证、良率与交付；目录含在研，现状未知 | https://uxfastic.com/products-1.html；https://uxfastic.com/products-2.html | 月查／半年报 | 合格产能 |
| LPO／LRO 固定负载成本 | 同距离、吞吐、误码、温度的整链路能耗、故障率、维护成本及含主机均衡成本；客户读数未知 | https://www.marvell.com/content/dam/marvell/en/public-collateral/dsp/marvell-ara-t-1-6t-transmit-retimed-pam4-product-brief.pdf；https://www.macom.com/pure-drive-linear-architecture | 部署变化／季度 | 固定负载资源成本 |
| 复购与价格留存 | 同客户同料号的复购量、净价、退货及回款；排除设计定点、集团 backlog，当前未知 | https://www.sec.gov/Archives/edgar/data/1493594/000149359426000038/mtsi-20260703.htm；https://www.sec.gov/Archives/edgar/data/88941/000008894126000034/smtc-20260726.htm | 季度，周查新 | 新增订单质量 |
| 前端现金与回报桥 | 前端收入、毛利、NOPAT、资本投入与现金流；暂仅集团代理，不填器件 ROIC | https://www.sec.gov/Archives/edgar/data/1493594/000149359426000038/mtsi-20260703.htm；https://investors.maxlinear.com/all-sec-filings/content/0001288469-26-000050/a06302026exhibit991.htm | 季度，周查新 | 公司每股现金与估值预期 |

【推断】公开产品页只提供查询入口与基准规格，不承诺能取得净报价；无新披露时保留未知，禁止用目录状态替代交期。
本问一手面板输入来自 MACOM、Semtech、MaxLinear、Marvell、优迅；同厂财报与产品页仅算同一独立主体。

## 5. 对既有档案的补算建议

| 档案 | 应新增的段／补算 | 数据来源与判定边界 |
|---|---|---|
| C34 | 「二阶输入：TIA／Driver」；全重定时／LRO／LPO 的器件配置和独立收入桥 | Marvell Ara T、Broadcom 集成 PHY、MACOM／Semtech 线性产品原文见上；先补 Ara 出货，不改阶段 |
| C30 | 「齐套物料：模拟前端」；按同规格模块区分光源、前端与测试约束 | R6 既有 MACOM 行及本报告供给矩阵；收入只按具体器件归属，杜绝重复累计 |
| C34 领先指标（交接） | 前端第二供应商认证、集成替代和已验收线性端口 | 使用上节一手入口；只有具名批量替代和价值量变化才触发优势复核 |

【推断】不新增公司拿租档案、不设解除年份；最大缺口是认证成本是否能转成稳定净价和超额现金回报，而不是技术路线是否存在。

## 6. 被否定的候选与假说

- 【否定／推断】「DSP 消失＝TIA／Driver 消失」：线性产品仍保留模拟收发功能，MACOM、Semtech 与 Ara T 原文均可反证。
- 【否定／推断】「去 DSP 必然提高独立前端收入」：单片驱动集成、平台采购和封装迁移会改变外售池；Broadcom 与 Credo 产品即反例。
- 【否定／推断】「MACOM 数据中心毛利等于集团毛利」：公司未给此拆分；宽口径收入不能证明 TIA／Driver 收费权。
- 【否定／推断】「高带宽、可供或设计定点足以新编号」：同规格交易与资本回报缺失，所有厂商的产品发布都不能越过候选门槛。
- 【否定／推断】「国产目录列出高速型号即已完全替代」：优迅明确目录含在研；中晟微投资公告的计划与未具名导入不能填作当前验收。
- 【事实／转述／实绩：口头陈述线索】MACOM 法说转录称自产产品交期拉长，并谈及 InP 光子产线；无前端料号对应，不入本主题供需依据（来源：https://stockanalysis.com/stocks/mtsi/transcripts/662254-q3-2026/，2026-08-06）。

## 7. 来源清单与独立性

下列原件均已联网读取；动态页面核验日只说明本次可见状态。同公司多页不新增独立样本，来源中的行业机构引语不升级为一手。

- https://www.sec.gov/Archives/edgar/data/1493594/000149359426000038/mtsi-20260703.htm；2026-08-06；一手；季报，市场收入／集团毛利／分部边界。
- https://www.macom.com/pure-drive-linear-architecture；2026-10-10 核验；一手；动态产品目录，生产可供自述。
- https://www.macom.com/updates/news/2026/macom-introduces-3-2t-chipset-solution-for-high-speed-optical-co；2026-09-17；一手；产品发布及可供声明。
- https://www.semtech.com/company/press/semtech-launches-224-gbps-ic-family-for-linear-optics-era；2026-03-16；一手；线性产品规格、可供与发布计划。
- https://www.semtech.com/company/press/semtech-sets-bar-for-224g-optical-connectivity；2026-08-25；一手；光引擎前端布局及功能。
- https://www.sec.gov/Archives/edgar/data/88941/000008894126000034/smtc-20260726.htm；2026-08-26；一手；季报，分部及集团利润。
- https://investors.semtech.com/media/document/ef9c8bcb-cd66-4a90-8a67-bc74479f8829/assets/SMTC_Quarterly_Earnings_Presentation_Q227_r2.pdf；2026-08-25；一手；IR 演示稿，设计定点实绩陈述与份额指引分开。
- https://investors.maxlinear.com/press-releases/detail/608/maxlinear-announces-availability-of-washington-200g-tia-for；2026-04-30；一手；Washington 规格、送样及量产计划。
- https://investors.maxlinear.com/all-sec-filings/content/0001288469-26-000050/a06302026exhibit991.htm；2026-07-23；一手；公司业绩稿，集团财务。
- https://www.marvell.com/company/newsroom/marvell-unveils-industrys-first-3nm-1-6tbps-pam4-interconnect-platform.html；2024-12-03；一手；Ara 发布及集成驱动。
- https://www.marvell.com/content/dam/marvell/en/public-collateral/dsp/marvell-ara-t-1-6t-transmit-retimed-pam4-product-brief.pdf；2026-10-10 核验；一手；产品简报，未取明确发布日期，发射重定时框图。
- https://investor.marvell.com/news-events/press-releases/detail/1013/marvell-ushers-in-the-1-6t-era-with-expanded-optical-dsp-platform-portfolio-redefining-ai-data-center-end-to-end-connectivity；2026-03-12；一手；Ara 出货及新变体送样。
- https://www.sec.gov/Archives/edgar/data/1835632/000183563226000025/mrvl-20260801.htm；2026-08-28；一手；季报，载体及经营分部。
- https://investors.broadcom.com/node/60996/pdf；2023-03-06；一手；单片集成 PHY 公告，原发布日期非网页抓取日。
- https://www.sec.gov/Archives/edgar/data/1730168/000173016826000080/avgo-20260802.htm；2026-09-10；一手；季报，载体及分部。
- https://credosemi.com/products/optical-dsp/dove-800/；2026-10-10 核验；一手；动态产品目录，集成与外置驱动。
- https://www.sec.gov/Archives/edgar/data/1807794/000162828026060111/crdo-20260801.htm；2026-09-02；一手；季报，注册普通股及披露边界。
- https://credosemi.com/blogs/cioe-is-back/；2026-10-10 核验；一手；历史展会产品介绍，不作当前供给证据。
- https://uxfastic.com/；2026-10-10 核验；一手；上市身份与产品定义。
- https://uxfastic.com/products-1.html；2026-10-10 核验；一手；TIA 目录，含在研。
- https://uxfastic.com/products-2.html；2026-10-10 核验；一手；Driver 目录，含在研。
- https://uxfastic.com/solutions/show-13.html；2026-10-10 核验；一手；AI 场景方案。
- https://disc.static.szse.cn/download/disc/disk03/finalpage/2025-10-28/5d547a39-0e35-4440-a84a-53bcd12b9660.PDF；2025-10-28；一手；交易方公告；其行业引文属转述。
- https://stockanalysis.com/stocks/mtsi/transcripts/662254-q3-2026/；2026-08-06；转述／Quartr 法说文字，仅作交期线索，不算新增一手主体。
- https://www.sse.com.cn/disclosure/listedinfo/summaries/indexDetail.shtml?SEQ=334679294；2026-08-25；一手摘要，仅核实公告存在；链接原 PDF 获取失败，未据其填写财务或认证数。

核验记录：只新增本文件，地图仅增加模拟前端表行及日志；不执行 git，不运行会生成其他仓库文件的构建。

