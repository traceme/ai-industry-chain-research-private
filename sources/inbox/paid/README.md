# 付费资料本地投放（目录保留但不启用）

2026-10-10 委托人决定不采购付费订阅，改用免费数据源（见 [sources.md「免费替代源」](../../../sources.md#免费替代源2026-10-10-委托人决定)）；目录保留但不启用。

若日后取得合法授权材料，仍按以下原规则投放：

- 文件命名为 `sources/inbox/paid/<供应商>/YYYY-MM-DD-<报告名>.<扩展名>`；供应商目录使用 `trendforce`、`lightcounting`、`mercury-research`、`semi`、`wood-mackenzie`，日期为下载／接收日，报告名保留数据期与版本，扩展名保留原格式，例如 `trendforce/2026-10-09-HBM-Industry-Analysis-3Q26.pdf`；下载日不代替发布日或数据期。
- 在授权范围内读取新增材料，首次取得对应口径的完整读数后更新指标状态；只取得部分字段仍记「部分读数」，缺字段继续记未取或未知。
- 版本库只记录读数、原文一句与页码及必要的来源、日期、单位；Excel 用工作表／单元格定位，不整本复制、OCR 或翻译。
- 订阅凭证、账号密码、Cookie、API key、支付资料、整本报告、完整数据库及其全文复制／OCR／翻译不得入库、发布到网站或移入 `sources/archive/`。
- 此目录仅作授权材料的本地暂存；原件已被 .gitignore 排除（规则 `sources/inbox/paid/*`，仅 README 入库），处理后移至仓库外的授权存储，不移入 `sources/archive/`。
