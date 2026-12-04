# 区域电力与负荷接入账本

## 2026-11-07：会后目录定向查新

【正式页面／11-07查新】ROS目录仍是三份其他提案投票；NOGRR289详情Pending，最新动作08-06、关键文档09-25。本轮未取得新决定或逐站根因/整改复测。[ERCOT会后接续](../reviews/2026-11-07-ercot-postmeeting-check.md)区分目录复查与昨日XLS读取，不据文件未列出判未讨论或否决。

## 2026-11-06：已取会后投票表，289决定仍待证

【正式原件／11-05发布、11-06核验】ROS三份XLS分别涉及Combined（NPRR1349继续暂缓及DWG任命）、NOGRR288、PGRR122；动议通过范围见[ROS会后核验](../reviews/2026-11-06-ros-postmeeting-evidence.md)。已读取全部工作表，三表均未包含NOGRR289；不据此断言未讨论或被否决。提案页仍Pending，未取得289新的表决/纪要、审批及生效文本。

【边界】规则进展与事故根因分列。九月两事件站址、控制版本、整改和同条件复测仍未知；NUECES GTC非IROL不归因Childress。IREN正式披露的客户网络变更不能当ERCOT事故证据，区域可靠MW与D07原读数保持。

## 2026-11-04下午：规则节点与事故原因分开

[新复核](../reviews/2026-11-04-ercot-engineering-followup.md)已取11-05 ROS正式议程，NOGRR289列可能表决，当前仍Pending；先看该会后文件，再接11-18 PDCWG。09-25意见中的遥测/冷却限制是已核历史工程评估，不是九月两事件根因。站址、现场版本和整改复测仍缺，D07-8沿用原读数，不归因Childress。

## 口径说明

- 比较单位为「某接入点、约定送电日、明确可靠性条件下的净可交付 MW」。按同站址、楼栋与合同批次去重；gross、进线、关键 IT 与 GPU 服务不互换。
- 申请 / 已签负荷侧互联协议 / 已送电 / 关键 IT 可用分列。ESA、TSA、CLOA、ELOA、工程授权、承诺接电日另保留相邻字段，均不冒充负荷互联协议或互联验收；房屋 RFS 不等于客户上线。
- firm 与 non-firm（非保证 / 可中断）在可靠性分列表分列；未核实服务等级的容量不分配到任一列。输电服务保证与发电商双边供能承诺分开。
- 同名 MW 不加总；同站上下游及区域与集团不加总；MVA 不换算 MW；系统峰值百分比不反推站点 MW。发电侧 GIA 与负荷侧协议分属不同总体。
- 排队年数不是建设周期；预测不填已投运列；合同容量不等于可靠已上线算力。「未核实」不是零，也不代表没有项目；兑现率不是利用率。
- 本账本承接登记表 D07「合同电力与投运电力」，不分配新编号、不赋予阶段。口径依据：[章程](../docs/RESEARCH-CHARTER.md)、[交付账本](./_delivery-ledger.md)、[登记表](../constraints/_register.md)。
- 初始区域表有源读数、条款与事件为「据候选评估」，沿用原 URL、发布日或标明的访问日；后续带批次与日期的补记另列新增联网核验及限制。动态页的历史访问日不代表今日状态。
- 【事实】表示原始主体确有披露；下文简记为【实绩 / 合同 / 验收 / 计划 / 预测 / 监管要求 / 提案 / 产品】。公司或客户自报不等于独立验收；【推断】与【口径】不作为实绩。
- 表内「来源」链接使用文末完整 URL 定义；同一括注覆盖紧邻同句数字。全称、边界、日期和缺项均保留；转载、同一主体或同一事故不重复计独立证据。
- 【口径异常】任务称区域表十二行，但指定名单与候选评估实际均为十三行；本账本全部保留，不合并不同电网总体。（来源：reviews/2026-10-09-candidate-regional-power.md，2026-10-09；本次逐项计数）
- 【统计口径】区域表只统计申请至可靠性条件的读数格；不计区域名称、资料来源列、相邻字段和可靠性补表。有源格可含未核实子项，不代表整格完整或已经交付。

## 区域表

区域名称及各行边界据候选评估；所有未列入相邻字段的协议、送电和关键 IT 验收读数仍为未核实。

| 区域 | 申请或项目池 | 已签负荷侧协议 | 已送电 | 关键 IT 可用 | 容量价格 | 大负荷规则 | 可中断与可靠性条件 | 资料时点与来源 |
|---|---|---|---|---|---|---|---|---|
| PJM Dominion 北弗吉尼亚（来源：reviews/2026-10-09-candidate-regional-power.md） | 【计划】25 GW有日期、45 GW无日期（来源：https://sustainability.dominionenergy.com/GS-5%20Large%20Load%20Rate%20Class%20Report.pdf，2026-10-09访问） | 未核实；合同梯级见下 | 未核实 | 未核实 | 【实绩】见拍卖节（来源：https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf，2026-07-14） | 【监管要求】共址分层（来源：https://www.ferc.gov/sites/default/files/2026-06/EL25-49-002_0.pdf，2026-06-18） | 逐站未核实 | 据候选评估；https://www.dominionenergy.com/-/media/content/about/our-company/irp/pdfs/2025-integrated-resource-plan-update.pdf、https://sustainability.dominionenergy.com/GS-5%20Large%20Load%20Rate%20Class%20Report.pdf，2026-10-09访问 |
| PJM AEP Ohio（来源：reviews/2026-10-09-candidate-regional-power.md） | 未核实；集团见下 | 未核实 | 未核实 | 未核实 | 【实绩】见拍卖节（来源：https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf，2026-07-14） | 【合同条件】最低付费（来源：https://aep-q.aep.com/news/stories/view/10327/，2025-07-09） | 不断电保证未核实 | 据候选评估；https://www.aep.com/news/stories/view/12135/，2026-07-30；https://aep-q.aep.com/news/stories/view/10327/，2025-07-09 |
| PJM ComEd（来源：reviews/2026-10-09-candidate-regional-power.md） | 未核实；集团见下 | 未核实；TSA见下 | 未核实 | 未核实 | 【实绩】见拍卖节（来源：https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf，2026-07-14） | 【合同条件】TSA（来源：https://investors.exeloncorp.com/static-files/d27ac8fa-ec3d-42fa-81c1-158e11b0d695，2026-05-06） | 中断条件未核实 | 据候选评估；https://investors.exeloncorp.com/static-files/d27ac8fa-ec3d-42fa-81c1-158e11b0d695，2026-05-06 |
| ERCOT 全区（来源：reviews/2026-10-09-candidate-regional-power.md） | 【实绩·申请】445.8 GW（来源：https://www.ercot.com/files/docs/2026/05/13/ERCOT-Monthly-April-2026-FINAL.pdf，2026-05-13） | 未核实 | 【实绩】观察到5,900 MW，非IT（来源：https://www.ercot.com/files/docs/2026/05/13/ERCOT-Monthly-April-2026-FINAL.pdf，2026-05-13） | 未核实 | 未核实 | 【监管要求】SB6（来源：https://www.ercot.com/files/docs/2025/09/15/89th-Legislative-Session-ERCOT-Status-September-2025-Final-Website.pdf，2025-09-15） | 全天可用容量未核实 | 据候选评估；https://www.ercot.com/files/docs/2026/05/13/ERCOT-Monthly-April-2026-FINAL.pdf，2026-05-13 |
| ERCOT Abilene（来源：reviews/2026-10-09-candidate-regional-power.md） | 未核实 | 未核实 | 【实绩·公司自报】首批楼栋已通电，MW未核实（来源：https://www.crusoe.ai/resources/newsroom/crusoe-announces-flagship-abilene-data-center-is-live，2025-09-30） | 【实绩·自报】已上线，关键IT MW与验收未核实（来源：https://www.crusoe.ai/resources/newsroom/crusoe-announces-flagship-abilene-data-center-is-live，2025-09-30） | 未核实 | 逐站未核实 | 稳定性测试未核实 | 据候选评估；https://www.crusoe.ai/resources/newsroom/crusoe-announces-flagship-abilene-data-center-is-live，2025-09-30 |
| ERCOT 南 DFW（来源：reviews/2026-10-09-candidate-regional-power.md） | 【预测/计划】研究新负荷约4,046 MW，非运行量（来源：https://www.ercot.com/files/docs/2026/04/13/5.1-25RPG004-Oncor-Southern-DFW-Load-Interconnection-and-General-Grid-Strengthening-Project.pdf，2026-04-13） | 未核实 | 未核实 | 未核实 | 未核实 | 【计划】输电与可靠性研究（来源：https://www.ercot.com/files/docs/2026/04/13/5.1-25RPG004-Oncor-Southern-DFW-Load-Interconnection-and-General-Grid-Strengthening-Project.pdf，2026-04-13） | 逐站未核实 | 据候选评估；https://www.ercot.com/files/docs/2026/04/13/5.1-25RPG004-Oncor-Southern-DFW-Load-Interconnection-and-General-Grid-Strengthening-Project.pdf，2026-04-13 |
| ERCOT Childress（来源：reviews/2026-10-09-candidate-regional-power.md） | 【计划】IREN额定750 MW（来源：https://iren.com/childress，2026-10-09访问） | 未核实 | 未核实 | 未核实；IT合同见下 | 未核实 | 逐站未核实 | firm验收未核实 | 据候选评估；https://iren.com/childress，2026-10-09访问；https://iren.com/resources/blog/iren-signs97-billion-agreement-with-microsoft-to-deploy-ai-cloud-infrastructure，2025-11-03 |
| MISO（来源：reviews/2026-10-09-candidate-regional-power.md） | 【预测】近期数据中心新增8到14 GW（来源：https://cdn.misoenergy.org/20260413%20LTLF%20Workshop%202026%20Long%20Term%20Load%20Forecast%20Summary_UPDATED750524.pdf，2026-04-13） | 未核实；发电GIA不填 | 未核实 | 未核实 | 未核实 | 【提案】FLITS/Interim NITS（来源：https://www.misoenergy.org/engage/stakeholder-feedback/2026/llwg-flexible-large-load-interconnections-and-transmission-service-flits-interim-nits-option-llwg-2026-5-20260923/，2026-09-23） | 逐站未核实 | 据候选评估；https://cdn.misoenergy.org/20260413%20LTLF%20Workshop%202026%20Long%20Term%20Load%20Forecast%20Summary_UPDATED750524.pdf，2026-04-13；https://www.misoenergy.org/engage/stakeholder-feedback/2026/llwg-flexible-large-load-interconnections-and-transmission-service-flits-interim-nits-option-llwg-2026-5-20260923/，2026-09-23 |
| SPP（来源：reviews/2026-10-09-candidate-regional-power.md） | 未核实 | 未核实 | 未核实 | 未核实 | 未核实 | 【计划】90天协议路径，非投运周期（来源：https://www.spp.org/largeload/，2026-10-09访问） | 【监管要求】有条件接入可减载（来源：https://www.spp.org/news-list/ferc-approves-spp-s-large-load-connection-proposal/，2026-01-15）；逐项tariff未核实 | 据候选评估；https://www.spp.org/largeload/，2026-10-09访问 |
| Arizona APS（来源：reviews/2026-10-09-candidate-regional-power.md） | 【计划】未承诺池19 GW（来源：https://www.aps.com/en/Utility/Company-wide-Events-and-Messages/Data_Centers_How_Were_Protecting_Customers_While_Planning-for_Big_Energy_Needs，2026-10-09访问） | 未核实 | 未核实；峰值占比见下 | 未核实 | 未核实 | 最终费率未核实 | 夏峰与限电原文未核实 | 据候选评估；https://www.aps.com/en/Utility/Company-wide-Events-and-Messages/Data_Centers_How_Were_Protecting_Customers_While_Planning-for_Big_Energy_Needs，2026-10-09访问 |
| Arizona SRP（来源：reviews/2026-10-09-candidate-regional-power.md） | 未核实 | 未核实 | 未核实；峰值占比见下 | 未核实 | 未核实 | 【合同条件】LCIP预付、最低账单（来源：https://www.srpnet.com/about/data-center-facts，2026-10-09访问） | 合同中断条件未核实 | 据候选评估；https://www.srpnet.com/about/data-center-facts，2026-10-09访问 |
| Georgia Power/Effingham（来源：reviews/2026-10-09-candidate-regional-power.md） | 未核实 | 未核实；获批供电合同见下 | 未核实 | 未核实 | 未核实 | 【合同条件】客户保护（来源：https://www.georgiapower.com/news-hub/press-releases/contract-openai-approved-part-portfolio-delivering-950-million-annual-savings.html，2026-08-26） | 【合同】最高1,000 MW灵活承诺，非实调（来源：https://www.georgiapower.com/news-hub/press-releases/contract-openai-approved-part-portfolio-delivering-950-million-annual-savings.html，2026-08-26） | 据候选评估；https://www.georgiapower.com/news-hub/press-releases/contract-openai-approved-part-portfolio-delivering-950-million-annual-savings.html，2026-08-26 |
| 爱尔兰 EirGrid（来源：reviews/2026-10-09-candidate-regional-power.md） | 未核实 | MW未核实；MVA合同见下 | MW未核实 | 未核实 | 未核实 | 【监管要求】CRU新政策边界（来源：https://cms.eirgrid.ie/sites/default/files/publications/AIRAA-2026-2035_Ireland.pdf，2026-10-09访问） | 【监管要求】紧急强制减载（来源：https://cms.eirgrid.ie/sites/default/files/publications/AIRAA-2026-2035_Ireland.pdf，2026-10-09访问） | 据候选评估；https://cms.eirgrid.ie/sites/default/files/publications/AIRAA-2026-2035_Ireland.pdf，2026-10-09访问 |

### 相邻合同、授权与非验收字段

下列为区域表的相邻字段；均据候选评估，不能填补负荷侧互联协议或可靠性验收缺项。公司披露按公司总体保留。

- Dominion（D，美国 NYSE）：【合同】已执行 ESA 9,815 MW、CLOA 7,098 MW、ELOA 30,132 MW；合同快照为上年七月，即 2025-07。（来源：https://www.dominionenergy.com/-/media/content/about/our-company/irp/pdfs/2025-integrated-resource-plan-update.pdf，2026-10-09访问）
- Dominion：【合同边界】ELOA 为研究阶段授权，不代表全部申请或确定接电日；工程授权不作验收。逐项目工程授权状态未核实；远期 coincident demand 仅为预测。（来源：https://www.dominionenergy.com/-/media/content/about/our-company/irp/pdfs/2025-integrated-resource-plan-update.pdf，2026-10-09访问）
- Dominion：【计划】承诺接电日相邻字段：25 GW 已安排日期、45 GW 尚无日期；具体站点约定日未核实。新排期总体与旧 IRP 合同梯级均保留，不能拼接增长率。（来源：https://sustainability.dominionenergy.com/GS-5%20Large%20Load%20Rate%20Class%20Report.pdf，2026-10-09访问）
- AEP（AEP，美国 Nasdaq）：【合同】集团已签新增负荷 69 GW，含德州等地区与工业客户；不得归入 Ohio，Ohio 项目池及送电分区读数未核实。（来源：https://www.aep.com/news/stories/view/12135/，2026-07-30）
- Exelon（EXC，美国 Nasdaq）：【合同/规划】集团工程项目池 18 GW、约 45% 有 TSA；含 Mid-Atlantic，非 ComEd 总体，不能用比例乘积充当区域协议。（来源：https://investors.exeloncorp.com/static-files/d27ac8fa-ec3d-42fa-81c1-158e11b0d695，2026-05-06）
- ComEd：【合同】年初新增 TSA 超 6.5 GW；TSA 为 Transmission Security Agreement（输电担保协议），不等于互联完成。公司材料沿用前一财年末业绩会集团口径。（来源：https://investors.exeloncorp.com/static-files/d27ac8fa-ec3d-42fa-81c1-158e11b0d695，2026-05-06）
- ERCOT：【实绩·流程状态】3.2 GW 获批送电尚未运行，22 GW 满足规划要求；批准、规划满足和观察到已送电属于不同状态，不加总为可靠交付。（来源：https://www.ercot.com/files/docs/2026/05/13/ERCOT-Monthly-April-2026-FINAL.pdf，2026-05-13）
- Abilene：【实绩·公司自报】Crusoe（私有）既有园区首批楼栋通电上线；分栋分批，不并入邻近微软新园区。本站净送电 MW、负荷侧互联协议及稳定性验收未核实。（来源：https://www.crusoe.ai/resources/newsroom/crusoe-announces-flagship-abilene-data-center-is-live，2025-09-30）
- Childress：IREN（IREN，美国 Nasdaq）【计划】额定总容量 750 MW，矿业与 AI 分开；非本期已送电量。（来源：https://iren.com/childress，2026-10-09访问）
- Childress：Microsoft（MSFT，美国 Nasdaq）批次【合同/计划】关键 IT 200 MW，非进线额定容量、非已验收可用 IT。（来源：https://iren.com/resources/blog/iren-signs97-billion-agreement-with-microsoft-to-deploy-ai-cloud-infrastructure，2025-11-03）
- MISO：【预测】近期新增需求 8 到 14 GW 指本年及次年；预测不填已投运。（来源：https://cdn.misoenergy.org/20260413%20LTLF%20Workshop%202026%20Long%20Term%20Load%20Forecast%20Summary_UPDATED750524.pdf，2026-04-13）【合同边界】ERAS 已完成 GIA 是发电项目，非负荷协议。（来源：https://www.misoenergy.org/meet-miso/media-center/2026---news-releases/miso-accelerates-resource-additions-with-fourth-eras-cycle/，2026-05-27）
- SPP：【计划】90 天协议路径以资料及协议满足要求为前提；排队、研究、施工与可靠送电不是同一周期。（来源：https://www.spp.org/largeload/，2026-10-09访问）
- APS：【实绩】上年数据中心约占系统峰值 5%。（来源：https://www.aps.com/en/Utility/Company-wide-Events-and-Messages/Data_Centers_How_Were_Protecting_Customers_While_Planning-for_Big_Energy_Needs，2026-10-09访问）SRP：【实绩】相应占比 5.1%。（来源：https://www.srpnet.com/about/data-center-facts，2026-10-09访问）不同系统边界，不加总、不换 MW，非本站已送电读数。
- Georgia Power（Southern 子公司，SO，美国 NYSE）：【合同】OpenAI/Effingham 供电合同获批 3,200 MW，最高 1,000 MW 灵活需求响应承诺；均非送电或响应验收。（来源：https://www.georgiapower.com/news-hub/press-releases/contract-openai-approved-part-portfolio-delivering-950-million-annual-savings.html，2026-08-26）
- EirGrid：【合同】输电层数据中心及新技术负荷约 2,100 MVA，配网高压层另约 300 MVA；保留源文含新技术负荷的较宽边界。功率因数未核实，不换 MW。（来源：https://cms.eirgrid.ie/sites/default/files/publications/AIRAA-2026-2035_Ireland.pdf，2026-10-09访问）

### 可靠性分列表

【口径】下表分列服务条件；逐站 firm 与 non-firm MW 均未核实，未分类容量不据差额分配。Georgia 灵活承诺不等于全部容量被认定为 non-firm。

| 区域 / 服务 | firm | non-firm（非保证 / 可中断） |
|---|---|---|
| PJM 共址（来源：https://www.ferc.gov/sites/default/files/2026-06/EL25-49-002_0.pdf，2026-06-18） | 【监管要求】NITS、FCD分层；逐站保证MW未核实（来源：https://www.ferc.gov/sites/default/files/2026-06/EL25-49-002_0.pdf，2026-06-18） | 【监管要求】Interim NITS、NFCD先于firm限电，可早于预紧急需求响应；逐站MW未核实（来源：https://www.ferc.gov/sites/default/files/2026-06/EL25-49-002_0.pdf，2026-06-18） |
| SPP（来源：https://www.spp.org/news-list/ferc-approves-spp-s-large-load-connection-proposal/，2026-01-15） | 未核实 | 【监管要求】有条件接入可减载；CHILL逐项tariff、站点MW未核实（来源：https://www.spp.org/news-list/ferc-approves-spp-s-large-load-connection-proposal/，2026-01-15） |
| Georgia/Effingham（来源：https://www.georgiapower.com/news-hub/press-releases/contract-openai-approved-part-portfolio-delivering-950-million-annual-savings.html，2026-08-26） | 未核实 | 【合同】灵活承诺见相邻字段；non-firm服务认定及实调MW未核实（来源：https://www.georgiapower.com/news-hub/press-releases/contract-openai-approved-part-portfolio-delivering-950-million-annual-savings.html，2026-08-26） |
| EirGrid（来源：https://cms.eirgrid.ie/sites/default/files/publications/AIRAA-2026-2035_Ireland.pdf，2026-10-09访问） | 未核实 | 【监管要求】紧急强制减载；逐站分级MW未核实（来源：https://cms.eirgrid.ie/sites/default/files/publications/AIRAA-2026-2035_Ireland.pdf，2026-10-09访问） |
| 其余区域：逐站服务未核实 | 未核实 | 未核实 |

## PJM 容量拍卖

- 【实绩·拍卖｜据候选评估】2027/28 BRA：333.44 美元/UCAP MW·日。（来源：https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-report.pdf，2025-12-17）
- 【实绩·拍卖｜据候选评估】2028/29 BRA：325 美元/UCAP MW·日；出清 138,317.8 MW UCAP；含 FRR 后距可靠性要求差 6,831.3 MW UCAP，全区仍触顶。（来源：https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf，2026-07-14）
- 【口径】上述是容量承诺价格，不是零售电价；适用于区域表内 PJM 区域，不能移植至其他电网。（来源：https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-report.pdf，2025-12-17；https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf，2026-07-14）
- 【推断｜据候选评估】价格下降受上限 UCAP 换算影响，不能据此宣布短缺解除；可靠性差额也不等于预计实际停电量。（来源：https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf，2026-07-14）

## 接入规则与条款

以下均据候选评估；状态截至评估日，待生效事项不提前转为监管实绩。

- 【监管要求】FERC 共址复议保留 NITS / Interim NITS / FCD / NFCD；Interim NITS、NFCD 先于 firm 限电，亦可早于预紧急需求响应。共址资格不等于无条件保供或免输电费。（来源：https://www.ferc.gov/sites/default/files/2026-06/EL25-49-002_0.pdf，2026-06-18）
- 【计划·申报｜待生效】PJM IRAS 与 Large Load Registry 请求 2026-10-12 生效，晚于评估日及建账日；实际获准范围未核实。（来源：https://elibrary.ferc.gov/eLibrary/filelist?accession_Number=20260813-5118，2026-08-13）
- 【提案 / 监管要求·程序】FERC 大负荷 ANOPR 与各区域 show-cause 非统一接入许可；最终 tariff、费用和生效日须逐区域核实。（来源：https://ferc.gov/rm26-4，2026-10-09访问；https://www.ferc.gov/sites/default/files/2026-06/EL26-68-000.pdf，2026-06-18）
- 【提案】MISO FLITS/Interim NITS 仍在意见征集；材料日期为 2026-09-23，页面反馈截至 2026-10-09，不能写成统一生效规则。（来源：https://www.misoenergy.org/engage/stakeholder-feedback/2026/llwg-flexible-large-load-interconnections-and-transmission-service-flits-interim-nits-option-llwg-2026-5-20260923/，2026-09-23；后续反馈时点据候选评估）
- 【监管要求】SPP HILL 已批准；CHILL 逐项生效范围须查最终 tariff，不能将两种服务混同。（来源：https://www.spp.org/news-list/ferc-approves-spp-s-large-load-connection-proposal/，2026-01-15）
- 【监管要求】ERCOT SB6 要求大负荷承担研究与接入义务；为有合格备用电源用户设置紧急启机或减载机制。（来源：https://www.ercot.com/files/docs/2025/09/15/89th-Legislative-Session-ERCOT-Status-September-2025-Final-Website.pdf，2025-09-15）
- 【计划·实施】ERCOT 减载操作、登记及规则草案仍有实施研讨；法律授权不等于全部具体调度条款已经实施。（来源：https://www.ercot.com/services/comm/mkt_notices/M-A090226-01，2026-09-02）
- 【监管要求·审核条件】ERCOT Batch Zero 仍附核验、模型补正等条件，送电前另需申请批准，不作为无条件送电许可。（来源：https://www.ercot.com/services/comm/mkt_notices/M-A080326-04，2026-09-03）
- 【监管要求】ERCOT NOGRR282 电压、频率穿越要求于 2026-08-01 生效；冷却负荷、豁免和逐站合规期限须核附录，逐站通过状态未核实。（来源：https://www.ercot.com/mktrules/issues/NOGRR282，2026-10-09访问）
- 【合同条件】AEP Ohio 最低付费为认购量 85%，期限 12 年，含 4 年爬坡；另有退出费与信用要求。精确计费基数须查生效 tariff，最低付费不等于最低用电率。（来源：https://aep-q.aep.com/news/stories/view/10327/，2025-07-09）
- 【合同条件】SRP 预测负荷 20 MW 门槛；最低账单取实际需求与预测需求 80% 较高者，LCIP 要求升级预付出资；合同中断条件未核实。（来源：https://www.srpnet.com/about/data-center-facts，2026-10-09访问）
- 【监管要求·政策边界】EirGrid 研究冻结后 CRU 发布新大用户政策；旧合同模型不代表全部新申请，灵活性及紧急减载不直接计入充裕度供给。新政策逐项条款未核实。（来源：https://cms.eirgrid.ie/sites/default/files/publications/AIRAA-2026-2035_Ireland.pdf，2026-10-09访问）

## 负荷动态与平滑路线事件

- 【实绩·事件｜据候选评估】PJM/Dominion 夏季事件近 3,800 MW 负荷切离；故障引发集中转备电，不能全归因于训练批次波动。括注为复盘发布日期，非精确事故日。（来源：https://insidelines.pjm.com/pjm-dominion-review-large-load-transfer-event/，2026-08-11）
- 【监管要求 / 实绩｜据候选评估】NERC Level 3 alert 记录秒级减载及显著振荡，要求建模、监测、调试与控制；风险指南另属自愿指导。（来源：https://www.nerc.com/newsroom/nerc-issues-level-3-alert-reliability-guideline-focused-on-large-load-challenges，2026-05-04）
- 【实绩·研究｜据候选评估】NERC 白皮书展示训练功率变化、控制引发振荡；报告标上年七月即 2025-07，具体发布日未核实；与 alert 不重复计独立来源。（来源：https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/3_doc_white-paper-characteristics-and-risks-of-emerging-large-loads.pdf，2026-10-09访问）
- 【验收·客户自报｜据候选评估】xAI（私有）称 Colossus 集成超过 200 套 Megapack；独立验收曲线、型号、可用 MW/MWh 未核实，不按单机参数相乘。（来源：https://x.ai/memphis/fact-v-fiction，2026-10-09访问）
- 【实绩·关联采购｜据候选评估】Tesla（TSLA，美国 Nasdaq）披露 xAI 历史采购约 1.91 亿美元，采购期 2024 年；关联采购不代表独立客户净价。（来源：https://ir.tesla.com/_flysystem/s3/sec/000110465925090875/tm252787d3_ars.pdf，2026-10-09访问）
- 【实绩 / 合同｜据候选评估】MLGW 原站供电 150 MW，并有 TVA/xAI/MLGW 高需求减载协议；后续扩容为附条件计划，不升级为建账日最新投运。（来源：https://www.mlgw.com/images/content/files/pdf/new/5-5-25%20xAI%20Update.pdf，2025-05-05）
- 【计划 / 测试｜据候选评估】Microsoft 披露 Dublin 电网互动 UPS 与 Chicago、Quincy 实验，供应链含 Eaton、Enel X；非 Megapack 案例，非本站秒级 AI 平滑验收。（来源：https://news.microsoft.com/source/features/sustainability/ireland-wind-farm-datacenter-ups/，2022-07-07）
- 【合同 / 实绩·客户自报｜据候选评估】Google（Alphabet，GOOGL，美国 Nasdaq）披露 I&M、TVA 灵活负荷协议；OPPD 响应三次事件，事件期 2024 年。实调 MW、持续时间及 SLA 损失未核实。（来源：https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/how-were-making-data-centers-more-flexible-to-benefit-power-grids/，2025-08-04）
- 【计划·参考架构｜据候选评估】Eaton（ETN，美国 NYSE）纳入超级电容、直流配电；具名批量验收及同规格涨价未核实。（来源：https://www.eaton.com/gb/en-gb/company/news-insights/news-releases/2025/eaton-unveils-next-generation-architecture.html，2025-10-13）
- 【实绩·公司出货｜据候选评估】Musashi（7220.T，东京）HSC 已向 AI 数据中心发货；订单净价、交期及重复验收量未核实，不将出货作为验收。（来源：https://www.musashi.co.jp/en/newsrelease/summary_of_the_latest_ir_information_sharing.html，2025-02-14）
- 【计划·展示｜据候选评估】台达（2308.TW，台湾）展示次代直流方案；非机柜缓冲器量产采购验收。（来源：https://www.deltaww.com/en-US/company/insights-stories/stories/40273，2026-03-17）
- 【产品说明｜据候选评估】台达 Power Capacitance Shelf 以锂离子电容缓冲 GPU 动态负荷；规模采购、短缺与租金未核实。仅检索摘要，正文抓取未成功。（来源：https://www.deltaww.com/en-US/products/power-solutions，2026-10-09访问）
- 【计划｜据候选评估】Vertiv（VRT，美国 NYSE）直流组合原定「本年下半年」发布，含集中整流、直流母线、备用系统；计划所指年份及规模验收未核实。（来源：https://investors.vertiv.com/news/news-details/2025/Vertiv-Accelerates-AI-Infrastructure-Evolution-in-Alignment-with-NVIDIA-800-VDC-Power-Architecture-Announcement/default.aspx，2025-05-19）
- 【口径异常】Vertiv「本年」若以评估日为锚指 2026 年，若以公告日为锚指 2025 年；保留两种日期口径，不擅选年份或把发布当客户验收。（来源：https://investors.vertiv.com/news/news-details/2025/Vertiv-Accelerates-AI-Infrastructure-Evolution-in-Alignment-with-NVIDIA-800-VDC-Power-Architecture-Announcement/default.aspx，2025-05-19；reviews/2026-10-09-candidate-regional-power.md，2026-10-09；年份解释属推断）
- 【推断｜据候选评估】训练脉冲平滑、故障穿越、小时级需求响应分开记录；储能不提供持续一次能源。设备出货、客户采购及合同可减载均不自动证明短缺、验收或设备商经济租。

## D07 子行与扫描接口

【口径｜据候选评估】下表为扫描定义、频率与面板归属，均承接reviews/2026-10-09-candidate-regional-power.md，2026-10-09；不是原始来源对本仓库扫描频率的规定。各元数据格共同以该评估为来源，URL 列是后续查新入口，不自行承担新增数值证据。

兑现率＝同批已送电且通过约定可靠性验收 MW ÷ 同批到期应交付协议 MW。必须同站、同容量口径、同期间；不得用全区申请量作分母，缺分子或分母及分母为零时不计算，记未核实；不称利用率。（口径来源：reviews/2026-10-09-candidate-regional-power.md，2026-10-09）

| 子行 | 定义 | 来源（完整 URL） | 频率 | 面板类别 |
|---|---|---|---|---|
| D07-区域协议 | 逐节点申请、协议、目标日、送电、撤回MW；同批兑现率，缺项不算 | https://www.ercot.com/services/rq/large-load-integration | 周查、月汇 | 区域电力与调试 |
| D07-PJM 合同梯级 | ESA/CLOA/ELOA分列，保留服务区；预测不当实际 | https://www.dominionenergy.com/-/media/content/about/our-company/irp/pdfs/2025-integrated-resource-plan-update.pdf | 季、IRP更新 | 合同与资金兑现 |
| D07-MISO/SPP | 负荷协议与发电GIA分开；加配发电、firm/conditional MW、升级完成日 | https://www.misoenergy.org/meet-miso/media-center/2026---news-releases/miso-accelerates-resource-additions-with-fourth-eras-cycle/；https://www.spp.org/largeload/ | 月、规则更新 | 区域电力与调试 |
| D07-Arizona | APS池/承诺/送电分列；SRP占比不换MW；补站点实负荷 | https://www.aps.com/en/Utility/Company-wide-Events-and-Messages/Data_Centers_How_Were_Protecting_Customers_While_Planning-for_Big_Energy_Needs；https://www.srpnet.com/about/data-center-facts | 季 | 区域电力与调试 |
| D07-Georgia/海外 | 合同/可减/实调/送电分列；MVA不换MW | https://www.georgiapower.com/news-hub/press-releases/contract-openai-approved-part-portfolio-delivering-950-million-annual-savings.html；https://cms.eirgrid.ie/sites/default/files/publications/AIRAA-2026-2035_Ireland.pdf | 季 | 区域电力与调试 |
| D07-可靠性条件 | firm/non-firm、限电顺序、升级费、燃料、检修；条款变更复核净MW | https://www.ferc.gov/sites/default/files/2026-06/EL25-49-002_0.pdf | 周查案件 | 区域电力与调试 |
| D07-负荷动态 | 功率变化/振荡/穿越/控制版本；故障与计划停机分列，新事故复核；关联C62 | https://www.nerc.com/initiatives/large-loads-action-plan | 事件后、周查 | 区域电力与调试 |
| D07-穿越合规 | 逐站模型、测试、豁免/限期、获准送电量；未通过不填可靠交付 | https://www.ercot.com/mktrules/issues/NOGRR282 | 周查、事件后 | 区域电力与调试 |
| D07-柔性兑现 | 合同可减/实调MW、时长、回补、补偿、SLA损失；实调不足复核 | https://www.mlgw.com/xai | 事件后、季 | 合同与资金兑现 |

【记录要求】每次扫描保留站址键、批次、服务等级、容量边界、目标日、观测期、发布日、取数日、主张性质及完整 URL；历史资料每周查新仍记原期，条款不明不填可靠交付。

【引用说明】各「来源」链接及下列 Markdown 引用定义保留完整 URL，与候选评估原链接一致；各读数旁日期为发布日，标「访问」者沿用评估访问日。扫描入口不等于交付证据。


## 2026-10-15 PJM三次拍卖补核

【事实／拍卖·一手】三个不同交付年的BRA价格如下，来源为PJM原始报告；同一机构多期，不计多家独立证据。复核2026-10-15。

| 交付年 | RTO及各分区出清价（美元/UCAP MW·日） | 同口径上限 | 相对上限 | 报告日期与来源 |
|---|---|---|---|---|
| 2026/27 | 329.17 | 329.17 | 触顶 | [2025-07-22报告](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2026-2027/2026-2027-bra-report.pdf) |
| 2027/28 | 333.44 | 333.44 | 触顶 | [2025-12-17报告](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-report.pdf) |
| 2028/29 | 325.00 | 325.00 | 触顶 | [2026-07-14报告](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf) |

【口径】三期ICAP上限均为256.75美元/MW·日，按参考资源AUCAP因子换为各期UCAP上限；不能把325低于333.44理解为价格脱离上限。各区同价不证明物理并网不再受限，拍卖承诺也不是当前送电实绩。2026/27报告封面日期与结果索引发布日期不同，本表用封面日期。

【事实／拍卖·一手】2028/29出清138,317.8 MW UCAP，加FRR10,863.8，合计149,181.6，仍低于可靠性要求6,831.3。来源：[报告执行摘要及表格](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)，2026-07-14。最新[结果索引](https://www.pjm.com/markets-and-operations/rpm)所见2029/30为规划材料，未取得更新BRA结果，不当作新成交价格。

【可比性缺口】历史GEN/DR、含PRD及FRR合计并非同口径；2027/28的134,478.1加PRD106.5等于后期叙述的134,584.6，但该期正文另列134,746.7尚未轧平；2026/27摘要和表格也有不同出清量。本次只确认三期价格与上限关系，不发布拼接的三期可靠性差额。原始PDF已通过网页文本读取；本机下载失败，未宣称PDF图像目视通过。

【推断／反证】不满足“价格脱顶且可靠性缺口消失”的联合缓解条件；这只是PJM容量拍卖指标的判断，不代表全库七条触发已经检查，也不能替代具名PPA净价、起供、节点可靠MW或电力公司现金验证。下一次实际拍卖、规则变更及公用事业披露继续复核。

## 变更日志

- 2026-10-10：据已审核候选评估建立区域电力与负荷接入账本，分离合同梯级、送电、IT验收及可靠性条件；保留区域行数、跨期合同与公告年份口径差异，缺项记未核实；仅创建本文件。（依据：reviews/2026-10-09-candidate-regional-power.md，2026-10-09）
- 2026-10-10：引用式链接展开为内联来源，内容不变。

- 2026-10-15：第五批原始资料补核；事实、资金分类与可比性缺口分列，不自动调整阶段。

## 第二十五批：工程产能与园区交付

第二十五批补工程同店积压/分部利润、招聘与模块边界、园区分期交付、历史租金及触发式担保；11行应取人工复核回写。累计155行（应取144、主动补核11），234项应取仍90项待审；当前47有读数/208部分/49未取/3待发布。

### 通电、RFS、客户接受与GPU利用率逐层区分

【事实／公司公告】以下不是可相加的同一时点容量，项目、电力与IT口径分别保留：

| 项目及主体 | 读取到的节点 | 尚缺的目标字段 |
|---|---|---|
| Polaris Forge 1，Applied Digital（APLD，Nasdaq） | [10月7日FY27Q1公告](https://ir.applieddigital.com/news-events/press-releases/detail/163/applied-digital-reports-fiscal-first-quarter-2027-results)称B2首75ITMW于7月1日RFS、第二75ITMW于10月1日RFS，园区共250ITMW；10月1日属于8月31日季末之后 | RFS不等于GPU客户接受；前批10-Q记7月2日，与公告差一天，未擅自归一；同批付费GPU小时缺 |
| Lake Mariner，TeraWulf（WULF，Nasdaq） | [8月5日Q2公告](https://investors.terawulf.com/news-events/press-releases/detail/144/terawulf-reports-second-quarter-2026-results)：6月30日81ITMW产生收入，7月初CB3交付后102ITMW；CB4/5另336ITMW在建 | 7月初不是准确接受日；CB4首厅调试不等于全部交付；Kentucky新签最多1GW电力服务不当IT可用容量 |
| Childress Horizon1，IREN（IREN，Nasdaq） | [8月13日公告](https://irisenergy.gcs-web.com/news-releases/news-release-details/iren-delivers-horizon-1-microsoft-and-achieves-nvidia-exemplar)称微软已接受首50ITMW；NVIDIA Exemplar为独立的技术性能事项 | 无微软独立验收文书与付费GPU时数；[8月27日财年公告](https://iren.gcs-web.com/news-releases/news-release-details/iren-reports-fy26-results)中的Horizon2调试、3/4建设与Q4目标不计已接受容量 |
| Vineland，Nebius（NBIS，Nasdaq） | [8月12日股东信PDF第5页](https://assets.nebius.com/assets/a6ecfd85-a6cb-4967-8ef7-9a25bd261f9c/SHLQ226.pdf?cache-buster=2026-08-12T11%3A54%3A46.695Z)称截至信日微软合同所有批次已交付，其中两批在过去一个月交付 | 后两批不能全归6月末季度；未给逐批正式接受日期、GPU小时和各批次回款 |
| Meta Louisiana／Entergy Louisiana | [2025年8月20日公告](https://www.entergy.com/news/entergy-louisiana-receives-lpsc-approval-for-major-infrastructure-investments-to-support-metas-data-center-and-improve-reliability)是LPSC批准：两座机组预计2028年末、一座2029年末上线 | 批准不等于投运；未取得同批次已供电及可用IT MW，不把历史公告访问日记为新审批 |

【口径】IREN的gross MW计划与后来IT MW计划不同，不直接计算升降。Nebius股东信第5页的年末5GW是签约电力目标，第二份Meta合同容量目标为2027年初上线，都不加到已交付IT MW。

【事实／财务与限制】Nebius同一PDF第9页Q2集团收入582.3百万美元、AI Cloud 574.9百万美元；公司将增长部分归因于价格和利用率改善，但未给付费GPU小时及已接受可服务GPU小时。不得用收入除MW或用已签合同计算利用率。D07-11、D13-1/2维持部分。

完整证据与剩余口径见tasks/results/p13-twenty-fifth-batch-delivery.md；本批不构成完整周扫描。

## 第二十六批：区域负荷与接入规则

第二十六批补区域电力合同梯级、ERCOT三个月实际负荷、FERC裁决范围及跨区接入边界；9行应取人工复核回写。累计164行（应取153、主动补核11），234项应取仍81项待审；当前47有读数/209部分/48未取/3待发布。

### IRAS裁决与共址服务：接受范围和合规期限

【事实／监管原令】[FERC 2026年10月9日ER26-3515-000令（197 FERC 61,019）](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)第2段接受大负荷定义与登记制度，生效日10月12日，并要求30天内合规提交；其余提案被拒，包括IRAS、配套新增容量/BYONC及部分负荷从VRR曲线排除的安排，不能写成整套IRAS已生效。定义采用50MW累计峰值门槛；同一电气站点、1英里范围内关联设施的合并规则，与单一连接点或新负荷限定不同（第28—30段）。具体费率、升级费分担与强制中断条款仍须分别核对最终合规文本及站点协议。

【事实／监管要求】[6月18日EL25-49-002等令（195 FERC 61,209）](https://www.ferc.gov/sites/default/files/2026-06/EL25-49-002_0.pdf)第555段要求：FCD中断优先级与NITS相同；Interim NITS及NFCD须在PJM启动Pre-Emergency Load Response之前，或系统可靠性造成输电能力不足时削减。非保证点对点服务、Interim NITS和NFCD之间的详细次序仍须合规申报，不能只凭这一段断言全部最终顺序已落实。原PDF第246页已目视。

【事实／程序范围】[8月14日延期通知](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260814-el25-49-002-et-al.pdf)把指定的第91、370—374、482、541段等合规事项延至11月16日；同时记载PJM仍计划8月17日提交部分定义、NITS、Necessary Study及Interim NITS内容。不能将延期扩展为整份6月令全部暂停，也不能用会议议程证明合规文本已经提交或获批。本批未取得全套后续生效费率及站点费用分摊；C52-5从未取改部分，D07-7保持部分，不认定新增可靠可交付MW。

### Dominion合同梯级：四期快照与实际负荷分开

【事实／合同；计算】[2025年10月15日IRP图2.1.15（原PDF第27页、印刷19页）](https://www.dominionenergy.com/-/media/content/about/our-company/irp/pdfs/2025-integrated-resource-plan-update.pdf)提供前三期；[2026年9月29日PJM LAS演示第5—6页](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5ai---dominion_energy.pdf)提供2026年7月合同及定义。单位MW，2026年的firm和总计为逐项相加；这些是不同合同成熟度，不是四期投运容量：

| 快照 | ESA供电协议 | CLOA施工授权 | 公司称firm：ESA+CLOA | ELOA工程授权 | 合同总计 |
|---|---:|---:|---:|---:|---:|
| 2023-07 | 5827 | 2008 | 7835 | 8658 | 16493 |
| 2024-07 | 8012 | 5835 | 13847 | 7570 | 21417 |
| 2025-07 | 9815 | 7098 | 16913 | 30132 | 47045 |
| 2026-07 | 11997 | 9356 | 21353 | 32473 | 53826 |

【口径】公司这里的firm指ESA/CLOA合同成熟度，不能自动映射为PJM保证输电服务。2026年ELOA中13,429MW进入预测、19,044MW未纳入，合计32,473MW；不能将所有工程授权都当确定需求。演示称截至2026年8月数据中心计费峰值约4.8GW，与合同总额及系统同时峰值口径不同，不相除得GPU利用率。

【事实／预测方法】同一演示把2027预测改为使用全部现有负荷、已签未来合同与送电日期的分位数方法；平均5年爬坡、成熟需求/合同容量63%是预测假设及历史统计口径，不是本季付费GPU使用率。2027/2028/2029需求5,075/5,871/6,661MW属于未来预测，不组成实际三期序列。新演示原PDF直接下载失败，已取得PJM托管正文；本批未取得2026正式IRP，不称已覆盖其最新申报全部内容。D07-3保持部分，逐站投运、服务等级及撤回仍缺。

### PJM负荷预测与发电队列的边界

【事实／目录及报告】[PJM负荷预测目录（10月16日读取）](https://www.pjm.com/planning/resource-adequacy-planning/load-forecast-dev-process)将7月24日中期XLSX标为Informational Only；不能自动当作正式容量义务预测。XLSX本批直接访问DNS失败，未取得可解析修订序列。另一个带2026服务器更新时间的“Mid-Year Forecast Update”附件，原文封面与路径实际为2017年7月17日，已排除，不当2026新预测。

【事实／历史核对】[5月29日Data Center Accuracy Report](https://www.pjm.com/-/media/DotCom/planning/res-adeq/load-forecast/2026-load-forecast-accuracy-report.pdf)用于比较历史实际负荷与预测；图表文字提取存在列序风险，本批不从错位文本采用各区数值。Dominion新合同及预测方法已另核，但未补齐PJM全区实际峰值增量、逐项目延期和去重撤回记录。

【事实／不同总体】[LBNL Queued Up 2026目录](https://emp.lbl.gov/queues)说明报告6月发布，数据截至2025年末：发电1,312GW、储能约749GW申请接入；549GW虽有草拟或执行的发电接入协议，尚未商业运营。这不是PJM数据中心负荷队列，也不能用其年数替代数据中心建设周期。C52-7保留部分。

### ERCOT三个月实际负荷：月度峰值与历史最高值分开

【事实／运行报告】分别读取[6月月报（封面7月16日，第10页）](https://www.ercot.com/files/docs/2026/07/17/ERCOT-Monthly-Operational-Overview-June-2026.pdf)、[7月月报（8月17日，第10页）](https://www.ercot.com/files/docs/2026/08/17/ERCOT-Monthly-Operational-Overview-July-2026.pdf)和[8月月报（9月16日，第9页）](https://www.ercot.com/files/docs/2026/09/16/ERCOT-Monthly-Operational-Overview-August-2026.pdf)。下表按各月原报告列数；7月与8月原图已目视。实际观察值是“每个负荷当月最大值之和”，不是同时峰值，也不是GPU付费利用率：

| 观察月 | 当月原报告获准送电MW | 各负荷当月非同时峰值合计MW | 比较限制 |
|---|---:|---:|---|
| 2026-06 | 8,926 | 3,966 | 6月报告及后续回列一致 |
| 2026-07 | 9,456 | 4,370 | 8月报告回列7月批准量为9,326，差130；原因未解释 |
| 2026-08 | 9,456 | 4,316 | 批准不等于全容量已经使用 |

【口径异常】7月原图“剩余获准”5,086，加观察4,370得9,456；8月图回列7月“剩余获准”4,956，加同一观察4,370得9,326。两版保留，不擅自认定错误、撤回或批准量净增加。观察值7月至8月下降54MW只是月度各负荷峰值合计变化，不能推断机房退役或同批兑现下降。

【口径】旧四月材料的“observed energized”按各负荷历史最高值汇总，与本表当月峰值不同；原5,900MW不能与8月4,316MW直接算投运减少。[当前大负荷流程页](https://www.ercot.com/services/rq/large-load-integration)要求送电前审批，但流程存在不证明具名站点已获批。逐站同批申请、批准、撤回、送电日期、IT容量与可靠性条款未齐，不计算兑现率；D07-2保持部分。

### 集团active power与具体站址供电

【事实／公司口径】CoreWeave（CRWV，Nasdaq）[8月11日Q2公告](https://investors.coreweave.com/news/news-details/2026/CoreWeave-Reports-Strong-Second-Quarter-2026-Results/default.aspx)披露合同电力约3.7GW、active power约1.5GW；两项是集团口径，不能当同站IT验收容量或相除计算利用率。

【事实／历史公用事业披露】MLGW[2025年5月5日说明](https://www.mlgw.com/images/content/files/pdf/new/5-5-25%20xAI%20Update.pdf)称Paul Lowry站址收到150MW（既有8MW加新增142MW）；第二个150MW仍需TVA及升级建设，原计划2025年秋或年底完成，不能因计划日期已过就记为实际送电。Tulane当时讨论的260MW至1.1GW并非已批准最终申请。[2025年7月22日说明](https://www.mlgw.com/images/content/files/pdf/XAIJuly2025Statement.pdf)进一步明确5420 Tulane仅约0.5MW一般服务、无新增基础设施，MLGW未向Colossus2供电。两个地址不能合并；这些历史事实也不能证明2026年仍未供电。本批未取得更新的逐站验收与限电履约数据，D07-1保持部分。

### MISO与SPP：发电接入不是负荷验收

【事实／电网公告】[MISO 9月8日第五轮ERAS公告](https://www.misoenergy.org/meet-miso/media-center/2026---news-releases/miso-accelerates-new-generation-and-storage-projects-with-fifth-eras-cycle/)列15个拟议项目、约7.3GW；累计58个项目约29GW已研究或拟研究，其中38个约18GW推进到完成发电接入协议、另5个约3GW接近完成。这是发电/储能研究与GIA，不能当负荷侧已送电MW，也不是全部商业投运。

【事实／流程】[SPP 1月15日HILL获批公告](https://www.spp.org/news-list/ferc-approves-spp-s-large-load-connection-proposal/)的90天指研究及批准流程；[当前HILL/CHILL说明（10月16日读取）](https://www.spp.org/largeload/)仍说明CHILL在系统紧张时存在限电。两者不能外推为90天建成或全天保证供电。本批未取得逐站firm/conditional MW、升级完工和负荷接受日，D07-4保持部分。

### Arizona：未承诺池、最低账单与真实负荷

【事实／公司说明】[APS页面](https://www.aps.com/en/Utility/Company-wide-Events-and-Messages/Data_Centers_How_Were_Protecting_Customers_While_Planning-for_Big_Energy_Needs)及其[原始图（10月16日目视）](https://www.aps.com/-/media/APS/APSCOM-Images/Utility/Data_Centers/Phoenix_Peak_Demand.png?sc_lang=en&hash=342663F05E17D900ADBB7C7952758A82)分别列2025年系统峰值8.7GW、2035年预测12.0GW、未承诺项目池19.0GW；三个时点/性质不同，19.0GW不是新增已送电。页面称2025年数据中心约占峰值5%；45%费率调整是2025年6月申请中的提议，本批未核最终生效费率，不写成已经提价。

【事实／公司说明】[SRP数据中心说明（10月16日读取）](https://www.srpnet.com/about/data-center-facts)称数据中心占2025年夏季峰值5.1%；2025年批准的新大客户计划对预测至少20MW的新账户采用实际需求与预测80%取高的最低计费要求。80%是计费底线，不是实际利用率；本批未取得完整费率附件及逐站账单验证。SRP与APS不是同一总体，不加总占比或反推站点MW；D07-5保持部分。

### Georgia与爱尔兰：合同、响应承诺和实际送电

【事实／合同公告】[Georgia Power 8月26日公告](https://www.georgiapower.com/news-hub/press-releases/contract-openai-approved-part-portfolio-delivering-950-million-annual-savings.html)称OpenAI合同获批，含3,200MW新需求及最多1,000MW灵活响应承诺，客户承担相关基础设施全成本；没有实际响应或送电数。约950百万美元年节省是2029年起大负荷合同组合预测，不是OpenAI单项当期现金。

【事实／报告口径】[EirGrid AIRAA2026—2035第12页（原PDF第14页）](https://cms.eirgrid.ie/sites/default/files/publications/AIRAA-2026-2035_Ireland.pdf)列输电层约2,100MVA、110kV配网另约300MVA已签需求容量，覆盖数据中心及其他新技术负荷，不能全标纯数据中心或换成MW。预测中17个输电层数据中心及1个110kV项目是“已连接或已签协议”，不是18个全部投运。原图还补记冻结日后CRU于2025年12月16日发布新LEU政策、要求2026年3月31日前发布接入流程；不能只读较早提案段就认定政策未出台，也未据该期限认定流程已经发布。本批未取得最新实际响应、送电及逐项目功率因数，D07-6保持部分。

完整证据与剩余口径见tasks/results/p13-twenty-sixth-batch-power.md；序列不替代逐站交付与核心证据整项验收，本批不构成完整周扫描。

## 第二十七批：机组实绩与负荷穿越

第二十七批取得EIA三个月原始机组表，按主键追踪投运、退役及容量修订，并补PJM负荷事件和穿越制度；4行应取人工复核回写。累计168行（应取157、主动补核11），234项应取仍77项待审；当前47有读数/211部分/46未取/3待发布。

### EIA机组清单：真实主键、状态与缺失值

【事实／官方初步清单】[EIA-860M目录](https://www.eia.gov/electricity/data/eia860m/index.php)本批仍列最新资料为2026年8月，9月24日发布，下次发布10月23日。[6月原表](https://www.eia.gov/electricity/data/eia860m/archive/xls/june_generator2026.xlsx)、[7月原表](https://www.eia.gov/electricity/data/eia860m/archive/xls/july_generator2026.xlsx)、[8月原表](https://www.eia.gov/electricity/data/eia860m/xls/august_generator2026.xlsx)已直接下载并读取，分别保留39,756／39,935／40,008条机组记录，含各自Operating、Planned、Retired、Canceled or Postponed及Puerto Rico分表；不是新增项目数。档案链接已替代错误的非archive路径；早期下载/解析障碍不再作为本行未取理由。

【口径／可复算】主键按Plant ID（对应机组清单中的Plant Code口径）+Generator ID，保留Unit Code、原工作表及行号。三个月有主键记录均无重复；8月新增列示的12条历史核电退役记录没有Plant ID，仍留在CSV但不参与主键匹配，也不算当月新增退役。最新全量提取见tasks/results/p13-eia860m-2026-08-records.csv，燃气子集三期及全部表间迁移、字段变化见p13-eia860m-ng-three-months.csv和p13-eia860m-three-months.json。

| 8月原工作表 | 机组记录数 | 边界 |
|---|---:|---|
| Operating | 28,377 | OP在运26,126；另有OA停运待恢复216、OS停运538、SB备用1,497，不全是在运 |
| Planned | 2,311 | 含155条TS已建成但尚未商业运营；不是已发电 |
| Retired | 7,336 | 含12条缺Plant ID历史记录，不伪造主键 |
| Canceled or Postponed | 1,741 | 取消与无限期推迟为原表合并类别，不擅拆分 |
| Operating_PR／Planned_PR／Retired_PR | 228／5／10 | 原Puerto Rico分表独立保留；主Retired表也有历史PR记录，不用表名推定严格地理互斥 |

【缺项】Operating主表夏季净容量65格缺失，其中OP为64格；Retired主表夏季净容量56格缺失。统计只加总已报数并列缺失数，不把空值当零。EIA按电厂合计铭牌至少1MW覆盖，不能据此声称已覆盖所有小型或站内发电。运营年月是EIA报告字段，不等于逐站独立商运/客户验收证明；C52-2由未取改部分，缺主键/容量等字段继续保留。

### 负荷切离事件与穿越制度：初报、审批和站点合规分开

【事实／电网初报】[PJM 8月6日Operating Committee原演示第2—3页](https://www.pjm.com/-/media/DotCom/committees-groups/committees/oc/2026/20260806/20260806-item-05---dominion-july-loss-of-load-event---presentation.pdf)记录7月22日07:56，Dominion区230kV线路故障后约3,800MW负荷转到备电；故障正常清除、未见继电保护误动或断路器拒动。报告将负荷转移与电压穿越表现联系，频率最高60.092Hz，BAAL偏离恢复在9分钟内。事件日期不是报告日期；这不是合同约定的柔性减载实调量，也不能全归AI训练功率振荡。逐站功率斜率、波形、控制版本、故障与计划停机拆分仍缺，D07-8保持部分。

【事实／标准制定进度】[NERC Q3行动更新原PDF第1—2页](https://www.nerc.com/globalassets/initiatives/large-loads-action-plan/llap-quarterly-update-q3-2026.pdf)（[官方目录](https://www.nerc.com/initiatives/large-loads-action-plan)修改日10月14日，文件未列独立准确发布日期）称10月8日董事会批准计算负荷所有者/运营者两类注册修订；修订门槛为连接点聚合50MW、100kV及以上，后续仍待FERC批准。不能与PJM大负荷50MW定义混为同一套适用条件，也不能把董事会批准记成所有站点通过穿越测试。文件将10月9—14日表决、Q4提交及扰动表现SAR后续审议写成流程计划，本批未以计划截止日已过判定结果已通过。

【事实／地区规则】[ERCOT NOGRR282官方记录](https://www.ercot.com/mktrules/issues/NOGRR282)明确7月9日批准、8月1日生效；这是地区规则状态，不是逐站模型、穿越测试通过、豁免与获准送电量。NERC注册程序与ERCOT规则的范围和效力分别保留。D07-9仍部分；未取得逐站合规记录，不新增可靠交付MW。

完整取数与源行见tasks/results/p13-eia860m-three-months.json；本批不构成完整周扫描或核心整项验收。

## 第二十八批：储能交付与柔性负荷

第二十八批补HSC工厂交接与客户验收边界、储能报价/维护条款、Collie四小时投运和关联采购；4行应取人工复核回写。累计172行（应取161、主动补核11），234项应取仍73项待审；当前47有读数/212部分/45未取/3待发布。

### HSC：工厂交接、量产爬坡与站点验收

【事实／公司披露】武蔵精密（7220，日本）[2026年8月6日FY2026 Q1演示印刷19/20页](https://contents.xj-storage.jp/xcontents/72200/3a6fa554/25bd/4a4e/9ead/30abcb7e4d0c/20260806184551863s.pdf)已写南阿尔卑斯工厂2026年6月交接，正在向全面运营爬坡；北杜工厂仍扩产。应替换“只有2026年9月计划”的旧理解，但不能把建筑交接自动记成合格产量或客户验收。英文IR库仅返回旧资料，本批改从[日文官方库](https://www.musashi.co.jp/ir/library/)取得新演示。[8月5日新订单公告](https://contents.xj-storage.jp/xcontents/72200/6fec2417/3457/4ada/a138/0d5c6cea0210/140120260805509307.pdf)列的是汽车/摩托车部件，不归入HSC订单。

【事实／历史出货与认证】[2025年2月14日说明](https://www.musashi.co.jp/en/newsrelease/summary_of_the_latest_ir_information_sharing.html)仍只证明公司自报提前向AI数据中心出货；[2025年9月29日ESS400公告](https://www.musashi.co.jp/newsrelease/_data_center_world_asia.html)说明UPS用途、展示与公司称取得UL1973安全认证，不代表指定负载波形下的站点验收。[未标日期的应用页](https://musashi-es.co.jp/en/use-case/data-center.html)给出预期15年寿命和数十秒至数分钟补偿范围；没有对应温度、循环/脉冲条件及合同衰减保证，不把预期寿命写成实测寿命。

【事实／新试验】[2026年9月24日EMS公告](https://www.musashi.co.jp/newsrelease/post_84.html)（日期核对[公司目录](https://www.musashi.co.jp/newsrelease/index.html)）称在大和制罐东京工厂（所在地神奈川县相模原市）开展再利用电池、太阳能、HSC和EMS的直流系统试验，PoC计划至2028年3月。它是实际工厂环境试验，尚未给出节电、回款或数据中心客户验收结果。C62-1仍部分；同波形功率/能量、重复客户、循环寿命与退货继续缺。

### Megapack：参数、估价与关联采购分列

【事实／产品参数】[Tesla配置页](https://www.tesla.com/megapack/design)10月16日读取：两小时规格为1,927kW／3,854kWh、往返效率92.0%；四小时为979kW／3,916kWh、93.7%。这些是网页规格，不是某个站点的可用能量验收；型号/版本与项目未配对，不能乘上Colossus设备数量外推MW/MWh，也不能拿效率单点比较不同工况。

【事实／报价边界】同页默认显示9.6MW／19.3MWh、估价5,045,400美元、首年维护估价29,610美元，明确价格可变且不含税和安装。页面还列维护价每年增加2%；本批没有固定地点、交付日期及最终配置，不计算可比净美元/kWh，也不把该估价当四小时系统报价。[预约条款第1—3条](https://digitalcontent.tesla.com/image/upload/prod/fulfillment/energy/Order/MegapackConfigurator/megapack-web-purchase-equipment-only-agreement)明确报价未最终确定，最终设计、性能测试、保证与价格须另签项目协议；随附模板不是具名项目签署文件。

【事实／维护边界】配置页直接链接的[维护协议第1—5、8条](https://digitalcontent.tesla.com/image/upload/prod/fulfillment/energy/Order/MegapackConfigurator/megapack-web-maintenance-agreement)以安装和测试完成为服务起点，维护期15年，年度费用加2%，维护工艺缺陷保修为服务后2年。维护期限与工艺保修均不是15年能量保持或衰减保证；具名站点更换责任、可用率及衰减保证仍未取得。

【事实／关联交易】[Tesla 2025代理声明印刷158页](https://ir.tesla.com/_flysystem/s3/sec/000110465925090875/tm252787d3_ars.pdf)披露xAI在相关商业、咨询和支持协议下2024年发生费用约198.3百万美元，其中Megapack采购191.0百万；2025年至2月分别36.9和36.8百万美元。这里的发生额不是付款记录，也没有设备批次、站点和可用能量配对，不将191.0百万除以“超过200套”作为单价。[客户Memphis说明页](https://x.ai/memphis/fact-v-fiction)本批仍称Colossus集成远超200套Megapack，正文现用SpaceXSI称谓；不据此推断法律主体变更，不改历史2024年xAI交易主体。C62-2仍部分，同站全成本、服务费、电费节省和现金回款缺口保留。

### Collie：四小时项目投运与合同服务容量

【事实／业主披露】[Neoen 2025年10月1日原公告](https://australia.neoen.com/app/uploads/2025/10/2025-10-01-MR_Neoen_Muchea-NTP-Collie-COD.pdf)确认Collie第二期341MW／1,363MWh已开始运营，10月1日起提供给AEMO的合同服务为300MW、4小时、期限2年。第一期219MW／877MWh，两期设备合计560MW／2,240MWh。合同服务功率与设备铭牌分列，不把341MW都写成合同可用功率，也不把2,240MWh都当已验收可用能量。[2024年建设公告](https://neoen.com/en/news/2024/neoen-to-build-stage-2-of-collie-battery-after-winning-its-second-4-hour-storage-contract-in-australia/)记录Tesla和UGL供应建设关系；当前投运结论来自2025年实际披露，不能只用旧计划。[澳大利亚政府项目概述](https://www.nzea.gov.au/neoen-collie-battery)另记第二期自2025年7月运营，网页发布日期未知；早期运营与10月合同服务开始是不同节点，不强行合并成一个COD日期。

【证据限制】本批未取得站点逐次放电记录、签署验收文件、衰减保证曲线、系统净成交价或付款。原10月公告同页Muchea是开工通知，不当作当时已经投运；也不以区域多项目总投资代替Collie成本。C62-3由未取改部分，固定持续时长与已运营项目已有来源，但不足以确认储能短缺或利润租金。

### 柔性负荷：协议与实际调度仍未闭环

【事实／历史协议】[MLGW 2025年5月5日更新](https://www.mlgw.com/images/content/files/pdf/new/5-5-25%20xAI%20Update.pdf)记录原站150MW供电与TVA／xAI／MLGW高需求减载安排。[10月16日读取的官方目录](https://www.mlgw.com/xai)仍链接2025年材料，服务器更新时间不作新实调日。客户Memphis说明称电网紧张时断开并使用现场能源与电池，但没有实调MW、持续时间、回补负荷、补偿或SLA损失。PJM前批线路故障转备电事件不是这个站点的合同响应记录。D07-10仍部分，不把“存在协议”提升为“已兑现可靠容量”。

## 第三十七批：PJM项目与AEP现金

第三十七批补主权算力项目去重、欧洲采购编号、PJM项目首屏与AEP现金桥；6行应取人工复核回写。累计225行（应取214、主动补核11），234项应取仍20项待审；当前47有读数/218部分/39未取/3待发布。

### PJM项目首屏：容量字段与真实投运分列

【事实／动态页面快照·一手】[PJM Cycle Service Request Status](https://www.pjm.com/planning/m/cycle-service-request-status)本次通过Reader取得第一页100行，页面标明共1,792行；这是相较10月9日空表的读取改善，不能当成全量取数完成。100个Project ID均唯一，首屏状态为Withdrawn 64、EP 28、UC 3、UC-ISP 4、Pending Termination 1。原状态码保留，不在未核图例时自行扩写；这些是首屏存量，不能当本周撤回数或全库比例。

| Project ID | Name | Status | MFO MW | MW Energy | MW Capacity | MW In Service |
|---|---|---|---|---|---|---|
| AF1-123 | Harper 230 kV | UC | 833.0 | 833.0 | 253.2 | 未列 |
| AF1-124 | Harper 230 kV | UC-ISP | 836.0 | 836.0 | 254.1 | 14.0 |
| AF1-125 | Harper 230 kV | UC-ISP | 820.0 | 820.0 | 249.3 | 5.0 |

【边界】即使同站名也先保留各Project ID，是否共用物理容量还需核对项目关系；不凭站名合并或直接加总。MW Capacity不能直接当已投运可获容量资格MW；MW In Service也没有给COD日期/新增时间窗。空白保持未知，不填0，不能用14/836等比例作为项目完成率。原始100行保存在本批结构化附件。

该页另说明旧serial和expedited项目有不同状态入口，Cycle表本身也不代表全部PJM项目。8月3日接纳201.5GW是研究周期铭牌申请容量，不是实际COD。浏览器及直接请求DNS失败，Reader公开HTML可取，但Full Export为脚本操作，脚本读取返回不支持内容类型，未取得剩余1,692行、协议/开工/COD日期及历史快照。本批不生成全网COD净新增，C52-1保持部分。下一步需完整导出与前期同键快照；资格核验和撤回需同一期、同范围后才比较。

### AEP现金桥：建设出资、融资与每股现金分开

【事实／财务实绩·监管一手】[AEP（Nasdaq: AEP）2026年6月30日10-Q](https://www.sec.gov/Archives/edgar/data/4904/000000490426000059/aep-20260630.htm)合并现金流表第43页、损益表第38页及附注12；以下为集团口径、百万美元，半年对半年，不是AEP Ohio或AI项目单独现金。报告期截至6月30日，访问10月16日，申报日未单独核定；配套财报公告与简报日期7月30日。

| 项目 | 2025H1 | 2026H1 | 口径 |
|---|---|---|---|
| 经营现金流 | 2,671 | 3,421 | 集团实绩，包含营运资本及客户保证金影响 |
| 建设施工现金支出 | 4,020 | 5,606 | 不含另列发电设施收购等，不等于维护资本 |
| 客户建设出资预收 | 106 | 425 | Contribution in Aid of Construction Advances，投资现金流单列 |
| 经营现金减施工支出 | -1,349 | -2,185 | 算术资金缺口，非正常化FCFF或所有者收益 |
| 再加客户建设出资 | -1,243 | -1,760 | 仅显示出资对建设资金缺口的缓冲，非可分配现金 |
| 普通股发行现金 | 132 | 405 | 已到账融资现金，不能与未交割远期合并 |
| 普通股现金分红 | 999 | 1,039 | 现金流表实付 |
| 半年基本加权平均股数（股） | 533,839,985 | 543,127,062 | 采用半年列，不用第二季度544,163,341作半年分母 |
| 经营现金/基本加权股数（美元/股，计算） | 5.0034 | 6.2987 | 集团现金的每股代理，未扣少数权益，非普通股股东可分配现金 |
| 经营现金减施工支出/基本加权股数（美元/股，计算） | -2.5270 | -4.0230 | 不代表当期盈利或维护后所有者收益 |

【现金质量】10-Q解释经营现金同比增加750，其中“其他非流动负债变化”增加540，主要与客户保证金增加及费率机制下退款时点有关；540不能全部归客户保证金，也不能全部算新增租金。利润表在建工程权益资本利息补偿（AFUDC）145在经营现金桥中减回；账面收益与客户实际支付不同。2026H1现金流起点净利润1,650包含少数权益，归普通股利润为1,587；不能混作同一分子。

【融资／未交割】附注12截至6月30日三组远期尚余18m、3m、24m股，预期净款分别1,728m、374m、2,932m美元。5月发行的24m股远期尚未结算，最终到期2028年5月；实际款受结算时点、利率、价差和股息调整。3月2025远期已结算的5m股/500m美元发生在2025年，不能计入2026H1；三组合计45m股尚未结算不是本期已发行股数。本次不把简报“执行30亿美元远期”当30亿美元到账，亦不在缺结算方式和未来股价时断言最终每股稀释比例。

【公司披露／监管核准与实现分列】[7月30日原始简报](https://docs.aep.com/docs/newsroom/resources/earnings/2026-07/2Q26EarningsReleasePresentation.pdf)第10页目视：SWEPCO Arkansas获准收入增加85m美元、ROE 9.65%；APCo West Virginia核准ROE由9.25%调整为9.75%；Virginia是另一个5月提交的费率案，不能误接Arkansas批准。第28页目视：截至6月30日过去12个月集团监管业务实现ROE为9.2%，按非GAAP经营利润/调整后权益、未做天气正常化；不是GAAP ROE，也不是每个项目实际回报。图左2026E的9.2%属于预测，图右TTM的同值为历史自述，不因数字相同混为一列；2030年约9.5%仍是目标。两页均为公司对监管/回报的披露，本批未逐案独立读取监管裁定。

【推断／反证】公司[7月30日公告](https://www.aep.com/news/stories/view/12135/)的2030年前69GW签约新增负荷含德州及工业客户，不等于Ohio已通电AI负荷。核准ROE、建设出资、现金到账和融资股数须分开；资本成本、维护资本、逐项目增量利润及实际成本回收仍缺，不能从收入或经营现金增长确认经济租。C52-10未取改部分，不据本批改变C52阶段、评级、供需或估值方向；也不增加22家完整验收计数。

## P13第八十五批：VST核电融资与审批节点（2026-10-16）

【事实／承诺与计划·一手】[DOE10月5日公告](https://www.energy.gov/articles/energy-department-announces-42-billion-investment-boost-nuclear-power-and-help-lower)为最高42亿美元有条件贷款，未证明实拨；433MW增容与既有Meta协议范围不重复加总。[NRC计划表](https://www.nrc.gov/facilities-safety/operating-reactors/operating-reactor-licensing/power-uprates/status-of-power-uprate-applications/expected-applications-for-power-uprates)（最后复核2026-09-08）列Perry 1／Beaver Valley 2／Beaver Valley 1／Davis Besse分别计划2029Q3／2030Q3／2031Q3／2032Q3提交增容申请，不能当批准或COD。

【边界】DOE的2026施工安排与NRC未来申请是不同节点；文化资源征询意见期结束不等于获得增容许可。公司A系列优先股股息宣派40百万美元与赎回面额分列，整体银行结算未取得；贷款和计划不改变现有现金/EV。详见[VST补核](../companies/VST.md)及`tasks/results/p13-eighty-fifth-batch-vst.json`。采集2026-10-16，C52具名PPA实收及核心三期仍缺，阶段与准入不变。



## 2026-10-21 Calvert Cliffs：合同、增容与场内方案去重

【2026-10-21来源去重】Calvert Cliffs介绍页重述既有20年协议及拟增190MW、2030—2032上线安排；现有电力继续流入PJM，现场Amazon开发提议已撤回，不等于购电合同取消。本轮不重复计新增签约，不把拟增容当已投运、实际MWh或PPA实收。（来源：https://www.constellationenergy.com/about/locations/calvert-cliffs-clean-energy-center/amazon-and-constellation-agreement-to-add-clean-energy-at-calvert-cliffs.html，2026-10-21访问；原合同已记2026-09-30，介绍页独立发布日期未核实）

【判读】本条只复核既有项目的合同与方案性质，不能将原合同总电力和拟增容重复相加，也不能把购电承诺当作数据中心已验收负荷。缺合同实付、起供净价、调试和客户接受数据仍记未知。对T3仅排除“现场提议撤回即该PPA已取消”的推断，不宣称全库未触发。


## 2026-10-21 ERCOT九月运行补点

【官方运行统计／实绩】[ERCOT九月运行报告](https://www.ercot.com/files/docs/2026/10/16/ERCOT-Monthly-Operational-Overview-September.pdf)第9页列获准送电9456MW，9月非同时月峰合计4132MW，8月为4316MW，差−184MW；该指标是各负荷当月最大值之和，非同步峰值、同批接电兑现率或付费GPU利用率。目录发布10月16日，本轮10月21日读取；原7月版本差130MW仍未解释。

【新增事件／待工程补核】第14页统计9月大负荷穿越事件2次、振荡0次，年度累计分别10/1次。启动C52/C62工程可靠性补核：逐站波形、控制版本、原因、整改和复测未取得；不由次数推断同因故障、全部机房停机或已调度合同柔性。[结构化证据及原PDF哈希](../tasks/results/weekly-2026-10-21-demand-snapshots.json)。

## 2026-10-23 工程原因续核

[工程证据与逐站缺口](../reviews/2026-10-23-priority-research-followthrough.md)：新增10-01 ROS的三个IROL分组、遥测／状态估计口径及尚未启用的限载预案；NOGRR289仍Pending，冷却延期不是已获豁免。9月两次事件仍缺站址、实际控制版本、整改和复测；Dominion匿名站点仅作异地参照，不能归到ERCOT或Childress。模型更新不等于现场整改。

## 2026-10-24 ERCOT逐事件定位与排除匹配

【事实／官方图示补读】[九月运行概览](https://www.ercot.com/files/docs/2026/10/16/ERCOT-Monthly-Operational-Overview-September.pdf)（10-16发布）第13页分别标出2026-09-20损失155MW、09-23损失137MW，均为LCL系列；第14页统计九月两次大负荷穿越事件。新增的是日期与图示损失提取，不是十月新增事故；不能相加为去重站点容量或合同取消量。

【缺口／处置】[本轮逐事件报告](../reviews/2026-10-24-ercot-event-identity-review.md)及[原图归档](../sources/archive/2026-10-24-priority/ercot-overview-page13.png)固定匹配依据。10-22发布的九月运行报告中9月6日／27日频率事件不能替代这两起事件；“无稳定性事件”不能否定另一统计分类。官方ID、站址、POI波形、实际控制版本、根因、整改及同条件复测仍缺，D07-8继续部分。NERC模型要求、NOGRR289提案和异地案例均不证明逐站闭环；不归因到Childress，不改变原窗口或可靠交付量。

## 2026-10-24：EIA九月原表与固定机组接续

【官方初步统计／逐键计算】[EIA目录](https://www.eia.gov/electricity/data/eia860m/index.php)10-23发布九月七表40149条。GREC（165/4，OK）从TS转OP，2026-09投运、铭牌594/夏季净416MW；Orange County三机组仍TS、计划9→10月，Matador六机组仍P、计划2027-09→2028-09。记录修订不直接证明工程责任或可靠供电，未将OP当AI客户接受。原表、47项NG目标变更及缺值处理见[复算数据](../tasks/results/weekly-2026-10-24-eia.json)与[补核说明](../reviews/2026-10-24-scan-source-findings.md)。
