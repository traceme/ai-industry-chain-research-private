# 审核意见：p5-free-memory（C05-3、C06-3）

结论：通过。按「免费替代源评估硬性项」逐项核对。

1. 来源数：C05-3 实际打开 Samsung IR 演示与财报、SK hynix 新闻站、Micron EDGAR 业绩附件与 10-Q、韩国产业部出口稿、KOSIS 目录、TrendForce 新闻稿；C06-3 打开 Samsung 财报、Micron 10-Q 与业绩附件、Dell、HP、Apple 10-Q、Lenovo 季度公告、十铨与宇瞻月营收页、DRAMeXchange 现货页。通过。
2. 首读数：H01—H06、I01—I11 均有数值、原文、数据期、发布日、主张性质。库存天数公式统一为期末存货 ÷ 当季营业成本 × 当季实际天数，六家复算一致（Samsung 124.46、Micron 141.53 最新、Dell 52.16、HP 74.59、Apple 18.47、Lenovo 63.69 天）。无估算填补；SK hynix 存货未取如实记录。通过。
3. 口径降级：两行均有原口径、替代口径、丢失字段表与新触发句；CSP 库存写明不可替代。通过。
4. 新扫描行：两行各 10 列、ID 与面板类别不变、状态部分读数。通过，落地时修正见下。
5. 合规：无付费墙绕过；TrendForce 标公开摘要；十铨引用 TrendForce 标转述；DRAMeXchange 与新闻站条款已核。通过。
6. 否定节 N01—N12 非空。通过。
7. 无采购、报价、联系方式。通过。

审核校准（写入落地任务与下次扫描）：
- 研究执行 把公司新闻站「非商业使用」条款理解为不能作扫描来源，过严。本库只记录事实读数、一句原文与出处，不转载全文或数据集，这属于条款普遍允许的引用；网站为内网。因此 SK hynix 新闻站、Samsung IR、Micron EDGAR 同列为 C05-3 来源；DRAMeXchange 现货价作 C06-3 旁证来源，读数保留原始价格数并注「单位未显示」。
- MOPS 月营收静态页对 研究执行 不可达，但 审核人员 2026-10-10 用 curl 可达（上市 https://mopsov.twse.com.tw/nas/t21/sii/t21sc03_115_9_0.html 返回 200）。MOPS 保留为 C06-3 备用源，下次扫描重试；本次四家模组商月营收以十铨官网读数为准。

落地阶段的修正指令（写入 p5-free-apply）：
- 两行保留原口径正文，只替换「**需订阅**：…」子句为「免费替代：…」并标代理。
- C05-3「来源 URL」列为 Samsung IR、SK hynix 新闻站季度业绩、Micron EDGAR 文件目录三条；「最近读数」并列 H01（Samsung 扩大 HBM4 销售）与 H02（SK hynix HBM4 二季度批量出货）两条原话读数；H04、H05 的 TrendForce 预测不进最近读数格。
- C06-3「来源 URL」列为 Samsung 财报 PDF、Micron EDGAR、Dell、HP、Apple、Lenovo 六条加 DRAMeXchange 与 MOPS 两条旁证；「最近读数」列六家库存天数（各带来源与数据期）、十铨 9 月营收同比、DDR5 现货读数，CSP 写未知。

方法记录：研究执行 沙箱对部分域名 DNS 失败（MOPS、BLS API、Census API、DART），审核人员 探测可达；以后任务规格附 审核人员 探测结果，研究执行 不可达时记「研究执行 不可达」而非「来源不可达」。
