# 11-24收费机制与条件价格：数据范围

- 分析日2026-11-24；价格为11-23美国正常收盘，美元、拆股后口径。
- `valuation-inputs.json`：5家沿用11-22财务桥与全部情景，仅更新报价；KLAC、APH新增3情景。入场范围为作者判断，不是行情接口字段。
- `valuation-calculations.json`：原DCF工具结果，附入场折价和永久降低30%现金的敏感性；未赋概率，不声称收入下滑30%的债务压力测试。
- `financial-source-manifest.json`：复用原财务归档的路径、哈希及发行人链接；11-24重新打开相关网页复核，非新财报。
- `quote-*.txt`及`quote-manifest.json`：Jina网页抓取尝试，全部遭遇验证页，**不是有效价格证据**。
- `web-quote-excerpts.json`：web工具实际返回的历史行情选段，作为有效价格来源；JSON内容为工具返回文本字符串。内部引用标识只为归档，不用作公开引用。
- TEL另一来源显示213.00，与统一采用的212.97相差0.03；报告披露差异，未拼接两来源的开高低或成交量。
- 未归档微信全文；文章身份、读取方式和正文哈希见上级目录`2026-11-24-revenue-source-notes.md`。

在仓库根目录复算：

```sh
python3 tasks/calculate_us_valuations.py sources/archive/2026-11-24-tollbooth-review/valuation-inputs.json /tmp/tollbooth-recomputed.json
python3 sources/archive/2026-11-24-tollbooth-review/audit.py
```

`audit.py`以独立闭式公式校验DCF，并检查现金桥、股数、范围、入场区间及旧假设一致性，写入`acceptance.json`。它校验一致性，不证明未来假设一定实现，也不替代客户、治理及债务契约尽调。
