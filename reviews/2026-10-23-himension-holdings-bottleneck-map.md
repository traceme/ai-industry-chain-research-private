# Himension持仓全量抓取与AI产业链卡点分类

核验与分类日期：2026-10-23。持仓时点：**2026-06-30**；提交日期：**2026-08-13**。申报主体：**HIMENSION CAPITAL (SINGAPORE) PTE. LTD.**，CIK 1817652，申报号0001817652-26-000005。本文为首次建立的基金持仓映射，没有上一期同口径基线，因此不判断加仓、减仓或轮动方向。[S1] [S3]

## 1. 抓取结果与适用范围

**【事实】全部168项已取得：162项股票/ADR、6项ETF；申报市值合计1,630,355,272美元（约16.3036亿美元）。** 原XML逐行加总与封面完全一致，168个CUSIP均唯一，未见Put/Call行。名称、证券类别、CUSIP、数量与美元市值保留原值；代码为后续识别字段，非SEC原表自带字段。[S1] [S2]

用户提供的[WhaleWisdom链接](https://whalewisdom.com/filer/himension-fund)本次浏览器访问返回404，未取得其完整表格；已改从SEC申报提取，经Jina/Exa读取并用封面对账。这是**本次可核实的最新披露**，不是10月23日实时持仓，也不是2026Q3持仓。SEC最新申报feed未成功获取，不将这一失败当作不存在后续披露的证据。

所有权重＝该行6月30日申报市值÷全部168项申报市值，分母包含ETF。13F覆盖规定证券的披露持仓，不能还原完整现金、空头、境外资产和净敞口，也不等于基金净资产规模。下文数值均为该期持仓，非现价、成本或收益率。[S4]

## 2. 分类方法与主要结论

**【研究判断】以项目现有[卡点登记表](../constraints/_register.md)作业务映射，每项只分配一个主组；跨环节关联另列，不重复加权。** 分类使用截至10月23日的项目知识与发行人资料，不能倒推基金6月30日的投资意图。公司所属卡点、卡点是否短缺、公司是否拿到租金是三个独立问题。本次只完成第一项映射，不升级原阶段、评级或市场准入。

1. **组合主要集中在芯片与制造。** TSM单项32.498%；TSM与INTC合计44.154%，但前者主要映射C11先进代工、后者主映射C03服务器CPU。不能把二者合计称作先进代工垄断权重。

2. **持仓数量多，资金仍高度集中。** 前十大持仓占72.704%；尾部大量小仓位不能解释为同等重要的产业判断。

3. **AI租赁公司是需求与资金观察。** NBIS和CRWV合计5.512%，映射原D类C66，不能与GPU、光刻机供应商的收费权等量齐观。

4. **能源与资源不能一锅归入电力卡点。** EQT/EXE是天然气上游，ALB/SQM是锂等资源；C52关注指定站址的可靠交付。MP/USAR保留C76政策背景属性。

5. 最近研究的**Bloom Energy（BE）为2,800股、847,560美元，占0.052%**，主映射C52现场供电替代；**AXT（AXTI）为7,364股、530,797美元，占0.033%**，映射C31上游InP衬底。两者都是该期小仓位，持有本身不证明垄断性或估值便宜。[S2]

### 2.1 全部持仓分组汇总

金额单位为百万美元；占比为未做业务纯度调整的**证券持仓分组占比**，不是卡点收入或利润敞口。四舍五入后的占比之和可能与100%略有差异。

| 主分组 | 项数 | 市值（百万美元） | 占比 | 组内全部代码（按市值降序） |
|---|---:|---:|---:|---|
| 先进代工与服务器CPU | 2 | 719.861 | 44.154% | TSM, INTC |
| GPU、定制ASIC与推理新路线 | 5 | 213.014 | 13.065% | NVDA, AMD, MRVL, AVGO, CBRS |
| 半导体设备、过程控制与耗材 | 8 | 142.440 | 8.737% | ASML, KLAC, LRCX, AMAT, TER, MKSI, ENTG, FORM |
| 存储、接口与近线HDD | 5 | 58.883 | 3.612% | MU, WDC, STX, SNDK, RMBS |
| 封装测试服务 | 2 | 2.281 | 0.140% | AMKR, ASX |
| 光互联、光芯片与光传输 | 11 | 38.773 | 2.378% | LITE, TSEM, AAOI, COHR, GLW, MTSI, CIEN, NOK, SMTC, POET, AXTI |
| 交换、铜互联、连接器与PCB | 6 | 9.778 | 0.600% | ALAB, CRDO, TTMI, ANET, CLS, APH |
| 处理器IP | 1 | 0.532 | 0.033% | ARM |
| 可靠电力、现场电源与核燃料 | 13 | 13.736 | 0.843% | CCJ, SRE, AES, CEG, NXE, DNN, BE, FRVO, PUMP, VST, AEP, TLN, CAT |
| 供配电、散热材料与机电施工 | 9 | 15.055 | 0.923% | VRT, MOD, ETN, SOLS, PWR, FIX, MTZ, MPWR, VSH |
| 数据中心托管与电力园区 | 5 | 8.627 | 0.529% | GDS, KEEL, CIFR, APLD, IREN |
| 算力租赁与服务器需求观察 | 3 | 92.355 | 5.665% | NBIS, CRWV, SMCI |
| 云资本开支、端侧与机器人观察 | 7 | 52.997 | 3.251% | TSLA, AAPL, GOOGL, HSAI, TEM, HIMX, ZETA |
| 油气、金属、稀土与建材背景 | 25 | 144.308 | 8.851% | ALB, EQT, EXE, VALE, MP, RIO, USAR, ALM, YPF, CRH, CENX, HBM, AA, ERO, VIST, AMR, EOG, SQM, LNG, BHP, NUE, MT, UAMY, GGB, ATI |
| 光伏与硅料背景 | 3 | 5.230 | 0.321% | DQ, JKS, FSLR |
| 医药与医疗服务 | 23 | 28.675 | 1.759% | NTLA, ALNY, CRSP, HIMS, MRNA, BEAM, RVMD, RLAY, ABVX, TDOC, VRTX, PTGX, XENE, PRAX, SRRK, TNGX, IMNM, DNLI, CYTK, GLUE, CRVS, TWST, OCS |
| 银行、券商与数字金融 | 10 | 31.254 | 1.917% | FUTU, CRCL, BMNR, HOOD, HDB, CLSK, IBN, IBKR, GS, GLXY |
| 航空航天与国防 | 8 | 9.341 | 0.573% | RTX, KTOS, LMT, HII, AVAV, NOC, LHX, BA |
| 消费、地产、通信与量子观察 | 16 | 29.884 | 1.833% | RBLX, DHI, TLK, PHM, KYIV, F, CMCSA, YMM, SIRI, IONQ, DASH, AMT, CUBE, WTRG, EXR, CVNA |
| ETF单列、不穿透 | 6 | 13.332 | 0.818% | EWZ, EWW, EIDO, ARKG, VNM, USD |
| **合计** | **168** | **1,630.355** | **100.000%** | **162股票/ADR＋6ETF** |

### 2.2 前十大持仓的卡点归属

| 股票代码 | 申报市值（百万美元） | 占比 | 主归属 | 关键边界 |
|---|---:|---:|---|---|
| TSM | 529.830 | 32.498% | [C11](../constraints/C11-leading-edge-foundry.md) | 先进制程主归属；CoWoS/SoIC和COUPE为次关联，不重复计权 |
| INTC | 190.031 | 11.656% | [C03](../constraints/C03-server-cpu.md) | 服务器CPU主归属；18A为代工挑战者，不能把全部持仓归为成熟先进代工租金 |
| NVDA | 130.556 | 8.008% | [C01](../constraints/C01-gpu-cuda.md) | GPU与CUDA主归属；Grace、交换互联及CPO为次关联 |
| ASML | 69.071 | 4.237% | [C16](../constraints/C16-euv-lithography.md) | EUV/High-NA入口，同时包含DUV和服务业务 |
| AMD | 56.097 | 3.441% | [C01](../constraints/C01-gpu-cuda.md) | GPU挑战者兼服务器CPU；不是CUDA生态持有人 |
| MU | 49.345 | 3.027% | [C05](../constraints/C05-hbm.md) | HBM切入口；集团仍包括通用DRAM、NAND及SSD |
| NBIS | 47.137 | 2.891% | [C66](../constraints/_register.md) | 算力租赁；算力采购增长不能替代现金回报 |
| CRWV | 42.730 | 2.621% | [C66](../constraints/_register.md) | 算力租赁；跟踪融资、客户接受、利用率及回款 |
| KLAC | 39.474 | 2.421% | [前道过程控制（未编号）](2026-10-22-front-end-process-control.md) | 主业检测量测；C17仅相关掩膜环节，不以全部KLA代表EUV掩膜检测 |
| ALB | 31.070 | 1.906% | 背景：锂 | 锂材料，不等于数据中心储能系统交付 |

## 3. 全量168项：逐项卡点映射

以下保留SEC发行人原名（可能截断或沿用历史名称）。股票代码为对应美国上市载体，包括ADR，不代表发行人的国籍或本地上市代码。ETF用原证券类别补充名称。每个分组按持仓市值降序排列；数量为该期申报股数/份额，ADR不换算成原股。每行事实来源均为[S2]；卡点及边界列为我们的研究判断。未编号邻接项仅是本文描述，不新增项目候选或C编号。

### 3.1 先进代工与服务器CPU（44.154%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **TSM** · TAIWAN SEMICONDUCTOR MANUFAC | 1,109,430 | 529,830,485 | 32.498% | [C11](../constraints/C11-leading-edge-foundry.md)；次：[C12](../constraints/C12-cowos-soic.md)、[C33](../constraints/C33-cpo.md) | 直接供应：先进制程主归属；CoWoS/SoIC和COUPE为次关联，不重复计权 |
| **INTC** · INTEL CORP | 1,360,958 | 190,030,566 | 11.656% | [C03](../constraints/C03-server-cpu.md)；次：[C11](../constraints/C11-leading-edge-foundry.md)、[C14](../constraints/_register.md) | 混合业务：服务器CPU主归属；18A为代工挑战者，不能把全部持仓归为成熟先进代工租金 |

### 3.2 GPU、定制ASIC与推理新路线（13.065%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **NVDA** · NVIDIA CORPORATION | 652,484 | 130,555,524 | 8.008% | [C01](../constraints/C01-gpu-cuda.md)；次：[C03](../constraints/C03-server-cpu.md)、[C33](../constraints/C33-cpo.md)、[C35](../constraints/C35-ethernet-switch-scaleup.md) | 直接供应：GPU与CUDA主归属；Grace、交换互联及CPO为次关联 |
| **AMD** · ADVANCED MICRO DEVICES INC | 96,568 | 56,097,317 | 3.441% | [C01](../constraints/C01-gpu-cuda.md)；次：[C03](../constraints/C03-server-cpu.md) | 挑战者：GPU挑战者兼服务器CPU；不是CUDA生态持有人 |
| **MRVL** · MARVELL TECHNOLOGY INC | 44,521 | 13,262,361 | 0.813% | [C02](../constraints/C02-custom-asic.md)；次：[C34](../constraints/C34-optical-dsp.md)、[C35](../constraints/C35-ethernet-switch-scaleup.md)、[C36](../constraints/C36-aec-retimer.md) | 混合业务：定制芯片与光电互联；不能把全部市值算作DSP业务 |
| **AVGO** · BROADCOM INC | 22,274 | 8,414,004 | 0.516% | [C02](../constraints/C02-custom-asic.md)；次：[C34](../constraints/C34-optical-dsp.md)、[C35](../constraints/C35-ethernet-switch-scaleup.md)、[C36](../constraints/C36-aec-retimer.md)、[C47](../constraints/_register.md) | 混合业务：定制ASIC设计与IP整合；集团还包括基础设施软件 |
| **CBRS** · CEREBRAS SYSTEMS INC | 21,196 | 4,684,316 | 0.287% | [C04](../constraints/_register.md) | 新路线：晶圆级推理计算；已有候选编号不等于收费权验证 |

### 3.3 半导体设备、过程控制与耗材（8.737%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **ASML** · ASML HLDG NV | 34,719 | 69,071,367 | 4.237% | [C16](../constraints/C16-euv-lithography.md) | 直接供应：EUV/High-NA入口，同时包含DUV和服务业务 |
| **KLAC** · KLA CORP | 130,835 | 39,474,228 | 2.421% | [前道过程控制（未编号）](2026-10-22-front-end-process-control.md)；次：[C17](../constraints/C17-euv-mask-inspection.md)、[C20](../constraints/C20-advanced-packaging-equipment.md)、[C41](../constraints/_register.md) | 直接供应：主业检测量测；C17仅相关掩膜环节，不以全部KLA代表EUV掩膜检测 |
| **LRCX** · LAM RESEARCH CORP | 42,214 | 18,292,593 | 1.122% | [C18](../constraints/C18-deposition-etch.md) | 直接供应：刻蚀、沉积及清洗，客户及存储周期不同 |
| **AMAT** · APPLIED MATLS INC | 14,922 | 10,788,606 | 0.662% | [C18](../constraints/C18-deposition-etch.md)；次：[C20](../constraints/C20-advanced-packaging-equipment.md) | 混合业务：沉积等晶圆制造设备；封装设备为次关联 |
| **TER** · TERADYNE INC | 3,497 | 1,691,988 | 0.104% | [C19](../constraints/C19-semiconductor-test.md) | 直接供应：半导体测试；其他业务不并入测试卡点 |
| **MKSI** · MKS INC. | 3,406 | 1,514,989 | 0.093% | [C82](../constraints/C82-mass-flow-controller.md)；次：[C41](../constraints/_register.md) | 混合业务：MFC为已有卡点切入口；集团含真空、射频、激光及化学品，纯度未知 |
| **ENTG** · ENTEGRIS INC | 5,548 | 997,863 | 0.061% | [C29](../constraints/C29-cmp-consumables.md)；次：[超纯过滤（未编号）](2026-10-22-ultrapure-filtration.md) | 混合业务：CMP耗材及过滤纯化；不能把集团现金流视为Torrento单产品现金 |
| **FORM** · FORMFACTOR INC | 3,805 | 608,534 | 0.037% | [C19](../constraints/C19-semiconductor-test.md) | 直接供应：探针卡及测试测量；客户认证需产品级检验 |

### 3.4 存储、接口与近线HDD（3.612%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **MU** · MICRON TECHNOLOGY INC | 42,749 | 49,344,743 | 3.027% | [C05](../constraints/C05-hbm.md)；次：[C06](../constraints/C06-dram-cycle.md)、[C07](../constraints/C07-nand-essd.md) | 混合业务：HBM切入口；集团仍包括通用DRAM、NAND及SSD |
| **WDC** · WESTERN DIGITAL CORP | 8,303 | 5,303,292 | 0.325% | [C83](../constraints/C83-nearline-hdd.md) | 直接供应：按分拆后HDD业务归类，不沿用旧NAND业务 |
| **STX** · SEAGATE TECHNOLOGY HLDNGS PL | 2,466 | 2,379,690 | 0.146% | [C83](../constraints/C83-nearline-hdd.md) | 直接供应：近线HDD容量及交付；不是半导体存储 |
| **SNDK** · SANDISK CORP | 503 | 1,143,686 | 0.070% | [C07](../constraints/C07-nand-essd.md) | 直接供应：NAND与SSD，不是HBM或近线机械硬盘 |
| **RMBS** · RAMBUS INC DEL | 5,364 | 712,017 | 0.044% | [C08](../constraints/C08-memory-interface-chips.md)；次：[C69](../constraints/C69-processor-interface-ip.md) | 混合业务：存储接口芯片兼IP授权 |

### 3.5 封装测试服务（0.140%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **AMKR** · AMKOR TECHNOLOGY INC | 16,990 | 1,465,048 | 0.090% | [C12](../constraints/C12-cowos-soic.md) | 溢出供应：OSAT封测；其先进封装不是台积电CoWoS的等价产能 |
| **ASX** · ASE TECHNOLOGY HLDG CO LTD | 18,087 | 816,085 | 0.050% | [C12](../constraints/C12-cowos-soic.md) | 溢出供应：日月光ADR；封测与电子制造并存，不全部等于先进封装 |

### 3.6 光互联、光芯片与光传输（2.378%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **LITE** · LUMENTUM HLDGS INC | 17,398 | 14,928,528 | 0.916% | [C31](../constraints/C31-laser-chips-inp.md)；次：[C30](../constraints/C30-optical-transceivers.md) | 直接供应：激光器/光芯片与光学部件；不同产品不能合并净价 |
| **TSEM** · TOWER SEMICONDUCTOR LTD | 45,487 | 11,855,732 | 0.727% | [C32](../constraints/C32-silicon-photonics-tfln.md) | 混合业务：硅光代工切入口；公司全部特色代工并非硅光 |
| **AAOI** · APPLIED OPTOELECTRONICS INC | 15,773 | 2,336,928 | 0.143% | [C30](../constraints/C30-optical-transceivers.md) | 直接供应：高速光模块与光器件；还需核数据中心产品占比 |
| **COHR** · COHERENT CORP | 5,082 | 2,004,697 | 0.123% | [C30](../constraints/C30-optical-transceivers.md)；次：[C31](../constraints/C31-laser-chips-inp.md) | 混合业务：光模块及光芯片，同时包含其他工业光学业务 |
| **GLW** · CORNING INC | 5,792 | 1,479,451 | 0.091% | [C38](../constraints/C38-datacenter-fiber.md)；次：[C33](../constraints/C33-cpo.md) | 混合业务：光纤、光缆及连接；集团显示玻璃等不属于该卡点 |
| **MTSI** · MACOM TECH SOLUTIONS HLDGS I | 3,394 | 1,290,976 | 0.079% | 未编号：高速模拟光电前端；次：[C30](../constraints/C30-optical-transceivers.md)、[C34](../constraints/C34-optical-dsp.md) | 邻接：模拟器件/驱动等；并非据此认定其持有光模块DSP寡头地位 |
| **CIEN** · CIENA CORP | 2,598 | 1,274,475 | 0.078% | 未编号：DCI/光传输系统；次：[C30](../constraints/C30-optical-transceivers.md)、[C38](../constraints/C38-datacenter-fiber.md) | 邻接：数据中心互连及光传输系统，不等于可插拔光模块供给 |
| **NOK** · NOKIA CORP | 93,223 | 1,238,001 | 0.076% | 未编号：DCI/光传输系统；次：[C30](../constraints/C30-optical-transceivers.md)、[C38](../constraints/C38-datacenter-fiber.md) | 混合业务：网络和光传输；移动网络业务降低光互联纯度 |
| **SMTC** · SEMTECH CORP | 6,886 | 1,114,499 | 0.068% | 未编号：高速模拟光电前端；次：[C30](../constraints/C30-optical-transceivers.md)、[C34](../constraints/C34-optical-dsp.md) | 邻接：信号完整性、TIA/驱动等相关；模拟前端不能等同DSP |
| **POET** · POET TECHNOLOGIES INC | 69,966 | 719,250 | 0.044% | [C33](../constraints/C33-cpo.md) | 新路线：光学集成平台邻接CPO；不代表已获规模CPO资格或超额利润 |
| **AXTI** · AXT INC | 7,364 | 530,797 | 0.033% | [C31](../constraints/C31-laser-chips-inp.md) | 上游供应：InP衬底，不是EML激光器成品；合同与许可另核 |

### 3.7 交换、铜互联、连接器与PCB（0.600%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **ALAB** · ASTERA LABS INC | 6,628 | 3,201,457 | 0.196% | [C36](../constraints/C36-aec-retimer.md)；次：[C47](../constraints/_register.md) | 直接供应：Retimer及连接产品；PCIe交换为次关联 |
| **CRDO** · CREDO TECHNOLOGY GROUP HOLDI | 7,592 | 2,064,644 | 0.127% | [C36](../constraints/C36-aec-retimer.md)；次：[C34](../constraints/C34-optical-dsp.md) | 直接供应：AEC与高速连接，DSP为次关联 |
| **TTMI** · TTM TECHNOLOGIES INC | 7,132 | 1,333,827 | 0.082% | [C39](../constraints/C39-high-end-pcb.md) | 混合业务：高端PCB切入口；并非全部PCB均为AI高规格 |
| **ANET** · ARISTA NETWORKS INC | 7,764 | 1,318,948 | 0.081% | [C35](../constraints/C35-ethernet-switch-scaleup.md) | 系统供应：以太网交换系统与软件，不是交换ASIC设计商 |
| **CLS** · CELESTICA INC | 3,231 | 1,178,669 | 0.072% | [C35](../constraints/C35-ethernet-switch-scaleup.md)；次：[C42](../constraints/_register.md) | 制造供应：交换系统制造兼服务器；不等于自有交换芯片IP |
| **APH** · AMPHENOL CORP | 3,857 | 680,066 | 0.042% | [C37](../constraints/C37-connectors-copper-cable.md) | 混合业务：高速连接器和线缆；公司还有多类终端市场 |

### 3.8 处理器IP（0.033%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **ARM** · ARM HOLDINGS PLC | 1,500 | 531,855 | 0.033% | [C69](../constraints/C69-processor-interface-ip.md)；次：[C03](../constraints/C03-server-cpu.md) | 直接供应：处理器IP授权，CPU架构关联不等于出售Intel式成品CPU |

### 3.9 可靠电力、现场电源与核燃料（0.843%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **CCJ** · CAMECO CORP | 25,706 | 2,618,413 | 0.161% | [C53](../constraints/C53-nuclear-fuel.md) | 混合业务：铀矿、燃料服务及核电服务；不是浓缩产能的直接替身 |
| **SRE** · SEMPRA | 23,001 | 2,132,423 | 0.131% | [C52](../constraints/C52-power-availability-ipp.md) | 邻接：受监管电网及能源基础设施，收益机制不同于独立发电商 |
| **AES** · AES CORP | 101,962 | 1,494,763 | 0.092% | [C52](../constraints/C52-power-availability-ipp.md) | 邻接：公用事业和发电组合；可再生装机不等于全天候可靠电源 |
| **CEG** · CONSTELLATION ENERGY CORP | 5,298 | 1,315,864 | 0.081% | [C52](../constraints/C52-power-availability-ipp.md) | 电力供应：发电资产和电力合同；指定站址可靠交付仍需单独验证 |
| **NXE** · NEXGEN ENERGY LTD | 97,087 | 911,647 | 0.056% | [C53](../constraints/C53-nuclear-fuel.md) | 上游观察：铀资源开发；不能把资源量当现有合格燃料供给 |
| **DNN** · DENISON MINES CORP | 296,395 | 906,969 | 0.056% | [C53](../constraints/C53-nuclear-fuel.md) | 上游观察：铀资源开发；不是铀浓缩环节，项目产出须核 |
| **BE** · BLOOM ENERGY CORP | 2,800 | 847,560 | 0.052% | [C52](../constraints/C52-power-availability-ipp.md)；次：[C48](../constraints/C48-gas-turbines.md) | 替代供应：现场燃料电池；不归为IPP电厂或重型燃气轮机垄断 |
| **FRVO** · FERVO ENERGY CO | 27,125 | 792,864 | 0.049% | [C52](../constraints/C52-power-availability-ipp.md) | 新路线：增强型地热供电，按逐站交付观察，不推定已形成卡点租金 |
| **PUMP** · PROPETRO HLDG CORP | 54,234 | 777,716 | 0.048% | 未编号：模块化现场供电；次：[C48](../constraints/C48-gas-turbines.md)、[C52](../constraints/C52-power-availability-ipp.md) | 邻接：PROPWR供电切入口；油服仍是重要业务，非重型燃机OEM |
| **VST** · VISTRA CORP | 4,169 | 661,328 | 0.041% | [C52](../constraints/C52-power-availability-ipp.md) | 电力供应：现成电源及PPA切入口，零售业务并存 |
| **AEP** · AMERICAN ELEC PWR CO INC | 4,486 | 613,730 | 0.038% | [C52](../constraints/C52-power-availability-ipp.md) | 邻接：区域公用事业与接入；并非全部收益来自AI电力溢价 |
| **TLN** · TALEN ENERGY CORP | 1,018 | 391,177 | 0.024% | [C52](../constraints/C52-power-availability-ipp.md) | 电力供应：发电资产与数据中心供电；合同、许可及投运分列 |
| **CAT** · CATERPILLAR INC | 255 | 271,550 | 0.017% | [C61](../constraints/C61-diesel-generators.md)；次：[C48](../constraints/C48-gas-turbines.md) | 混合业务：柴油备用电源及中小型燃气设备；工程机械不计为电源纯业务 |

### 3.10 供配电、散热材料与机电施工（0.923%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **VRT** · VERTIV HOLDINGS CO | 19,605 | 6,564,146 | 0.403% | [C57](../constraints/C57-liquid-cooling.md)；次：[C58](../constraints/C58-ups-bbu.md)、[C60](../constraints/C60-chillers.md) | 混合业务：液冷、供配电及热管理；机型、产能和验收分列 |
| **MOD** · MODINE MFG CO | 11,688 | 3,120,930 | 0.191% | [C60](../constraints/C60-chillers.md)；次：[C57](../constraints/C57-liquid-cooling.md) | 混合业务：Airedale冷水机和热管理；不等于全部冷板/CDU业务 |
| **ETN** · EATON CORP PLC | 2,895 | 1,233,617 | 0.076% | [C51](../constraints/C51-switchgear.md)；次：[C49](../constraints/C49-power-transformers.md)、[C58](../constraints/C58-ups-bbu.md)、[C62](../constraints/_register.md) | 混合业务：配电设备、UPS及相关电力产品，非单一变压器纯业务 |
| **SOLS** · SOLSTICE ADVANCED MATLS INC | 10,756 | 952,982 | 0.058% | 未编号：散热界面/电子材料；次：[C57](../constraints/C57-liquid-cooling.md)、[C60](../constraints/C60-chillers.md) | 邻接：TIM及电子材料，不能把导热界面材料直接当CDU冷却液 |
| **PWR** · QUANTA SVCS INC | 1,137 | 818,685 | 0.050% | [C63](../constraints/C63-electrical-contractors.md) | 施工供应：电网及基础设施施工；公司全部订单不是数据中心订单 |
| **FIX** · COMFORT SYS USA INC | 413 | 818,545 | 0.050% | [C63](../constraints/C63-electrical-contractors.md) | 施工供应：机械/电气安装；需要项目及客户级验收与净价 |
| **MTZ** · MASTEC INC | 1,275 | 530,476 | 0.033% | [C63](../constraints/C63-electrical-contractors.md) | 施工供应：能源和通信基础设施施工；AI业务占比未拆 |
| **MPWR** · MONOLITHIC PWR SYS INC | 369 | 510,091 | 0.031% | [C44](../constraints/C44-power-semis.md) | 直接供应：电源管理IC/电源级，不把全部产品称为GaN或SiC |
| **VSH** · VISHAY INTERTECHNOLOGY INC | 9,399 | 505,478 | 0.031% | [C44](../constraints/C44-power-semis.md) | 邻接：分立功率器件兼无源元件，不直接推定高容MLCC卡点 |

### 3.11 数据中心托管与电力园区（0.529%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **GDS** · GDS HLDGS LTD | 190,553 | 5,722,307 | 0.351% | [C64](../constraints/C64-dc-reit.md) | 区域交付：数据中心托管ADR；需区分地域、客户和已计费容量 |
| **KEEL** · KEEL INFRASTRUCTURE CORP | 258,459 | 1,483,555 | 0.091% | [C65](../constraints/C65-power-ready-campuses.md) | 候选邻接：原Bitfarms，现KEEL；园区路线不代表已确认区域交付租金 |
| **CIFR** · CIPHER DIGITAL INC | 26,555 | 650,598 | 0.040% | [C65](../constraints/C65-power-ready-campuses.md) | 区域交付：现名Cipher Digital、代码CIFR；矿工转型按园区核验 |
| **APLD** · APPLIED DIGITAL CORP | 14,021 | 522,983 | 0.032% | [C65](../constraints/C65-power-ready-campuses.md) | 区域交付：园区和HPC开发；合同电力不等于已验收可收费容量 |
| **IREN** · IREN LIMITED | 5,411 | 247,445 | 0.015% | [C65](../constraints/C65-power-ready-campuses.md)；次：[C66](../constraints/_register.md) | 混合业务：园区电力与算力服务；沿用Childress同批验收原窗口 |

### 3.12 算力租赁与服务器需求观察（5.665%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **NBIS** · NEBIUS GROUP N.V. | 170,681 | 47,136,972 | 2.891% | [C66](../constraints/_register.md) | 需求金融：算力租赁；算力采购增长不能替代现金回报 |
| **CRWV** · COREWEAVE INC | 429,274 | 42,729,934 | 2.621% | [C66](../constraints/_register.md) | 需求金融：算力租赁；跟踪融资、客户接受、利用率及回款 |
| **SMCI** · SUPER MICRO COMPUTER INC | 84,831 | 2,488,093 | 0.153% | [C42](../constraints/_register.md) | 需求观察：AI服务器与机柜；原项目为D类需求观察 |

### 3.13 云资本开支、端侧与机器人观察（3.251%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **TSLA** · TESLA INC | 60,465 | 25,431,579 | 1.560% | 需求层：汽车/机器人 | 需求观察：整车、储能、机器人需求；不能据此认定滚柱丝杠供应垄断 |
| **AAPL** · APPLE INC | 51,296 | 14,843,011 | 0.910% | 需求层：端侧AI | 需求观察：消费终端与生态；不是AI训练上游卡点 |
| **GOOGL** · ALPHABET INC | 22,466 | 8,028,674 | 0.492% | [D01](../constraints/_register.md) | 需求观察：云资本开支和AI需求端；不据TPU自研归为对外GPU生态收费权 |
| **HSAI** · HESAI GROUP | 115,081 | 2,096,776 | 0.129% | [C81](../constraints/_register.md) | 候选供应：激光雷达；汽车与机器人业务需分拆，不能全部视为机器人卡点 |
| **TEM** · TEMPUS AI INC | 26,781 | 1,551,423 | 0.095% | 需求层：医疗AI | 需求观察：医疗数据/诊断应用；非上游算力供给卡点 |
| **HIMX** · HIMAX TECHNOLOGIES INC | 41,891 | 642,608 | 0.039% | 需求层：显示/端侧AI；次：[C33](../constraints/C33-cpo.md) | 邻接观察：显示驱动为主，光学集成仅低纯度路线观察 |
| **ZETA** · ZETA GLOBAL HOLDINGS CORP | 20,449 | 402,436 | 0.025% | 需求层：营销AI | 需求观察：营销软件及数据应用；付费与回报仍需验证 |

### 3.14 油气、金属、稀土与建材背景（8.851%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **ALB** · ALBEMARLE CORP | 230,095 | 31,069,728 | 1.906% | 背景：锂 | 资源背景：锂材料，不等于数据中心储能系统交付 |
| **EQT** · EQT CORP | 438,294 | 23,304,092 | 1.429% | 背景：天然气；次：[C52](../constraints/C52-power-availability-ipp.md) | 资源背景：燃气电源上游燃料；天然气生产不是区域电力交付权 |
| **EXE** · EXPAND ENERGY CORPORATION | 239,197 | 21,812,374 | 1.338% | 背景：天然气；次：[C52](../constraints/C52-power-availability-ipp.md) | 资源背景：Expand Energy，代码EXE而非旧CHK；天然气生产商 |
| **VALE** · VALE S A | 852,163 | 12,816,532 | 0.786% | 非主线：油气、金属、稀土与建材背景 | 背景或其他行业：资源价格与建设成本背景，不自动认定AI高壁垒卡点 |
| **MP** · MP MATERIALS CORP | 111,774 | 6,260,462 | 0.384% | [C76](../constraints/_register.md) | 政策背景：稀土及磁体供应链；项目D类背景，不升格为AI核心卡点 |
| **RIO** · RIO TINTO PLC | 55,394 | 5,258,552 | 0.323% | 非主线：油气、金属、稀土与建材背景 | 背景或其他行业：资源价格与建设成本背景，不自动认定AI高壁垒卡点 |
| **USAR** · USA RARE EARTH INC | 216,562 | 4,673,408 | 0.287% | [C76](../constraints/_register.md) | 政策背景：美国稀土/磁体路线；项目和合格产出需另核 |
| **ALM** · ALMONTY INDS INC | 270,895 | 4,486,021 | 0.275% | 背景：钨 | 资源背景：钨供应，不归入C76稀土或C31 InP |
| **YPF** · YPF SOCIEDAD ANONIMA | 91,469 | 4,159,095 | 0.255% | 非主线：油气、金属、稀土与建材背景 | 背景或其他行业：资源价格与建设成本背景，不自动认定AI高壁垒卡点 |
| **CRH** · CRH PLC | 30,575 | 3,271,525 | 0.201% | 非主线：油气、金属、稀土与建材背景 | 背景或其他行业：资源价格与建设成本背景，不自动认定AI高壁垒卡点 |
| **CENX** · CENTURY ALUM CO | 70,667 | 3,251,389 | 0.199% | 非主线：油气、金属、稀土与建材背景 | 背景或其他行业：资源价格与建设成本背景，不自动认定AI高壁垒卡点 |
| **HBM** · HUDBAY MINERALS INC | 131,167 | 3,096,853 | 0.190% | 背景：铜矿；次：[C54](../constraints/C54-power-cable-copper.md) | 资源背景：Hudbay Minerals股票代码HBM，与高带宽存储器HBM不是同一对象 |
| **AA** · ALCOA CORP | 54,441 | 2,838,554 | 0.174% | 非主线：油气、金属、稀土与建材背景 | 背景或其他行业：资源价格与建设成本背景，不自动认定AI高壁垒卡点 |
| **ERO** · ERO COPPER CORP | 102,831 | 2,750,729 | 0.169% | 背景：铜矿；次：[C54](../constraints/C54-power-cable-copper.md) | 资源背景：铜矿上游，不是高压电缆认证供给 |
| **VIST** · VISTA ENERGY S.A.B. DE C.V. | 41,087 | 2,621,351 | 0.161% | 非主线：油气、金属、稀土与建材背景 | 背景或其他行业：资源价格与建设成本背景，不自动认定AI高壁垒卡点 |
| **AMR** · ALPHA METALLURGICAL RESOUR I | 10,768 | 1,776,074 | 0.109% | 非主线：油气、金属、稀土与建材背景 | 背景或其他行业：资源价格与建设成本背景，不自动认定AI高壁垒卡点 |
| **EOG** · EOG RES INC | 13,689 | 1,775,874 | 0.109% | 非主线：油气、金属、稀土与建材背景 | 背景或其他行业：资源价格与建设成本背景，不自动认定AI高壁垒卡点 |
| **SQM** · SOCIEDAD QUIMICA Y MINERA DE | 22,701 | 1,680,782 | 0.103% | 背景：锂及化工 | 资源背景：锂等资源业务，不直接对应C62负载平滑技术 |
| **LNG** · CHENIERE ENERGY INC | 6,098 | 1,457,483 | 0.089% | 非主线：油气、金属、稀土与建材背景 | 背景或其他行业：资源价格与建设成本背景，不自动认定AI高壁垒卡点 |
| **BHP** · BHP BILLITON LIMITED | 17,224 | 1,434,931 | 0.088% | 非主线：油气、金属、稀土与建材背景 | 背景或其他行业：资源价格与建设成本背景，不自动认定AI高壁垒卡点 |
| **NUE** · NUCOR CORP | 6,256 | 1,393,524 | 0.085% | 非主线：油气、金属、稀土与建材背景 | 背景或其他行业：资源价格与建设成本背景，不自动认定AI高壁垒卡点 |
| **MT** · ARCELORMITTAL SA LUXEMBOURG | 19,371 | 1,166,522 | 0.072% | 非主线：油气、金属、稀土与建材背景 | 背景或其他行业：资源价格与建设成本背景，不自动认定AI高壁垒卡点 |
| **UAMY** · UNITED STATES ANTIMONY CORP | 129,396 | 939,415 | 0.058% | 背景：锑 | 资源背景：锑供应，不是稀土永磁 |
| **GGB** · GERDAU SA | 128,587 | 519,491 | 0.032% | 非主线：油气、金属、稀土与建材背景 | 背景或其他行业：资源价格与建设成本背景，不自动认定AI高壁垒卡点 |
| **ATI** · ATI INC | 2,502 | 493,144 | 0.030% | 背景：特种合金 | 资源背景：ATI Inc.金属材料；不是C80的ATI Industrial Automation/Novanta |

### 3.15 光伏与硅料背景（0.321%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **DQ** · DAQO NEW ENERGY CORP | 152,409 | 2,040,757 | 0.125% | 非主线：光伏与硅料背景 | 背景或其他行业：发电供给背景；组件与硅料不等于站址可靠电力 |
| **JKS** · JINKOSOLAR HLDG CO LTD | 102,636 | 1,724,285 | 0.106% | 非主线：光伏与硅料背景 | 背景或其他行业：发电供给背景；组件与硅料不等于站址可靠电力 |
| **FSLR** · FIRST SOLAR INC | 6,207 | 1,464,604 | 0.090% | 非主线：光伏与硅料背景 | 背景或其他行业：发电供给背景；组件与硅料不等于站址可靠电力 |

### 3.16 医药与医疗服务（1.759%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **NTLA** · INTELLIA THERAPEUTICS INC | 326,893 | 5,531,030 | 0.339% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **ALNY** · ALNYLAM PHARMACEUTICALS INC | 18,136 | 5,459,480 | 0.335% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **CRSP** · CRISPR THERAPEUTICS AG | 83,897 | 4,575,742 | 0.281% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **HIMS** · HIMS & HERS HEALTH INC | 54,967 | 1,905,706 | 0.117% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **MRNA** · MODERNA INC | 25,218 | 1,766,017 | 0.108% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **BEAM** · BEAM THERAPEUTICS INC | 36,419 | 1,249,900 | 0.077% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **RVMD** · REVOLUTION MEDICINES INC | 5,653 | 1,058,694 | 0.065% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **RLAY** · RELAY THERAPEUTICS INC | 50,111 | 937,577 | 0.058% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **ABVX** · ABIVAX SA | 4,591 | 611,797 | 0.038% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **TDOC** · TELADOC HEALTH INC | 57,994 | 491,789 | 0.030% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **VRTX** · VERTEX PHARMACEUTICALS INC | 949 | 471,397 | 0.029% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **PTGX** · PROTAGONIST THERAPEUTICS INC | 3,844 | 471,198 | 0.029% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **XENE** · XENON PHARMACEUTICALS INC | 7,666 | 462,720 | 0.028% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **PRAX** · PRAXIS PRECISION MEDICINES I | 1,327 | 444,266 | 0.027% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **SRRK** · SCHOLAR ROCK HLDG CORP | 7,721 | 424,655 | 0.026% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **TNGX** · TANGO THERAPEUTICS INC | 13,209 | 412,913 | 0.025% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **IMNM** · IMMUNOME INC | 19,477 | 412,718 | 0.025% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **DNLI** · DENALI THERAPEUTICS INC | 15,949 | 410,208 | 0.025% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **CYTK** · CYTOKINETICS INC | 4,601 | 391,959 | 0.024% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **GLUE** · MONTE ROSA THERAPEUTICS INC | 14,661 | 354,796 | 0.022% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **CRVS** · CORVUS PHARMACEUTICALS INC | 21,771 | 325,259 | 0.020% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **TWST** · TWIST BIOSCIENCE CORP | 2,581 | 265,533 | 0.016% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |
| **OCS** · OCULIS HOLDING AG | 17,276 | 239,618 | 0.015% | 非主线：医药与医疗服务 | 背景或其他行业：医药或医疗服务；未映射AI产业链供给卡点 |

### 3.17 银行、券商与数字金融（1.917%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **FUTU** · FUTU HLDGS LTD | 132,025 | 12,376,024 | 0.759% | 非主线：银行、券商与数字金融 | 背景或其他行业：金融、数字资产或挖矿业务；不能等同AI电力园区租金 |
| **CRCL** · CIRCLE INTERNET GROUP INC | 149,752 | 9,378,968 | 0.575% | 非主线：银行、券商与数字金融 | 背景或其他行业：金融、数字资产或挖矿业务；不能等同AI电力园区租金 |
| **BMNR** · BITMINE IMMERSION TECHS INC | 194,493 | 2,588,702 | 0.159% | 非主线：数字资产 | 金融背景：数字资产资金运作；不因公司名称含Immersion就归液冷卡点 |
| **HOOD** · ROBINHOOD MKTS INC | 25,468 | 2,553,931 | 0.157% | 非主线：银行、券商与数字金融 | 背景或其他行业：金融、数字资产或挖矿业务；不能等同AI电力园区租金 |
| **HDB** · HDFC BANK LTD | 39,622 | 1,023,436 | 0.063% | 非主线：银行、券商与数字金融 | 背景或其他行业：金融、数字资产或挖矿业务；不能等同AI电力园区租金 |
| **CLSK** · CLEANSPARK INC | 69,979 | 1,018,194 | 0.062% | 非主线：数字资产挖矿 | 转型观察：不因矿场电力或转型愿景直接计入C65合格AI园区 |
| **IBN** · ICICI BANK LIMITED | 28,777 | 835,396 | 0.051% | 非主线：银行、券商与数字金融 | 背景或其他行业：金融、数字资产或挖矿业务；不能等同AI电力园区租金 |
| **IBKR** · INTERACTIVE BROKERS GROUP IN | 8,758 | 762,296 | 0.047% | 非主线：银行、券商与数字金融 | 背景或其他行业：金融、数字资产或挖矿业务；不能等同AI电力园区租金 |
| **GS** · GOLDMAN SACHS GROUP INC | 444 | 449,048 | 0.028% | 非主线：银行、券商与数字金融 | 背景或其他行业：金融、数字资产或挖矿业务；不能等同AI电力园区租金 |
| **GLXY** · GALAXY DIGITAL INC. | 9,806 | 268,096 | 0.016% | 非主线：银行、券商与数字金融 | 背景或其他行业：金融、数字资产或挖矿业务；不能等同AI电力园区租金 |

### 3.18 航空航天与国防（0.573%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **RTX** · RTX CORPORATION | 12,353 | 2,343,735 | 0.144% | 非主线：航空航天与国防 | 背景或其他行业：航空航天或国防；与本项目AI供给卡点不直接对应 |
| **KTOS** · KRATOS DEFENSE & SEC SOLUTIO | 40,985 | 2,043,512 | 0.125% | 非主线：航空航天与国防 | 背景或其他行业：航空航天或国防；与本项目AI供给卡点不直接对应 |
| **LMT** · LOCKHEED MARTIN CORP | 2,741 | 1,396,430 | 0.086% | 非主线：航空航天与国防 | 背景或其他行业：航空航天或国防；与本项目AI供给卡点不直接对应 |
| **HII** · HUNTINGTON INGALLS INDS INC | 3,959 | 1,108,085 | 0.068% | 非主线：航空航天与国防 | 背景或其他行业：航空航天或国防；与本项目AI供给卡点不直接对应 |
| **AVAV** · AEROVIRONMENT INC | 5,984 | 987,779 | 0.061% | 非主线：航空航天与国防 | 背景或其他行业：航空航天或国防；与本项目AI供给卡点不直接对应 |
| **NOC** · NORTHROP GRUMMAN CORP | 1,260 | 641,731 | 0.039% | 非主线：航空航天与国防 | 背景或其他行业：航空航天或国防；与本项目AI供给卡点不直接对应 |
| **LHX** · L3HARRIS TECHNOLOGIES INC | 1,527 | 443,731 | 0.027% | 非主线：航空航天与国防 | 背景或其他行业：航空航天或国防；与本项目AI供给卡点不直接对应 |
| **BA** · BOEING CO | 1,738 | 376,225 | 0.023% | 非主线：航空航天与国防 | 背景或其他行业：航空航天或国防；与本项目AI供给卡点不直接对应 |

### 3.19 消费、地产、通信与量子观察（1.833%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **RBLX** · ROBLOX CORP | 138,175 | 7,513,956 | 0.461% | 非主线：消费、地产、通信与量子观察 | 背景或其他行业：保留原业务分类，不强行映射AI卡点 |
| **DHI** · D R HORTON INC | 44,209 | 7,200,762 | 0.442% | 非主线：消费、地产、通信与量子观察 | 背景或其他行业：保留原业务分类，不强行映射AI卡点 |
| **TLK** · TELEKOMUNIKASI IND | 238,016 | 3,196,555 | 0.196% | 非主线：消费、地产、通信与量子观察 | 背景或其他行业：保留原业务分类，不强行映射AI卡点 |
| **PHM** · PULTE GROUP INC | 20,263 | 2,780,286 | 0.171% | 非主线：消费、地产、通信与量子观察 | 背景或其他行业：保留原业务分类，不强行映射AI卡点 |
| **KYIV** · KYIVSTAR GROUP LTD | 145,000 | 2,344,650 | 0.144% | 非主线：消费、地产、通信与量子观察 | 背景或其他行业：保留原业务分类，不强行映射AI卡点 |
| **F** · FORD MTR CO | 69,717 | 969,066 | 0.059% | 非主线：消费、地产、通信与量子观察 | 背景或其他行业：保留原业务分类，不强行映射AI卡点 |
| **CMCSA** · COMCAST CORP NEW | 35,528 | 872,212 | 0.053% | 非主线：消费、地产、通信与量子观察 | 背景或其他行业：保留原业务分类，不强行映射AI卡点 |
| **YMM** · FULL TRUCK ALLIANCE CO LTD | 94,443 | 766,877 | 0.047% | 非主线：消费、地产、通信与量子观察 | 背景或其他行业：保留原业务分类，不强行映射AI卡点 |
| **SIRI** · SIRIUSXM HOLDINGS INC | 24,133 | 712,889 | 0.044% | 非主线：消费、地产、通信与量子观察 | 背景或其他行业：保留原业务分类，不强行映射AI卡点 |
| **IONQ** · IONQ INC | 11,998 | 639,013 | 0.039% | 未编号：量子计算 | 新路线观察：量子计算，不直接归入C04推理加速芯片 |
| **DASH** · DOORDASH INC | 3,190 | 588,651 | 0.036% | 非主线：消费、地产、通信与量子观察 | 背景或其他行业：保留原业务分类，不强行映射AI卡点 |
| **AMT** · AMERICAN TOWER CORP | 3,092 | 505,758 | 0.031% | 非主线：通信铁塔；次：[C64](../constraints/C64-dc-reit.md) | 混合业务：铁塔主归类；CoreSite数据中心次关联，不将集团全部计入托管 |
| **CUBE** · CUBESMART | 11,965 | 475,848 | 0.029% | 非主线：消费、地产、通信与量子观察 | 背景或其他行业：保留原业务分类，不强行映射AI卡点 |
| **WTRG** · ESSENTIAL UTILS INC | 12,371 | 473,933 | 0.029% | 非主线：公用水务；次：[C67](../constraints/_register.md) | 背景：水务运营，不等于拥有受限AI站址冷却水许可 |
| **EXR** · EXTRA SPACE STORAGE INC | 3,104 | 451,011 | 0.028% | 非主线：消费、地产、通信与量子观察 | 背景或其他行业：保留原业务分类，不强行映射AI卡点 |
| **CVNA** · CARVANA CO | 5,969 | 392,880 | 0.024% | 非主线：消费、地产、通信与量子观察 | 背景或其他行业：保留原业务分类，不强行映射AI卡点 |

### 3.20 ETF单列、不穿透（0.818%）

| 代码／原发行人 | 股数／份额 | 市值（美元） | 占比 | 主卡点／次关联 | 角色与边界 |
|---|---:|---:|---:|---|---|
| **EWZ** · ISHARES INC / MSCI BRAZIL ETF | 103,901 | 3,584,584 | 0.220% | ETF：巴西股票 | ETF：iShares MSCI Brazil ETF，不穿透 |
| **EWW** · ISHARES INC / MSCI MEXICO ETF | 42,726 | 3,215,986 | 0.197% | ETF：墨西哥股票 | ETF：iShares MSCI Mexico ETF，不穿透 |
| **EIDO** · ISHARES TR / MSCI INDONIA ETF | 208,850 | 2,362,094 | 0.145% | ETF：印尼股票 | ETF：CUSIP 46429B309为印尼ETF，不是Home Depot（HD） |
| **ARKG** · ARK ETF TR / GENOMIC REV ETF | 47,698 | 2,006,178 | 0.123% | ETF：基因组主题 | ETF：ARK Genomic Revolution ETF，不穿透 |
| **VNM** · VANECK ETF TRUST / VANECK VIETNAM | 85,255 | 1,574,660 | 0.097% | ETF：越南股票 | ETF：VanEck Vietnam ETF，不穿透 |
| **USD** · PROSHARES TR / PSHS ULT SEMICDT | 5,641 | 588,131 | 0.036% | ETF：半导体杠杆 | ETF：ProShares Ultra Semiconductors；日目标2倍，USD是代码不是现金币种 |

## 4. 数据清洗与容易误判的对象

- **EIDO不是HD。** CUSIP 46429B309对应iShares MSCI Indonesia ETF，原表208,850份、2,362,094美元。公开聚合结果曾将该行关联Home Depot代码及不同金额；本报告以SEC原值和发行人CUSIP为准。[S2] [S5] [S16]

- **MP不是GEHC。** 原表MP Materials的CUSIP为553368101、111,774股、6,260,462美元；聚合结果存在GEHC错配，不采用错配行情重算持仓。[S2] [S16]

- **USD是ETF代码。** 它是ProShares Ultra Semiconductors，目标为标的指数每日两倍回报，不能当美元现金，也不按简单两倍市值并入GPU权重。其余五只ETF同样不穿透，避免与直接持股重复计数。[S6]

- **旧代码与新主体。** Expand Energy使用EXE，非旧CHK；Keel使用KEEL，前身Bitfarms；Cipher Digital保留CIFR。Cerebras的CBRS和Fervo的FRVO已按发行人资料核对，不沿用旧“未上市”印象。[S7] [S8] [S9] [S10] [S11]

- **同名不等于同卡点。** HBM是Hudbay Minerals股票代码，不是高带宽存储芯片；ATI Inc.是特种金属公司，不是C80的ATI Industrial Automation；Bitmine名称中的Immersion不能成为归入液冷的依据。[S2] [S15]

- **相邻产品不能冒充核心产品。** Solstice的TIM属于散热界面材料；PROPWR提供模块化供电方案，并非重型燃机OEM；Almonty的钨也不是稀土。本报告单列这些差异，不用同一主题词直接升级卡点。[S12] [S13] [S14]

## 5. 对本项目的研究用途与下一次更新

**【研究用途】** 这份持仓可作为外部覆盖对照：验证我们是否漏看供应链公司、哪些产品值得追问、基金证券分组与项目研究重点哪里不同。它不能证明基金选股逻辑、成本优势、未来收益或行业迁移。

下一轮可优先复核三个交叉点：①KLAC前道过程控制与ENTG超纯过滤，沿用本项目具名客户、合格产出、复购净价及现金桥标准；②LITE/TSEM/AXTI的光芯片—硅光代工—衬底层级，不能合并成同一产能；③BE/FRVO/PUMP的现场/地热电源与C65园区，逐站补合同、就绪、客户接受和回款。上述是研究候选方向，不是持仓建议。

更新规则：取得下一期13F或修正申报后，按CUSIP与证券类别连接、核公司行动与ADR比例，再比较数量及市值。市值变化须拆价格与股数；首次本表不输出“基金正在从A轮动到B”。原观察窗口、卡点阶段、九卡验收、307项扫描和P14估值模型均不因这份持仓改变。

## 6. 来源与复核文件

全部链接本次核验日期为2026-10-23；公司公告日期见各条，动态产品页只用于身份/业务核对。S1—S3是同一SEC申报的不同部分，不算三份独立投资证据；Jina和Exa只是获取渠道。

- [S1：SEC 13F申报封面（截至2026-06-30，2026-08-13提交）](https://www.sec.gov/Archives/edgar/data/1817652/000181765226000005/xslForm13F_X02/primary_doc.xml)

- [S2：SEC全部168项信息表（美元及股数原值）](https://www.sec.gov/Archives/edgar/data/1817652/000181765226000005/13F-Q22026_XML.xml)

- [S3：SEC申报索引](https://www.sec.gov/Archives/edgar/data/1817652/000181765226000005/0001817652-26-000005-index.htm)

- [S4：SEC Form 13F常见问题](https://www.sec.gov/rules-regulations/staff-guidance/division-investment-management-frequently-asked-questions/frequently-asked-questions-about-form-13f)

- [S5：iShares EIDO发行人资料及CUSIP](https://www.ishares.com/us/products/239661/ishares-msci-indonesia-etf)

- [S6：ProShares USD产品与日目标说明](https://www.proshares.com/our-etfs/leveraged-and-inverse/USD)

- [S7：Keel更名及上市代码公告（2026-04-01）](https://ir.keelinfra.com/fr/node/11941/pdf)

- [S8：Cipher更名8-K（2026-02-20）](https://www.sec.gov/Archives/edgar/data/1819989/000181998926000007/cifr-20260220.htm)

- [S9：Cerebras投资者FAQ：CBRS及上市日期](https://investors.cerebras.ai/shareholder-services/investor-faqs)

- [S10：Fervo IPO定价公告（2026-05-12）](https://ir.fervoenergy.com/news-releases/news-release-details/fervo-energy-announces-pricing-its-upsized-initial-public)

- [S11：Expand Energy更名与EXE代码（2024-10-01）](https://investors.expandenergy.com/news-releases/news-release-details/chesapeake-energy-and-southwestern-energy-complete-merger-and)

- [S12：Solstice电子材料与TIM产品](https://www.solstice.com/us/en/applications/electronic-materials)

- [S13：ProPetro PROPWR供电合同（2025-10-27；计划不作验收）](https://ir.propetroservices.com/news-events/press-releases/detail/136/propwr-signs-long-term-60-megawatt-power-contract-for-hyperscaler-data-center-leveraging-hybrid-energy-storage-technology)

- [S14：Almonty发行人股票代码与钨业务](https://almonty.com/investors/shareholder-information/)

- [S15：Bitmine发行人投资者资料](https://www.bitminetech.io/investor-relations)

- [S16：HoldingsChannel公开聚合表（仅作差异核对，不作为金额基准）](https://www.holdingschannel.com/all/stocks-held-by-himension-capital-singapore-pte-ltd/)



本地可复核文件：

- 原信息表、封面、索引及哈希：`sources/archive/2026-10-23-himension-2026q2/`。XML为经读取服务获取的SEC正文，不声称与SEC直接HTTP响应字节完全一致。

- 全168项数量、CUSIP、原币值、权重、主次映射：`tasks/results/himension-2026-10-23-holdings.json`。

- 来源、访问缺口与封面对账：`tasks/results/himension-2026-10-23-evidence.json`。

- 离线复核：`python3 tasks/himension_20261023_validate.py`。



[S1]: https://www.sec.gov/Archives/edgar/data/1817652/000181765226000005/xslForm13F_X02/primary_doc.xml

[S2]: https://www.sec.gov/Archives/edgar/data/1817652/000181765226000005/13F-Q22026_XML.xml

[S3]: https://www.sec.gov/Archives/edgar/data/1817652/000181765226000005/0001817652-26-000005-index.htm

[S4]: https://www.sec.gov/rules-regulations/staff-guidance/division-investment-management-frequently-asked-questions/frequently-asked-questions-about-form-13f

[S5]: https://www.ishares.com/us/products/239661/ishares-msci-indonesia-etf

[S6]: https://www.proshares.com/our-etfs/leveraged-and-inverse/USD

[S7]: https://ir.keelinfra.com/fr/node/11941/pdf

[S8]: https://www.sec.gov/Archives/edgar/data/1819989/000181998926000007/cifr-20260220.htm

[S9]: https://investors.cerebras.ai/shareholder-services/investor-faqs

[S10]: https://ir.fervoenergy.com/news-releases/news-release-details/fervo-energy-announces-pricing-its-upsized-initial-public

[S11]: https://investors.expandenergy.com/news-releases/news-release-details/chesapeake-energy-and-southwestern-energy-complete-merger-and

[S12]: https://www.solstice.com/us/en/applications/electronic-materials

[S13]: https://ir.propetroservices.com/news-events/press-releases/detail/136/propwr-signs-long-term-60-megawatt-power-contract-for-hyperscaler-data-center-leveraging-hybrid-energy-storage-technology

[S14]: https://almonty.com/investors/shareholder-information/

[S15]: https://www.bitminetech.io/investor-relations

[S16]: https://www.holdingschannel.com/all/stocks-held-by-himension-capital-singapore-pte-ltd/
