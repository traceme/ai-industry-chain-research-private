# 八份退回档案整改与复审：版本、证据边界和遗留缺项

日期：2026-10-24。范围：C07、C28、C32、C37、C44、C46、C58、C61，逐项接续[10月23日补审](2026-10-23-current-dossier-audit.md)。本轮完成的是明确退回项的修正及新版复审，不是补齐全部产业证据或重新审核全档每个外部数字。

## 结果与上一版差异

**8份明确整改全部完成，逐份生成v2意见及新SHA-256。** 当前有效的26份审核中，8份为10月24日整改复审，18份保留10月23日意见、日期与原文件哈希；均为有保留研究用途，待处理的明确退回项由8降至0，无保留实证通过仍为0。历史34份原审／26份缺原审的统计不变。

旧审核文件及`current-audit-2026-10-23.json`完整保留；当前索引每个对象只有一个有效版本，通过新意见链接追溯前审。当前快照为`tasks/results/current-audit-2026-10-24.json`。执行与复审均由本轮代理完成，不宣称独立第三方审计。

## 逐份整改结论

| 对象 | 原问题 | 本轮修正与复审结果 | 尚未完成的产业验证 |
|---|---|---|---|
| [C07 NAND／企业SSD](../constraints/C07-nand-essd.md) | PSTG／P混用；K2日期09-29／09-30不一致 | 当前P与3月事件历史PSTG分开，核4月切换安排和8月财报；K2按英文正文2025-09-29引用，解释URL日期片段，整改项通过 | 同容量／耐久／固件的客户接受、净价、到货与控制器型号原文差异 |
| [C28 EUV零部件](../constraints/C28-euv-supply-chain-parts.md) | Comet／ASM与直接候选并列，展示可能夸大EUV暴露 | 两者移到独立“相邻环节观察”，直接候选仅VAT；同步登记表和设备结构图，整改项通过 | VAT具体EUV零件、客户资格、交期、替代供方及独立现金贡献 |
| [C32 硅光／TFLN](../constraints/C32-silicon-photonics-tfln.md) | 合同与扩产不能确认S3共识顶 | 摘要、字段、历程、观察窗、结论均标明沿用历史S3假设；明确阶段证据重新审核条件，整改项通过 | 独立共识、扩产覆盖与可比估值证据；ASP、预收新收／抵扣／退款和合格产出 |
| [C37 连接器／铜缆](../constraints/C37-connectors-copper-cable.md) | 单一卖方研报镜像被用于阶段确认 | 仅保留主题讨论线索，S2及2024Q1起点为历史假设；不作独立供需或估值实证，整改项通过 | 具名客户采购、同规格交期／净价、盈利预期重估及现金贡献 |
| [C44 功率半导体](../constraints/C44-power-semis.md) | Wolfspeed两份发行人文件误标“独立” | 两处改发行人一手、非独立，明确SEC只是披露渠道，不增加独立产业证据数，整改项通过 | 按电压／材料／转换位置验证AI客户量产、净价和现金 |
| [C46 BMC](../constraints/C46-bmc.md) | 仍要求另验台湾本地直接交易通道 | 删除旧待办，与市场清单统一台湾本地暂不交易；ADR未核实保留，整改项通过 | 客户固件／安全版本资格、第二来源及BMC独立现金 |
| [C58 UPS／BBU](../constraints/C58-ups-bbu.md) | 台达观察段和备注残留“准入待核／另核通道” | 两处统一台湾本地暂不交易，与准入列一致，不混淆泰国主体，整改项通过 | 同配置认证、切换持续时间、批量接受、净价与现金 |
| [C61 柴油发电机](../constraints/C61-diesel-generators.md) | 本年／前年随阅读时点漂移 | 重读2025-06-03公告，固定目标2026年、基期2024年；计划与实际产量分开，整改项通过 | 2026同厂同产品实际产量、发动机／整机分段交期及逐单净价 |

## 三处必须保留的事实边界

**C07不是把所有PSTG机械替换成P。** 发行人4月7日公告安排4月17日起切换，8月26日财报已使用NYSE: P；3月调价时的历史代码仍为PSTG。K2英文公告正文为9月29日，URL中含9月30日；本次未证实另有修订版本或时区解释。[代码切换公告](https://www.everpuredata.com/company/newsroom/press-releases/everpure-to-change-ticker-symbol.html)、[后续财报](https://investor.everpuredata.com/news-and-events/press-releases/press-release-details/2026/Everpure-Announces-Second-Quarter-Fiscal-2027-Financial-Results/default.aspx)、[K2原文](https://www.kioxia.com/en-jp/about/news/2025/20250930-1.html)；核验2026-10-24。

**C61目标为到2026年较2024年增长超过120%。** 原公告发布于2025年6月3日，比较用语为“by 2026 as compared to last year”；不能按2026年阅读时点解释“上一年”，也不能把计划当成已实现产量。Minnesota机组组装与Aiken发动机扩产分别验证。[Rolls-Royce原公告](https://www.rolls-royce.com/media/press-releases/2025/03-06-2025-rr-powers-data-center-growth-with-increased-investment-in-us-manufacturing.aspx)；核验2026-10-24。

**C28相邻业务不再进入直接候选聚合。** Comet产品资料说明其服务沉积／刻蚀等离子体工艺，ASM资料明确为ALD设备；尚无据此认定EUV整机部件直接供货的证据。缺证据不等于断言绝无相关客户；补出具体物料、客户资格及商业供货后才能另审归属。[Comet产品](https://pct.comet.tech/en/products)、[ASM产品](https://www.asm.com/our-technology-products/ald)；动态页核验2026-10-24。

## 阶段、准入及网站影响

- C32保留历史S3，C37保留历史S2，均明确阶段依据待重新审核。本轮没有自动升级、降级或作新阶段裁决；不要把“整改项通过”读成“共识顶已证实”。
- 台湾本地暂不交易依[市场清单](../docs/MARKETS.md)执行；证券载体、权限与业务竞争力分别判断。
- C28两家相邻对象不再进入直接候选表，网站聚合公司条目由292变为290；其原始业务与载体信息仍保留在C28相邻表和设备结构图。该差异是归属纠正，不是新建或删除产业层。
- 84项登记、60份卡点档案、22份公司档案保留；其他18份当前补审文件未改。全库阶段代码、评级与准入政策保持；307项扫描、九卡、Childress原观察窗、P14/P15与历史图卡不因本次整改重算。

## 验收与后续

每份v2意见列明前审、前后文件哈希、具体整改、复审范围及遗留缺项；可从对应档案页的当前审核区域查看。`tasks/review-index.md`和派生`constraints/_status.md`指向新版，旧审核不被覆盖。

验证记录：`tasks/results/dossier-revisions-2026-10-24-acceptance.json`。定向取证、短引文、来源日期及返回文本哈希：`tasks/results/dossier-revisions-2026-10-24-evidence.json`。离线复核命令：`python3 tasks/verify_dossier_revisions_20261024.py`。网站构建、内网HTTP、搜索及当前哈希显示按本轮实际结果记录，不沿用10月23日验收。

下一步按正式披露接续客户资格、同批交付、净价和现金；C32/C37单独补阶段证据并裁决。8项整改不再列为未做，也不将保留的产业缺项隐藏成整档通过。
