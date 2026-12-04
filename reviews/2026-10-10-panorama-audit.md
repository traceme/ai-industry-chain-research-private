# AI 产业链全景完整性审计｜2026-10-10

口径：先冻结物料、工程、需求与交付节点，再映射登记表；二阶输入只展开一层。同一节点可跨层，但只计一次；覆盖不等于短缺成立，索引层不因没有 C 编号而自动构成投资缺口。
保守处理：登记表优先于旧评审的候选称谓；C82 已登记，不重复提案；MFC 评审无第零节，改读开头。动态网页日期标核验日，未取得的净报价、留存和合格产出写未核实；所有建议只在本文生效。

## 0. 结论表

| 结构层 | 覆盖判断 | 缺口节点 | 建议动作 |
|---|---|---|---|
| 01 算力芯片 | 齐全 | 无新增物料空白；推理芯片证据仍薄 | C04 维持 C，补复购与完整成本 |
| 02 存储 | 有缺口 | 近线 HDD、企业 SSD 控制器 | HDD 新候选评估；控制器观察 |
| 03 先进制程与封装 | 齐全 | 无新增节点空白 | C14、C15 保留验证，不以路线图升级 |
| 04 半导体设备与材料 | 有缺口 | 晶圆厂设施、超纯水、研发人才仅提及 | 补观察口径；C29 建议升 B |
| 05 互联与网络 | 有缺口 | 铜箔、MT 插芯与 FAU；NIC/DPU、OCS 仅提及 | 分产品观察，不新增宽泛“互联”卡点 |
| 06 服务器与整机 | 有缺口 | 电源磁性元件 | 固定料号跟踪交期与净价 |
| 07 电力 | 有缺口 | 天然气管道与燃料仅提及；长时储能跨层缺项 | 按站址检验燃料保障；C53 建议升 B |
| 08 散热与数据中心基础设施 | 有缺口 | 园区长时及电网级储能 | 区别 BBU、负载平滑与能源搬移，维持观察 |
| 09 数据中心建设与运营 | 有缺口 | 环境与建设许可只有文字；交付节点缺可比实绩 | 保留站址账本；C67 建议转 D 背景 |
| 10 EDA 与 IP | 齐全 | 无新增节点空白 | C70 保留，补收购后续约证据 |
| 11 模型与应用—需求侧指标 | 索引层 | 付费复购与推理后毛利未形成可比序列 | 沿需求指标跟踪，不强行立卡点 |
| 12 中国国产替代链 | 齐全 | 编号齐全，政策到租金的证据未闭环 | 保留产品级验证；C76 建议转 D |
| 13 具身智能延伸链 | 有缺口 | 采集、仿真、部署数据仅提及 | 观察；不把机器人采购意向等同复购 |
| 14 AI 运行软件 | 索引层 | 调度、缓存与编译存在；收费权未核实 | 固定负载测成本，补客户续费 |
| 15 数据层 | 索引层 | 权限、治理、评测存在；租金归属未核实 | 同客户合同和续费跟踪 |
| 16 端侧 AI | 索引层 | 云端替代与增量需求未可比 | 观察净资源效应，不单设卡点 |
| 17 资金合同与交付 | 索引层 | 链条齐全，兑现数据仍不完整 | 跟踪提款、验收、可计费利用率、收入与回款 |

**总判断（推断）：全景尚不齐全；最重要的缺口是近线 HDD、NIC/DPU 的独立收费权验证、电源磁性元件，只有 HDD 达到本期新候选评估门槛。**
前三项按覆盖风险与后续验证价值排序，不表示它们都有稀缺证据。计数按下表唯一节点计算；“缺”指独立物料对象在登记与结构文字中均未明确出现，“仅提及”包含有意保留的索引对象，不能合计后宣称都是可投资卡点。

## 1. 节点清单表

方法：章程层级对应算力芯片、存储封装、互联光、电力散热土建、材料耗材设备、人才；再沿付费任务→调用→有效算力→硬件能源，以及资金→电力→土建→机电→集群→客户→收入回款逐节点核对。
证据等级仅表示本期拿到的核心检验证据；有 C 编号但标“无”的行只是未重新做核心证据审计，不否定已有档案。产品说明、营收增长与路线图本身不计稀缺证据；详细来源、观察口径和 C 级判断见后文。
| 节点 | 所在层 | 登记状态（C 编号或 map 行） | 稀缺证据等级 | 建议动作 | 一句依据 |
|---|---|---|---|---|---|
| GPU/训练加速器 | 01 | 有 C 编号：C01 | 无 | 沿档跟踪 | CUDA 生态与硬件供给分开检验 |
| 定制 ASIC 与推理芯片 | 01 | 有 C 编号：C02、C04 | 无 | C04 维持 C | 实际服务收入不直接证明留存与成本优势 |
| 服务器 CPU | 01 | 有 C 编号：C03 | 无 | 沿档跟踪 | 主机侧处理不可由加速器编号替代 |
| HBM | 02 | 有 C 编号：C05 | 无 | 沿档跟踪 | 限定代际、堆叠与合格出货 |
| 服务器 DRAM 与接口芯片 | 02 | 有 C 编号：C06、C08 | 无 | 沿档跟踪 | 内存接口不等于企业 SSD 控制器 |
| NAND 与企业 SSD | 02 | 有 C 编号：C07 | 无 | 沿档跟踪 | 容量与耐久等级须固定 |
| 近线 HDD | 02 | 缺 | 公司级 | 新候选评估 | Seagate 已披露近线产能配给；详见第二节 |
| 企业 SSD 控制器 | 02 | 缺 | 无 | 维持观察，见观察表 | 慧荣产品存在，但独立净价、续单未核实 |
| 先进封装产能 | 03 | 有 C 编号：C12 | 无 | 沿档跟踪 | 晶圆产能不等于封装合格产出 |
| ABF 基板与 ABF 膜 | 03/04 | 有 C 编号：C13、C24 | 无 | 沿档跟踪 | 基板供给与材料认证租分开 |
| 玻璃基板 | 03 | 有 C 编号：C14 | 无 | 维持 C | 补贴与建厂不证明合格良率 |
| 封装键合设备与底填材料 | 02/04 | 有 C 编号：C09、C10、C20 | 无 | 沿档跟踪 | 设备验收与材料工艺认证分别核对 |
| 先进测试与探针 | 04 | 有 C 编号：C19 | 无 | 沿档跟踪 | 测试时间、良率与客户认证独立于扩产公告 |
| PCB | 05 | 有 C 编号：C39、C41 | 无 | C41 维持 C | PCB 设备不能借集团其他设备利润证明租金 |
| CCL 与树脂填料 | 04/05 | 有 C 编号：C26、C40 | 无 | 沿档跟踪 | 限定材料等级，避免升级产品组合冒充涨价 |
| 特种玻纤 | 04 | 有 C 编号：C25 | 无 | 沿档跟踪 | 布种、厚度与良率是同规格前提 |
| 高端铜箔 | 05 | 缺 | 无 | 维持观察，见观察表 | C54 的电缆铜不能覆盖低粗糙度铜箔 |
| 光模块、硅光与 CPO | 05 | 有 C 编号：C30、C32、C33 | 无 | 沿档跟踪 | 替代路线与现行交付瓶颈分别观察 |
| 激光器与光芯片 | 05 | 有 C 编号：C31 | 无 | 沿档跟踪 | 激光芯片与模块产能不互相代替 |
| 光纤与光缆 | 05 | 有 C 编号：C38 | 无 | 沿档跟踪 | 按合格连接与交付长度观察 |
| MT 插芯与 FAU | 05 | 缺 | 无 | 维持观察，见观察表 | C38 的 MPO 成品与 C33 泛称光耦合未独立拆出本输入 |
| 光 DSP | 05 | 有 C 编号：C34 | 无 | 沿档跟踪 | 固定速率和功耗检验价格 |
| OCS 与跨园区互联 | 05 | 仅结构层文字提及：map/05-互联与网络.md:78 | 无 | 维持观察，见观察表 | 光路交换不能混同 CPO 封装路线 |
| 交换芯片 | 05 | 有 C 编号：C35 | 无 | 沿档跟踪 | 芯片与整机各自核算租金 |
| NIC/DPU 与 SmartNIC | 05/14 | 仅结构层文字提及：map/05-互联与网络.md:78 | 无 | 维持观察，见观察表 | 网络产品组合未给出独立复购、价格与资本回报 |
| 交换机系统 | 05 | 有 C 编号：C35 | 无 | 沿档跟踪 | 登记拿租者已有系统厂商 |
| 铜缆 AEC/DAC | 05 | 有 C 编号：C36、C37 | 无 | 沿档跟踪 | 主动与被动线缆按距离、速率拆分 |
| 高速连接器 | 05 | 有 C 编号：C37 | 无 | 沿档跟踪 | 插损与寿命认证是观察口径 |
| Retimer | 05/06 | 有 C 编号：C36、C47 | 无 | 归 C36 为主，保留交叉索引 | 避免对同一颗芯片重复计租 |
| PCIe Switch | 06 | 有 C 编号：C47 | 无 | 维持 C | Scorpio 量产增长尚非同客户续单证据 |
| 电源架与 PSU | 06 | 有 C 编号：C43 | 无 | 沿档跟踪 | 架构升级不能自动重判短缺 |
| 功率器件 | 06 | 有 C 编号：C44 | 无 | 沿档跟踪 | 硅、GaN、SiC 不能合并判断 |
| 电源磁性元件 | 06 | 缺 | 无 | 维持观察，见观察表 | 电感、磁芯、平面变压器未由 C44 半导体覆盖 |
| MLCC | 06 | 有 C 编号：C45 | 无 | 沿档跟踪 | 按容值、尺寸与温度等级看合格供给 |
| BMC | 06 | 有 C 编号：C46 | 无 | 沿档跟踪 | 管理芯片与服务器 ODM 分属不同对象 |
| 冷板与 CDU | 08 | 有 C 编号：C57 | 无 | 沿档跟踪 | 冷却能力需系统验收 |
| 快接与歧管泵阀 | 08 | 有 C 编号：C57；map/08-散热与数据中心基础设施.md:37 | 无 | 在 C57 内补细分观察 | 快接已登记，泵阀不能沿用其短缺结论 |
| 冷却液 | 08 | 有 C 编号：C57 | 无 | 沿档跟踪 | 介质兼容认证不等于全行业配给 |
| 冷机与冷却塔 | 08 | 有 C 编号：C60 | 无 | 沿档跟踪 | 机组制冷量与当地气候工况相匹配 |
| 风冷与风扇 | 08 | 有 C 编号：C59 | 无 | 维持 D，不另纳入 | 普通风扇供应商增长不能证明租金 |
| UPS | 08 | 有 C 编号：C58 | 无 | 沿档跟踪 | 可靠性、桥接时长与可用率分别核验 |
| BBU | 08 | 有 C 编号：C58 | 无 | 沿档跟踪 | 桥接备电不是园区持续能源 |
| 柴油发电机 | 08 | 有 C 编号：C61 | 无 | 沿档跟踪 | 需同时核排放许可、燃油保障与负载验收 |
| 园区长时及电网级储能 | 07/08 | 缺 | 无 | 维持观察，见观察表 | C62 负载平滑不能代替能源搬移与持续供电 |
| 变压器与取向硅钢 | 07 | 有 C 编号：C49、C50 | 无 | 沿档跟踪 | 只展开电力设备上游材料这一层 |
| 开关设备 | 07 | 有 C 编号：C51 | 无 | 沿档跟踪 | 规定电压等级与交付地域 |
| 电力电缆 | 07 | 有 C 编号：C54 | 无 | 沿档跟踪 | 电缆合格产能区别于铜矿总产量 |
| HVDC | 07 | 有 C 编号：C55 | 无 | 沿档跟踪 | 输电系统不等于机柜直流供电 |
| 燃气轮机与现场发电 | 07 | 有 C 编号：C48、C52 | 无 | 沿档及区域账本跟踪 | 现场发电还依赖燃料、许可和可靠性 |
| 并网与输配电接入 | 07 | 有 C 编号：C52、C56 | 无 | 按站址跟踪 | 合同容量不等于已送电、可靠可用容量 |
| 天然气管道与燃料 | 07 | 仅结构层文字提及：map/07-电力.md:76 | 行业叙事 | 维持观察，见观察表 | 气电依赖存在，指定站址可交付气量未核实 |
| 核燃料 | 07 | 有 C 编号：C53 | 公司级 | 建议升 B | Urenco 实现价格与续约证据见第三节 |
| 土建与可用土地 | 09 | 有 C 编号：C63、C65 | 无 | 沿档跟踪 | 有土地不等于具备供电和验收条件 |
| 机电承包 | 09 | 有 C 编号：C63 | 无 | 沿档跟踪 | 限定站址与日期看交付人力 |
| 电工与工程劳动力 | 09 | 有 C 编号：C63 | 无 | 沿档跟踪 | 总就业人数不能代替当地持证工时 |
| 水资源与排水 | 09 | 有 C 编号：C67 | 行业叙事 | 建议转 D，保留站址观察 | 物理限制存在，直接拿租与水权交易未核实 |
| 建设环境与用水许可 | 09 | 仅结构层文字提及：map/09-数据中心建设与运营.md:36 | 无 | 维持观察，见观察表 | 行政延迟是真实交付风险，但不天然产生公司租金 |
| EDA | 10 | 有 C 编号：C68 | 无 | 沿档跟踪 | 签核与客户生态绑定已有专门登记 |
| 半导体 IP | 10 | 有 C 编号：C69、C70 | 公司级 | C70 维持 C，补现期证据 | 历史复购不直接外推收购后的独立产品收费权 |
| 晶圆代工 | 03 | 有 C 编号：C11 | 无 | 沿档跟踪 | 合格晶圆产出优先于名义月产能 |
| 光刻设备 | 04 | 有 C 编号：C16 | 无 | 沿档跟踪 | 设备与关键光学零部件保持因果映射 |
| 刻蚀沉积与清洗设备 | 04/12 | 有 C 编号：C18、C73 | 无 | C73 维持 C | 客户端验证通过不等于短缺或续单溢价 |
| 量测与缺陷检测 | 04 | 有 C 编号：C17、C20 | 无 | 沿档跟踪 | 独立检测与封装检测已有对应 |
| 硅片与特殊衬底 | 04 | 有 C 编号：C21 | 无 | 在 C21 内补衬底等级口径 | 不能由普通硅片供给推断特殊衬底 |
| 光刻胶与掩膜 | 03/04 | 有 C 编号：C15、C22 | 无 | C15 维持 C | 高端品占比提高不能证明同规格净价上涨 |
| 电子特气、湿化学品与 CMP | 04/12 | 有 C 编号：C23、C29、C74 | 公司级 | C29 升 B；其余维持 C | 工艺绑定证据仅适用于已验证耗材 |
| 石英陶瓷等设备零部件 | 04 | 有 C 编号：C27、C28、C82 | 无 | C27 维持 C | 含真空阀和 MFC；光伏石英不能代证半导体纯度 |
| 晶圆厂设施与超纯水 | 04 | 仅结构层文字提及：map/04-半导体设备与材料.md:85 | 无 | 维持观察，见观察表 | 洁净室、化学品输送和超纯水需整体验收 |
| 先进研发人才 | 04/01 | 仅结构层文字提及：map/04-半导体设备与材料.md:57 | 无 | 不纳入独立卡点 | 薪酬租多归个人，未核实可归属公司超额回报 |
| 付费任务与复购 | 11 | 仅结构层文字提及：map/11-模型与应用-需求侧指标.md:26 | 无 | 维持观察，见观察表 | 已有 D10；需求侧不新设 C |
| 调用结构与推理成本 | 11 | 仅结构层文字提及：map/11-模型与应用-需求侧指标.md:27 | 无 | 维持观察，见观察表 | 按任务质量和输入输出结构归一化 |
| 调度编译、缓存与有效算力 | 14 | 仅结构层文字提及：map/14-AI运行软件.md:14 | 无 | 维持观察，见观察表 | 软件提高效率不等于软件供应商拿租 |
| 数据平台、客户权限与治理 | 15 | 仅结构层文字提及：map/15-数据层.md:14、map/15-数据层.md:79 | 无 | 维持观察，见观察表 | 含高性能存储平台；权限与缓存的收费权需分别验证 |
| 训练标注与评测数据 | 15 | 仅结构层文字提及：map/15-数据层.md:16 | 无 | 维持观察，见观察表 | 通用标注人力不等于独占数据权 |
| 端侧运行与存储 | 16 | 仅结构层文字提及：map/16-端侧AI.md:14 | 无 | 维持观察，见观察表 | 终端部署可能分流云调用，也可能诱发增量任务 |
| 具身采集与执行硬件 | 13 | 有 C 编号：C77—C81；map/13-具身智能延伸链.md:80 | 无 | 执行硬件沿档；数据观察 | 机械件已有编号，采集仿真未验证收费权 |
| 项目资金落实 | 17 | 仅结构层文字提及：map/17-资金合同与交付.md:33 | 无 | 维持观察，见观察表 | 已有 D12；融资承诺不等于到账 |
| 电力合同与供电兑现 | 17 | 仅结构层文字提及：map/17-资金合同与交付.md:34 | 无 | 维持观察，见观察表 | 已有 D07；容量合同与可靠送电分列 |
| 土建完工验收 | 17 | 仅结构层文字提及：map/17-资金合同与交付.md:35 | 无 | 维持观察，见观察表 | 完成建筑不等于可服务集群 |
| 机电验收与调试 | 17 | 仅结构层文字提及：map/17-资金合同与交付.md:36 | 无 | 维持观察，见观察表 | 已有 D13；设备到场不等于综合负载测试通过 |
| 集群调试与客户上线 | 17 | 仅结构层文字提及：map/17-资金合同与交付.md:37 | 公司级 | 维持观察，见观察表 | Crusoe 披露上线，但无可比交付租金与客户验收明细 |
| 收入确认与回款 | 17 | 仅结构层文字提及：map/17-资金合同与交付.md:39 | 无 | 维持观察，见观察表 | 已有 D14；RPO、预收款、确认收入、实收现金分列 |
| 中国替代与出口限制 | 12 | 有 C 编号：C71—C76 | 行业叙事 | 逐项见第三节 | 受限资格和国产化增长不能直接代替产品租金 |
| 模型平台收费权 | 11 | 仅结构层文字提及：map/11-模型与应用-需求侧指标.md:16 | 无 | 维持观察，见观察表 | 价格表存在不等于实际付费留存与推理后毛利 |
| 机柜服务器集成 | 06/09 | 有 C 编号：C42、C64、C65、C66 | 无 | ODM、租赁维持 D；交付沿档 | 一站式交付合作不证明集成商独立溢价 |
| 负载平滑储能 | 08 | 有 C 编号：C62 | 无 | 维持 C | 技术架构证明用途，未证明合格量产和净价 |

本表审计结果：86 个节点，其中有 C 编号 61 个、仅结构文字提及 19 个、完全缺项 6 个；后两类共 25 个待分流节点。完全缺项不含已有父项下需要细化的泵阀、冷却塔等，也不把交付链上的检查点重复算作物料缺项。
事实＝已披露资料或可复算本地检查；推断＝本文判断；共识＝市场叙事。本期不以共识作升级依据。表内建议及覆盖归类均为推断；以下动态入口仅为监测来源，不声称其中已存在核心证据。

### 未编号与仅提及节点的观察口径

| 节点 | 口径与触发条件 | 来源 URL（无发布日期者为核验日） | 频率 | 面板类别 |
|---|---|---|---|---|
| 近线 HDD | 同容量、接口、保修的净价与可交付 EB，长约是否绑定数量及价格；详见候选节 | https://investor.wdc.com/node/28586，2026-08-05 | 季度 | 同规格价格与交期 |
| 企业 SSD 控制器 | 同耐久等级、固件版本的客户量产认证、续单和每颗净价；设计导入不算 | https://www.siliconmotion.com/products/enterprise/detail，2026-10-10 核验 | 季度 | 合格产能 |
| 高端铜箔 | 同粗糙度、厚度的报价交期及客户合格供应商数；铜价涨幅剔除 | https://www.jx-nmm.com/products/，2026-10-10 核验 | 月度 | 同规格价格与交期 |
| MT 插芯与 FAU | 固定插损等级、纤芯数，跟踪认证良率及批量交期；样品规格不算 | https://www.usconec.com/ferrules/mt，2026-10-10 核验 | 月度 | 合格产能 |
| OCS 与跨园区互联 | 同端口规模、可靠性条件的验收、替换成本与重复采购；无披露记缺数 | https://www.nvidia.com/en-us/networking/，2026-10-10 核验 | 季度 | 新增订单质量 |
| NIC/DPU | 固定速率、卸载功能的净价、同群客户续单与网络利润；剔除 GPU 捆绑 | https://www.nvidia.com/en-us/networking/，2026-10-10 核验 | 季度 | 新增订单质量 |
| 电源磁性元件 | 固定电感值、饱和电流、温升的批量净价交期；免费样品不算产能 | https://www.coilcraft.com/en-us/products/，2026-10-10 核验 | 月度 | 同规格价格与交期 |
| 园区长时及电网储能 | 固定持续时长的可用能量、衰减保证、投运验收与系统净价；不使用签约装机 | https://www.tesla.com/support/energy/megapack/resources，2026-10-10 核验 | 季度 | 区域电力与调试 |
| 天然气管道与燃料 | 指定电站的 firm 输气、压力、冬季中断条件和上线日；全国气价不算 | https://www.energy.gov/oe/north-american-energy-resilience-model，2026-10-10 核验 | 月度及事件 | 区域电力与调试 |
| 建设、环境及用水许可 | 指定站址许可编号、限制条件与生效日期；DOE 方法入口后须落到地方许可原件 | https://www.energy.gov/cmei/femp/cooling-water-efficiency-opportunities-federal-data-centers，2026-10-10 核验 | 月度及事件 | 区域电力与调试 |
| 晶圆厂设施与超纯水 | 按客户厂址核气液系统验收、纯度与停机罚则；载气站合同不代替超纯水租金 | https://www.airliquide.com/group/activities/electronics，2026-10-10 核验 | 季度 | 合格产能 |
| 付费任务与复购 | 同群非关联客户实收现金、续约、优惠抵扣与推理后毛利；平台总体增长不代替 | https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4，2026-07-29 | 季度 | 终端付费与推理后毛利 |
| 调用结构与推理成本 | 同模型质量、上下文、并发及延迟目标的每成功任务成本；价格表作边界 | https://docs.nvidia.com/dynamo/，2026-10-10 核验 | 月度 | 固定负载资源成本 |
| 调度编译与有效算力 | 固定任务的 GPU 时、缓存命中和可计费利用率；另核软件续费与迁移工时 | https://docs.nvidia.com/dynamo/，2026-10-10 核验 | 月度 | 固定负载资源成本 |
| 数据平台、权限与治理 | 同客户授权可迁移性、净续费、迁移工时；存储平台另扣硬件成本，调用 API 不证明独占权 | https://docs.snowflake.com/en/user-guide/snowflake-cortex/aisql，2026-10-10 核验 | 季度 | 终端付费与推理后毛利 |
| 标注与评测数据 | 固定质量与任务集的验收价格、重标率、权属及复购；缺公开合同则未核实 | https://docs.snowflake.com/en/user-guide/snowflake-cortex/aisql，2026-10-10 核验 | 季度 | 固定负载资源成本 |
| 端侧运行与存储 | 同任务质量的端侧能耗、云回落率、净云调用；不以终端出货替代 | https://machinelearning.apple.com/research/introducing-apple-foundation-models，2024-06-10 | 季度 | 固定负载资源成本 |
| 具身采集、仿真与部署 | 同场景成功率、人工接管、付费复购和数据使用权；执行件出货不能代证 | https://investor.hesaitech.com/zh-hant/node/8506/pdf，2026-08-18 | 季度 | 终端付费与推理后毛利 |
| 项目资金落实 | 同借款主体的承诺、可提款、已到账、已支出及追索；不混融资估值 | https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4，2026-07-29 | 季度及事件 | 合同与资金兑现 |
| 电力合同与供电兑现 | 同站址合同 MW、实际送电 MW、供电可靠性与日期分别记录 | https://www.crusoe.ai/resources/newsroom/crusoe-announces-flagship-abilene-data-center-is-live，2025-09-30 | 月度及事件 | 区域电力与调试 |
| 土建完工验收 | 同期别的建筑竣工证明、移交范围与计划差异；未取得验收书即缺数 | https://www.crusoe.ai/resources/newsroom/crusoe-announces-flagship-abilene-data-center-is-live，2025-09-30 | 月度及事件 | 区域电力与调试 |
| 机电验收与调试 | 同期别综合负载测试、故障切换和冷却验收；设备到场不算 | https://www.crusoe.ai/resources/newsroom/crusoe-announces-flagship-abilene-data-center-is-live，2025-09-30 | 月度及事件 | 区域电力与调试 |
| 集群调试与客户上线 | 同批集群客户验收日、可计费 GPU 时与实际利用率，区分公告上线 | https://www.crusoe.ai/resources/newsroom/crusoe-announces-flagship-abilene-data-center-is-live，2025-09-30 | 月度及事件 | 可收费算力与实际利用率 |
| 收入确认与回款 | 同合同 RPO、确认收入、递延与应收账龄、现金实收；不同公司口径不拼接 | https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4，2026-07-29 | 季度 | 合同与资金兑现 |
| 模型平台收费权 | 同客户实付单价、复购、毛利及退出成本；只披露增长则不升级 | https://investors.cerebras.ai/news-releases/news-release-details/cerebras-systems-fast-inference-cloud-business-nearly-quadruples，2026-08-12 | 季度 | 终端付费与推理后毛利 |

反证线索（计划）：US Conec 发布插芯与连接器多源供应框架；合作不是合格增量产能，但不能忽略潜在可替代供给。来源：https://www.usconec.com/，2026-10-10 核验。
研发人才不纳入独立卡点，理由见否定节；其工程交付影响仍通过 C63 与厂址观察。上表是可执行取数定义，产品入口无法提供的净报价、留存或验收明细仍标未核实，不能把监测设计写成已有面板实绩。

## 2. 新候选评估

### 近线 HDD：容量配给与集中供应下的收费能力

边界（推断）：对象是云与企业近线硬盘的合格容量及长约交付，不包括消费盘、NAND，也不把硬盘所有需求归因于 AI。位于 C07 与数据平台之间；盘片、磁头只作下一层验证，不在本期再立候选。
核心证据（事实／合同口径）：Seagate 管理层称近线产能几乎全数分配至下一自然年末，且多数云客户已有容量协议；并非已经交付，也并非逐料号配给。来源：https://s24.q4cdn.com/101481333/files/doc_financials/2026/q3/CORRECTED-TRANSCRIPT_-Seagate-Technology-Holdings-Plc-STX-US-Q3-2026-Earnings-Call-28-April-2026-5_00-PM-ET.pdf，2026-04-28。
实绩：Seagate 末财季 GAAP 毛利率 52.3%（来源：https://investors.seagate.com/news/news-details/2026/Seagate-Technology-Reports-Fiscal-Fourth-Quarter-and-Fiscal-Year-2026-Financial-Results/，2026-07-28），上年同期 37.4%（同上）。
实绩：同季 GAAP 营业利润率 43.0%（同上），上年同期 23.2%（同上）；这支持利润兑现，不能单独识别同规格涨价。
实绩：全年 GAAP 毛利率 45.6%（同上），上年 35.2%（同上）；全年经营现金流 37 亿美元（同上），自由现金流 31 亿美元（同上）。
独立交叉验证（实绩）：Western Digital 末财季 GAAP 毛利率 54.1%（来源：https://investor.wdc.com/node/28586，2026-08-05），上年同期 41.0%（同上）。
实绩：同期 GAAP 营业利润率 41.7%（同上），上年同期 26.1%（同上）；经营现金流 13.9 亿美元（同上），自由现金流 12.8 亿美元（同上）。
实绩：Western Digital 全年 GAAP 毛利率 48.9%（同上），上年 38.8%（同上）；使用持续经营口径，不把剥离后的闪存利润混入硬盘。
独立反证源（计划）：东芝提出 40TB 级产品（来源：https://www.toshiba-storage.com/wp/wp-content/uploads/2026/03/TOSHIBA_Article-Storage-Trends-2026.pdf，2026-10-10 核验，原文标三月）及增加盘片、采用玻璃的技术路线；不是已认证合格供给。
来源独立性：Seagate、Western Digital、东芝是独立披露主体；Seagate 财报与法说只算一个主体。第一份证明容量分配，第二份检验利润兑现，第三份检验供给解除路径；不声称三家都确认短缺。
证据等级：公司级；主属性证据句：Seagate 对近线产能分配的明确陈述构成局部可供容量受约束的证据，因此暂拟“物理短缺”，但同规格净价、交期和分客户履约仍未核实。
拟登记行（只供评估；ID 留空，阶段仍是假设）：

| ID | 卡点 | 类型 | 假设阶段 | 主要拿租者 | 优先级 | 对象属性 | 供需状态 | 优势状态 |
|---|---|---|---|---|---|---|---|---|
|  | 近线 HDD 合格容量与长约交付 | 寡头、局部容量配给 | S2（假设） | Seagate（STX，NASDAQ）；Western Digital（WDC，NASDAQ）；东芝（私有，无直接上市载体） | B | 物理短缺 +次：技术-生态收费权 | 局部紧张 | 验证中 |

谁可能拿租（推断）：优先检验成品盘厂 Seagate、Western Digital；东芝为未上市对照。毛利和现金流不等于增量资本回报，尚不能把利润归给盘片、磁头或控制器供应商。
最小验证：取得同容量、接口、保修、认证版本的净报价、交期、可交付容量和不可取消条款；至少跨独立供方与客户核验，分清容量预留、订单和实际出货；按季度跟踪合格 EB，而非盘片厂扩产金额。
反证：面积密度提升和客户资格通过使供给增加，交期回归正常、单位容量净价下行且现金回报恶化；或长约没有数量约束、可无成本延期，则降回观察。
共识隔离：AI 数据增长只是需求叙事；本提案依据容量配给与经营兑现，未用营收增速、投资计划或股价证明阶段。

## 3. C 级登记项升级检查

判断门槛：有公司级以上核心证据才建议 B；这里的 B 是研究优先级，不是阶段上升或买入意见。量产认证、集团毛利、营收与扩产只说明经营活动，必须继续连到切换成本、复购、净价或可交付能力。
| ID／对象 | 当前现状与来源（事实，含主张性质） | 核心证据／建议 | 理由与下一次触发 |
|---|---|---|---|
| C04 推理芯片 | Cerebras 已披露实际云收入，但尚无同群客户续费与完整成本优势。https://investors.cerebras.ai/news-releases/news-release-details/cerebras-systems-fast-inference-cloud-business-nearly-quadruples，2026-08-12 | 无；维持 C | 云增长不是芯片租金；补实付复购、推理后毛利 |
| C14 玻璃基板 | Absolics 页面主要为合作与政策支持，商业合格良率和同规格交期未核实。https://www.absolicsinc.com/strategic-partners_news，2026-10-10 核验 | 无；维持 C | 从计划转客户验收并重复采购后再评 |
| C15 掩膜 | HOYA 将 EUV 销售与 ASP 改善联系到高端产品组合，未给出同规格涨价与配给。https://www.hoya.com/wp-content/uploads/2026/09/FY26-Q1-FAQ_English.pdf，2026-09-25 | 无；维持 C | 不能把组合改善当同规格提价；补续购、认证转换成本 |
| C23 特气 | Air Liquide 说明载气现场供应与特种材料用途，未核实特气产品的切换成本或配给。https://www.airliquide.com/group/activities/electronics，2026-10-10 核验 | 无；维持 C | 不把现场载气站长期合同移植成所有特气收费权 |
| C27 石英 | Sibelco 半年报称光伏相关高纯石英疲弱，不能据此确认半导体级供给。https://www.sibelco.com/en/news/sibelco-delivers-resilient-2026-first-half-results，2026-08-28 | 无；维持 C | 分纯度、坩埚寿命与客户资格后看净价交期 |
| C29 CMP | Entegris 年报披露耗材随客户工艺指定，替换耗时、成本高且影响良率，并具有重复消耗属性。https://www.sec.gov/Archives/edgar/data/1101302/000110130226000055/ars2025final.pdf，2026-05-06 | 公司级；升级为 B | 收费权检验成立，供需仍未证实；简档限定 CMP 耗材 |
| C41 PCB 设备化学品 | MKS 披露冗长资格验证，但涉及集团多产品，重要客户无最低购买承诺。https://investor.mks.com/static-files/1733e9ef-bfc7-49db-ac8a-ba9032ce45f2，2026-02-24 | 无；维持 C | 需 PCB 电镀配方或设备客户复购，不能借半导体气路认证租 |
| C47 PCIe Switch | Astera 已披露产品放量和集团利润；Scorpio 将成为最大产品仍属指引。https://www.sec.gov/Archives/edgar/data/1736297/000173629726000033/q226exhibit991.htm，2026-10-10 核验 | 无；维持 C | 剥离 Retimer 后补 Switch 客户续单、净价和切换成本 |
| C53 核燃料浓缩 | Urenco 明确已实现价格提高，并续签既有客户合同。https://www.urenco.com/news/global/2026/full-year-2025-audited-results，2026-03-12 | 公司级；升级为 B | 先限定浓缩服务收费权；铀矿、转化、HALEU 不互证 |
| C62 负载平滑 | NVIDIA 方案说明不同时间尺度的储能用途，未提供供应商净报价和验收复购。https://developer.nvidia.com/blog/building-the-800-vdc-ecosystem-for-efficient-scalable-ai-factories/，2025-10-13 | 无；维持 C | 架构必要性不等于供应稀缺；补料号认证与量产 |
| C67 水与许可 | DOE 指出数据中心冷却用水可优化，未提供特定水权的可交易租金。https://www.energy.gov/cmei/femp/cooling-water-efficiency-opportunities-federal-data-centers，2026-10-10 核验 | 行业叙事；降为 D | 保留真实站址约束；无直接拿租者及租金证据，不独立立档 |
| C70 高速 IP | Alphawave 历史年报有重复客户与不可取消 IP 合同，但现期独立产品延续未核实。https://s204.q4cdn.com/645488518/files/doc_downloads/2025/07/Annual-Report-of-Alphawave-for-the-financial-year-ended-31-December-2024.pdf，2026-10-10 核验 | 公司级历史；维持 C | 收购后净续费与归属未闭环；不靠过期业务边界升级 |
| C71 国产加速卡 | 寒武纪半年报提供经营实绩，未核实同任务可用算力、同客户续购与租金。https://static.cninfo.com.cn/finalpage/2026-08-08/1225464969.PDF，2026-08-08 | 无；维持 C | 收入增长不代替可服务算力；补验收、软件迁移与实付 |
| C72 制程与 HBM | 中芯季度报告是公司经营口径，不提供国产 HBM 合格出货或特定先进节点净价。https://www.hkexnews.hk/listedco/listconews/sehk/2026/0514/2026051400908.pdf，2026-05-14 | 无；维持 C | 拆节点、代工与 HBM 后验证，不能用公司利用率代替 |
| C73 国产设备 | 中微半年报披露先进逻辑设备通过客户验证、交付按时率较高，未披露同款配给与续购溢价。https://static.cninfo.com.cn/finalpage/2026-08-20/1225482884.PDF，2026-08-20 | 无；维持 C | 验证通过是资格事实，不能直接升级为认证收费权 |
| C74 国产材料 | 安集半年报称先进清洗液放量、部分刻蚀液小量量产，未披露同配方净价与客户转换成本。https://static.cninfo.com.cn/finalpage/2026-08-27/1225513853.PDF，2026-08-27 | 无；维持 C | 不把“提高粘性”的管理层目标当已验证留存；与 C29 去重 |
| C75 国产互联 | 华为展示超节点系统，产品规模与性能说明未给出客户验收净价或复购。https://www.huawei.com/cn/news/2026/7/atlas-950-superpod，2026-10-10 核验 | 无；维持 C | 定点项目调试成功、实收及迁移成本后再评 |
| C76 稀土管制 | 商务部规则入口可核政策，未核实许可差异造成的同规格交期和企业超额净价。https://exportcontrol.mofcom.gov.cn/，2026-10-10 核验 | 行业叙事；降为 D | 政策本身不是拿租者；保留出口合规与供应风险观察 |
| C78 谐波减速器 | HDS 披露业绩预测，未取得机器人指定规格的配给、实际涨价或重复合同。https://www.hds.co.jp/english/ir/achievements/forecast/，2026-10-10 核验 | 无；维持 C | 需求预测不等于合格产能约束；补寿命认证与订单质量 |
| C79 电机 | Maxon 官方披露经营及可持续资料，未拆无框、空心杯产品净价或续单。https://www.maxongroup.com/en-gb/company/sustainability，2026-10-10 核验 | 无；维持 C | 普通电机不能借高精度产品名称推定收费权 |
| C80 力觉传感 | Novanta 年报为集团与分部口径，不能从医疗及自动化综合毛利推出 ATI 力觉租金。https://s24.q4cdn.com/409314640/files/doc_financials/2025/ar/80443_002_BMK1.pdf，2026-10-10 核验 | 无；维持 C | 需机器人力觉的认证、客户切换损失与续购 |
| C81 雷达视觉 | 禾赛机器人雷达出货增长，但公告称总体 ASP 下降，产品组合拖累毛利。https://investor.hesaitech.com/zh-hant/node/8506/pdf，2026-08-18 | 无；维持 C | 量增不是同规格配给；分机器人产品测净价与留存 |

汇总（推断）：建议升级 B：C29、C53；建议转 D：C67、C76；其余维持 C。未出现足以把所有国产设备、材料或机器人零件一并升级的证据。
C53 的实绩核对：Urenco 全年收入 20.962 亿欧元（来源：https://www.urenco.com/news/global/2026/full-year-2025-audited-results，2026-03-12），公司明确归因于实现价格提高；EBITDA 8.042 亿欧元（同上）。
反向检查（实绩）：Urenco 半年收入 6.454 亿欧元（来源：https://www.urenco.com/news/global/2026/half-year-2026-unaudited-financial-results，2026-08-13），上年同期 8.304 亿欧元（同上），交货时间导致收入后移。
实绩：同期经营现金 2.204 亿欧元（同上），资本开支 2.514 亿欧元（同上）；新增产能已经部分上线。订单簿不能当收入，扩产也不能当已完成的短缺解除。
C53 边界：Urenco 无直接上市载体；登记的 Cameco、Centrus 与其产品组合不同，不能把 Urenco 浓缩价格证据直接外推为这些公司的同等回报。
C81 实绩：机器人雷达季度交付 142,371 台（来源：https://investor.hesaitech.com/zh-hant/node/8506/pdf，2026-08-18），上年同期 48,531 台（同上）；集团毛利率 40.1%（同上），上年同期 42.5%（同上）。
上述数字只用于辨别需求增长、现金兑现与产品组合；没有用营收增速、集团毛利或预测替代各项核心检验。

## 4. 清晰性检查结果

机械范围：仅扫描 constraints/ 下实际存在的 C 档案，不把无档案的登记项算缺字段；“摘要第 1 行”取摘要首个“阶段与一句依据”条目，阶段仅取顶部同名字段；文件名和数量为本地复算事实。
| 检查项 | 数量 | ID／原文 |
|---|---|---|
| 实际 C 档案 | 57 | 以本次读取文件为准，登记总数不等于档案数 |
| 摘要首条仍含“简档阶段未填” | 26 | C07、C08、C10、C18、C21、C22、C26、C28、C32、C34、C36、C37、C44、C46、C50、C51、C54、C55、C56、C58、C60、C61、C64、C69、C77、C82 |
| 顶部阶段无 S 码 | 2 | C10、C22：待定 |
| 顶部阶段无日期 | 0 | 无 |
| 主要拿租者含“待确认” | 3 行 | C13：Shinko（已私有化，待确认）；C71：摩尔线程、沐曦、壁仞（ticker 待确认）；C72：长鑫（上市状态待确认） |

只列不改。C43 保留完整档案而现登记 B，不能因其优先级推定摘要为占位；C10、C22 顶部写待定仍有日期，所以无 S 码与缺日期不能合并计数。
额外差异：map/11 仍把部分 D 指标称候选，而登记表已收录；以登记表为准。C47 与 C36 在 Retimer 范围重叠，保留 PCIe Switch 观察，避免重复拿租计算。
上市状态异常（事实）：C04 登记仍称 Cerebras 私有或待上市，但公司公告已使用 NASDAQ: CBRS。来源：https://investors.cerebras.ai/news-releases/news-release-details/cerebras-systems-fast-inference-cloud-business-nearly-quadruples，2026-08-12；本任务不回填。
不可达记录：Alphawave 现期账户正文未成功取得，登记入口可达；改用历史原始年报，并维持 C。入口：https://find-and-update.company-information.service.gov.uk/company/13073661/filing-history，不可达（2026-10-10，指所链接现期账户正文）。

## 5. 被否定的候选与假说

| 被否定的主张 | 理由与保留边界 |
|---|---|
| GPU 机柜每个零件都应该有独立 C 编号 | 物料必要性不等于拿租能力；普通风扇、常规连接件与 ODM 若无切换损失和超额回报，维持需求或成本观察 |
| 磁性元件、MT 插芯、铜箔有产品就能立卡点 | 本期否定直接立项，不否定将来短缺；缺同规格净价、交期和合格产出，先列观察 |
| BBU、平滑储能可解决持续电力不足 | 备电与瞬态缓冲不增加长期净能源；长时储能还需要充电来源、持续时长与并网许可 |
| 人才稀缺必然产生上市公司租金 | 薪酬可能由个人获取且侵蚀企业回报；无可归属公司租金，研发人才不独立纳入 |
| 有水资源或许可限制就应建立可投资水权卡点 | 区域限制真实，但水权可转让性、定价和拿租载体均未核实；C67 转背景，保留工程否决条件 |
| 通用标注、仿真合作名单构成数据护城河 | 未证明独占权、复购和客户迁移损失；不新增通用标注卡点 |
| 模型付费增长、融资估值证明平台收费权 | 未扣完整推理成本、优惠和关联交易，增长可能依赖补贴；保留需求指标 |
| MFC、Retimer、现场电源应重新编号 | 分别已有 C82、C36/C47、C48/C52；补证据和边界即可，不能以重复编号冒充覆盖增加 |
| 国产化、扩产和路线图足以把所有 C 项升 B | 本期未取得对应产品核心证据；政策许可、可生产、可验收、可复购及拿租是不同命题 |
| HDD 或浓缩服务利润上升证明全产业普遍短缺 | 产品组合、技术进步和交货时点都会影响财务；只把明确容量分配和已实现价格作为相应核心证据 |

## 6. 来源清单

日期为披露日；明确写“核验”的是访问日期，不能冒充发表日。所有外部依据为发行人、监管机构或政府的一手材料；未引用二级媒体作为结论证据。本期未使用行业机构公开摘要。
本地基准：RESEARCH-CHARTER.md 指定章节；docs/2026-10-10-goal-review.md 指定章节；constraints/_register.md 全文；map/ 全部结构文件及待补、当日补记；docs/2026-10-09-ai-value-chain-coverage-review.md 指定章节；reviews/2026-10-09-candidate-*.md 建议表；docs/DESIGN.md 指定章节。读取日：2026-10-10。
- Seagate 法说原始发言（公司托管的整理稿）：https://s24.q4cdn.com/101481333/files/doc_financials/2026/q3/CORRECTED-TRANSCRIPT_-Seagate-Technology-Holdings-Plc-STX-US-Q3-2026-Earnings-Call-28-April-2026-5_00-PM-ET.pdf，2026-04-28。
- Seagate 财年及末季业绩：https://investors.seagate.com/news/news-details/2026/Seagate-Technology-Reports-Fiscal-Fourth-Quarter-and-Fiscal-Year-2026-Financial-Results/，2026-07-28。
- Western Digital 财年及末季业绩：https://investor.wdc.com/node/28586，2026-08-05。
- 东芝储存趋势技术文档：https://www.toshiba-storage.com/wp/wp-content/uploads/2026/03/TOSHIBA_Article-Storage-Trends-2026.pdf，2026-10-10 核验；原文标三月。
- HOYA 季度问答：https://www.hoya.com/wp-content/uploads/2026/09/FY26-Q1-FAQ_English.pdf，2026-09-25。
- Entegris 年度报告：https://www.sec.gov/Archives/edgar/data/1101302/000110130226000055/ars2025final.pdf，2026-05-06。
- MKS 年度报告：https://investor.mks.com/static-files/1733e9ef-bfc7-49db-ac8a-ba9032ce45f2，2026-02-24。
- Urenco 全年审计业绩：https://www.urenco.com/news/global/2026/full-year-2025-audited-results，2026-03-12。
- Urenco 半年未审计业绩：https://www.urenco.com/news/global/2026/half-year-2026-unaudited-financial-results，2026-08-13。
- Cerebras 云业务业绩：https://investors.cerebras.ai/news-releases/news-release-details/cerebras-systems-fast-inference-cloud-business-nearly-quadruples，2026-08-12。
- Absolics 官方新闻：https://www.absolicsinc.com/strategic-partners_news，2026-10-10 核验。
- Air Liquide 电子业务：https://www.airliquide.com/group/activities/electronics，2026-10-10 核验。
- Sibelco 半年业绩：https://www.sibelco.com/en/news/sibelco-delivers-resilient-2026-first-half-results，2026-08-28。
- Astera 季度业绩原始公告：https://www.sec.gov/Archives/edgar/data/1736297/000173629726000033/q226exhibit991.htm，2026-10-10 核验。
- NVIDIA 直流生态技术说明：https://developer.nvidia.com/blog/building-the-800-vdc-ecosystem-for-efficient-scalable-ai-factories/，2025-10-13。
- DOE 冷却水效率指南：https://www.energy.gov/cmei/femp/cooling-water-efficiency-opportunities-federal-data-centers，2026-10-10 核验。
- Alphawave 历史年度报告：https://s204.q4cdn.com/645488518/files/doc_downloads/2025/07/Annual-Report-of-Alphawave-for-the-financial-year-ended-31-December-2024.pdf，2026-10-10 核验；非现期。
- Companies House 账户登记入口：https://find-and-update.company-information.service.gov.uk/company/13073661/filing-history，2026-10-10 核验；现期正文不可达。
- 寒武纪半年报：https://static.cninfo.com.cn/finalpage/2026-08-08/1225464969.PDF，2026-08-08。
- 中芯季度公告：https://www.hkexnews.hk/listedco/listconews/sehk/2026/0514/2026051400908.pdf，2026-05-14。
- 中微半年报：https://static.cninfo.com.cn/finalpage/2026-08-20/1225482884.PDF，2026-08-20。
- 安集半年报：https://static.cninfo.com.cn/finalpage/2026-08-27/1225513853.PDF，2026-08-27。
- 华为 Atlas 超节点公告：https://www.huawei.com/cn/news/2026/7/atlas-950-superpod，2026-10-10 核验。
- 商务部出口管制信息：https://exportcontrol.mofcom.gov.cn/，2026-10-10 核验。
- HDS 业绩预测：https://www.hds.co.jp/english/ir/achievements/forecast/，2026-10-10 核验。
- Maxon 企业披露：https://www.maxongroup.com/en-gb/company/sustainability，2026-10-10 核验。
- Novanta 年度报告：https://s24.q4cdn.com/409314640/files/doc_financials/2025/ar/80443_002_BMK1.pdf，2026-10-10 核验。
- 禾赛季度公告：https://investor.hesaitech.com/zh-hant/node/8506/pdf，2026-08-18。
- 慧荣企业 SSD 控制器：https://www.siliconmotion.com/products/enterprise/detail，2026-10-10 核验。
- Coilcraft 磁性元件目录：https://www.coilcraft.com/en-us/products/，2026-10-10 核验。
- US Conec MT 插芯：https://www.usconec.com/ferrules/mt，2026-10-10 核验。
- NVIDIA 网络产品：https://www.nvidia.com/en-us/networking/，2026-10-10 核验。
- Tesla 储能技术资料入口：https://www.tesla.com/support/energy/megapack/resources，2026-10-10 核验。
- JX 金属铜箔等产品：https://www.jx-nmm.com/products/，2026-10-10 核验。
- DOE 能源韧性模型：https://www.energy.gov/oe/north-american-energy-resilience-model，2026-10-10 核验。
- NVIDIA Dynamo 官方文档：https://docs.nvidia.com/dynamo/，2026-10-10 核验。
- Snowflake Cortex 官方文档：https://docs.snowflake.com/en/user-guide/snowflake-cortex/aisql，2026-10-10 核验。
- Apple 端云模型技术说明：https://machinelearning.apple.com/research/introducing-apple-foundation-models，2024-06-10。
- Crusoe Abilene 上线披露：https://www.crusoe.ai/resources/newsroom/crusoe-announces-flagship-abilene-data-center-is-live，2025-09-30。
- Microsoft 财年末季法说：https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4，2026-07-29。
 - US Conec 官方多源供应公告索引：https://www.usconec.com/，2026-10-10 核验。
