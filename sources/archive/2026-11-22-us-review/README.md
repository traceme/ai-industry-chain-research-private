# 2026-11-22美股卡点复核证据包

主报告：`reviews/2026-11-22-us-bottleneck-opportunities.md`。这是固定日期的研究快照，不是实时行情服务，也不替代307项产业指标扫描。

- `universe.json`：以提交1b0f506为基线的152个载体；证券身份修正保留依据。
- `market-screen.json`：从逐日收盘及聚合统计解析的筛查数据。行情截至11-20，比较起点09-22；分红调整、窗口高点回撤与当前收盘分列。
- `review-data.json`：主报告/逐项清单的结构化发布快照；处置与反证是研究判断，不由P/E或跌幅自动生成。
- `valuation-inputs.json`与`valuation-calculations.json`：11家公司现金桥、股数、三种假设及复算结果。美元billion与原报表million、ADR和汇率假设均显式列出。
- `manifest.json`：取数尝试、原始响应路径与SHA-256；HTTP 200不代表内容有效，失败、403、429、目录和拦截响应也保留。
- `issuer-search-*.json`与`raw/search-*.json`：152个发现性检索及摘录，不是原件全文。`review-data.json`另列每家真正取得的证据范围。
- `raw/nvt-sec-web-excerpts.txt`：SEC通过web工具核对的选段，不是完整下载；Jina失败响应同时保留。Cadence沿用同一Q3的11-11原归档，来源与哈希另列。

从仓库根目录复算：

```sh
python3 tasks/calculate_us_valuations.py sources/archive/2026-11-22-us-review/valuation-inputs.json /tmp/us-valuations-reproduced.json
python3 tasks/audit_us_review.py
PYTHONPATH=tasks python3 -m unittest tasks/test_us_equity_review.py
```

审计检查已采用数据的哈希、行情重解析、缺失保留、覆盖关系和DCF再现。它不证明发行人的主张独立真实，也不使正常化假设变成事实。修订判断先更新研究文档，再同步这一日期快照与网站；新一轮另存日期，禁止覆盖原观察窗口。
