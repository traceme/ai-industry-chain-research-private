# p4-subscriptions 审核意见（2026-10-09）

结论：通过。一处待改项随波次 2 任务顺带处理，不退回。

核对：
1. 范围：8 行、5 家供应商与扫描清单文末统计一致；只改 sources.md，新建 sources/inbox/paid/README.md；扫描清单未动。
2. 价格抽查（审核人员 直接打开页面）：LightCounting 季度报告 $5,995 一致；SEMI EDMD 订阅 6,950／10,900、单次 3,300／5,200 美元一致；TrendForce 会员页「描述 → Contact Us → 价格 → 下一套餐名」的排版下，HBM Package 为 USD 30,000、Server Market Bulletin 单独 USD 11,000／年一致，USD 18,000 对应 DRAM Platinum（含 DRAM Market Bulletin）与 研究执行 的保守表述相符。Mercury 直连失败、采用官网索引文本并已注明，可接受。
3. 不编造：Wood Mackenzie 写「需询价」；C39-2 的 PCB 交期表明确标「未证实可解锁」；LightCounting 币种保留 `$` 不擅写 USD。
4. 接入方法与 README 把凭证、整本报告排除在版本库之外，与章程一致。

待改（波次 2 顺带）：
- 审核人员 已在 .gitignore 加入 `sources/inbox/paid/*`（保留 README），sources.md 第 5 条与 README 中「现有 .gitignore 尚未排除本目录」一句已过时，改为「原件已被 .gitignore 排除，仍不得移入 archive 或网站」。

补充观察（不改文件）：TrendForce 会员页另有 Enterprise SSD Package（USD 25,000）、AI Server Package（USD 12,000，双周 PDF，含 800G／1.6T 与 CPO／LPO）、Data Center Tracker（USD 15,000），与推理数据路径、C30、C33 相关，等 T2 候选评估后再决定是否纳入。
