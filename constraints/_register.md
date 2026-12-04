# 约束台账索引（Register）

2026-10-10：C32 按档案 R4 阶段变更对齐。

更新：2026-10-09。2026-10-09 口径一致修正：逐行核对优先级与统计，卡点行保持不变；类型沿用已获同意的重分类记录。状态：Phase 1 初稿。2026-10-09 修正 C16 光源归属（map-1 审核发现）；C09 Hanwha 母公司、C40 台燿代码据档案核验修正；C43 经委托人同意改类型为技术升级并降为 B 级（已有 A 级档案保留）；2026-10-09 据子代理评估新增 C82 MFC（见 reviews/2026-10-09-candidate-MFC.md）。阶段标注全部为假设；ticker 初稿未核验，本次代码回填及核验范围见文末记录。

2026-10-10 更新：阶段列按档案顶部「阶段」字段对齐（档案为准），本次只回填登记表，不改档案；对齐 ID：C03、C05、C09、C12、C13、C19、C25、C31、C33、C38、C39、C40、C45。C65 按 Phase 4 决定记录升为 A；C66 对象属性去【假设】，明确合同条件、提款与收费兑现观察。C01、C11、C68 的「S2 长期停留」与 C10、C22 的「待定」保持原值。

2026-10-09 追加三列，解析器只读前 6 列，新列供网站与审核使用。对象属性保留主属性，次属性以「+次：…」简写；无档案条目的属性映射标【假设】，不明确者待评估；档案字段缺失写待回填。取值规整以 * 标记，本次被规整的 ID：无。

2026-10-10 审计更新：据 reviews/2026-10-10-panorama-audit.md 与 审核决定，新增 C83 近线 HDD（B）；C29、C53 升 B；C67、C76 降 D；C04 拿租者补上市信息。阶段列与其余行不变。

2026-10-10 B1 更新：回填拿租者代码并核对统一 23 条无档案条目的语法，来源见文末；第 10 列「子行与观察」登记不编号的子行、具名气种行、材料层索引、候选观察，每条 ≤40 字并链接 reviews/ 处置文件（如[候选处置](../reviews/2026-10-10-semiconstocks-candidates.md)），本次全部留空。「网站解析器只读前 6 列」为原设计说明；当前实现另读第 7–9 列状态，第 10 列不参与解析。

2026-10-10 R5 更新：按候选处置补 C23 气种、C14 设备／材料、C49 边界观察索引；C80 增 VPG 候选；02 层新增 C84 传统存储 C 级登记项（不建档，S3 为假设）。第 10 列用分号分开的短链接，每条不超过 40 字；其状态只限所写子规格，不改父项阶段与供需。独立指直接原始披露而非转载，不表示公司主张已获外部独立验证；来源与核验边界见文末 R5 说明。

优先级定义：
- A：Phase 1 建完整档案（templates/constraint.md 全字段，关键数字联网核验）。
- B：Phase 1 建简档（机制、拿租者、领先指标、假设阶段；不做深度核验）。
- C：仅登记，季度复盘时评估是否升级。
- D：需求侧指标或背景，不立档，纳入 signals/ 跟踪。

阶段：S0 潜伏 / S1 显现 / S2 确认 / S3 共识顶 / S4 供给响应 / S5 解除。见 RESEARCH-CHARTER.md 第 3.1 节。

## 01 算力芯片

| ID | 卡点 | 类型 | 假设阶段 | 主要拿租者 | 优先级 | 对象属性 | 供需状态 | 优势状态 | 子行与观察 |
|---|---|---|---|---|---|---|---|---|---|
| C01 | GPU 与 CUDA 生态 | 技术垄断 | S2 长期停留 | NVIDIA (NVDA, US)；挑战者 AMD (AMD, US) | A | 技术-生态收费权 +次：物理短缺 | 局部紧张 | 稳定 |  |
| C02 | 定制 ASIC 设计服务与 IP 整合 | 技术寡头 | S2 | Broadcom (AVGO, US)、Marvell (MRVL, US)、世芯 Alchip (3661.TW)、创意 GUC (3443.TW)、MediaTek (2454.TW) | A | 技术-生态收费权 | 未证实 | 稳定 |  |
| C03 | 服务器 CPU | 产能短缺 | S2 | Intel (INTC, US)、AMD (AMD, US)；Arm 阵营 NVIDIA Grace (NVDA, Nasdaq)（NVIDIA 载体）、AWS Graviton (AMZN, Nasdaq)（Amazon 载体） | A | 物理短缺 | 局部紧张 | 稳定 |  |
| C04 | 推理专用芯片 | 技术路线 | S0 | Groq（私有）、Cerebras (CBRS, US)（2026-10-10 审计核验已上市） | C | 新路线观察【假设】 | 未证实 | 未评估 |  |

## 02 存储

| ID | 卡点 | 类型 | 假设阶段 | 主要拿租者 | 优先级 | 对象属性 | 供需状态 | 优势状态 | 子行与观察 |
|---|---|---|---|---|---|---|---|---|---|
| C05 | HBM | 产能短缺，寡头 | S2（后段） | SK Hynix (000660.KS)、Samsung (005930.KS)、Micron (MU, US) | A | 物理短缺 | 局部紧张 | 被侵蚀 |  |
| C06 | 通用 DRAM 周期 | 产能短缺 | S3 | SK Hynix (000660.KS, KOSPI)、Samsung (005930.KS, KOSPI)、Micron (MU, Nasdaq) | A | 物理短缺 | 局部紧张 | 稳定 |  |
| C07 | NAND 与企业级 SSD | 产能短缺 | S2 | Samsung (005930.KS, KOSPI)、SK Hynix/Solidigm (000660.KS, KOSPI)（SK Hynix 载体）、Kioxia (285A.T)、Micron (MU, Nasdaq)、SanDisk (SNDK, US) | B | 物理短缺 +次：技术-生态收费权 | 未证实 | 验证中 |  |
| C08 | 存储接口与配套芯片 | 技术寡头 | S2 | 澜起 Montage (688008.SS)、Rambus (RMBS, US)、聚辰 (688123.SS) | B | 技术-生态收费权 | 未证实 | 验证中 |  |
| C09 | HBM 制造设备：TC bonder、混合键合、压缩成型 | 寡头 | S3 | Hanmi Semiconductor (042700.KS)、Hanwha Semitech (母公司 Hanwha Vision 489790.KS)、ASMPT (0522.HK)、BESI (BESI.AS)、Towa (6315.T) | A | 技术-生态收费权 +次：新路线观察 | 未证实 | 被侵蚀 |  |
| C10 | HBM 材料：MR-MUF 环氧塑封料、NCF 膜、底填 | 寡头 | 待定 | Namics（私有）、Resonac (4004.T)、Nagase (8012.T) | B | 技术-生态收费权 | 未证实 | 验证中 |  |
| C83 | 近线 HDD 合格容量与长约交付 | 寡头，局部容量配给 | S2（假设） | Seagate (STX, US)、Western Digital (WDC, US)；东芝（私有）（无直接上市载体） | B | 物理短缺 +次：技术-生态收费权 | 局部紧张 | 验证中 |  |
| C84 | 传统存储（DDR2／DDR3、SLC NAND、NOR）产能迁移挤出 | 产能短缺 | S3（假设） | 华邦 (2344.TW, TWSE)、南亚科 (2408.TW, TWSE)、晶豪科 (3006.TW, TWSE)、旺宏 (2337.TW, TWSE)；兆易创新 (603986.SS, 上交所) | C | 物理短缺 | 普遍紧张（利基 DRAM 与 NOR，2026Q2–Q3，TrendForce 为预测） | 验证中 | [传统存储观察，见 §1.12；台股暂不交易](../reviews/2026-10-10-semiconstocks-candidates.md#112-传统存储产能迁移挤出) |

## 03 先进制程与封装

| ID | 卡点 | 类型 | 假设阶段 | 主要拿租者 | 优先级 | 对象属性 | 供需状态 | 优势状态 | 子行与观察 |
|---|---|---|---|---|---|---|---|---|---|
| C11 | 先进制程 N3 与 N2 代工 | 技术垄断 | S2 长期停留 | TSMC (2330.TW / TSM)；挑战者 Samsung (005930.KS, KOSPI)、Intel 18A (INTC, Nasdaq)（Intel 载体） | A | 技术-生态收费权 | 未证实 | 稳定 |  |
| C12 | CoWoS 与 SoIC 先进封装产能 | 产能短缺 | S3 | TSMC (TSM, NYSE)；溢出 ASE/SPIL (3711.TW / ASX)、Amkor (AMKR, US) | A | 物理短缺 +次：技术-生态收费权 | 局部紧张 | 验证中 |  |
| C13 | ABF 封装基板 | 产能短缺 | S3 | Ibiden (4062.T)、欣兴 Unimicron (3037.TW)、Shinko（私有）、景硕 Kinsus (3189.TW)、南电 (8046.TW)、AT&S (ATS.VI) | A | 物理短缺 +次：技术-生态收费权 | 局部紧张 | 增强 |  |
| C14 | 玻璃基板与面板级封装 | 技术替代路线 | S0 | Intel (INTC, Nasdaq)、Absolics/SKC (011790.KS, KOSPI)、Samsung Electro-Mechanics (009150.KS, KOSPI) | C | 新路线观察【假设】 | 未证实 | 未评估 | [设备层 LPKF LPK.DE（观察）](../reviews/2026-10-10-semiconstocks-candidates.md#111-玻璃基板-tgv-激光设备lpkf)；[设备层 Philoptics 161580.KQ（观察）](../reviews/2026-10-10-semiconstocks-candidates.md#111-玻璃基板-tgv-激光设备lpkf)；[材料层 Corning GLW（低纯度，未核实）](../reviews/2026-10-10-semiconstocks-candidates.md#2-缺失标的核验7-项)；[材料层 GlaSSEM（未上市；玻璃芯新路线观察）](../reviews/2026-10-10-semiconstocks-candidates.md#3-批评者指出并纳入任务的缺口) |
| C15 | 光罩与 EUV 空白掩膜 | 寡头 | 待定 | Hoya (7741.T, 东京)、AGC (5201.T, 东京)、Toppan (7911.T, 东京)、DNP (7912.T, 东京) | C | 技术-生态收费权【假设】 | 未证实 | 未评估 |  |

## 04 半导体设备与材料

| ID | 卡点 | 类型 | 假设阶段 | 主要拿租者 | 优先级 | 对象属性 | 供需状态 | 优势状态 | 子行与观察 |
|---|---|---|---|---|---|---|---|---|---|
| C16 | EUV 与 High-NA 光刻 | 技术垄断 | S2 | ASML (ASML.AS / ASML)；光学 Zeiss（私有）；EUV 光源 Cymer (ASML, Nasdaq)（ASML 子公司，母公司载体）；驱动激光 Trumpf（私有）。Gigaphoton (Komatsu 6301.T) 为 DUV 光源，不是 EUV 主供 | A | 技术-生态收费权 +次：物理短缺 | 局部紧张 | 稳定 |  |
| C17 | EUV 掩膜检测与计量 | 技术垄断 | S2 | Lasertec (6920.T)、KLA (KLAC, US) | A | 技术-生态收费权 | 未证实 | 稳定 |  |
| C18 | 沉积与刻蚀设备（存储扩产受益） | 寡头 | S1 到 S2 | AMAT (AMAT, Nasdaq)、Lam (LRCX, US)、TEL (8035.T)、Kokusai (6525.T) | B | 技术-生态收费权 | 未证实 | 验证中 |  |
| C19 | 测试：测试机、探针卡、测试座、老化 | 寡头 | S3 | Advantest (6857.T)、Teradyne (TER, US)、FormFactor (FORM)、Technoprobe (TPRO.MI)、MJC (6871.T)、LEENO (058470.KQ)、ISC (095340.KQ)、Aehr (AEHR) | A | 技术-生态收费权 +次：物理短缺 | 局部紧张 | 稳定 |  |
| C20 | 先进封装设备：切割研磨、键合、检测 | 寡头 | S2 | Disco (6146.T)、BESI (BESI.AS)、ASMPT (0522.HK, 港交所)、EV Group（私有）、SUSS (SMHN.DE)、Camtek (CAMT)、Onto (ONTO) | A | 技术-生态收费权 +次：新路线观察 | 未证实 | 稳定 |  |
| C21 | 硅片 | 寡头 | S1 | Shin-Etsu (4063.T)、SUMCO (3436.T)、GlobalWafers (6488.TWO)、Siltronic (WAF.DE) | B | 技术-生态收费权 | 未证实 | 验证中 |  |
| C22 | 光刻胶与 EUV 胶 | 寡头 | 待定 | JSR（私有）、TOK (4186.T)、Shin-Etsu (4063.T, 东京)、Fujifilm (4901.T) | B | 技术-生态收费权 | 未证实 | 验证中 |  |
| C23 | 特种气体 | 寡头 | 待定 | Air Liquide (AI.PA, Euronext)、Linde (LIN, US)、Nippon Sanso (4091.T, 东京) | C | 技术-生态收费权【假设】 | 未证实 | 未评估 | [WF6 气种行：局部紧张（6N）](../reviews/2026-10-10-semiconstocks-candidates.md#19-wf6-六氟化钨)；[东亚非中国客户，2026Q2–Q3](../reviews/2026-10-10-semiconstocks-candidates.md#19-wf6-六氟化钨)；[后成 093370.KS、関東電化 4047.T](../reviews/2026-10-10-semiconstocks-candidates.md#19-wf6-六氟化钨)；[セントラル硝子 4044.T、中船特气 688146.SS](../reviews/2026-10-10-semiconstocks-candidates.md#19-wf6-六氟化钨) |
| C24 | ABF 树脂 | 技术垄断（档案核验：无短缺证据，纯认证租） | S2 | 味之素 Ajinomoto (2802.T) | A | 技术-生态收费权 | 未证实 | 稳定 |  |
| C25 | T-glass 低介电玻纤布 | 技术垄断 | S3 | 日东纺 Nittobo (3110.T)；追赶者 台玻 (1802.TW)、宏和科技 (603256.SS) | A | 技术-生态收费权 +次：物理短缺 | 局部紧张 | 稳定 |  |
| C26 | 高端 CCL 树脂与低 Dk 填料 | 寡头 | S1 | SABIC (2010.SR)、Asahi Kasei (3407.T)、Denka (4061.T)、联瑞新材 (688300.SS) | B | 技术-生态收费权 | 未证实 | 验证中 |  |
| C27 | 高纯石英与石英坩埚 | 寡头 | 待定 | Sibelco（私有）、Quartz Corp（私有） | C | 技术-生态收费权【假设】 | 未证实 | 未评估 |  |
| C28 | EUV 供应链零部件 | 寡头 | S1 | VAT Group (VACN.SW)（直接应用候选，EUV纯度待拆） | B | 技术-生态收费权 | 未证实 | 验证中 | 2026-10-24：Comet／ASM仅作相邻观察，见[C28](C28-euv-supply-chain-parts.md)；不计直接候选 |
| C29 | CMP 耗材 | 寡头 | S2（假设） | Entegris (ENTG)、Fujimi (5384.T)、Resonac (4004.T, 东京) | B | 技术-生态收费权 | 未证实 | 验证中 |  |
| C82 | 质量流量控制器 MFC（刻蚀、沉积设备气路核心部件） | 技术垄断（寡头认证租；2026-10 评估无短缺证据） | S2 | HORIBA 堀场 (6856.T)、MKS (MKSI)、Fujikin（私有）、Brooks Instrument (ITW, NYSE)（ITW 旗下，母公司载体）、Proterial（私有）；中国替代 北方华创华丞电子 (002371.SZ 子公司)、高凯技术 (688835.SS)、富创精密/Compart (688409.SS) | B | 技术-生态收费权 | 未证实 | 验证中 |  |

## 05 互联与网络

| ID | 卡点 | 类型 | 假设阶段 | 主要拿租者 | 优先级 | 对象属性 | 供需状态 | 优势状态 | 子行与观察 |
|---|---|---|---|---|---|---|---|---|---|
| C30 | 高速光模块 800G 与 1.6T | 产能短缺 | S3 | 中际旭创 (300308.SZ)、新易盛 (300502.SZ)、Coherent (COHR)、Fabrinet (FN)、光迅 (002281.SZ)、华工 (000988.SZ) | A | 物理短缺 | 局部紧张 | 验证中 |  |
| C31 | 光芯片：EML、CW 激光器、InP 衬底 | 产能短缺，寡头 | S3 | Lumentum (LITE)、Coherent (COHR, NYSE)、Broadcom (AVGO, Nasdaq)、Mitsubishi Electric (6503.T)、Sumitomo Electric (5802.T)、源杰 (688498.SS) | A | 物理短缺 | 局部紧张 | 验证中 |  |
| C32 | 硅光与薄膜铌酸锂 | 技术路线 | S3（假设） | Tower (TSEM)、GlobalFoundries (GFS)、HyperLight（私有） | B | 技术-生态收费权 +次：物理短缺（候选）、新路线观察（TFLN） | 局部紧张 | 验证中 | 2026-10-24：阶段复审后仍未确认S3；已补独立观点及扩供，正常化估值待证 |
| C33 | CPO 共封装光学 | 替代路线，解除 C30 的机制 | S2 | NVIDIA (NVDA, Nasdaq)、Broadcom (AVGO, Nasdaq)、TSMC COUPE (TSM, NYSE)（TSMC 载体）、Fabrinet (FN, NYSE)、Corning (GLW)、Fujikura (5803.T, 东京)、天孚 (300394.SZ) | A | 新路线观察 | 未证实 | 验证中 |  |
| C34 | 光模块 DSP | 寡头 | S2 | Marvell (MRVL, Nasdaq)、Broadcom (AVGO, Nasdaq)、Credo (CRDO) | B | 技术-生态收费权 | 未证实 | 验证中 |  |
| C35 | 以太网交换芯片与 Scale-up 互联 | 技术寡头 | S2 | Broadcom (AVGO, Nasdaq)、NVIDIA (NVDA, Nasdaq)、Marvell (MRVL, Nasdaq)；整机 Arista (ANET)、Celestica (CLS)、智邦 Accton (2345.TW) | A | 技术-生态收费权 +次：物理短缺 | 局部紧张 | 稳定 |  |
| C36 | AEC 有源铜缆与 Retimer | 寡头 | S2 | Credo (CRDO, Nasdaq)、Astera Labs (ALAB)、Marvell (MRVL, Nasdaq) | B | 技术-生态收费权 | 未证实 | 验证中 |  |
| C37 | 高速连接器与铜缆 | 寡头 | S2 | Amphenol (APH)、TE (TEL)、立讯 (002475.SZ)、兆龙 (300913.SZ) | B | 技术-生态收费权 | 未证实 | 验证中 | 2026-10-24：阶段复审后仍未确认S2；具名合作已补，同规格合格采购与净价待证 |
| C38 | 数据中心光纤、光缆、MPO 连接 | 产能短缺 | S3 | Corning (GLW, NYSE)、Fujikura (5803.T)、Furukawa (5801.T)、Sumitomo Electric (5802.T, 东京)、Prysmian (PRY.MI)、长飞 (601869.SS) | A | 物理短缺 | 局部紧张 | 稳定 |  |
| C39 | 高端 PCB（高层数、HDI、背板） | 产能短缺 | S3 | 沪电 (002463.SZ)、胜宏 (300476.SZ)、深南 (002916.SZ)、金像电 (2368.TW)、健鼎 (3044.TW)、臻鼎 (4958.TW)、Isu Petasys (007660.KS)、TTM (TTMI) | A | 物理短缺 | 局部紧张 | 增强 |  |
| C40 | 高端 CCL（M8、M9 级） | 产能短缺，寡头 | S3 | 台光电 (2383.TW)、生益 (600183.SS)、联茂 (6213.TW)、台燿 (6274.TWO, 柜买)、Panasonic (6752.T)、Doosan (000150.KS) | A | 技术-生态收费权 | 未证实 | 验证中 |  |
| C41 | PCB 设备与化学品 | 寡头 | 待定 | 大族数控 (301200.SZ, 深交所)、芯碁微装 (688630.SS, 上交所)、KLA/Orbotech (KLAC, Nasdaq)（KLA 载体）、MKS (MKSI, US) | C | 技术-生态收费权【假设】 | 未证实 | 未评估 |  |

## 06 服务器与整机

| ID | 卡点 | 类型 | 假设阶段 | 主要拿租者 | 优先级 | 对象属性 | 供需状态 | 优势状态 | 子行与观察 |
|---|---|---|---|---|---|---|---|---|---|
| C42 | AI 服务器与机柜 ODM | 低壁垒，需求指标 | 不适用 | 工业富联 (601138.SS, 上交所)、鸿海 (2317.TW)、广达 (2382.TW)、纬颖 (6669.TW)、纬创 (3231.TW)、SMCI (SMCI, Nasdaq)、Dell (DELL, NYSE) | D | 需求或金融约束【假设】 | 未证实 | 未评估 |  |
| C43 | 机架电源与 48V 到 800V 直流架构 | 技术升级（2026-10-09 重分类：档案核验 AEIS 称产能不受限，非短缺） | S2 | 台达 (2308.TW)、光宝 (2301.TW)、麦格米特 (002851.SZ)、Advanced Energy (AEIS)、Vicor (VICR) | B | 新路线观察 +次：技术-生态收费权 | 未证实 | 验证中 |  |
| C44 | 功率半导体（GaN、SiC、电源级） | 寡头 | S1 | Infineon (IFX.DE)、MPS (MPWR)、Navitas (NVTS)、onsemi (ON)、STM (STM, NYSE)、Renesas (6723.T) | B | 技术-生态收费权 | 未证实 | 验证中 |  |
| C45 | MLCC 高容值 | 寡头 | S2 | Murata (6981.T)、Samsung Electro-Mechanics (009150.KS, KOSPI)、TDK (6762.T)、Taiyo Yuden (6976.T)、国巨 (2327.TW) | A | 物理短缺 | 局部紧张 | 验证中 |  |
| C46 | BMC 管理芯片 | 技术垄断 | S2 | 信骅 Aspeed (5274.TWO) | B | 技术-生态收费权 | 未证实 | 验证中 |  |
| C47 | PCIe Switch 与 Retimer | 寡头 | 待定 | Broadcom (AVGO, Nasdaq)、Astera (ALAB, Nasdaq)、Microchip (MCHP, US)、澜起 (688008.SS, 上交所) | C | 技术-生态收费权【假设】 | 未证实 | 未评估 |  |

## 07 电力

| ID | 卡点 | 类型 | 假设阶段 | 主要拿租者 | 优先级 | 对象属性 | 供需状态 | 优势状态 | 子行与观察 |
|---|---|---|---|---|---|---|---|---|---|
| C48 | 重型燃气轮机 | 产能短缺，寡头 | S2 | GE Vernova (GEV)、Siemens Energy (ENR.DE)、三菱重工 (7011.T)；中小型 Caterpillar Solar Turbines (CAT)、Baker Hughes (BKR) | A | 物理短缺 | 局部紧张 | 增强 |  |
| C49 | 大型电力变压器 | 产能短缺 | S2 | Hitachi Energy (6501.T)、Siemens Energy (ENR.DE, Xetra)、GE Vernova (GEV, NYSE)、Eaton (ETN)、Schneider (SU.PA)、ABB (ABBN.SW)、HD Hyundai Electric (267260.KS)、Hyosung Heavy (298040.KS)、LS Electric (010120.KS)、特变 (600089.SS)、金盘 (688676.SS) | A | 物理短缺 | 局部紧张 | 稳定 | [配电级干式变压器：观察，不建档，见 §1.14](../reviews/2026-10-10-semiconstocks-candidates.md#114-配电级干式中低压变压器) |
| C50 | 取向硅钢 GOES（变压器上游二阶） | 寡头，政策敏感 | S1 | 宝钢 (600019.SS)、Nippon Steel (5401.T)、POSCO (005490.KS)、Cleveland-Cliffs (CLF) | B | 物理短缺 | 未证实 | 验证中 |  |
| C51 | 中压开关与配电设备 | 产能短缺 | S2 | Eaton (ETN, NYSE)、Schneider (SU.PA, Euronext)、ABB (ABBN.SW, SIX)、Siemens (SIE.DE, Xetra)、Powell (POWL)、Hubbell (HUBB)、Legrand (LR.PA)、nVent (NVT) | B | 物理短缺 | 未证实 | 验证中 |  |
| C52 | 现成电力与并网容量：独立发电商、核电 PPA | 结构性 | S2 | Vistra (VST)、Constellation (CEG)、Talen (TLN)、NRG (NRG)、PSEG (PEG)；SMR NuScale (SMR)、Oklo (OKLO)；燃料电池 Bloom (BE) | A | 区域交付权 +次：物理短缺 | 局部紧张 | 稳定 |  |
| C53 | 核燃料与浓缩 | 二阶，长周期 | S1 | Cameco (CCJ)、Centrus (LEU)、Urenco（私有） | B | 技术-生态收费权 +次：物理短缺【假设】 | 未证实 | 验证中 |  |
| C54 | 电力电缆与铜 | 结构性 | S2 | Prysmian (PRY.MI, Euronext)、Nexans (NEX.PA)、Southwire（私有）；铜 Freeport (FCX) | B | 物理短缺 | 局部紧张 | 验证中 |  |
| C55 | HVDC 与特高压输电设备 | 寡头 | S2 | Siemens Energy (ENR.DE, Xetra)、Hitachi Energy (6501.T, 东京)（Hitachi 母公司载体）、GE Vernova (GEV, NYSE)、国电南瑞 (600406.SS)、许继 (000400.SZ)、中国西电 (601179.SS) | B | 技术-生态收费权 | 未证实 | 验证中 |  |
| C56 | 中国输变电设备出口 | 产能短缺受益 | S2 | 特变 (600089.SS, 上交所)、思源 (002028.SZ)、金盘 (688676.SS, 上交所)、华明装备 (002270.SZ)、伊戈尔 (002922.SZ) | B | 区域交付权 | 未证实 | 验证中 |  |

观察议题（2026-10-10，不编号）：大负荷互联协议与接入权、燃机租赁与临时电站、Bloom 现场燃料电池；跟踪见 signals/_regional-power.md 与 reviews/2026-10-09-candidate-regional-power.md。

## 08 散热与数据中心基础设施

| ID | 卡点 | 类型 | 假设阶段 | 主要拿租者 | 优先级 | 对象属性 | 供需状态 | 优势状态 | 子行与观察 |
|---|---|---|---|---|---|---|---|---|---|
| C57 | 液冷：CDU、冷板、快接头、冷却液 | 产能短缺 | S2 | Vertiv (VRT)、CoolIT（私有）、Boyd（私有）、Schneider/Motivair (SU.PA, Euronext)（Schneider 载体）、台达 (2308.TW)、奇鋐 AVC (3017.TW)、双鸿 (3324.TWO, 柜买)、英维克 (002837.SZ)、申菱 (301018.SZ)、高澜 (300499.SZ)；快接头 Staubli（私有）、Parker (PH)、Dover CPC (DOV) | A | 物理短缺 +次：技术-生态收费权 | 局部紧张 | 验证中 |  |
| C58 | UPS、配电与机架备电 BBU | 产能短缺 | S1 到 S2 | Vertiv (VRT, NYSE)、Schneider (SU.PA, Euronext)、Eaton (ETN, NYSE)、ABB (ABBN.SW, SIX)、台达 (2308.TW)、科华 (002335.SZ)、科士达 (002518.SZ)；电芯 Samsung SDI (006400.KS)、LGES (373220.KS)、亿纬 (300014.SZ) | B | 物理短缺 | 未证实 | 验证中 |  |
| C59 | 风冷与散热模组 | 低壁垒 | 不适用 | AVC (3017.TW)、Auras (3324.TWO, 柜买)、Delta (2308.TW)、Nidec (6594.T, 东京)、Sunon (2421.TW) | D | 待评估 | 未证实 | 未评估 |  |
| C60 | 大型冷水机组与制冷 | 产能短缺 | S1 | Trane (TT)、Carrier (CARR)、Johnson Controls (JCI)、Daikin (6367.T)、Vertiv (VRT, NYSE)、Munters (MTRS.ST) | B | 物理短缺 | 未证实 | 验证中 |  |
| C61 | 数据中心柴油发电机 | 产能短缺 | S1 到 S2 | Caterpillar (CAT, NYSE)、Cummins (CMI)、Rolls-Royce Power Systems (RR.L)、Generac (GNRC) | B | 物理短缺 | 未证实 | 验证中 |  |
| C62 | 负载平滑储能与超级电容 | 技术路线 | S0 | Eaton (ETN, NYSE)、宁德时代 (300750.SZ, 深交所)、Musashi (7220.T, 东京) | C | 新路线观察【假设】 | 未证实 | 未评估 |  |

观察议题（2026-10-10，不编号）：数据中心 800V 直流配电与机柜储能缓冲（机架级已有 C43，不重复编号）。

## 09 数据中心建设与运营

| ID | 卡点 | 类型 | 假设阶段 | 主要拿租者 | 优先级 | 对象属性 | 供需状态 | 优势状态 | 子行与观察 |
|---|---|---|---|---|---|---|---|---|---|
| C63 | 电气与机械承包商、电工劳动力 | 产能短缺 | S2 | Quanta Services (PWR)、Comfort Systems (FIX)、EMCOR (EME)、IES (IESC)、Primoris (PRIM)、MasTec (MTZ)、Sterling (STRL) | A | 区域交付权 | 未证实 | 增强 |  |
| C64 | 数据中心 REIT 与批发托管 | 结构性 | S2 | Equinix (EQIX)、Digital Realty (DLR)、Iron Mountain (IRM)、万国 GDS (9698.HK)、世纪互联 (VNET)、润泽 (300442.SZ)、Keppel DC (AJBU.SI)、NEXTDC (NXT.AX) | B | 区域交付权 +次：技术-生态收费权 | 未证实 | 验证中 |  |
| C65 | 持有现成电力与土地的园区（含矿工转型） | 结构性 | S1 到 S2 | Applied Digital (APLD)、TeraWulf (WULF)、Cipher (CIFR)、IREN (IREN) | A | 区域交付权 | 未证实 | 验证中 |  |
| C66 | Neocloud 算力租赁 | 需求指标 | 不适用 | CoreWeave (CRWV, US)、Nebius (NBIS, US)、Oracle (ORCL, US) | D | 需求或金融约束（合同条件、提款与收费兑现观察；见 signals/_delivery-ledger.md 与 signals/_funding-quality.md） | 未证实 | 未评估 |  |
| C67 | 水资源与冷却水许可 | 地域约束（2026-10-10 审计：降为背景，保留站址或供应风险观察，不立档） | 待定 | 无直接拿租者 | D | 区域交付权【假设】 | 未证实 | 未评估 |  |

观察议题（2026-10-10，不编号）：预制模块化电力与机电撬装、数据中心交付集成；见 reviews/2026-10-09-candidate-compute-delivery.md 与 signals/_delivery-ledger.md 站址样本。

## 10 EDA 与 IP

| ID | 卡点 | 类型 | 假设阶段 | 主要拿租者 | 优先级 | 对象属性 | 供需状态 | 优势状态 | 子行与观察 |
|---|---|---|---|---|---|---|---|---|---|
| C68 | EDA | 技术双寡头 | S2 长期停留 | Synopsys (SNPS)、Cadence (CDNS)、Siemens EDA (SIE.DE) | A | 技术-生态收费权 | 未证实 | 稳定 |  |
| C69 | 处理器与接口 IP | 技术寡头 | S2 | Arm (ARM)、Synopsys (SNPS, Nasdaq)、Cadence (CDNS, Nasdaq)、Rambus (RMBS, Nasdaq)、芯原 (688521.SS) | B | 技术-生态收费权 | 未证实 | 验证中 |  |
| C70 | 高速 SerDes 与 chiplet 互联 IP | 寡头 | 待定 | Synopsys (SNPS, Nasdaq)、Alphawave (QCOM, Nasdaq)（已被 Qualcomm 收购，母公司载体）、Eliyan（私有） | C | 技术-生态收费权【假设】 | 未证实 | 未评估 |  |

## 11 需求侧指标（不立档，入 signals/）

| 编号 | 名称 | 说明 |
|---|---|---|
| D01 | 超大规模云与模型公司 Capex 指引 | 需求锚。微软、谷歌、亚马逊、Meta、Oracle、OpenAI、xAI、Anthropic |
| D02 | Token 消耗量与推理单价 | 需求真实性 |
| D03 | GPU 租金现货价 | 周期拐点先行指标 |
| D04 | 主权 AI 订单 | 增量需求。HUMAIN、G42、欧盟 |
| D05 | 台湾供应链月度营收 | 最快硬数据：台积电、日月光、欣兴、台光电、金像电、纬颖、广达、鸿海 |
| D06 | 韩国半导体出口 | 存储周期 |
| D07 | 合同电力与投运电力 | 按站址分列合同与已送电 MW、供电可靠性、容量口径和交付日期；见 signals/_delivery-ledger.md。 |
| D08 | 资本投入与租赁桥 | 桥接现金购置、融资与经营租赁的新增资产及支付，单列供应商融资并记录分类变化；见 signals/_delivery-ledger.md。 |
| D09 | 云 RPO/backlog 与履约条件 | 分列 RPO、其他承诺、预计收入确认时间及履约、验收、取消条件；见 signals/_delivery-ledger.md。 |
| D10 | 非关联客户付费 | 跟踪同群非关联付费客户、收款及续约留存，拆分关联方、渠道与优惠额度；见 signals/_delivery-ledger.md。 |
| D11 | 推理后毛利 | 同产品收入扣足推理与交付成本，注明折旧、租赁、电力及训练费用分摊；见 signals/_delivery-ledger.md。 |
| D12 | 资金承诺到实际支出 | 按项目与债务主体跟踪融资承诺、可提款额、到账及支出，注明提款与追索条件；见 signals/_delivery-ledger.md。 |
| D13 | 验收到可计费利用率 | 跟踪同批次工程与客户验收节点，按可计费 GPU 时数除以同规格可服务时数；见 signals/_delivery-ledger.md。 |
| D14 | 收入与回款兑现 | 同客户合同跟踪收入、回款、递延收入及应收账龄，分离预付款融资与关联往来；见 signals/_delivery-ledger.md。 |

## 12 中国国产替代链（背景，政策型）

| ID | 卡点 | 类型 | 假设阶段 | 主要拿租者 | 优先级 | 对象属性 | 供需状态 | 优势状态 | 子行与观察 |
|---|---|---|---|---|---|---|---|---|---|
| C71 | 国产 GPU 与加速卡 | 政策型 | S2 | 华为（私有）、寒武纪 (688256.SS, 上交所)、海光 (688041.SS, 上交所)、摩尔线程 (688795.SS, 上交所)、沐曦 (688802.SS, 上交所)、壁仞 (6082.HK, 港交所) | C | 政策管制【假设】 | 未证实 | 未评估 |  |
| C72 | 国产先进制程与 HBM | 政策型 | S1 | 中芯 (0981.HK, 港交所 / 688981.SS, 上交所)、长鑫 (688825.SS, 上交所)、长江存储（私有） | C | 政策管制【假设】 | 未证实 | 未评估 |  |
| C73 | 国产半导体设备 | 政策型 | S2 | 北方华创 (002371.SZ, 深交所)、中微 (688012.SS, 上交所)、拓荆 (688072.SS, 上交所)、华海清科 (688120.SS, 上交所)、上海微电子（私有） | C | 政策管制【假设】 | 未证实 | 未评估 |  |
| C74 | 国产半导体材料 | 政策型 | S1 | 南大光电 (300346.SZ, 深交所)、彤程 (603650.SS, 上交所)、沪硅产业 (688126.SS, 上交所)、安集 (688019.SS, 上交所) | C | 政策管制【假设】 | 未证实 | 未评估 |  |
| C75 | 国产超节点互联与光互联 | 政策型 | S1 | 华为（私有）、光迅 (002281.SZ, 深交所)、华工正源 (000988.SZ, 深交所)（华工科技母公司载体）、源杰 (688498.SS, 上交所) | C | 政策管制【假设】 | 未证实 | 未评估 |  |
| C76 | 稀土永磁出口管制（中国持有的反向卡点） | 政策型，二阶（2026-10-10 审计：降为背景，保留站址或供应风险观察，不立档） | S2 | 北方稀土 (600111.SS, 上交所)、金力永磁 (300748.SZ, 深交所)；海外替代 Lynas (LYC.AX, ASX)、MP Materials (MP, US) | D | 政策管制【假设】 | 未证实 | 未评估 |  |

## 13 具身智能延伸链（观察）

| ID | 卡点 | 类型 | 假设阶段 | 主要拿租者 | 优先级 | 对象属性 | 供需状态 | 优势状态 | 子行与观察 |
|---|---|---|---|---|---|---|---|---|---|
| C77 | 行星滚柱丝杠 | 产能短缺 | S1 | Rollvis（私有）、Schaeffler/Ewellix (SHA.DE)、Bosch Rexroth（私有）、NSK (6471.T)、THK (6481.T)、恒立液压 (601100.SS)、北特科技 (603009.SS)、五洲新春 (603667.SS) | B | 新路线观察 +次：物理短缺 | 未证实 | 验证中 |  |
| C78 | 谐波减速器 | 寡头 | S2 | Harmonic Drive Systems (6324.T, 东京)、绿的谐波 (688017.SS, 上交所) | C | 技术-生态收费权【假设】 | 未证实 | 未评估 |  |
| C79 | 无框力矩电机与空心杯电机 | 寡头 | S1 | Maxon（私有）、Faulhaber（私有）、鸣志 (603728.SS, 上交所)、雷赛 (002979.SZ, 深交所) | C | 技术-生态收费权【假设】 | 未证实 | 未评估 |  |
| C80 | 六维力与触觉传感器 | 寡头 | S0 | ATI/Novanta (NOVT, US)、柯力 (603662.SS, 上交所)；VPG (VPG, NYSE)（候选，纯度低，客户未具名） | C | 技术-生态收费权【假设】 | 未证实 | 未评估 |  |
| C81 | 机器人激光雷达与 3D 视觉 | 寡头 | S1 | 速腾 (2498.HK, 港交所)、禾赛 (HSAI, US)、奥比中光 (688322.SS, 上交所) | C | 技术-生态收费权【假设】 | 未证实 | 未评估 |  |

## 14 AI 运行软件

索引层，暂无登记卡点；观察指标见 map/ 对应文件与 signals/_delivery-ledger.md。

观察议题（2026-10-10）：推理软件与服务平台收费权、KV 内存池与分级缓存；见 reviews/2026-10-09-candidate-inference-datapath.md。

## 15 数据层

索引层，暂无登记卡点；观察指标见 map/ 对应文件与 signals/_delivery-ledger.md。

观察议题（2026-10-10）：高性能存储平台与分层缓存的收费权；同上。

## 16 端侧 AI

索引层，暂无登记卡点；观察指标见 map/ 对应文件与 signals/_delivery-ledger.md。

## 17 资金合同与交付

索引层，暂无登记卡点；观察指标见 map/ 对应文件与 signals/_delivery-ledger.md。

账本：signals/_delivery-ledger.md（交付节点）、signals/_funding-quality.md（付费与融资质量）、signals/_regional-power.md（区域电力与接入）。

## 统计

- A 级 30 个：C01 C02 C03 C05 C06 C09 C11 C12 C13 C16 C17 C19 C20 C24 C25 C30 C31 C33 C35 C38 C39 C40 C45 C48 C49 C52 C57 C63 C65 C68。
- B 级 30 个：C07 C08 C10 C18 C21 C22 C26 C28 C29 C32 C34 C36 C37 C43 C44 C46 C50 C51 C53 C54 C55 C56 C58 C60 C61 C64 C69 C77 C82 C83。
- C 级 19 个：C04 C14 C15 C23 C27 C41 C47 C62 C70 C71 C72 C73 C74 C75 C78 C79 C80 C81 C84。
- D 级 5 个：C42 C59 C66 C67 C76。
- 合计登记卡点 84 个，另有需求侧指标 D01 到 D14。

## 拿租者代码核验记录（2026-10-10）

事实：下表为本次新增代码的逐处核验，日期为联网核验日；子公司、产品及收购标的注明母公司载体，不代表其独立上市。既有代码仅作语法整理，不视为本次重新核验；台湾本地代码保留本地格式。ID 使用行内代码，避免与卡点主表行混计。

| ID | 公司 | 代码／市场 | 来源 URL | 日期 |
|---|---|---|---|---|
| `C03` | NVIDIA Grace | NVDA, Nasdaq（NVIDIA 载体） | https://investor.nvidia.com/stock-info/stock-quote-and-chart/default.aspx | 2026-10-10 |
| `C03` | AWS Graviton | AMZN, Nasdaq（Amazon 载体） | https://ir.aboutamazon.com/overview/default.aspx | 2026-10-10 |
| `C06` | SK Hynix | 000660.KS, KOSPI | https://m.skhynix.com/ir/UI-FR-IR03/ | 2026-10-10 |
| `C06` | Samsung | 005930.KS, KOSPI | https://org-sec-b2c.samsung.com/sec/ir/ir-resources/faq/ | 2026-10-10 |
| `C06` | Micron | MU, Nasdaq | https://www.sec.gov/Archives/edgar/data/723125/000072312526000015/mu-20260528.htm | 2026-10-10 |
| `C07` | SK Hynix/Solidigm | 000660.KS, KOSPI（SK Hynix 载体） | https://m.skhynix.com/ir/UI-FR-IR03/ | 2026-10-10 |
| `C07` | Samsung | 005930.KS, KOSPI | https://org-sec-b2c.samsung.com/sec/ir/ir-resources/faq/ | 2026-10-10 |
| `C07` | Micron | MU, Nasdaq | https://www.sec.gov/Archives/edgar/data/723125/000072312526000015/mu-20260528.htm | 2026-10-10 |
| `C11` | Intel 18A | INTC, Nasdaq（Intel 载体） | https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm | 2026-10-10 |
| `C11` | Samsung | 005930.KS, KOSPI | https://org-sec-b2c.samsung.com/sec/ir/ir-resources/faq/ | 2026-10-10 |
| `C12` | TSMC | TSM, NYSE | https://investor.tsmc.com/english/faq | 2026-10-10 |
| `C14` | Intel | INTC, Nasdaq | https://www.sec.gov/Archives/edgar/data/50863/000005086326000011/intc-20251227.htm | 2026-10-10 |
| `C16` | Cymer | ASML, Nasdaq（ASML 子公司，母公司载体） | https://www.asml.com/en/investors/shares | 2026-10-10 |
| `C18` | AMAT | AMAT, Nasdaq | https://ir.appliedmaterials.com/shareholder-services/investor-faqs | 2026-10-10 |
| `C20` | ASMPT | 0522.HK, 港交所 | https://www.asmpt.com/en/investor-relations/ | 2026-10-10 |
| `C22` | Shin-Etsu | 4063.T, 东京 | https://www.shinetsu.co.jp/en/ir/ir-faq/ | 2026-10-10 |
| `C29` | Resonac | 4004.T, 东京 | https://www.resonac.com/sites/default/files/2023-03/pdf-news-20230302-114meeting-notice_en.pdf | 2026-10-10 |
| `C31` | Coherent | COHR, NYSE | https://ir.coherent.com/node/6416/pdf | 2026-10-10 |
| `C31` | Broadcom | AVGO, Nasdaq | https://investors.broadcom.com/company-information/faqs | 2026-10-10 |
| `C33` | TSMC COUPE | TSM, NYSE（TSMC 载体） | https://investor.tsmc.com/english/faq | 2026-10-10 |
| `C33` | Broadcom | AVGO, Nasdaq | https://investors.broadcom.com/company-information/faqs | 2026-10-10 |
| `C33` | Fabrinet | FN, NYSE | https://www.sec.gov/edgar/browse/?CIK=1408710 | 2026-10-10 |
| `C33` | Fujikura | 5803.T, 东京 | https://www.fujikura.co.jp/en/ir/basic-information/ | 2026-10-10 |
| `C33` | NVIDIA | NVDA, Nasdaq | https://investor.nvidia.com/stock-info/stock-quote-and-chart/default.aspx | 2026-10-10 |
| `C34` | Broadcom | AVGO, Nasdaq | https://investors.broadcom.com/company-information/faqs | 2026-10-10 |
| `C34` | Marvell | MRVL, Nasdaq | https://investor.marvell.com/news-events/press-releases/detail/298/marvell-added-to-nasdaq-100-index | 2026-10-10 |
| `C35` | Broadcom | AVGO, Nasdaq | https://investors.broadcom.com/company-information/faqs | 2026-10-10 |
| `C35` | Marvell | MRVL, Nasdaq | https://investor.marvell.com/news-events/press-releases/detail/298/marvell-added-to-nasdaq-100-index | 2026-10-10 |
| `C35` | NVIDIA | NVDA, Nasdaq | https://investor.nvidia.com/stock-info/stock-quote-and-chart/default.aspx | 2026-10-10 |
| `C36` | Marvell | MRVL, Nasdaq | https://investor.marvell.com/news-events/press-releases/detail/298/marvell-added-to-nasdaq-100-index | 2026-10-10 |
| `C36` | Credo | CRDO, Nasdaq | https://investors.credosemi.com/news-events/news/news-details/2026/Credo-Technology-Group-Holding-Ltd-Reports-First-Quarter-of-Fiscal-Year-2027-Financial-Results/default.aspx | 2026-10-10 |
| `C38` | Sumitomo Electric | 5802.T, 东京 | https://sumitomoelectric.com/ir/faq | 2026-10-10 |
| `C38` | Corning | GLW, NYSE | https://www.corning.com/content/dam/corning/media/worldwide/global/documents/corning_10-k_2025.pdf | 2026-10-10 |
| `C41` | KLA/Orbotech | KLAC, Nasdaq（KLA 载体） | https://ir.kla.com/news-events/press-releases/detail/59/kla-completes-acquisition-of-orbotech-ltd | 2026-10-10 |
| `C42` | SMCI | SMCI, Nasdaq | https://ir.supermicro.com/files/doc_financials/2024/q3/smci-20240331.pdf | 2026-10-10 |
| `C42` | Dell | DELL, NYSE | https://www.sec.gov/edgar/browse/?CIK=0001571996&owner=exclude | 2026-10-10 |
| `C44` | STM | STM, NYSE | https://investors.st.com/resources/faqs | 2026-10-10 |
| `C45` | Samsung Electro-Mechanics | 009150.KS, KOSPI | https://www.samsungsem.com/global/about-us/investor-relations/stock.do | 2026-10-10 |
| `C47` | Broadcom | AVGO, Nasdaq | https://investors.broadcom.com/company-information/faqs | 2026-10-10 |
| `C47` | Astera | ALAB, Nasdaq | https://ir.asteralabs.com/node/6991/pdf | 2026-10-10 |
| `C47` | 澜起 | 688008.SS, 上交所 | https://www.sse.com.cn/star/market/stocklist/info/overview/index.shtml?COMPANY_CODE=688008 | 2026-10-10 |
| `C49` | Siemens Energy | ENR.DE, Xetra | https://live.deutsche-boerse.com/equity/siemens-energy-ag?mic=XETR | 2026-10-10 |
| `C49` | GE Vernova | GEV, NYSE | https://www.gevernova.com/investors/faq | 2026-10-10 |
| `C51` | Schneider | SU.PA, Euronext | https://www.se.com/ww/fr/about-us/investor-relations/share-information/share-price/ | 2026-10-10 |
| `C51` | Siemens | SIE.DE, Xetra | https://live.deutsche-boerse.com/equity/siemens-ag?mic=XETR | 2026-10-10 |
| `C51` | Eaton | ETN, NYSE | https://www.eaton.com/us/en-us/company/investor-relations.html | 2026-10-10 |
| `C51` | ABB | ABBN.SW, SIX | https://global.abb/group/en/investors/investor-and-shareholder-resources/share-listing | 2026-10-10 |
| `C54` | Prysmian | PRY.MI, Euronext | https://www.borsaitaliana.it/borsa/azioni/scheda/IT0004176001-MTAA.html?lang=it | 2026-10-10 |
| `C55` | Siemens Energy | ENR.DE, Xetra | https://live.deutsche-boerse.com/equity/siemens-energy-ag?mic=XETR | 2026-10-10 |
| `C55` | Hitachi Energy | 6501.T, 东京（Hitachi 母公司载体） | https://www.hitachi.com/en/ir/faq/ | 2026-10-10 |
| `C55` | GE Vernova | GEV, NYSE | https://www.gevernova.com/investors/faq | 2026-10-10 |
| `C56` | 特变 | 600089.SS, 上交所 | https://www.sse.com.cn/listing/renewal/refinancing/index_listing_detail.shtml?auditId=1001044&bussinesType=3 | 2026-10-10 |
| `C56` | 金盘 | 688676.SS, 上交所 | https://www.sse.com.cn/disclosure/announcement/listing/ipo/c/c_20210308_80780562.shtml | 2026-10-10 |
| `C57` | Schneider/Motivair | SU.PA, Euronext（Schneider 载体） | https://www.se.com/ww/fr/about-us/investor-relations/share-information/share-price/ | 2026-10-10 |
| `C57` | 台达 | 2308.TW | https://www.deltaww.com/zh-TW/investors | 2026-10-10 |
| `C58` | Schneider | SU.PA, Euronext | https://www.se.com/ww/fr/about-us/investor-relations/share-information/share-price/ | 2026-10-10 |
| `C58` | Vertiv | VRT, NYSE | https://investors.vertiv.com/news/news-details/2026/Vertiv-Hosts-Investor-Conference/default.aspx | 2026-10-10 |
| `C58` | Eaton | ETN, NYSE | https://www.eaton.com/us/en-us/company/investor-relations.html | 2026-10-10 |
| `C58` | ABB | ABBN.SW, SIX | https://global.abb/group/en/investors/investor-and-shareholder-resources/share-listing | 2026-10-10 |
| `C58` | 台达 | 2308.TW | https://www.deltaww.com/zh-TW/investors | 2026-10-10 |
| `C59` | Delta | 2308.TW | https://www.deltaww.com/zh-TW/investors | 2026-10-10 |
| `C59` | Auras | 3324.TWO, 柜买 | https://ic.tpex.org.tw/company_contact.php?stk_code=3324 | 2026-10-10 |
| `C59` | AVC | 3017.TW | https://www.twse.com.tw/pdf/ch/3017_ch.pdf | 2026-10-10 |
| `C60` | Vertiv | VRT, NYSE | https://investors.vertiv.com/news/news-details/2026/Vertiv-Hosts-Investor-Conference/default.aspx | 2026-10-10 |
| `C61` | Caterpillar | CAT, NYSE | https://investors.caterpillar.com/stock-info/default.aspx/1000/ | 2026-10-10 |
| `C62` | Eaton | ETN, NYSE | https://www.eaton.com/us/en-us/company/investor-relations.html | 2026-10-10 |
| `C69` | Synopsys | SNPS, Nasdaq | https://investor.synopsys.com/resources/investor-faqs/default.aspx | 2026-10-10 |
| `C69` | Cadence | CDNS, Nasdaq | https://investor.cadence.com/ | 2026-10-10 |
| `C69` | Rambus | RMBS, Nasdaq | https://investor.rambus.com/investor-home/default.aspx | 2026-10-10 |
| `C70` | Alphawave | QCOM, Nasdaq（已被 Qualcomm 收购，母公司载体） | https://www.sec.gov/Archives/edgar/data/804328/000080432826000086/qcom-20260628.htm | 2026-10-10 |
| `C70` | Synopsys | SNPS, Nasdaq | https://investor.synopsys.com/resources/investor-faqs/default.aspx | 2026-10-10 |
| `C71` | 壁仞 | 6082.HK, 港交所 | https://di.hkex.com.hk/di/NSForm2.aspx?fn=CS20260116E00117&g_lang=zh-HK&lang=ZH | 2026-10-10 |
| `C71` | 摩尔线程 | 688795.SS, 上交所 | https://www.sse.com.cn/disclosure/announcement/listing/ipo/c/c_20251204_10800678.shtml | 2026-10-10 |
| `C71` | 沐曦 | 688802.SS, 上交所 | https://www.sse.com.cn/disclosure/announcement/listing/ipo/c/c_20251216_10801769.shtml | 2026-10-10 |
| `C72` | 长鑫 | 688825.SS, 上交所 | https://www.sse.com.cn/disclosure/announcement/listing/ipo/c/c_20260724_10826610.shtml | 2026-10-10 |
| `C75` | 华工正源 | 000988.SZ, 深交所（华工科技母公司载体） | https://www.hgtech.com.cn/gsgg/2094.jhtml | 2026-10-10 |
| `C75` | 光迅 | 002281.SZ, 深交所 | https://www.szse.cn/disclosure/notice/company/t20090819_508315.html | 2026-10-10 |
| `C75` | 源杰 | 688498.SS, 上交所 | https://www.sse.com.cn/assortment/stock/list/info/announcement/index.shtml?productId=688498 | 2026-10-10 |
| `C82` | Brooks Instrument | ITW, NYSE（ITW 旗下，母公司载体） | https://investor.itw.com/stock-info/default.aspx | 2026-10-10 |
| `C13` | Shinko | 私有（已退市） | https://www.shinko.co.jp/english/ir/faq/ | 2026-10-10 |

## R5 子行与观察核验（2026-10-10）

- C23：【事实｜实绩】関東電化公告称 WF6 销量下降、价格修正带来增收（来源：https://www2.jpx.co.jp/disc/40470/140120260807515811.pdf，2026-08-10，独立）；【推断】局部紧张的规格、地区、客户及期间沿用[复盘 §1.9](../reviews/2026-10-10-semiconstocks-candidates.md#19-wf6-六氟化钨)的研究边界，原公告不直接证明该范围客户全部配给，不设子阶段；候选名单不等于已证实拿租。
- C14：【事实｜计划】LPKF 半年报仍将玻璃先进封装列为待订单验证的新路线（来源：https://www.lpkf.com/fileadmin/mediafiles/Half-yearly_Financial_Report_2026.pdf，2026-07-23，独立）；Philoptics 为复盘设备层观察索引，最新订单一手未核实。Corning（GLW，NYSE）玻璃芯收入与量产供货未核实，集团分部不能替代该业务纯度。【事实｜合同／计划】GlaSSEM 为三星电机与东友精细化工拟设玻璃芯合资业务（来源：https://www.sumitomo-chem.co.jp/english/news/detail/20260702e_2.html，2026-07-02，独立）；【推断】按 [R6 GlaSSEM 核验](../tasks/results/p9-R6-verification.md#glassem)仅记未上市材料层外围观察，关联母公司三星电机（009150.KS，KRX）／住友化学（4005.T，东京）为间接载体，集团纯度未披露，出资完成及合格商业交付未核实。
- C80：【事实｜实绩／合同】VPG 披露人形机器人订单与开发接洽，客户未具名（来源：https://www.sec.gov/Archives/edgar/data/1487952/000143774926016226/ex_924354.htm，2026-05-12，独立）；【推断】低纯度候选沿用[复盘 §2](../reviews/2026-10-10-semiconstocks-candidates.md#2-缺失标的核验7-项)，不以订单替代已实现收入或收费权。
- C84：【事实｜实绩】华邦利基 DRAM 量价与利用率见 [C06 子规格观察](C06-dram-cycle.md#子规格观察段不编号ddr2ddr3)（来源：https://www.winbond.com/export/sites/winbond/about-winbond/investor/investor-conference/2Q26-investor-conference_EN_Final.pdf，2026-08-06，独立）；【共识｜预测】NOR 与 SLC NAND 价格及供给判断取自 TrendForce 自有研究摘要（来源：https://www.trendforce.com.tw/presscenter/news/20260616-13100.html，2026-06-16，独立），同一机构不重复计独立证据。【推断｜假设】登记供需限定利基 DRAM 与 NOR 的观察期，不外推 DDR5、全部 NAND 或 C06／C07 主状态；S3 为处置假设，不是已完成的阶段审核。台湾本地载体暂不交易；A 股代理只记名单，不建公司档案。
- C49：【事实｜报价】Terrapin 产品交期阶梯见 [C49 边界注记](C49-power-transformers.md#机制为什么卡)（来源：https://terrapincg.com/news/switchgear-transformer-generator-lead-times-2026，2026-06-10，独立）；配电级干式／中低压独立观察，不并入大型主变供需。

## 2026-10-15 设备订单与膜材补核

### C14设备观察：LPKF订单用途与利润边界

【事实／订单自述·一手】LPKF（LPK.DE，Xetra）7月23日半年报第4页称Q1已有首笔生产用途复购，但明确不足以证明已在玻璃先进封装供应链站稳。第6页Q2新增一家未具名特种玻璃厂LIDE设备订单，用于争取未来供应链资格；Penn State大学订单用于工业适用性研究。来源：[lpkf-h1](https://www.lpkf.com/fileadmin/mediafiles/Half-yearly_Financial_Report_2026.pdf)（2026-07-23；核验2026-10-15）。正式订单、资格验证和研究用途分列，不能都算客户量产线验收；未建立具体LOI到同一PO的对应关系。

【事实／财务·一手】同一半年报第3、14页：2026H1集团收入36.5、EBIT−14.1、调整后EBIT−10.4、订单44.0、期末积压34.7百万欧元；Electronics分部收入12.8、调整后EBIT−4.0百万欧元。原表已目视核对，分部包含其他电子加工设备，不能当LIDE独立利润；分部调整后口径不能与集团未调整EBIT混比。目录查新来源：[lpkf-ir](https://www.lpkf.com/en/investor-relations)（动态网页，无统一发布日期；核验2026-10-15）。

【缺口与处置】取消条件、订单专属预付款、交付验收及LIDE独立利润未披露到所需粒度，C14-1改部分读数，C14继续登记观察、不新建档案或改阶段。应以具名客户不可随意取消的采购、验收和利润兑现检验供给链地位，技术就绪与潜在市场规模不替代订单。

## 2026-10-15 材料认证与特气补核

### WF6销量、调价与复评日历

- 【实绩／公司定性披露·一手】関東電化（4047.T，日本）2027年3月期Q1对应2026年4—6月；8月10日原报说明WF6销量同比下降，但价格修正使收入同比增加。原文件名含8月7日，不能代替正文公告日期。精密化学品同时包括NF3、LiPF6等，分部利润不归为WF6利润。来源：https://www2.jpx.co.jp/disc/40470/140120260807515811.pdf，2026-08-10，核验2026-10-15，PDF第4页。
- 【推断】该披露未分固定纯度、东亚非中国客户、净价与原料成本，也未说明销量下降是否来自配给。只能作为历史量价方向，不足以确认短缺或新增经济租；三星/DB HiTek供应分配未核实。
- 【计划／公司日历·一手】関東電化中期决算计划11月10日；中央硝子（4044.T，日本）动态日历列11月12日13:00予定。前者来源：https://www.kantodenka.co.jp/ir/calendar/，发布日期未核实，核验2026-10-15；后者来源：https://www.cgco.co.jp/ir/schedule.html，发布日期未核实，核验2026-10-15。中央硝子日期原先未取，本次浏览器渲染后补齐；两个实际财报复评仍未完成，不把预约当披露。

### WF6独立税号与出口均价缺口

- 【事实／编码·政府原表】财政部2026年税目表第29页将28261930列为六氟化钨，28261990为其他氟化物。该表为特惠税目附件，本次仅核8位编码与品名，不推导出口税率、管制或10位申报码。来源：https://gss.mof.gov.cn/gzdt/zhengcefabu/202604/P020260428407579725260.pdf，发布日期未核实，核验2026-10-15。
- 【取数结果】海关旧静态入口只返回壳页；当前“我要查”入口 https://online.customs.gov.cn/ocportal/mySearch/ 可见“海关统计数据查询”，点击后指向 http://stats.customs.gov.cn/ ，浏览器报net::ERR_BLOCKED_BY_CLIENT，未取得月度表。访问2026-10-15；失败不记零出口。
- 【口径限制】专属化学品编码不自动分离半导体纯度和客户范围。月度美元金额、净重、目的地、贸易方式及品级仍缺，均价不计算；C23-2保持“本周未取”。后续先取官方同口径表，再检验混合品级影响，不以媒体均价代替。

## 变更日志

- 2026-10-10：B1 回填拿租者代码并附一手来源；核对统一 23 条无档案条目语法；全部卡点表增加留空的第 10 列。保留公司名单及原有阶段、优先级、类型、对象属性、供需状态、优势状态。
- 2026-10-10：R5 新增 C84，登记合计 84 项；补 C23、C14、C49 与 C84 的第 10 列（4 格、10 条短索引），C80 增 VPG 候选；附一手核验与未核实边界，既有阶段和供需字段不变。
- 2026-10-10：Q1 审核修订

- 2026-10-15：补设备订单、材料制造/认证口径；纠正积水客户与量产状态概括，保留未取字段，不改阶段/评级。

- 2026-10-15：补材料供给、客户认证与特气口径，中央硝子复评日期核为11月12日；保留未取字段，不改阶段/评级/准入。
