# p4-site-fix  status=completed

- 测试：修正 C12 旧阶段与固定数量断言，补充 D 行、新账本及 C65 验收；未改解析语义或知识库。
- 页面：`/ledger/` 含「C65」；`/signals/_funding-quality/` 含指定触发候选字样；`/signals/_regional-power/` 存在；C65 评级、阶段原文、三徽章正确。
- 验证：43 项测试、10 项构建验收、build、check-dist、check-t3 全通过；最终 121 页。
- README：补齐四份账本清单与 H2 折叠说明；目录跳转自动展开，正文完整保留。
- 异常：无构建告警；采用 dist HTML 核验，未启动服务，HTTP 200 与移动端实测未验证。

