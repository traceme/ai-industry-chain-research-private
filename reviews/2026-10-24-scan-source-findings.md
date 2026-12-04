# 10月24日扫描原件补核：电力、光互连、现金与平台样本

## 本轮新增与使用边界

核验日2026-10-24。以下为本轮扫描的原件补核，不替代307项逐行处置，也不表示九张重点卡的核心事实已经闭环。事实、公司声明、计划和报价分别列示；未调整阶段、评级、准入或P14估值目标。

## EIA九月机组表：投运与计划修订分开

【官方初步统计／计算】[EIA目录](https://www.eia.gov/electricity/data/eia860m/index.php)10-23发布九月表。原始八月、九月XLSX已归档；按Plant ID＋Generator ID连接，七张表均读取。八月40,008条、九月40,149条；九月Operating 28,484条，其中OP 26,235条；Planned 2,358条，其中TS 157条；Retired 7,321条。Puerto Rico各表单列，未混入以上三类数字。记录增加141条不等于净投运141台。

【官方初步统计】NG燃料且原动机为CT／GT／CA的跨月比较发现47项字段变化，其中唯一由非OP进入OP的主键为俄克拉荷马GREC（165／4）：八月TS，九月OP，投运年月2026-09，铭牌594MW、夏季净容量416MW。不同容量口径分列；不证明向AI客户供电或获得可靠容量资格。

【计划修订】Orange County（66621／1A、1B、1C）仍TS，计划投运月9→10月；Project Matador（69799／六个机组）仍P，计划2027-09→2028-09。新增Grey Wolf／WT2记录仍TS，不能因“建设完成”算作商运。以上是初步登记修订，延期责任和工程原因没有取得。

八月12条缺Plant ID的历史退役记录不以站名强行接续；九月未发现缺Plant ID，不代表这12条已经补齐或复活。容量空白保留，Retired数量减少也不解释为退役逆转。数据与离线复算见[比较结果](../tasks/results/weekly-2026-10-24-eia.json)、`python3 tasks/weekly_20261024_eia.py`。对应C48-6、C52-2。

## WDC新申报：同一季度补现金与集中度口径

【财务实绩／发行人】[WDC FY27Q1 10-Q](https://investor.wdc.com/static-files/3d436529-f9fb-4ab0-8d2a-cdee0e84e703)10-23申报，财期截至10-02；原PDF直接访问403，Jina取得90页文本，不能声称原PDF已目视验真。第8页：OCF1,604、PP&E购置227、现金回购1,001、股权归属代扣税317、普通股股息56百万美元。OCF减PP&E＝1,377，为集团现金代理；回购、代扣税不得漏出股东现金桥，不能当近线业务独立现金。

【口径变更／发行人】收入附注将客户归属从中间采购者转为最终客户，并重述同期：前十大客户占比本季64%、上年同期73%。不得与未经重述的旧披露直接拼接，也不据此推断真实客户分散。该变化是客户集中度归属方法，未证明收入总净额法、合并范围或预付现金分类改变，**不新增T7触发**。

附注6的长期采购承诺合计304百万美元是供应商侧义务，不能当作客户HDD长约或销售积压；按表现、质量和技术等条件区分。原10-22已记近线223EB及毛利读数不重复算第二个新季度。对应C83-2。

## 光互连：新声明有进展，验收与净价仍缺

| 对象及原件 | 可采用事实／声明／计划 | 尚不能推出 |
|---|---|---|
| [中际旭创300308.SZ，10-23公告原件镜像](https://file.finance.sina.com.cn/211.154.219.97:9494/MRGG/CNSESZ_STOCK/2026/2026-10/2026-10-23/12655759.PDF) | 发行人称主要客户订单覆盖2027、部分客户给出2028需求指引；部分下一代产品合作研发及送样 | 需求指引不等约束订单；“价格体系健康”没有固定规格净价、取消条款或收款；拟注销不当已减少股数 |
| [新易盛300502.SZ，10-23公告](https://static.cninfo.com.cn/finalpage/2026-10-23/1225617676.pdf) | 发行人称800G／1.6T为今年交付主力、1.6T持续放量 | 无新增逐型号合格交付量、独立客户接受及产品现金，不改半年产销数属期 |
| [天孚通信300394.SZ，10-23公告](https://static.cninfo.com.cn/finalpage/2026-10-23/1225617692.pdf) | 明确称CPO配套FAU、ELS稳定量产交付，较笼统路线描述增加产品层声明 | 未给具名客户、合格批次数、良率、CPO分拆收入；不可外推NPO产品均已量产，激励目标不当盈利指引 |
| [源杰科技688498.SH，10-23公告](https://static.cninfo.com.cn/finalpage/2026-10-23/1225617693.PDF) | 二期土建、部分洁净室已完成；设备拟近期进厂，预计2026年底至2027年初形成产能 | 设备到厂、合格产出及客户接受尚未证明；Q3收入6.5—7亿元为预告，非完整季报实绩 |

对应C30-1／3、C31-4、C33-3和C38-6。同源挂多个指标只记录一次来源，不增加独立性。[联讯仪器10-23公告](https://static.cninfo.com.cn/finalpage/2026-10-23/1225617694.PDF)称下一代采样保持芯片已流片、计划下半年送样；只作测试路线观察，不替代Advantest／FormFactor指标或具名量产认证。

【产品进展／发行人】[聚辰股份688123.SH三季报](https://static.cninfo.com.cn/finalpage/2026-10-24/1225620951.PDF)第2页称eSSD／CXL配套VPD通过目标模组客户测试，搭载模组样品送终端验证；客户未具名、终端资格尚未完成，不能迁移为MRDIMM芯片资格或合格产出。原文对SOCAMM2／LPCAMM2与DDR5的并列表述只作为发行人产品说明，不作为内存总线分类依据。对应C08-1。

## 固定模型与租价：更新观测日，不混版本和服务档

【平台样本／计算】[OpenRouter排名](https://openrouter.ai/rankings)明确数据截至10-23，滚动周样本：原固定三模型DeepSeek V4.1 Flash 20.5T、GPT-6 Luna 6.74T、Claude Opus5.5 8.04T，合计35.28T；篮内占比约58.11%、19.10%、22.79%。与上次10-20窗口重叠四天，不能称完整独立周环比。1017新版本26.7T另列，不并入固定篮子；输入／输出／缓存／付费拆分仍未知。

【平台报价】同日端点API固定tag为relace、openai、anthropic，输入／输出／缓存读美元每百万Token分别0.07／0.50／0.008、0.10／0.50／0.01、4／20／0.20，与前次所记数值一致；没有新生效日。OpenAI flex另档不混入，标准档272,000输入阈值的加价仍单列。端点URL与原JSON见归档清单。对应D02-1／2／15。

【挂牌／平台】[Vast](https://vast.ai/pricing)10-24页面H100 SXM 80GB起价2.13、中位2.46美元/GPU小时；地区、可靠性、租约及样本量未固定，不能按中位数变化判断同篮子成交降价。[Nebius文档](https://docs.nebius.com/compute/resources/pricing)与[Lambda](https://lambda.ai/service/gpu-cloud)同配置美元价本次复读与已有记录一致；spot底价、普通按量及配置档位分开。均未补足四周实付租金和现金运行成本，T5仍不可判定。对应D03-1／3。

## 其他新增与排除项

- 【计划】[G42希腊合作](https://www.g42.ai/resources/news/g42-signs-strategic-agreement-explore-ai-infrastructure-applications-greece)：正文事件日10-22、网页日期10-23，MoU探索建设AI工厂，尚无可采用验收MW／GPU或回款。对应D04-2／4。
- 【日程】[HPS公告](https://www.globenewswire.com/news-release/2026/10/23/3387516/0/en/hammond-power-solutions-announces-third-quarter-2026-financial-results-conference-call-and-webcast-notification.html)10-23称Q3拟10-29盘后发布、10-30 09:00 ET电话会；[Oracle](https://investor.oracle.com/investor-news/news-details/2026/ORACLE-INVESTOR-DAY-MEETING-TO-BE-HELD-OCTOBER-28-2026/default.aspx)10-23称投资者日10-28 10:55美国中部时间。日程不提前计财务实绩。
- 搜索摘要把古河目录10-20日期与Hakusan条目拼接；[完整目录](https://www.furukawaelectric.com/en/release/2026/)显示Hakusan新厂消息为06-02，排除“十月新公告”。[TrendForce目录](https://insights.trendforce.com/archive)10-22文章是机器人主题，最新Radar仍10-19第006期，不能刷新DRAM周交期。
- 长电10-23三季报已取，但不是ASE／Amkor的同一财务主体；不混填这两家C12指标。检索未获得的逐产品报价、遥测、净价及同群回款继续未知。

## 对既有判断的影响

【推断】新增证据加强了部分供给推进、光互连产品交付声明及集团现金的可观察性，尚未补齐“同客户合格产出—净价—实收”的链条。EIA具体计划推迟提示工程窗口仍应逐站追踪；不能据匿名ERCOT事件归因Childress。C32／C37维持专项审核结论，七条触发须按各自联合条件复核，不能由行情或厂商乐观声明替代。
