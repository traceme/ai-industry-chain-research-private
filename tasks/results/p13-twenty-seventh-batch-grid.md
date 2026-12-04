# P13 第二十七批：机组实绩与负荷穿越

2026-10-16。第二十七批取得EIA三个月原始机组表，按主键追踪投运、退役及容量修订，并补PJM负荷事件和穿越制度；4行应取人工复核回写。累计168行（应取157、主动补核11），234项应取仍77项待审；当前47有读数/211部分/46未取/3待发布。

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

### 天然气机组三期：燃气轮机与蒸汽部分分列

【定义】按[EIA能源及原动机代码表](https://www.eia.gov/electricity/data/eia860m/archive/xls/energy_source_codes_prime_mover.xlsx)固定筛选NG与CT、GT、CA：CT为联合循环燃气轮机部分，GT为非联合循环燃气轮机，CA为联合循环蒸汽部分。CA不能计成一台燃气轮机；CS单轴联合循环及CC整组规划等不在本筛选，以下不是全部天然气装机。只取Operating主表中的OP状态，PR分表另存、不并入下表。单位MW，夏季容量为已报数之和，括号为缺失格数：

| 月末 | 原动机 | OP记录数 | 铭牌MW | 夏季净容量已报MW（缺失格） |
|---|---|---:|---:|---|
| 2026-06 | CA | 643 | 115,164.2 | 109,112.9（11） |
| 2026-06 | CT | 1197 | 188,151.2 | 163,979.6（40） |
| 2026-06 | GT | 2143 | 155,966.0 | 132,124.0（0） |
| 2026-07 | CA | 642 | 115,089.2 | 109,054.4（11） |
| 2026-07 | CT | 1197 | 188,461.6 | 163,867.0（42） |
| 2026-07 | GT | 2144 | 155,940.1 | 132,182.1（0） |
| 2026-08 | CA | 642 | 115,089.2 | 109,054.4（11） |
| 2026-08 | CT | 1197 | 188,500.1 | 163,867.0（42） |
| 2026-08 | GT | 2149 | 156,080.4 | 132,321.3（0） |

【事实／同主键变化】7月至8月，Canyon Peak Power Station（Plant ID 68741）的CPP_1至CPP_6从Planned进入Operating/OP，原表运营月2026-08；每台铭牌26.1MW、夏季22.2MW，合计156.6／133.2MW。Riverton（1239）的10、11号从Operating进入Retired，原表退役月2026-08；每台铭牌16.3MW、夏季13及14MW，合计32.6／27MW。上述为EIA报告转换，不外推其服务数据中心或得到PJM容量资格。

【口径异常／修订】Odyssey Energy Altura Cogen（50815）GEN1—GEN5两月均已在Operating，CT铭牌各从77.2改84.9MW，合计增加38.5MW，但机组数及夏季净容量未同样增加；没有独立升级/验收证据，不记作五台新交付。MRP与Bayonne部分GT夏季容量也有修订，不能用区域总量差额直接当新燃机投运。原表Operating中仍包括停运/备用，规划日期不能充作实际日期。C48-6由未取改部分：机组追踪已建立，部分容量和独立验收/修订原因仍缺，不能据此判断供应商当季合格交付。

### 负荷切离事件与穿越制度：初报、审批和站点合规分开

【事实／电网初报】[PJM 8月6日Operating Committee原演示第2—3页](https://www.pjm.com/-/media/DotCom/committees-groups/committees/oc/2026/20260806/20260806-item-05---dominion-july-loss-of-load-event---presentation.pdf)记录7月22日07:56，Dominion区230kV线路故障后约3,800MW负荷转到备电；故障正常清除、未见继电保护误动或断路器拒动。报告将负荷转移与电压穿越表现联系，频率最高60.092Hz，BAAL偏离恢复在9分钟内。事件日期不是报告日期；这不是合同约定的柔性减载实调量，也不能全归AI训练功率振荡。逐站功率斜率、波形、控制版本、故障与计划停机拆分仍缺，D07-8保持部分。

【事实／标准制定进度】[NERC Q3行动更新原PDF第1—2页](https://www.nerc.com/globalassets/initiatives/large-loads-action-plan/llap-quarterly-update-q3-2026.pdf)（[官方目录](https://www.nerc.com/initiatives/large-loads-action-plan)修改日10月14日，文件未列独立准确发布日期）称10月8日董事会批准计算负荷所有者/运营者两类注册修订；修订门槛为连接点聚合50MW、100kV及以上，后续仍待FERC批准。不能与PJM大负荷50MW定义混为同一套适用条件，也不能把董事会批准记成所有站点通过穿越测试。文件将10月9—14日表决、Q4提交及扰动表现SAR后续审议写成流程计划，本批未以计划截止日已过判定结果已通过。

【事实／地区规则】[ERCOT NOGRR282官方记录](https://www.ercot.com/mktrules/issues/NOGRR282)明确7月9日批准、8月1日生效；这是地区规则状态，不是逐站模型、穿越测试通过、豁免与获准送电量。NERC注册程序与ERCOT规则的范围和效力分别保留。D07-9仍部分；未取得逐站合规记录，不新增可靠交付MW。

## 复算与验收边界

读取脚本tasks/p13_eia860.py只读XLSX，不修改工作簿；运行时传入--input-dir，原文件名见同名JSON。全量最新记录及燃气三期CSV保留原始字符串、缺失值、工作表和源行。资料读取不等于九项核心或公司整项通过。
