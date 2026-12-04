# P13 第十二批：光互联部署与替代口径

2026-10-15。范围为C33-1/4/5、C39-6、C40-5五行；不等于全库扫描。生产、送样、规格、预测、客户验收分别记述。没有客户验收台数与端口数时不以设备规格填入。

## 型号与客户证据

| 对象 | 本批可确认的原文含义 | 不能据此确认 |
|---|---|---|
| Broadcom TH6-Davisson BCM78919 | 【事实／厂商供货表述·一手】2025年公告开头称出货，但Availability段明确是向早期客户/伙伴送样；102.4Tb/s、16×6.4Tb/s为规格。来源：[bcom-davisson-html](https://investors.broadcom.com/news-releases/news-release-details/broadcom-announces-tomahawkr-6-davisson-industrys-first-1024)（2025-10-08，核验2026-10-15） | 不能删去送样限定，也不能把102.4Tb/s当商业交付规模；原C33-1只引出货措辞现纠正。 |
| Broadcom 2026年展会 | 【事实／展会安排·一手】3月OFC把Tomahawk 6量产出货与TH6-Davisson CPO分别列举；10月OCP公告仍是展示产品组合。来源：[bcom-ofc-reader](https://investors.broadcom.com/node/64036/pdf)（2026-03-12，核验2026-10-15）；[bcom-ocp](https://investors.broadcom.com/news-releases/news-release-details/broadcom-redefines-ai-infrastructure-industry-leading-networking)（2026-10-08，核验2026-10-15） | 不将Tomahawk 6基础交换芯片的量产表述直接移植到Davisson客户验收；展会展示没有替代交付记录。 |
| NVIDIA Spectrum-X Ethernet Photonics | 【事实／厂商生产声明·一手】5月31日公告称已在生产，列CoreWeave、Lambda、OCI为首批伙伴/采用方；同篇Vera Rubin整机生产出货仍安排在秋季。动态页还保留2026下半年供货说明。来源：[nv-production](https://nvidianews.nvidia.com/news/vera-rubin-full-production-agentic-ai-factory)（2026-05-31，核验2026-10-15）；[nv-product](https://www.nvidia.com/en-au/networking/products/silicon-photonics/)（动态页未列发布日期，核验2026-10-15） | 生产里程碑不等于具名客户验收；公告名单与规格不形成累计交换机/端口出货数。 |
| Lambda Quantum-X Q3450-LD | 【事实／客户工程样机·一手】客户披露开箱、机架/母线/液冷/光纤安装，明确处于工程样机阶段。144×800G、115.2Tb/s、18个外置光源模块为设备规格。来源：[lambda-sample](https://lambda.ai/blog/unbox-one-of-nvidias-first-co-packaged-optics-samples-with-lambda)（2026-06-01，核验2026-10-15） | 客户自行描述安装可支持样机接触和工程验证；不能把规划表中的12/100/216/1,440台当实际部署，亦非商业验收端口数。 |
| CoreWeave Spectrum-X Multiplane | 【事实／厂商部署声明·一手】8月24日NVIDIA称CoreWeave将Multiplane用于生产。来源：[nv-august](https://blogs.nvidia.com/blog/vera-rubin-lpx-spectrum-x-nvlink-fusion/)（2026-08-24，核验2026-10-15） | 原段未把该部署限定为Photonics CPO型号；不将普通Spectrum-X或Multiplane与CPO混同。 |
| CoreWeave客户自述及NVIDIA后续量产声明 | 【事实／客户采用及厂商量产声明·一手】[CoreWeave正文](https://coreweave.com/blog/why-ai-factories-need-proof-before-production)（取得页元数据2026-10-02）自行声明属于Photonics早期采用方；[NVIDIA博客](https://blogs.nvidia.com/blog/vera-rubin/)（页元数据2026-07-21）称CPO交换机处于规模制造。均核验2026-10-15。 | 客户自述采用强于单方名单，但未给CPO型号/商业验收数量/日期；元数据时间不是首次采用时间，性能倍数不代替现场测试序列。 |

【来源独立性】Lambda为客户自身工程安装叙述，与厂商公告分列，但其节能估算仍沿用厂商参数，不能重复算独立运行测试。不同NVIDIA网页、不同Broadcom公告不增加独立客户证据数。CoreWeave正文自行声明属于Photonics早期采用方，提供客户侧采用线索，但仍未给具体CPO型号、验收台数/端口数与验收日；正文中的SN6600-LD部署另列，不混同。

## 技术路线与预测

【预测／研究机构原始公开摘要】TrendForce 6月15日预测CPO/NPO市场由2025年约1亿美元增至2030年超过390亿美元；同篇认为多路线共存。10月8日对VCSEL NPO预计2027—2028年有方案推出、2031年VCSEL数量6.5亿颗。来源：[tf-cpo](https://www.trendforce.com/presscenter/news/20260615-13098.html)（2026-06-15，核验2026-10-15）；[tf-npo](https://www.trendforce.com/presscenter/news/20261008-13260.html)（2026-10-08，核验2026-10-15）。两份材料对象、单位、终点不同，不算同口径预测上调或下调；客户路线归属是机构判断，未取得逐客户认证供应商/实际订单/量产日期。

【预测／研究机构观点】10月13日测试摘要将对准与完整PIC测试分开，举例完整测试可能超过100秒，讨论2027年平台整合及2028年规模验证。来源：[tf-test](https://www.trendforce.com/presscenter/news/20261013-13267.html)（2026-10-13，核验2026-10-15）。未披露指定型号良率、现场返修率、外置光源采购交期与每Tb/s总成本；测试耗时不是良率或订单兑现。

【事实／计划与设计规格·一手】NVIDIA/Cisco 10月12日发布USFP计划，面向400Gb/s每lane，首批规划16个全双工lane、未来可扩至32个及以上，标称整体容量最高12.8Tb/s；开源行业规格仍待推进。来源：[nv-pluggable](https://nvidianews.nvidia.com/news/nvidia-and-cisco-introduce-new-pluggable-optics-form-factor-to-scale-ai-factories)（2026-10-12，核验2026-10-15）。这支持继续跟踪可插拔路线，不是客户已经量产验收，更不能据此算CCL净替代面积。

## 成本、板材与规则判定

【事实／厂商规格·一手】Samtec Flyover描述以twinax绕过高损耗PCB高速路径，相关SFP/QSFP/OSFP产品仍用PCB低速信号/电源连接。来源：[samtec](https://www.samtec.com/high-speed-cable/flyover/)（动态页未列发布日期，核验2026-10-15）。这是路径设计，未给可比新旧平台的板层、面积、工时或实际设计定点数量，不能推定整块板材消失。

- C33-1：可确认厂商生产声明和客户工程样机；累计商业验收交换机/端口数量仍未知，维持部分读数。
- C33-4：公开预测与路线描述补入，改部分读数；未取得同口径修订、NPO实际订单领先及逐客户CPO排期后移，不能认定触发。
- C33-5：指定型号每Tb/s成本、一次通过率、现场返修率、外置光源交期未取，保持本周未取；宣传倍数与测试时间不充当这些字段。
- C39-6：平台PCB层数/面积与可比工时未取，保持本周未取；光互联生产不直接证明板材需求下降。
- C40-5：新增厂商生产与USFP计划、机构路线预测，改部分读数；同口径需求修订、实际量产替代和CCL面积/价值量仍缺。

【下一步】按具名客户/型号核验收到设备、运行与验收日期及数量；补相同负载、规格、运行时长的成本和返修分母；对PCB/CCL要求平台BOM或厂商分部证据。没有这些字段，不改阶段、供需、评级或重点跟踪方向。
