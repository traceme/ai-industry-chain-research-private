# 候选评估：空芯光纤在 AI 数据中心互联中的供给与收费权

评估日与联网核验日：2026-10-10。范围：反谐振／嵌套管空芯光纤（HCF）；结论为维持观察，建议归入 C38 新路线观察段，本文件不执行回填。
保守口径：商业部署、累计交付、追加订单分别记实绩、供方实绩陈述、供方合同陈述；均不自动等于紧缺、客户独立验收或持续经济租。未取得的数据写「未核实」，未单列财务数据写「未披露」。

- 【事实／一手】指原始研究、公司公告、申报或客户自述；一手不等于独立审计。公司在通讯社发布的原文仍属一手；媒体摘要与官网转载媒体报道属【共识／转述】。本文不把合作双方重复报道计为独立事件。
数字后的日期为发布日；无明确发布日时用核验日并注明。章节号、证券代码、型号及仓库行号为标识符。收入纯度只问 HCF，拒绝借用传统光通信分部比例；不作估值或交易指令。
执行边界：仅创建本文；未执行 git，也不运行会改写站点产物的构建。完整 URL 保留；候选规则以本任务的行数与单文件要求为准。

## 0. 建议表

| 对象 | 动作 | 一句依据 | 证据等级 | 主属性 |
|---|---|---|---|---|
| 反谐振 HCF／C38 新路线子项 | 维持观察 | 有现网、累计交付与追加订单，但同规格交期、净价和资本回报缺口未闭合；建议并入 C38 观察段 | 产品级 | 新路线观察 |
| C38 的路线、纯度与准入边界 | 既有档案补算 | 补充 HCF 与传统光缆的分母隔离、委外制造关系及 OTC 准入差异；不改现有阶段 | 产品级 | 物理短缺（限原档案范围） |
| HCF 连接、熔接、测试工具 | 维持观察 | 有专用器件及设备演示，缺合格批量产出约束、复购价格与利润证据 | 产品级 | 新路线观察 |
| 「网站点名即可认定 HCF 拿租者」假说 | 否定 | 点名与传统光纤地位不能证明 HCF 独供、短缺或经济租 | 行业叙事 | 新路线观察 |

- 【推断】主属性依据：客户已使用 HCF，但跨客户可靠交付与经济性仍需逐规格验证；技术-生态收费权暂不列已成立次属性。HCF 供需状态：未证实；优势状态：验证中；不单独标 S 阶段、不申请新编号。
- 【推断】产品级证据在本文证明「产品可部署、存在交付与需求」，尚未证明「供不应求且有超额经济租」；证据等级和建档门槛分开判断。

## 1. 解读与边界

- 【事实／一手；实绩】反谐振 HCF 以玻璃薄壁微结构约束主要在空气中传播的光，嵌套管／双嵌套管用于抑制泄漏与不需要的模式（来源：https://www.nature.com/articles/s41566-025-01747-5，2025-09-01）。
- 【推断】研究链条：高纯玻璃管与预制结构 → 保形拉丝、涂覆 → 成缆 → 模场适配与熔接 → 链路测试 → 客户认证、上线与维护；不能把「预制棒」理解为可直接套用普通单模光纤的实心母棒。
- 【推断】数据中心内可用于对传播时延敏感的跨机房链路及 DCI 的室内端接；短距收益受交换、收发器、排队和协议时延占比限制，尚无普遍替换机柜布线的经济性证据。
- 【事实／一手；实绩】微软明确区分：MicroLED 成像光纤面向中心内部连接，HCF 延展中心之间和 Azure 区域的连接；不能把前者节能成果归给 HCF（来源：https://news.microsoft.com/source/features/innovation/using-inexpensive-microleds-microsoft-networking-innovation-aims-to-make-datacenters-more-efficient，2026-03-17）。
- 【推断】DCI、城域与跨园区更可能兑现传播时延收益；不能由此推断远端 GPU 已实现同机柜互联效率，也不把网络距离余量等同已经获得电力或机房。
- 【推断】不覆盖激光加工导光管、气体传感 HCF、普通多芯光纤、CPO 光引擎；光子带隙 HCF 仅作为旧路线商业履历对照。

## 2. 仓库核对：四处分别检查

- 【事实／仓库原文】已用 `rg -n -i` 检索「空芯、空心光、hollow.?core、Lumenisity、Relativity、HollowBand」及供应商中英文名，范围覆盖 constraints、signals、reviews、docs、watchlist.md、companies；另读 map 与市场映射。

| 必查位置 | 有无与已有覆盖 | 本期缺口／引用位置 |
|---|---|---|
| constraints/ 档案拿租者表 | 有传统光纤供应商，无 HCF 专属拿租者行 | `constraints/C38-datacenter-fiber.md:93` 起为康宁、藤仓、古河、住友、普睿司曼、长飞；`:120` 仅一句空芯改善时延 |
| constraints/_register.md 拿租者列 | 有上述传统光纤公司，无独立 HCF 条目 | `constraints/_register.md:82` 为 C38；未列微软／Lumenisity／Relativity，不等于这些主体在产业中不存在 |
| signals/_scan-list.md 指标行 | 有 C38 传统交期、扩产、财务与连接生态，无 HCF 专行 | `signals/_scan-list.md:284` 至 `:288` 及 `:584`；后者为 MT／FAU，不能当 HCF 认证读数 |
| reviews/ 与 docs/ 复盘 | 有待评估任务，无既有完整 HCF 评估 | `reviews/2026-10-10-semiconstocks-candidates.md:146`、`reviews/_candidates.md:23`、`docs/2026-10-10-semiconstocks-benchmark.md:57` |

- 【事实／仓库原文】`map/05-互联与网络.md:20` 已列光纤／MPO 玩家，`:37` 指向 C38；未设 HCF 子行。上述主题词在 companies、watchlist.md 未命中，不能据此宣称缺失全部相关上市公司覆盖。
- 【事实／仓库原文】C38 阶段 S3、供需「局部紧张」及优势「稳定」见 `constraints/C38-datacenter-fiber.md:11` 起；本期原样引用，不重判。原文含估值依据，本评估不采用股价或估值作为阶段证据。
- 【事实／仓库复用】C38 的 DC Blox 长交期读数、古河传统光缆投运及康宁分部财务已有扫描记录，直接引用 `signals/_scan-list.md:284` 至 `:287`，不重采，不挪用于 HCF。
- 【推断】处置先例：`reviews/2026-10-10-semiconstocks-candidates.md:82` 的 FAU／MT 案例强调交付或技术难度不足以证明收费权；本文有更强 HCF 部署证据，但仍沿用经济租检验，不机械沿用该例「无产品证据」措辞。
- 【事实／仓库原文】市场准入按 `docs/MARKETS.md:9` 至 `:25`；C38 公司表将部分 ADR 与本地市场合写「已确认」，本评估纠正为本地与 OTC 分列，原档案本期不改。

## 3. 证据：对象、供给、收费权、载体与 C38

### 3.1 技术收益与真正的约束步骤

- 【事实／一手；实绩·实验】微软研究团队报告损耗 0.091 dB/km（来源：https://www.nature.com/articles/s41566-025-01747-5，2025-09-01），对应波长 1,550 nm（来源：https://www.nature.com/articles/s41566-025-01747-5，2025-09-01）。
- 【事实／一手；实绩·实验】其低损耗窗口为 66 THz（来源：https://www.nature.com/articles/s41566-025-01747-5，2025-09-01），判据为低于 0.2 dB/km（来源：https://www.nature.com/articles/s41566-025-01747-5，2025-09-01）；不是已交付网络的数据吞吐率。
- 【事实／一手；实绩·公司技术陈述】长飞报告传播时延降低 31%（来源：https://en.yofc.com/view/3543.html，2026-03-06），传播速度提高 47%（来源：https://en.yofc.com/view/3543.html，2026-03-06）；分母不同，不相加、不换称吞吐量增幅。
- 【事实／一手；实绩·公司技术陈述】长飞报告纪录损耗 0.04 dB/km（来源：https://en.yofc.com/view/3543.html，2026-03-06）；未提供该数值对应的全部商业批次分布，不能当标准出厂保证值。
- 【事实／一手；实绩·产品发布】古河旗下 Lightera 的反谐振产品报告 C／L 波段损耗不高于 0.5 dB/km（来源：https://lightera.com/n/lightera-launches-second-generation-antiresonant-hollow-core-fiber-and-integrated-hcf-ecosystem/，2026-09-21）。
- 【事实／一手；实绩·产品发布】Lightera 给出的传播时延节省约为 1.54 微秒/公里（来源：https://lightera.com/n/lightera-launches-second-generation-antiresonant-hollow-core-fiber-and-integrated-hcf-ecosystem/，2026-09-21）。
- 【推断】时延收益随线路长度增加；低非线性可增加允许入纤功率与调制余量，宽低损耗窗口可容纳更多波段，但放大器、收发器、色散、弯曲和耦合损耗仍限制可用容量。
- 【推断】不同厂商的纪录样品、量产规格与成缆链路不可直接排名；HCF 相对普通单模光纤的优势不能简化为「全面更低损耗、更大带宽」。

| 工序 | 已有一手依据与判断 | 尚缺的绑定证据 |
|---|---|---|
| 预制结构与拉丝 | 原始研究要求精密微结构；长飞已有长段拉丝；康宁公告仍强调改进良率和制造平台 | 同损耗、同弯曲规格的稳定批量良率、合格芯公里/月、废品成本 |
| 成缆、连接与熔接 | 微软现网需要专用尾纤、接续盒与熔接；Lightera 开发模场适配器；藤仓演示 HCF 熔接 | 现场接续合格率、返工率、培训限制、同规格批量交期 |
| 测试与维护 | 微软部署包含 HCF 专用 OTDR；标准组织有部署表征议题 | 测试节拍、仪器供应交期、跨供应商一致性、故障修复记录 |
| 客户认证 | 有微软自用现网和 Relativity 客户测试后追加订单 | 外部具名客户认证周期、切换重验成本、批次验收及持续运行数据 |

- 【事实／一手；实绩】微软部署原文明确列出上述接续、尾纤与专用测试设备（来源：https://techcommunity.microsoft.com/blog/azurenetworkingblog/the-deployment-of-hollow-core-fiber-hcf-in-azure%E2%80%99s-network/4395340，2025-03-20）。
- 【事实／一手；计划】ITU 的议题目录包含 HCF 部署表征及现有单模基础设施兼容性提案；目录不等于已发布强制认证标准（来源：https://www.itu.int/md/meetingdoc.asp?lang=en&parent=T25-SG15-260629-C&question=Q5%2F15&source=Indian+Institute+of+Technology+Madras，2026-06-11）。
- 【推断】当前最值得跟踪的是「保形拉丝的合格成本＋现场连接测试＋客户验收」组合；无法据公开资料选定全球唯一短缺步骤。设备可做 HCF 不等于设备本身被配给。

### 3.2 谁已生产、交付或只是参与

- 【事实／一手；实绩·客户自述】微软 Microsoft（MSFT，Nasdaq；Lumenisity 为其旗下无独立上市载体）称 HCF 已在多个 Azure 区域承载客户流量，未报告现场失效（来源：https://techcommunity.microsoft.com/blog/azurenetworkingblog/the-deployment-of-hollow-core-fiber-hcf-in-azure%E2%80%99s-network/4395340，2025-03-20）。
- 【事实／一手；实绩·客户自述】披露的城域线路每条超过 20 km（来源：https://techcommunity.microsoft.com/blog/azurenetworkingblog/the-deployment-of-hollow-core-fiber-hcf-in-azure%E2%80%99s-network/4395340，2025-03-20）；限该案例，不代表全球规模。
- 【事实／一手；实绩·客户自述】混合缆含 HCF 32 芯（来源：https://techcommunity.microsoft.com/blog/azurenetworkingblog/the-deployment-of-hollow-core-fiber-hcf-in-azure%E2%80%99s-network/4395340，2025-03-20）。
- 【事实／一手；实绩·客户自述】同缆含传统单模光纤 48 芯（来源：https://techcommunity.microsoft.com/blog/azurenetworkingblog/the-deployment-of-hollow-core-fiber-hcf-in-azure%E2%80%99s-network/4395340，2025-03-20）；这是共存实例。
- 【事实／一手；计划】康宁 Corning（GLW，NYSE）公告在北卡设施生产微软 HCF，并共同改进良率与制造平台；公告没有合格产出、单价或利润分配（来源：https://www.corning.com/optical-communications/emea/en/home/the-signal-network-blog/corning-collaborates-with-microsoft-to-advance-performance-and-reliability-of-ai-networks.html，2025-09-23）。
- 【事实／一手；计划】微软将 Heraeus 贺利氏（私有、无上市代码）同列为制造合作方，部署利用欧美工厂；不是微软向独家上市供应商永久支付专利租的证据（来源：https://techcommunity.microsoft.com/blog/azurenetworkingblog/microsoft-azure-scales-hollow-core-fiber-hcf-production-through-outsourced-manuf/4455953，2025-09-23）。
- 【事实／一手；合同陈述】Relativity Networks（美国私有、无上市代码）称匿名超大规模客户测试后追加订单 4,000 万美元（来源：https://www.prnewswire.com/news-releases/relativity-networks-raises-22m-and-lands-40m-hyperscaler-contract-to-power-the-ai-geography-era-302854769.html，2026-08-19）。
- 【事实／一手；实绩·供方陈述】同公告给出 ChronoCore 缆内 24 芯（来源：https://www.prnewswire.com/news-releases/relativity-networks-raises-22m-and-lands-40m-hyperscaler-contract-to-power-the-ai-geography-era-302854769.html，2026-08-19）。
- 【事实／一手；实绩·供方陈述】相应缆径 10 mm（来源：https://www.prnewswire.com/news-releases/relativity-networks-raises-22m-and-lands-40m-hyperscaler-contract-to-power-the-ai-geography-era-302854769.html，2026-08-19）；不能与 C38 不同芯数缆直接比较交期。
- 【事实／一手；实绩·供方陈述】ChronoCore 在普睿司曼 Prysmian（PRY.MI，米兰）埃因霍温厂制纤、北卡 Claremont 厂成缆；耦合器、表征与安装培训在奥兰多（来源：https://www.prnewswire.com/news-releases/relativity-networks-raises-22m-and-lands-40m-hyperscaler-contract-to-power-the-ai-geography-era-302854769.html，2026-08-19）。
- 【事实／一手；实绩·安装试验】普睿司曼公告与 Dura-Line 完成微管安装试验，并称产品可用于 AI 数据中心；试验地点不是具名客户业务验收（来源：https://www.prysmian.com/it/media/comunicati-stampa/fibra-hollow-core-prysmian-e-relativity-networks-realizzano-il-cavo-hcf-a-piu-alta-densita-mai-realizzato，2026-07-22）。
- 【事实／一手；实绩·申报】长飞 YOFC（601869.SS，上交所；06869.HK，港交所）中期公告称累计交付 HCF 超过 10,000 芯公里（来源：https://yofc-oss.oss-cn-beijing.aliyuncs.com/en/upload/20260821/ANNOUNCEMENT%20OF%20INTERIM%20RESULTS%20FOR%20THE%20SIX%20MONTHS%20ENDED%2030%20JUNE%202026.pdf，2026-08-21）。
- 【事实／一手；实绩·申报】同公告称商业及试点项目超过 13 个（来源：https://yofc-oss.oss-cn-beijing.aliyuncs.com/en/upload/20260821/ANNOUNCEMENT%20OF%20INTERIM%20RESULTS%20FOR%20THE%20SIX%20MONTHS%20ENDED%2030%20JUNE%202026.pdf，2026-08-21）；并未全列客户、规格与验收。
- 【事实／一手；实绩·供方陈述】长飞此前公布连续拉丝长度 91.2 km（来源：https://en.yofc.com/view/3543.html，2026-03-06）；单次最长值不是平均成品率或年产能。
- 【事实／一手；实绩·供方陈述】长飞列粤港商业连接 100 km（来源：https://en.yofc.com/view/3543.html，2026-03-06）；该数为线路口径，不能与累计芯公里相加。
- 【事实／一手；实绩·客户申报】中国电信（601728.SS，上交所；00728.HK，港交所）中期报告确认在高价值场景采用 HCF 降低时延，但未逐项验证长飞交付总量（来源：https://www.chinatelecom-h.com/en/ir/report/interim2026/interim2026_06.pdf，2026-10-10 核验）。
- 【事实／一手；实绩／计划】古河电工 Furukawa（5801.T，东证 Prime）旗下 Lightera 区分旧光子带隙型的现网履历和正在发展的反谐振生态；旧路线交付不可迁移计数（来源：https://lightera.com/n/lightera-launches-second-generation-antiresonant-hollow-core-fiber-and-integrated-hcf-ecosystem/，2026-09-21）。
- 【事实／一手；实绩·能力演示】藤仓 Fujikura（5803.T，东证 Prime）展示 FSM-100P+ 可熔接 HCF；证明工具能力，未核实自有通信 HCF 规模制纤业务（来源：https://www.europe.fujikura.com/events/we-are-exhibiting-at-data-centre-world-with-afl/，2026-10-10 核验）。
- 【事实／一手；计划·研发描述】住友电工 Sumitomo Electric（5802.T，东京）旗下公司将 HCF 列为进一步发展的创新；未提供通信 HCF 批量供货规格（来源：https://blog.sumitomoelectriclightwave.com/what-you-need-to-know-about-16-fiber-cable，2026-06-03）。
- 【推断】可确认微软现网、长飞累计交付及 Relativity／普睿司曼生产与订单；不能统一称所有点名厂商都已稳定量产。康宁属制造导入证据，古河须分代，藤仓属工具，住友量产未核实。

| 产品级供给检验 | 当前读数及边界 |
|---|---|
| 同规格交期／配给 | 未核实；匿名订单金额、客户想多采购、扩产声明均不能替代标准交期与配额 |
| 净报价 | 未核实；须同时给损耗、波段、弯曲、芯数、端接、长度、税运及安装条件 |
| 合格产出 | 有长飞累计交付陈述；没有同规格逐月合格量、良率和供需平衡分母 |
| 客户认证 | 微软自用现网强于样机；Relativity 测试与追加订单为供方陈述，匿名客户未独立确认 |
| 规模交付／验收回款 | 长飞累计交付、微软具体现网均有效；无法推定所有订单交付、验收或回款 |

### 3.3 收费权：复购已见，持续经济租未证实

- 【推断】潜在切换成本是重新验证耦合、熔接、环境可靠性与修复流程；仅有工艺难度不足以证明客户不能换供方，需核验切换耗时、实际替换行为和价格结果。
- 【事实／一手；实绩】微软现网通过专用尾纤连接既有 DWDM 设备，说明接口兼容性可保留；这限制「必须全面更换网络」式锁定推论（来源：https://techcommunity.microsoft.com/blog/azurenetworkingblog/the-deployment-of-hollow-core-fiber-hcf-in-azure%E2%80%99s-network/4395340，2025-03-20）。
- 【事实／一手；合同陈述】Relativity 公告提供测试后追加订单线索；未披露客户身份、重复采购间隔、单价、不可撤销条款、交货时间和回款，不升级为已验证持续收费权（来源：https://www.prnewswire.com/news-releases/relativity-networks-raises-22m-and-lands-40m-hyperscaler-contract-to-power-the-ai-geography-era-302854769.html，2026-08-19）。
- 【事实／一手；实绩·申报】长飞中期分部披露未单列 HCF 收入、利润或资本占用；累计交付不能反推出 HCF 资本回报（来源：https://yofc-oss.oss-cn-beijing.aliyuncs.com/en/upload/20260821/ANNOUNCEMENT%20OF%20INTERIM%20RESULTS%20FOR%20THE%20SIX%20MONTHS%20ENDED%2030%20JUNE%202026.pdf，2026-08-21）。
- 【事实／一手；实绩·申报】康宁年报的光通信同时覆盖运营商网和企业网，没有 HCF 独立财务分项；C38 分部盈利不能转写为空芯利润（来源：https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm，2026-02-12）。
- 【事实／一手；合同／计划】普睿司曼入股 Relativity 并支持扩产；未披露持股经济权利、专利许可费率与 HCF 毛利分配（来源：https://www.prysmian.com/en/media/press-releases/prysmian-invests-in-relativity-networks-to-establish-a-long-term-partnership，2025-07-23）。
- 【推断】微软的技术收益可能内化为 Azure 成本或选址优势；Relativity／长飞可能在工艺与连接系统捕获价值；制造合作方可能仅获加工回报。谁拿超额租、拿多久均未核实，不能以私企融资或集团利润补空。
- 【推断】能力圈：可识别物理收益与交付链，HCF 正常化现金流仍属边界。收费权强度、管理层资本配置效果、独立 ROIC、维护资本开支、现金转换与内在价值均未评估；不强行给估值区间。
- 【假设】后续成立条件：同规格采购持续；认证成本确实阻碍换供方；价格覆盖良率、维护和资本占用。任一失效须重审，不能把这些条件写成已知事实。

### 3.4 拿租者候选、上市载体与收入纯度

- 【推断】以下为技术或供应参与者，不是已确立拿租者。收入比例分母为各上市集团，分子仅含 HCF 及可归属连接业务；在已核验材料中均未披露，绝不填零或套用 C38 的研究情景。

| 公司／角色 | 本地载体、市场、币种与准入 | HCF 占集团收入 | 美股载体与准入 |
|---|---|---|---|
| Microsoft／Lumenisity；技术与自用网络 | MSFT／Nasdaq／USD；已确认 | 未披露 | MSFT 已确认；Lumenisity 无独立股票 |
| Relativity Networks；技术、耦合及系统 | 美国私有；无上市载体 | 未披露 | 无；普睿司曼股权暴露不能当作等值替代 |
| Corning；微软制造合作方 | GLW／NYSE／USD；已确认 | 未披露 | GLW 已确认；非 HCF 纯标的 |
| Prysmian；制纤、成缆及投资 | PRY.MI／米兰／EUR；已确认 | 未披露 | PRYMY／OTC／USD；待确认 |
| Furukawa／Lightera；分代 HCF 与连接 | 5801.T／东证 Prime／JPY；已确认 | 未披露 | FUWAY／OTC 候选；代码沿用仓库、当前存续未核实；待确认 |
| Fujikura／AFL；熔接工具 | 5803.T／东证 Prime／JPY；已确认 | 未披露 | FJIKY／OTC 候选；代码沿用仓库、当前存续未核实；待确认 |
| Sumitomo Electric；路线及传统连接 | 5802.T／东京／JPY；已确认 | 未披露 | SMTOY／OTC 候选；代码沿用仓库、当前存续未核实；待确认 |
| YOFC 长飞；制纤、成缆与商业交付 | 601869.SS／上交所／CNY；已确认；06869.HK／港交所／HKD；待确认 | 未披露 | 美国挂牌载体未核实 |
| Heraeus；微软制造合作方 | 德国私有；无上市载体 | 未披露 | 无可确认上市载体 |

- 【事实／一手；载体核验】微软公司公告确认 Nasdaq MSFT（来源：https://news.microsoft.com/source/2026/01/28/microsoft-earnings-press-release-available-on-investor-relations-website-28/，2026-01-28）；康宁年报确认 GLW／NYSE（来源：https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm，2026-02-12）。
- 【事实／一手；载体核验】普睿司曼 PRY 见米兰交易所（来源：https://www.borsaitaliana.it/borsa/azioni/listino-ufficiale.html?isin=IT0004176001&lang=it，2026-10-10 核验）；PRYMY 见 OTC 运营方页面（来源：https://www.otcmarkets.com/stock/PRYMY/disclosure，2026-10-10 核验）。
- 【事实／一手；载体核验】古河与藤仓本地代码分别由 IR 页面确认（来源：https://www.furukawaelectric.com/en/ir/stock/information.html，2026-10-10 核验；https://www.fujikura.co.jp/en/ir/，2026-10-10 核验）。
- 【事实／一手；载体核验】住友代码见 IR，长飞本地及港股代码见官网（来源：https://sumitomoelectric.com/jp/ir/stock-info/status，2026-10-10 核验；https://en.yofc.com/view/3543.html，2026-03-06）。
- 【推断】美国交易所可确认的相关载体是 GLW、MSFT；均缺 HCF 分部桥。全部证券流动性：未核实。OTC 与港股严格标「待确认」，不因日本或欧洲本地股票已准入而继承权限。

### 3.5 与 C38 的关系、阶段和供需影响

- 【推断】HCF 是 C38「传输介质与光缆」下的新路线子项；不是传统光纤必须消耗的二阶输入。玻璃管、专用拉丝控制、适配器、熔接及测试工具才可能成为该路线的二阶约束。
- 【推断】微软混合缆的共存实例、长飞申报的累计交付、Lightera 分代开发分别提供独立路线证据；它们支持增加观察段，不支持把 C38 传统光缆需求立即归零或把其紧张复制到 HCF。
- 【推断】对 C38 阶段与供需：本期不变，保留档案的 S3／局部紧张；HCF 另列「供需未证实／优势验证中」。不把工业化合作自动判为全行业 S4，也不将新技术自动判为 S0。
- 【推断】方向存在两面：低损耗与低非线性可能减少中继和部分并行线路；更大的可连接地理范围也可能增加布线需求。净效应需按相同有效吞吐、尾延迟、可靠性及路线长度测量。
- 【推断】后续编号门槛：同规格正常交期／配给／净价与合格供给形成可复核缺口，或跨采购期复购与价格、资本回报共同证明持续收费权；当前尚未满足。

## 4. 共同口径与领先指标：可转为扫描行

- 【假设】以下均为拟设指标，尚未写入扫描清单；频率是检查安排，不表示每周都有新数据。冻结原始观测日；无更新记「无新披露」，缺读数记「未知」。
- 【推断】统一键：厂商、反谐振结构／代次、波段、保证损耗、弯曲半径、纤芯与缆径、接续方式、客户与地区；区分纤公里、芯公里、路由公里、链路数；混合缆分开统计。

| 指标／定义 | 来源 URL（一手公开入口） | 频率 | 面板类别 |
|---|---|---|---|
| 合格交付：固定规格累计芯公里及当期增量；逐批验收、废品率与工厂产出分列 | https://en.yofc.com/index.php/list/33.html | 月查新；半年观测 | 合格产能 |
| 制造爬坡：逐厂记录试产、认证与可交付量；不把投资或面积换算产能 | https://www.prysmian.com/en/media/press-releases/prysmian-invests-in-relativity-networks-to-establish-a-long-term-partnership | 月 | 合格产能 |
| 固定规格净价／正常交期／配额：区分出厂缆、端接与安装；没有报价就记未知 | https://en.yofc.com/index.php/list/33.html | 月 | 同规格价格与交期 |
| 重复采购质量：区分订单、交付、客户验收、回款与撤销条款；公司转载新闻不能新增独立样本 | https://relativitynetworks.ai/press-coverage/ | 月 | 新增订单质量 |
| 现网验收与可靠性：客户、线路、失效、修复、接续损耗及持续运行，排除实验环回 | https://www.chinatelecom-h.com/en/ir/report/interim2026/interim2026_06.pdf | 月查新；半年观测 | 合同与资金兑现 |
| 同负载总成本：单位有效吞吐的布线、收发、放大、测试维护成本与尾延迟，按同路由比较 | https://www.nature.com/articles/s41566-025-01747-5 | 季 | 固定负载资源成本 |
| HCF 财务桥：单列收入、经营利润、维护投入、营运资本及投入资本；分部数据仅代理 | https://investor.corning.com/financials/quarterly-results/default.aspx | 季 | 公司每股现金与估值预期 |
| 连接认证：固定结构及损耗等级的熔接合格率、返工率、客户认证与批量交期 | https://www.europe.fujikura.com/events/we-are-exhibiting-at-data-centre-world-with-afl/ | 月 | 合格产能 |

- 【推断】这些来源提供披露入口或技术基线，不保证包含成交价格；目前同规格价格／交期、HCF 财务桥、量产接续良率均未知。Relativity 新闻入口须追溯公司原稿，媒体解读保持「转述」。
- 【假设】增强观察：新增具名客户验收和同规格复购，且交期拉长伴正常净价上行；解除复核：合格供方增加、同规格交期缩短与净价下降；收费权复核：复购仍在但现金回报下行。
- 【假设】技术否定触发：同负载节省不足以覆盖总安装维护成本，或现场失效率／修复时间恶化；不预设认证周期和缓解年份。

## 5. 对既有档案的补算建议（仅建议，未执行）

| 文件／对象 | 应补段落与数据来源 | 对原结论的影响 |
|---|---|---|
| C38 | 「HCF 新路线」：纳入微软现网、长飞累计芯公里、Relativity 追加订单、古河分代边界；来源见各证据行 | 保持传统范围与阶段；HCF 独立列未证实 |
| C38 | 「经济租归属」：微软 IP／自用、康宁及贺利氏制造、Relativity 与普睿司曼合作；不把名单写成份额 | HCF 收入与利润未披露，不调整纯度情景 |
| C38 | 「载体与准入」：按 docs/MARKETS.md 将日欧本地与 OTC 分开 | OTC 改待确认；不改变本地准入 |
| map/05 与扫描清单 | 结构层加 C38 新路线观察索引，采用上节指标；未验收不记合格产能 | 不增加 C 编号、不加入独立拿租者档案 |

- 【推断】独立性审计按主体与事件合并：微软／Lumenisity／其研究论文为同组；康宁与贺利氏的微软制造合作不另计独立市场需求；Relativity 与普睿司曼同一订单链合并；长飞与客户对同一线路的报道合并。

| 研究问题 | 至少覆盖的独立一手来源组（完整链接见正文与来源清单） | 能回答的边界 |
|---|---|---|
| 对象与约束步骤 | 微软原始研究／部署；长飞产品原稿；Lightera 产品原稿；ITU 议题目录 | 能定义技术与交付步骤，不能判唯一全球短缺 |
| 供给证据 | 微软现网；长飞中期申报；Relativity 公司原稿；Lightera 分代公告 | 部署／交付成立；同规格短缺未核实 |
| 收费权 | 微软接口与制造安排；Relativity 追加订单；长飞分部申报；Lightera 连接生态 | 有复购线索；切换成本金额、净价与回报缺失 |
| 载体与纯度 | 康宁 SEC；长飞公告；古河／藤仓／住友 IR；米兰交易所 | 载体可核，HCF 比例未披露；账户权限来自仓库 |
| C38 关系 | 微软混合缆；长飞申报；Lightera 新旧路线公告 | 关系为研究推断，不冒充公司给出的 C38 判断 |
| 领先指标 | 长飞公告；普睿司曼公告；中国电信申报；藤仓产品原稿 | 指标定义与频率为研究规则，缺读数不补造 |
| 网站点名核对 | 康宁制造原稿；普睿司曼原稿；Lightera 原稿 | 仅核各自角色；未得到独立经济租证明，网站主张不采 |

## 6. 被否定的候选与假说

- 【推断】否定「传播速度提高就是端口带宽提高」：速度、时延、低损耗频谱窗口与系统吞吐是不同量，系统仍受收发与网络设备限制。
- 【推断】否定「所有传统光纤龙头都已量产反谐振 HCF」：藤仓工具演示不等于制纤量产，住友展望不是交付；古河旧光子带隙履历不能迁移给新结构。
- 【推断】否定「HCF 完全没有商业或复购证据」：微软现网、长飞累计交付及 Relativity 追加订单已足以反驳，但仍不能直接推出超额经济租。
- 【推断】否定「新增制造合作证明康宁独享空芯专利租」：技术与制造的权利归属不同，微软还有其他制造合作方；费率及利润分配未披露。
- 【推断】否定「累计交付等于同规格有效产能、订单等于收入」：缺期间、规格、验收及回款桥，不能估算紧缺份额或租金期限。
- 【推断】否定「HCF 立刻解除 C38」：改变传播介质仍需成缆、端接和施工；微软披露的混合缆说明新旧介质可以共存。

### 未核实的网站说法

- 【共识／转述】semiconstocks.com 的第七层把「光缆与光纤（空芯＋传统）」合列，并点名 GLW、Prysmian、古河电工，称其服务 AI 集群低时延互联（来源：https://semiconstocks.com/，2026-10-10 核验，网页未标该段发布日期）。
- 【共识／转述】网站将上述公司放入卡点持有者框架；没有在该段提供 HCF 同规格交期、净成交价、合格产出或资本回报。网站说法一律不采，不能升为事实、阶段依据或拿租者确认。
- 【推断】康宁、普睿司曼及 Lightera 的独立原稿仅用于核实各自角色；与网站点名重合不构成对网站经济租主张的验证。所需短缺与持续收费权仍未核实。

## 7. 来源清单与核验边界

以下均于 2026-10-10 联网核验；一手以原发布主体判断。访问到正文者可支撑对应段落；合作报道不重复计数，列表不以字母代码替代正文引用。

- 一手／原始研究：Microsoft／Southampton，https://www.nature.com/articles/s41566-025-01747-5，2025-09-01；使用当前页面版本，实验数据不外推商业批次。
- 一手／客户原稿：Microsoft Azure 现网部署，https://techcommunity.microsoft.com/blog/azurenetworkingblog/the-deployment-of-hollow-core-fiber-hcf-in-azure%E2%80%99s-network/4395340，2025-03-20；正文由搜索抓取可读。
- 一手／公司原稿：Microsoft 委外制造，https://techcommunity.microsoft.com/blog/azurenetworkingblog/microsoft-azure-scales-hollow-core-fiber-hcf-production-through-outsourced-manuf/4455953，2025-09-23；搜索抓取可读。
- 一手／公司原稿：Microsoft 技术用途边界，https://news.microsoft.com/source/features/innovation/using-inexpensive-microleds-microsoft-networking-innovation-aims-to-make-datacenters-more-efficient，2026-03-17。
- 一手／公司原稿：Corning 制造合作，https://www.corning.com/optical-communications/emea/en/home/the-signal-network-blog/corning-collaborates-with-microsoft-to-advance-performance-and-reliability-of-ai-networks.html，2025-09-23。
- 一手／公司原稿：YOFC HollowBand，https://en.yofc.com/view/3543.html，2026-03-06。
- 一手／申报：YOFC 中期业绩，https://yofc-oss.oss-cn-beijing.aliyuncs.com/en/upload/20260821/ANNOUNCEMENT%20OF%20INTERIM%20RESULTS%20FOR%20THE%20SIX%20MONTHS%20ENDED%2030%20JUNE%202026.pdf，2026-08-21；分部与累计交付正文已读。
- 一手／公司供稿：Relativity 追加订单与生产，https://www.prnewswire.com/news-releases/relativity-networks-raises-22m-and-lands-40m-hyperscaler-contract-to-power-the-ai-geography-era-302854769.html，2026-08-19；通讯社代发，非独立记者核验。
- 一手／公司原稿：Prysmian 安装试验，https://www.prysmian.com/it/media/comunicati-stampa/fibra-hollow-core-prysmian-e-relativity-networks-realizzano-il-cavo-hcf-a-piu-alta-densita-mai-realizzato，2026-07-22。
- 一手／公司原稿：Prysmian 投资，https://www.prysmian.com/en/media/press-releases/prysmian-invests-in-relativity-networks-to-establish-a-long-term-partnership，2025-07-23。
- 一手／公司原稿：Lightera 反谐振与旧路线区别，https://lightera.com/n/lightera-launches-second-generation-antiresonant-hollow-core-fiber-and-integrated-hcf-ecosystem/，2026-09-21。
- 一手／公司原稿：Fujikura 熔接演示，https://www.europe.fujikura.com/events/we-are-exhibiting-at-data-centre-world-with-afl/，2026-10-10 核验，正文未给明确发布日期。
- 一手／公司原稿：Sumitomo Electric Lightwave 路线展望，https://blog.sumitomoelectriclightwave.com/what-you-need-to-know-about-16-fiber-cable，2026-06-03。
- 一手／客户申报：中国电信中期报告，https://www.chinatelecom-h.com/en/ir/report/interim2026/interim2026_06.pdf，2026-10-10 核验；不补写未核实的报告发布日。
- 一手／标准组织目录：ITU 部署与兼容性议题，https://www.itu.int/md/meetingdoc.asp?lang=en&parent=T25-SG15-260629-C&question=Q5%2F15&source=Indian+Institute+of+Technology+Madras，2026-06-11；未把提案写成生效标准。
- 一手／申报：Corning 年报，https://www.sec.gov/Archives/edgar/data/24741/000002474126000124/glw-20251231.htm，2026-02-12；光通信分部含多类业务。
- 一手／载体：Microsoft，https://news.microsoft.com/source/2026/01/28/microsoft-earnings-press-release-available-on-investor-relations-website-28/，2026-01-28。
- 一手／交易场所：Prysmian，https://www.borsaitaliana.it/borsa/azioni/listino-ufficiale.html?isin=IT0004176001&lang=it；https://www.otcmarkets.com/stock/PRYMY/disclosure，均为 2026-10-10 核验。
- 一手／IR：古河 https://www.furukawaelectric.com/en/ir/stock/information.html；藤仓 https://www.fujikura.co.jp/en/ir/；住友 https://sumitomoelectric.com/jp/ir/stock-info/status，均为 2026-10-10 核验。
- 转述／仅线索：Relativity 媒体汇编，https://relativitynetworks.ai/press-coverage/，2026-10-10 核验；包括 AWS 供给紧张说法，未取得同规格原始采购记录，不采作配给证据。
- 共识／转述：网站点名，https://semiconstocks.com/，2026-10-10 核验；隔离于「未核实的网站说法」。

核验限制：长飞巨潮中文版抓取超时，改读公司官网中期英文申报；Prysmian 全年报告与微软年度申报正文体积超限，未据未读全文断言不存在任何 HCF 披露。贺利氏原页拒绝访问，角色采用微软原稿，不计额外独立来源。
变更日志：2026-10-10｜建立候选评估；保留产品部署、累计交付与复购正证，隔离网站共识；建议 C38 内观察，不新编号、不改阶段；仅创建本文件。
