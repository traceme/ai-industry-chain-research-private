# 候选卡点评估：MFC 质量流量控制器（Mass Flow Controller）

日期：2026-10-09。性质：候选评估，不修改台账与全景图；拟登记行见第 5 节。标注规则：【事实】有源；【推断】我们的逻辑；【共识】市场或二级媒体说法。每个数字附（来源：URL，日期）；查不到写「未核实」。本文不含买卖建议。

## 1. 解读说明

- 本文按「半导体设备用质量流量控制器」理解 MFC：装在刻蚀、CVD/ALD、外延等设备气路（气柜 gas panel／集成气路 IGS）上，按设定值精确控制每路工艺气体质量流量的部件。
- 检索核对：中文财经语境 2026 年下半年的「MFC」主题即指质量流量控制器（高凯技术科创板上市、北方华创自研 MFC、星源材质并购压电陶瓷厂）（来源：https://finance.ifeng.com/c/8wPf0xyQkWy，2026-09-14；https://www.cls.cn/detail/2405780，2026-06-22）。未发现本语境下 MFC 指其他事物（硅光「模场转换器 mode field converter」等缩写相同，但与 AI 产业链卡点讨论无关），不另给第二种解读。

## 2. 仓库核对结果

- 【事实】`constraints/`、`map/`、`signals/` 三目录 grep「MFC」「质量流量」「流量控制」「mass flow」：0 命中。
- 【事实】grep「Horiba／堀场／Fujikin／七星华创／北方华创精密／Brooks／Pivotal／Proterial／万业／Compart／华氟」：0 命中。唯一相关命中是「MKS (MKSI)」，出现在 `constraints/_register.md` 第 77 行 C41「PCB 设备与化学品」及 `map/05-互联与网络.md` 第 23 行，属 PCB 化学品（Atotech）暴露，不是 MFC。
- 【事实】网站台账与全景图由 `constraints/_register.md` 解析生成（`site/src/lib/kb.ts` 第 248 行 `parseRegister(files['constraints/_register.md'])`）。MFC 未登记，因此网站台账（/ledger）与全景图均不出现 MFC。
- 结论：MFC 未登记、未入图。04 环节现有 C16 到 C29 中最接近的是 C28「EUV 供应链零部件」与 C18「沉积与刻蚀设备」，但两者均未覆盖气路部件。

## 3. 四问

### 3.1 机制：为什么可能卡

技术壁垒与认证租（技术垄断型机制）：
- 【事实】HORIBA 堀场制作所（6856.T，东证 Prime）将 MFC 定位为「用于沉积与刻蚀工艺，支持高温应用、新材料、超低流量气体与液体的前沿流量控制」，并称逻辑制程「器件结构复杂化带来痕量气体控制需求增加」（来源：https://static.horiba.com/fileadmin/Horiba/Company/Investor_Relations/IR_Library/Presentation_Materials/20260821_PR_en_01_mL3.pdf，2026-08-21，第 16、19 页）。
- 【事实】HORIBA STEC S600 系列（通用型）规格：精度 ±1.0% S.P.（>30% F.S.）、±0.3% F.S.（≤30% F.S.）；重复性 ±0.2% F.S.；响应 ≤1.5 秒（典型 ≤1.0 秒，定义为进入设定值 ±2% F.S.）；标注应用含 LPCVD/PECVD/ALD；支持 EtherCAT/DeviceNet（来源：https://static.horiba.com/fileadmin/Horiba/Products/Semiconductor/Brochures/S600series_2023_V2.pdf，文件日期 2023-08-17，访问 2026-10-09）。
- 【事实】HORIBA 在福知山技术中心取得美国 NIST 基于 ISO/IEC 17025 的气体质量流量校准认可，并建重量法测量系统以提高 MFC 精度（来源：https://static.horiba.com/fileadmin/Horiba/Company/Investor_Relations/IR_Library/Presentation_Materials/20260225_PR_en_01_B5s.pdf，2026-02-25，第 20 页）。校准溯源体系是壁垒的一部分。
- 【事实】MKS（MKS Inc.，MKSI，Nasdaq）热式 MFC 产品族标注「多气体、多量程」「1% 设定点精度」「超快响应」（来源：https://www.mks.com/mam/celum/celum_assets/mks/resources/MassFlowProductFamily-DS.pdf，文件版本 MFC_Family_03/24，访问 2026-10-09）。
- 【共识】国内分析师给出的前道门槛：精度 ±1% F.S. 以内、响应 <0.5 秒、耐腐蚀密封材料、平均无故障时间 10 年以上；压电式 MFC 在刻蚀与 ALD/CVD 中份额上升（来源：https://www.cls.cn/detail/2405780，2026-06-22）。客户认证周期：未核实（无一手来源给出年限）。
- 【事实】Ichor（Ichor Holdings，ICHR，Nasdaq）10-K：气体输送子系统「由若干气路组成，每路由一系列 MFC 控制」；外购件含「过滤器、MFC、调压器、压力传感器、基板与阀」；供应来源「含单一来源与独家来源供应商」；「为复杂部件认证新供应商过程漫长，可能延误生产」（来源：https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm，FY2025 10-K，访问 2026-10-09）。
- 【推断】壁垒来自三层叠加：传感与阀控精度（热式／压差式／压电阀）、对腐蚀性与高温工艺气体的材料与密封、以及设备厂—晶圆厂两级认证与现场校准追溯。单颗价值低、失效代价高，使设备厂几乎不为省钱换供应商，这是认证租而非短缺租。

与先进制程、ALD／刻蚀的关系：
- 【事实】HORIBA：AI 驱动的先进逻辑与 DRAM 投资「正在增加半导体生产设备需求」；NAND「供需紧张正推高 CAPEX」（来源：同上 20260225 第 7 页；20260821_mL3 第 16 页）。HORIBA 对 WFE 的假设：2026 年较 2025 年增长约 25% 到 30%，2028 年较 2026 年增长约 30% 到 40%（基于 TechInsights 2026 年 6 月数据）（来源：20260821_mL3，第 16 页）。
- 【事实】HORIBA 2026 年上半年「面向半导体生产设备厂商的销售因 AI 与数据中心所需先进半导体需求而增长」（来源：https://static.horiba.com/fileadmin/Horiba/Company/Investor_Relations/IR_Library/Presentation_Materials/20260821_PR_en_01_Pc9.pdf，2026-08-21，第 4 页）。
- 【共识】每台刻蚀机标配约 6 颗 MFC，增加气路后 8 到 12 颗；热式约 3,000 元/颗，压差式约 9,000 到 12,000 元/颗（来源：https://m.gelonghui.com/p/6625670，自媒体，无日期；未核实）。单机用量的一手来源：未核实。
- 【推断】MFC 需求 = WFE × 每台设备气路数 × 单价。AI 对 MFC 的拉动是二阶：先进逻辑（GAA 增加 ALD 步骤）、HBM/DRAM 与 NAND 扩产拉高沉积刻蚀设备台数与每台气路数。MFC 本身不是 AI 链一阶约束。

是否存在产能短缺证据：
- 【事实】HORIBA 2026 年 Materials & Semiconductor 分部指引三次上调：销售额 2 月 1,680 亿日元 → 5 月 1,960 亿 → 8 月 2,050 亿日元；营业利润 460 亿 → 580 亿 → 615 亿日元；理由为「近期半导体订单趋势」（来源：20260225 第 9 页；20260821_Pc9 第 6 页）。HORIBA 未披露订单积压与交期。
- 【事实】2026-07-28 熊本 M7.1 地震（最大震度 7）（来源：https://wxtech.weathernews.com/en/news/20260728-02/，2026-07-28）；HORIBA 阿苏工厂（2026 年承担 HORIBA MFC 产量约 60%）自 7 月 31 日恢复含 MFC 的生产，公司称财务影响有限（来源：20260821_Pc9 第 2 页；20260821_mL3 第 17 页）。这是单点供给风险的实证，不是持续短缺。
- 【事实】MKS 10-K：「2025 年全年因全球供应链扰动经历了显著约束」，并因此提高安全库存（来源：https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm，2026-02-24）。该表述指 MKS 自身采购端，不能直接等同于 MFC 供不应求。
- 【事实】2022 年设备交期拉长至 18 到 30 个月时，TrendForce 点名的短缺件是工控芯片与原材料，未点名 MFC（来源：https://www.eetasia.com/material-shortages-impede-semiconductor-equipment-lead-time/，2022-07-04）。
- 【共识】自媒体称 2026 年 MFC 涨价约 6%（来源：https://m.gelonghui.com/p/6625670，无日期）；未核实，不采信。
- 结论【推断】：无 MFC 交期拉长或涨价的一手证据。现状是技术寡头在 WFE 上行周期中的量增，不是产能短缺。

### 3.2 谁拿租

全球格局：
- 【事实】HORIBA 自称全球 MFC 份额约 60%（公司内部调研，2021 年 12 月）（来源：https://www.horiba.com/int/company/news/detail/news/12/2021/horiba-strengthens-mass-flow-controller-production-system-in-china/，2021-12-16）；约 60%（HORIBA 调研，2023 年 12 月）（来源：https://horiba.com/usa/company/news/detail/news/12/2023/20231226-stec，2023-12-26）；MLMAP2028 标注 MFC「全球份额第一」（来源：20260821_mL3 第 19 页）。
- 【共识】QYResearch：2024 年全球半导体用 MFC 市场 9.91 亿美元，2031 年 15.76 亿美元，2025 到 2031 年 CAGR 7.0%；前五家合计约 85%，HORIBA 约 61%；热式占 86%；日本 38%、北美 22%、中国 21%；列名厂商 HORIBA、Fujikin、MKS、Sevenstar（七星）、Hitachi Metals、Pivotal（来源：https://www.dri.co.jp/auto/report/qyr/250901-global-semiconductor-mass-flow-controller.html，2025-09-01）。市场研究口径，仅作参考。
- 【共识】全行业 MFC 市场 2024 年 16.3 亿美元（来源：https://www.marketsandmarkets.com/ResearchInsight/mass-flow-controller-market.asp，访问 2026-10-09）。
- 【事实】MKS 10-K 列出材料输送（含流量与阀）产品竞争者为「Hitachi Ltd.、Horiba Ltd.、Brooks Instrument 与 VAT」（来源：MKS FY2025 10-K，2026-02-24）。

| 公司 | ticker / 市场 | MFC 相关业务占收入比 | 暴露纯度 | 备注 |
|---|---|---|---|---|
| HORIBA 堀场 | 6856.T / 东证 Prime | Materials & Semiconductor 分部 FY2025 销售 1,565 亿日元，占集团 3,330 亿日元的 47%；分部营业利润 445 亿日元，占集团 530 亿日元的 84%（我方据公司数据计算）（来源：20260225 第 4、5 页）。2026 年上半年分部营业利润 301 亿日元，占集团 304 亿日元的 99%（来源：20260821_Pc9 第 4 页）。MFC 在分部内占比未披露 | 中高 | 分部还含化学浓度监测仪、电容压力计、晶圆检测、材料分析。利润口径上已接近纯半导体流控公司。2028 年目标：分部销售 2,620 亿、营业利润 770 亿日元（来源：20260821_mL3 第 12 页） |
| MKS | MKSI / Nasdaq | FY2025 总收入 39.31 亿美元，半导体终端市场 16.96 亿美元占 43%（来源：MKS FY2025 10-K，2026-02-24）；流量产品收入不单独披露 | 低 | 流量只是 Vacuum Solutions 分部内一条产品线；射频电源、真空、光学、PCB 化学品占大头 |
| Fujikin フジキン | 私有（东京／大阪） | 集团合并销售额 2,212 亿日元（2026-03-31），员工 6,742 人，自述「以半导体行业为主力」（来源：https://hrmos.co/pages/fujikin/jobs/06_06_260706_01，访问 2026-10-09）；MFC 占比未核实 | 不可投 | 主业是超高纯阀与集成气路 IGS，MFC 为配套 |
| Brooks Instrument | ITW（Illinois Tool Works）旗下，ITW / NYSE | ITW FY2025 总收入 160.44 亿美元，Test & Measurement and Electronics 分部 28.25 亿美元（来源：https://www.sec.gov/Archives/edgar/data/49826/000004982626000008/itw-20251231.htm，FY2025 10-K，访问 2026-10-09）；Brooks 收入未单独披露 | 极低 | 2012 年 1 月被 ITW 收购（来源：https://en.wikipedia.org/wiki/Brooks_Instrument，页面更新 2026-07-07） |
| Proterial（原日立金属） | 私有（Bain 牵头财团） | 未核实 | 不可投 | 2022-10-25 要约收购完成后退市并更名（来源：https://www.marklines.com/en/news/277915，搜索摘要，未逐字核对） |
| Pivotal Systems | 已退市（原 ASX: PVS） | 未核实 | 不可投 | 2023-11-13 与 OmegaX 签订合并协议，估值约 1,800 万美元，退出 ASX（来源：https://www.marketindex.com.au/asx/pvs/announcements/pivotal-enters-into-merger-agreement-with-omegax-2A1487167，2023-11；页面拒绝抓取，内容来自搜索摘要） |
| Ichor（相邻：气路集成商） | ICHR / Nasdaq | FY2025 收入 9.477 亿美元；Lam 与 AMAT 合计占销售 76%（来源：Ichor FY2025 10-K） | 相邻，非拿租者 | 自研 AFC「用于替代传统流体输送子系统中的 MFC」（来源：同上），是对 MFC 租金的潜在侵蚀者 |

中国替代者：
- 【共识】2024 年中国大陆半导体前道 MFC 国产化率不足 5%（智能制造行业分析师说法，非招股书）（来源：https://www.cls.cn/detail/2405780，2026-06-22）；「Horiba、MKS、Brooks 三家 90% 以上」（来源：https://finance.ifeng.com/c/8wPf0xyQkWy，2026-09-14）。均为二级来源。
- 北方华创（002371.SZ，深交所）：【事实】子公司北京华丞电子有限公司，主营「精密零部件的研发制造及销售」，北方华创持股 71.16%，少数股东 28.84%；2025 年上半年营业收入 838,308,217.31 元（2024 年同期 961,968,588.50 元），净利润 11,911,179.41 元（同期 16,026,252.76 元），期末总资产 3,184,075,544.25 元，净资产 2,171,611,221.93 元（来源：https://static.cninfo.com.cn/finalpage/2025-08-29/1224615664.PDF，2025-08-29，第 130 到 131 页）。【事实】2024-03-25 董事会同意北京电控与员工持股平台对全资子公司北京七星华创流量计有限公司现金增资，北京电控取得不低于 18.84%、员工持股平台不超过 10% 股权（来源：https://static.cninfo.com.cn/finalpage/2024-03-26/1219403933.PDF，2024-03-26）。【推断】18.84% + 10% = 28.84% 与华丞电子少数股东比例完全一致，华丞电子即原七星华创流量计更名；SEMI 会员目录亦载「华丞电子原名北京七星华创流量计有限公司」（来源：https://www.semi.org/en/resources/ecs-directory/beijinghuachengdianziyouxiangongsi，访问 2026-10-09，页面拒绝抓取，内容来自搜索摘要）。【事实】北方华创 2025 年营业收入 3,935,311.24 万元（+30.85%），净利润 552,199.30 万元（-1.77%）（来源：https://paper.cnstock.com/html/2026-04/18/content_2201683.htm，2026-04-18）；MFC 收入未单独披露。【推断】华丞电子半年 8.4 亿元收入含 MFC 之外的精密零部件，且主要内供北方华创整机，不能作为中国 MFC 市场规模或外销份额的证据；2025 年上半年收入同比下降 12.9%（我方计算）与整机收入 +29.51% 背离，需在后续核验中解释。
- 高凯技术（江苏高凯精密流体技术，688835.SS，科创板）：【事实】2026-06-22 上市委通过，2026-08-25 上市，发行价 61.36 元，首日收 235 元（+282.99%），总市值 235 亿元；2026 年上半年收入 3.27 亿元（+35.46%），归母净利润 1.06 亿元（+95.07%）（来源：https://www.cls.cn/detail/2463504，2026-08-25）。【事实】2023 到 2025 年收入 2.26 / 4.23 / 5.11 亿元，归母净利润 2,649.15 万 / 9,976.04 万 / 1.33 亿元，2025 年毛利率 58.54%；流量控制系列收入占比 14.50% / 26.96% / 26.31%，点胶封装系列 46.48%、精密涂胶系列 25.25%（2025 年）；拟募资 15 亿元，其中 10.1 亿元投向高端半导体设备零部件研发及产业化（来源：https://finance.eastmoney.com/a/202605243747444253.html，2026-05-24，引述 2026-05-22 更新的招股书）。【推断】流量控制系列 2025 年收入约 5.11 亿 × 26.31% ≈ 1.34 亿元，且该系列未必全部为半导体 MFC；披露客户为立讯精密、富士康、瑞声、宁德时代、比亚迪、晶科能源（来源：cls 2026-06-22），半导体设备客户未具名。作为 MFC 的 A 股代理，暴露质量低。
- 富创精密（688409.SS，科创板）与 Compart Systems：【事实】浙江镨芯（持有新加坡 Compart Systems 96.56% 的持股平台）2024 年营业收入 87,831.54 万元（2023 年 67,248.29 万元），净利润 10,465.28 万元（2023 年 10,315.85 万元），总资产 402,487.74 万元，净资产 329,357.26 万元；100% 股权整体定价 38 亿元；万业企业以 8.3044983 亿元出让其 21.8539%（来源：https://static.cninfo.com.cn/finalpage/2025-04-01/1222971974.PDF，2025-04-01）。【事实】富创精密牵头的无锡正芯于 2025-05-23 完成镨芯 64.42% 股权交割，对价 24.48 亿元；富创出资 6 亿元持沈阳正芯 27.65%；若竞得国资股权，合计以约 30.7 亿元收购 80.81%（来源：https://static.cninfo.com.cn/finalpage/2025-05-24/1223646336.PDF，2025-05-24）。【事实】Compart 产品含接头、焊接件、气棒与 MFC 组件，2020 年 Platinum Equity 以 3.98 亿美元企业价值出售给万业（来源：https://bdapartners.com/transaction/bda-advises-platinum-equity-on-sale-of-compart-to-shanghai-wanye，2020-12-22）。【推断】Compart 是 MFC 的上游机加工与组装件供应商而非 MFC 品牌商，且不并入富创报表，富创对 MFC 的暴露间接且低。万业企业（已更名先导基电，600641.SS）2025 年起已不再持有镨芯，不是 MFC 载体（来源：https://paper.cnstock.com/html/2026-04/10/content_2198231.htm，2026-04-10）。
- 华氟：未检索到任何与 MFC 相关的公开资料，未核实，不列入。
- 【共识】万讯自控（300112.SZ）2026 年上半年半导体新兴业务收入 1,407.66 万元，MFC 未形成规模收入；星源材质拟以 2.42 亿元收购压电陶瓷厂邦瓷电子 73.48% 切入压电式 MFC 上游（来源：https://finance.ifeng.com/c/8wPf0xyQkWy，2026-09-14）。二级来源，仅作线索。

### 3.3 拿多久

- 供给响应【事实】：HORIBA STEC 京都福知山工厂 2026 年 7 月全面投产，总投资约 170 亿日元，总建筑面积 23,292 平方米，国内 MFC 产能「未来最多提升至约 3 倍」（来源：https://www.horiba.com/int/company/news/detail/news/7/2026/20260702fp/，2026-07；https://horiba.com/usa/company/news/detail/news/12/2023/20231226-stec，2023-12-26）；另追加约 130 亿日元用于福知山自动化扩产，「2030 年起实现最多 3 倍供给能力」；2026 年产量分布：阿苏 60%、京都 30%、福知山 5%、其他 5%（来源：20260821_mL3 第 17 页）。北京工厂 2021 年起扩建，目标 2025 年产能 3 倍、人员 90 → 180 人（来源：HORIBA 2021-12-16 新闻稿）。
- 【推断】在位者扩产节奏（3 倍，分步到 2030 年）明显快于需求假设（WFE 2026 到 2028 年累计约 +30% 到 40%），说明在位者自己也不认为 MFC 会长期短缺；扩产是为锁定份额，不是追赶缺口。产能型「距缓解时间」对 MFC 不适用。
- 技术替代路线【事实／推断】：压差式／压力式 MFC（Fujikin FCS 压力系列、HORIBA 压力式模块）在刻蚀与 ALD 中份额上升（来源：cls 2026-06-22，二级）；Ichor AFC 把限流器集成到下游截止阀以缩小气柜并减少部件（来源：Ichor FY2025 10-K）；集成气路 IGS 与 MFC 小型化（HORIBA DZ-107 宽 10 mm、最大 20 SLM，面向 CVD/ALD 高流量）（来源：https://aei.dempa.net/archives/32647，页面日期 2024-02-05，脚注数据截至 2025-01）。【推断】这些路线都不取消流量控制需求，只在在位者之间或向集成商转移价值；对 HORIBA 的真正风险是设备厂（Lam、AMAT）或其一级集成商（Ichor、UCT）自研内化，以及中国市场被政策性替代。
- 技术垄断型「拿多久」的判断【推断】：HORIBA 份额约 60% 已持续至少 2021 到 2025 年（三次自报），认证租预计可维持 5 年以上；侵蚀来自中国国产化（份额 21% 的市场）与设备厂内化，而非新进入者。

### 3.4 政策

- 美国【事实】：通用 MFC 的出口分类为 EAR99（厂商自报），Alicat MC 系列 MFC 为 EAR99，Schedule B 9032.89.6060（来源：https://www.alicat.com/documentation/export-codes-for-international-orders/，访问 2026-10-09）。2024-12-02 BIS 规则新增 3B993、3B994 等 ECCN 并修订 3B001，法律事务所摘要未提及 MFC、气体输送或阀（来源：https://www.cov.com/en/news-and-insights/insights/2024/12/us-department-of-commerce-strengthens-export-controls-on-advanced-computing-and-semiconductor-manufacturing-items，2024-12-09）。同日 BIS 将 140 家实体列入实体清单（来源：https://www.federalregister.gov/documents/2024/12/05/2024-28267/additions-and-modifications-to-the-entity-list-removals-from-the-validated-end-user-veu-program，2024-12-05），其中含北方华创及其子公司（来源：https://rhg.com/?p=9826，Rhodium 制裁追踪，搜索摘要）。【推断】MFC 本身不受管制，但美产 MFC（MKS、Brooks）向北方华创等实体清单对象供货需许可；日产 HORIBA MFC 不受 EAR 约束（除非含受控美国成分），这解释了为何中国设备厂一面依赖 HORIBA、一面加速内化 MFC。
- 日本【事实】：2023-07-23 起 23 类先进半导体制造设备列入清单管制（来源：https://www.hlc.com/en/publications/japans-new-chip-equipment-export-rules-take-effect，2023-08-17）；清单未逐条核验，公开摘要均未将 MFC 单列；专栏指出受控设备的「专门设计」零部件可能被纳入（来源：https://timewell.jp/en/columns/semiconductor-equipment-industry-export-control，2026-04-24，更新 2026-10-04）。HORIBA 在北京设有 MFC 生产基地（来源：HORIBA 2021-12-16 新闻稿），说明对华供应未被切断。
- 荷兰【事实】：2025-01-15 宣布自 2025-04-01 起扩大对量测与检测设备的管制（来源：https://government.nl/latest/news/2025/01/15/klever-export-controls-on-advanced-semiconductor-manufacturing-equipment-to-be-tightened，2025-01-15）；与 MFC 无关。
- 中国国产替代进度【事实／共识】：国产化率不足 5%（2024 年，二级）；北方华创自有 MFC 子公司（华丞电子）；高凯技术 2026-08-25 上市并把 10.1 亿元募资投向半导体设备零部件（来源见 3.2）；富创精密 2025-05 控股 Compart（来源见 3.2）。首台套目录等官方扶持文件：未核实。
- 结论【推断】：MFC 不是出口管制清单上的物项，政策因素只作为背景（实体清单驱动的中国内化、国产替代主题），符合章程中「政策管制型仅作背景」的处理。

## 4. 类型、阶段、级别建议

- 类型：技术垄断（寡头，认证租）。不是产能短缺：无交期拉长或涨价的一手证据，在位者扩产 3 倍且公开说产量「按半导体市场状况分步扩大」（来源：20260225 第 21 页）。政策型因素仅作背景。
- 假设阶段：S2（2026-10-09）。依据：主题已成形并被定价。HORIBA 2026 年分部指引年内上调两次、2028 年目标上修（来源：20260821_Pc9；20260821_mL3）；A 股 MFC 主题以高凯技术首日 +282.99% 为标志（来源：cls 2026-08-25）。未见「售罄至 20XX 年」类头条与交期证据，不到 S3。技术垄断型可在 S2 到 S3 长期停留，买点逻辑按章程 3.1 为「市场错判持久性」时，而非扩产顶。
- 建议级别：B（建简档）。理由：存在可投市场内的中高纯度载体（HORIBA，日本）；垄断机制清楚；但对 AI 链是二阶暴露（WFE 乘数），且无短缺证据，不足以进入 A 级深研。若后续出现 MFC 交期或涨价一手证据、或 HORIBA 披露 MFC 订单积压，再评估升级。
- 建议登记环节：04 半导体设备与材料，编号 C82。
- 高纯度上市载体：存在。HORIBA（6856.T）按营业利润口径 FY2025 84%、2026 年上半年 99% 来自 Materials & Semiconductor 分部（我方据公司数据计算，来源见 3.2 表）；MFC 在分部内占比未披露，故纯度判为「中高」而非「高」。MKS 低；ITW 极低；A 股代理（高凯、北方华创、富创）暴露质量低。
- 待验证：HORIBA MFC 收入与分部内占比；MFC 交期与价格的一手数据（设备厂或气路集成商披露）；华丞电子收入下降原因与外销比例；高凯半导体 MFC 实际收入与设备厂客户；Lam/AMAT 自研或内化流控部件的进度。

## 5. 拟登记行

照 `constraints/_register.md`「04 半导体设备与材料」表格式，追加一行：

| C82 | 质量流量控制器 MFC（刻蚀、沉积设备气路核心部件） | 技术垄断（寡头，认证租；无短缺证据） | S2 | HORIBA 堀场 (6856.T)；MKS (MKSI)；Fujikin（私有）；Brooks Instrument（ITW 旗下）；Proterial（私有）；中国替代 北方华创华丞电子（002371.SZ 子公司）、高凯技术 (688835.SS)、富创精密/Compart (688409.SS) | B |

登记后需同步：统计段 B 级计数 27 → 28、合计 81 → 82；`map/04-半导体设备与材料.md` 子环节清单增加「气体输送与质量流量控制」一行并在「卡点在哪」加 C82 一条；网站重建后自动出现。本文不执行这些修改。

## 6. 来源清单

一手（公司 IR、监管文件）：
1. HORIBA FY2025 业绩说明资料：https://static.horiba.com/fileadmin/Horiba/Company/Investor_Relations/IR_Library/Presentation_Materials/20260225_PR_en_01_B5s.pdf（2026-02-25）
2. HORIBA 2026 年第二季度业绩说明资料：https://static.horiba.com/fileadmin/Horiba/Company/Investor_Relations/IR_Library/Presentation_Materials/20260821_PR_en_01_Pc9.pdf（2026-08-21）
3. HORIBA MLMAP2028 更新：https://static.horiba.com/fileadmin/Horiba/Company/Investor_Relations/IR_Library/Presentation_Materials/20260821_PR_en_01_mL3.pdf（2026-08-21）
4. HORIBA STEC 福知山工厂全面投产：https://www.horiba.com/int/company/news/detail/news/7/2026/20260702fp/（2026-07）
5. HORIBA STEC 福知山新工厂公告：https://horiba.com/usa/company/news/detail/news/12/2023/20231226-stec（2023-12-26）
6. HORIBA 北京 MFC 产能扩充：https://www.horiba.com/int/company/news/detail/news/12/2021/horiba-strengthens-mass-flow-controller-production-system-in-china/（2021-12-16）
7. HORIBA STEC S600 系列手册：https://static.horiba.com/fileadmin/Horiba/Products/Semiconductor/Brochures/S600series_2023_V2.pdf（2023-08-17）
8. MKS FY2025 10-K：https://www.sec.gov/Archives/edgar/data/1049502/000119312526066820/mksi-20251231.htm（2026-02-24）
9. MKS MFC 产品族资料：https://www.mks.com/mam/celum/celum_assets/mks/resources/MassFlowProductFamily-DS.pdf（2024-03）
10. ITW FY2025 10-K：https://www.sec.gov/Archives/edgar/data/49826/000004982626000008/itw-20251231.htm（访问 2026-10-09）
11. Ichor FY2025 10-K：https://www.sec.gov/Archives/edgar/data/1652535/000165253526000012/ichr-20251226.htm（访问 2026-10-09）
12. 北方华创 2025 年半年度报告：https://static.cninfo.com.cn/finalpage/2025-08-29/1224615664.PDF（2025-08-29）
13. 北方华创第八届董事会第九次会议决议（七星流量计增资）：https://static.cninfo.com.cn/finalpage/2024-03-26/1219403933.PDF（2024-03-26）
14. 北方华创 2025 年年度报告摘要（上海证券报）：https://paper.cnstock.com/html/2026-04/18/content_2201683.htm（2026-04-18）
15. 万业企业关于出售参股公司股权的公告（临 2025-015）：https://static.cninfo.com.cn/finalpage/2025-04-01/1222971974.PDF（2025-04-01）
16. 富创精密收购浙江镨芯阶段性进展公告：https://static.cninfo.com.cn/finalpage/2025-05-24/1223646336.PDF（2025-05-24）
17. 先导基电（原万业企业）2025 年年度报告摘要：https://paper.cnstock.com/html/2026-04/10/content_2198231.htm（2026-04-10）
18. 美国联邦公报：实体清单增补（2024-28267）：https://www.federalregister.gov/documents/2024/12/05/2024-28267/additions-and-modifications-to-the-entity-list-removals-from-the-validated-end-user-veu-program（2024-12-05）
19. 荷兰政府新闻稿：https://government.nl/latest/news/2025/01/15/klever-export-controls-on-advanced-semiconductor-manufacturing-equipment-to-be-tightened（2025-01-15）
20. Alicat 出口分类页：https://www.alicat.com/documentation/export-codes-for-international-orders/（访问 2026-10-09）

二级（行业机构、法律事务所、财经媒体、交易顾问；仅作线索或背景）：
21. 财联社／科创板日报 高凯技术上市委通过：https://www.cls.cn/detail/2405780（2026-06-22）
22. 财联社 高凯技术上市首日：https://www.cls.cn/detail/2463504（2026-08-25）
23. 东方财富 高凯技术招股书更新：https://finance.eastmoney.com/a/202605243747444253.html（2026-05-24）
24. 凤凰网财经 MFC 国产化：https://finance.ifeng.com/c/8wPf0xyQkWy（2026-09-14）
25. 格隆汇自媒体 MFC 梳理（未核实）：https://m.gelonghui.com/p/6625670（无日期）
26. QYResearch 半导体 MFC 市场（dri.co.jp 转载）：https://www.dri.co.jp/auto/report/qyr/250901-global-semiconductor-mass-flow-controller.html（2025-09-01）
27. MarketsandMarkets MFC 市场：https://www.marketsandmarkets.com/ResearchInsight/mass-flow-controller-market.asp（访问 2026-10-09）
28. Covington 对 2024-12 BIS 规则的摘要：https://www.cov.com/en/news-and-insights/insights/2024/12/us-department-of-commerce-strengthens-export-controls-on-advanced-computing-and-semiconductor-manufacturing-items（2024-12-09）
29. Hogan Lovells 日本设备出口管制：https://www.hlc.com/en/publications/japans-new-chip-equipment-export-rules-take-effect（2023-08-17）
30. Timewell 日本出口管制专栏：https://timewell.jp/en/columns/semiconductor-equipment-industry-export-control（2026-04-24，更新 2026-10-04）
31. Rhodium 制裁追踪（北方华创入实体清单）：https://rhg.com/?p=9826（搜索摘要）
32. EE Times Asia／TrendForce 设备交期：https://www.eetasia.com/material-shortages-impede-semiconductor-equipment-lead-time/（2022-07-04）
33. Weathernews 熊本地震：https://wxtech.weathernews.com/en/news/20260728-02/（2026-07-28）
34. 电波新闻 HORIBA STEC DZ-107 报道：https://aei.dempa.net/archives/32647（页面日期 2024-02-05，脚注数据截至 2025-01）
35. BDA Partners Compart 交易：https://bdapartners.com/transaction/bda-advises-platinum-equity-on-sale-of-compart-to-shanghai-wanye（2020-12-22）
36. Fujikin 招聘页公司数据：https://hrmos.co/pages/fujikin/jobs/06_06_260706_01（访问 2026-10-09）
37. Wikipedia Brooks Instrument：https://en.wikipedia.org/wiki/Brooks_Instrument（页面更新 2026-07-07）
38. MarketIndex Pivotal/OmegaX 公告：https://www.marketindex.com.au/asx/pvs/announcements/pivotal-enters-into-merger-agreement-with-omegax-2A1487167（2023-11；页面拒绝抓取）
39. MarkLines 日立金属要约收购完成：https://www.marklines.com/en/news/277915（2022-10；搜索摘要）
40. SEMI 会员目录 华丞电子：https://www.semi.org/en/resources/ecs-directory/beijinghuachengdianziyouxiangongsi（访问 2026-10-09；页面拒绝抓取）

变更日志：
- 2026-10-09：建立候选评估；仓库核对无登记；建议作为 C82 以 B 级登记到 04 环节。未修改其他文件。
