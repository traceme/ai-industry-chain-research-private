# P13 第九批：四家公司财报、现金与条件估值

核验2026-10-15。四家公司均已从来源线索推进到原始财务核对；完整FCFF/EV、核心产品证据和载体核验仍未通过。金额各用本币百万，不横向相加。

## 3443-TW

| 期间 | 集团收入 | 营业利润 | OCF | 固定资产现金投入 | 无形资产现金投入 | 扣上述投入后现金 |
|---|---:|---:|---:|---:|---:|---:|
| Q425 | 12,399.649 | 1,256.517 | -317.788 | 364.024 | 125.748 | -807.560 |
| Q126 | 11,447.812 | 1,824.178 | 1,745.645 | 195.366 | 131.028 | 1,419.251 |
| Q226 | 13,896.557 | 1,676.346 | 3,477.901 | 653.386 | 170.110 | 2,654.405 |
| TTM至2026-06-30 | 46,357.126 | 5,811.841 | 4,329.426 | 1,452.883 | 516.396 | 2,360.147 |

## 3661-TW

| 期间 | 集团收入 | 营业利润 | OCF | 固定资产现金投入 | 无形资产现金投入 | 扣上述投入后现金 |
|---|---:|---:|---:|---:|---:|---:|
| Q425 | 4,727.380 | 1,215.052 | -1,357.100 | 203.625 | 110.903 | -1,671.628 |
| Q126 | 4,186.855 | 1,367.609 | 249.480 | 377.922 | 20.284 | -148.726 |
| Q226 | 7,639.767 | 1,646.681 | -4,112.509 | 583.130 | 167.703 | -4,863.342 |
| TTM至2026-06-30 | 23,123.862 | 5,386.582 | -361.986 | 1,714.348 | 342.499 | -2,418.833 |

## ONTO

| 期间 | 集团收入 | 营业利润 | OCF | 固定资产现金投入 | 另列无形资产投入 | 扣上述投入后现金 |
|---|---:|---:|---:|---:|---:|---:|
| Q425 | 266.866 | 13.858 | 94.996 | 5.129 | 未单列 | 89.867 |
| Q126 | 291.949 | 33.514 | 26.322 | 3.585 | 未单列 | 22.737 |
| Q226 | 343.129 | 63.550 | 61.507 | 3.657 | 未单列 | 57.850 |
| TTM至2026-06-30 | 1,120.137 | 134.610 | 266.221 | 13.750 | 未单列 | 252.471 |

## 600089-SS

| 期间 | 集团营业收入 | 报表营业利润 | OCF | 长期资产现金投入 | 扣上述投入后现金 |
|---|---:|---:|---:|---:|---:|
| Q425 | 24,308.901 | 未核实 | 3,219.933 | 未核实 | 未核实 |
| Q126 | 24,946.055 | 2,552.978 | 527.405 | 8,216.497 | -7,689.092 |
| Q226 | 31,608.700 | 1,464.984 | 5,692.282 | 3,881.866 | 1,810.416 |
| TTM至2026-06-30 | 105,430.023 | 7,792.908 | 10,913.547 | 24,436.224 | -13,522.677 |

## 核算与访问边界

- 原始累计数、三季差分、TTM和48个条件CAP情景存于 `p13-ninth-batch-financials.json`，每个有解情景须回代验证；负率不强求正EV解。
- 创意和世芯额外扣除无形资产现金；没有同时把研发费用重复扣除。
- Onto财年变化及Rigaku期后投资不以简单旧净现金桥消除；CAP全部是条件敏感性。
- 特变电工2025Q4资本开支仍缺，不用未重述报表作差冒充可比；少数权益、永续债及受限资金未当零。
- Jina返回的隐私政策页、七个行情验证页和Onto错误Q4 URL的404均不计取数成功。行情及预测改用公开网页读取；未访问订阅内容。
- 世芯英文译本上传日期不是新季度；GDR披露中的存续数量未勾稽，身份确认与流动性确认分开。

## 已阅读的一手来源

- [alchip-9m25-fs](https://www.alchip.com/upload/2025_12_23/3_20251223161833b0e3c3lQH0.pdf)；访问2026-10-15；同一发行人披露，SHA256 `42fcf33f94162d8ac87eb7e775c07b93b7ac0c7de4bb7f9f87f2474db4ee8c6b`。
- [alchip-fy25-fs](https://www.alchip.com/upload/2026_03_13/3_20260313132602g9r1x7xce0.pdf)；访问2026-10-15；同一发行人披露，SHA256 `b0784b2648da8c5e4f2ec416ec29c486c4b57f65df0d6e3dcc440aaa94266875`。
- [alchip-q1-fs](https://www.alchip.com/upload/2026_05_11/3_20260511103050qb9wdhpSC1.pdf)；访问2026-10-15；同一发行人披露，SHA256 `dbaa46196cac7e10909259a562f7eb28d09e1fb6825d1700a712c0df9d09a7a6`。
- [alchip-q2-current-fs](https://www.alchip.com/upload/2026_10_14/3_20261014163104otro1wfvN0.pdf)；访问2026-10-15；同一发行人披露，SHA256 `e3ecd813ac05c363da66c4ad1adf38b3478cd8955e239f59562e3c87fd253cc7`。
- [alchip-q2-old-fs](https://www.alchip.com/upload/2026_08_20/3_20260820142747byzwj5qm60.pdf)；访问2026-10-15；同一发行人披露，SHA256 `d0976c44e297956464a0038b419de10257686c1299751255fd07397e41c436bc`。
- [guc-9m25-fs](https://www.guc-asic.com/upload/2025_10_30/8_202510301652058jg1jaVeT1.pdf)；访问2026-10-15；同一发行人披露，SHA256 `1acc2b7d70f6c10b14cda8d1e058dd9caf67432ecf35babad88c310542f58239`。
- [guc-fy25-fs](https://www.guc-asic.com/upload/2026_01_29/8_20260129161502ryd2n2II41.pdf)；访问2026-10-15；同一发行人披露，SHA256 `2105370bb75e6d8cdbe0d844924682e4ed28cd56638a52316b40601672277521`。
- [guc-q1-fs](https://www.guc-asic.com/upload/2026_04_30/8_20260430170852ab0lr426C4.pdf)；访问2026-10-15；同一发行人披露，SHA256 `a96a498317410ada0d3cdef0c327b2f0b48301cdeecf2409efb8f49032a655c0`。
- [guc-q1-management](https://www.guc-asic.com/upload/2026_04_30/8_20260430170804zqdqffIba1.pdf)；访问2026-10-15；同一发行人披露，SHA256 `7b17f71955eaa83250d9aa179491efa4481cc0086224ea9db4e1b02724472a15`。
- [guc-q2-fs](https://www.guc-asic.com/upload/2026_07_30/8_202607301505036267hcvmS1.pdf)；访问2026-10-15；同一发行人披露，SHA256 `0a2625c92694968e8ecbc43313bc8cae7c0f68ac6a1168b5c9a33d0b092719a5`。
- [guc-q2-management](https://www.guc-asic.com/upload/2026_07_30/8_20260730150614vk7g0sPpn4.pdf)；访问2026-10-15；同一发行人披露，SHA256 `35ea94e707c9f586847221ec916b46435769ef1994c570bb8a21f2892ef7d8bd`。
- [guc-q425-management](https://www.guc-asic.com/upload/2026_01_29/8_20260129184435tjqzu9PHp1.pdf)；访问2026-10-15；同一发行人披露，SHA256 `28126e91f2ef35f95350b996e3b6138aa55120f97f778ea40854e16a3588e6b1`。
- [onto-9m25-sec](https://www.sec.gov/Archives/edgar/data/704532/000119312525270040/onto-20250927.htm)；访问2026-10-15；同一发行人披露，SHA256 `097817e3fa564fc5d0c8717322ff6122a882c553cef164011a2a1f59f40e25d1`。
- [onto-fy25-official](https://s24.q4cdn.com/480160064/files/doc_financials/2025/ar/onto-innovation-annual-report-25-web-IR.pdf)；访问2026-10-15；同一发行人披露，SHA256 `34061938637049e93ed7f31a586bdf9e334ca5631463b2f77d3bd5bddb7b9497`。
- [onto-q1-release](https://investors.ontoinnovation.com/news/news-details/2026/Onto-Innovation-Reports-2026-First-Quarter-Results/default.aspx)；访问2026-10-15；同一发行人披露，SHA256 `acaee4dfdf5d57536155571b5f56ce5d14e6499d2910610ebd8e81802e1363ff`。
- [onto-q1-sec](https://www.sec.gov/Archives/edgar/data/704532/000119312526206707/onto-20260331.htm)；访问2026-10-15；同一发行人披露，SHA256 `68d072e4bc08558fc3d4aaa30c669130b34e09bab205c006fff5ea436b19611a`。
- [onto-q2-release](https://investors.ontoinnovation.com/news/news-details/2026/Onto-Innovation-Reports-2026-Second-Quarter-Results/default.aspx)；访问2026-10-15；同一发行人披露，SHA256 `853b89aa85365b7ba4edbad7c301b7ebe5747a10747442c075fbf8dd19786a72`。
- [onto-q2-sec](https://www.sec.gov/Archives/edgar/data/704532/000119312526338401/onto-20260630.htm)；访问2026-10-15；同一发行人披露，SHA256 `2986fb93e2fd095f4cb53d470aaa9d64bbe79db35c356e69eed07740175edad1`。
- [onto-rigaku-close](https://investors.ontoinnovation.com/news/news-details/2026/Onto-Innovation-Completes-Strategic-Investment-in-Rigaku-Holdings-Corporation/default.aspx)；访问2026-10-15；同一发行人披露，SHA256 `d70223a601638580938792fca07f31266805e08155a4762f1affd51bfaded0fb`。
- [tbea-fy25-fs](https://static.cninfo.com.cn/finalpage/2026-04-16/1225105816.PDF)；访问2026-10-15；同一发行人披露，SHA256 `84d08386c5ad48875d48aeb32d611f75832ab0c6cef9d7fc15df1f3bec186c17`。
- [tbea-q1-fs](https://static.cninfo.com.cn/finalpage/2026-04-30/1225255161.PDF)；访问2026-10-15；同一发行人披露，SHA256 `f3d928539f5a11bca5d50b751984086556718d7d64a3b3831bb6dae980673c53`。
- [tbea-q2-cninfo](https://static.cninfo.com.cn/finalpage/2026-08-22/1225493638.PDF)；访问2026-10-15；同一发行人披露，SHA256 `f158db10f765f4feb97df9d4026b032417336b90c3da19d8e560d4a349089ef4`。
