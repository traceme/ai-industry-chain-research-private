# 约束台账状态索引

生成：2026-10-24。由 tasks/build_status.py 从登记表与档案自动生成；阶段取档案「阶段」字段首段，登记表假设阶段并列以显示偏差。

| ID | 卡点 | 环节 | 级别 | 登记假设 | 档案阶段 | 持久性 | 档案 | 审核 |
|---|---|---|---|---|---|---|---|---|
| C01 | GPU 与 CUDA 生态 | 01 算力芯片 | A | S2 长期停留 | S2 长期停留 | 4 | [C01-gpu-cuda.md](C01-gpu-cuda.md) | 原审：[通过](../tasks/results/C01.review.md)（仅原版本，范围见审核索引） |
| C02 | 定制 ASIC 设计服务与 IP 整合 | 01 算力芯片 | A | S2 | S2 | 4 | [C02-custom-asic.md](C02-custom-asic.md) | 原审：[通过](../tasks/results/C02.review.md)（仅原版本，范围见审核索引） |
| C03 | 服务器 CPU | 01 算力芯片 | A | S2 | S2 | 3 | [C03-server-cpu.md](C03-server-cpu.md) | 原审：[通过](../tasks/results/C03.review.md)（仅原版本，范围见审核索引） |
| C04 | 推理专用芯片 | 01 算力芯片 | C | S0 | — | — | 未建档 | — |
| C05 | HBM | 02 存储 | A | S2（后段） | S2 后段 | 3 | [C05-hbm.md](C05-hbm.md) | 原审：[通过](../tasks/results/C05.review.md)（仅原版本，范围见审核索引） |
| C06 | 通用 DRAM 周期 | 02 存储 | A | S3 | S3 | 3 | [C06-dram-cycle.md](C06-dram-cycle.md) | 原审：[通过](../tasks/results/C06.review.md)（仅原版本，范围见审核索引） |
| C07 | NAND 与企业级 SSD | 02 存储 | B | S2 | S2 | — | [C07-nand-essd.md](C07-nand-essd.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（整改项已通过；B级观察用途）；产业证据待补](../tasks/results/current-2026-10-24-C07.review.md)（当前哈希匹配） |
| C08 | 存储接口与配套芯片 | 02 存储 | B | S2 | S2 | — | [C08-memory-interface-chips.md](C08-memory-interface-chips.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C08.review.md)（当前哈希匹配） |
| C09 | HBM 制造设备：TC bonder、混合键合、压缩成型 | 02 存储 | A | S3 | S3 | 3 | [C09-hbm-equipment.md](C09-hbm-equipment.md) | 原审：[通过](../tasks/results/C09.review.md)（仅原版本，范围见审核索引） |
| C10 | HBM 材料：MR-MUF 环氧塑封料、NCF 膜、底填 | 02 存储 | B | 待定 | 待定（假设，2026-10-09）： | — | [C10-hbm-materials.md](C10-hbm-materials.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C10.review.md)（当前哈希匹配） |
| C11 | 先进制程 N3 与 N2 代工 | 03 先进制程与封装 | A | S2 长期停留 | S2 确认 | 4 | [C11-leading-edge-foundry.md](C11-leading-edge-foundry.md) | 原审：[通过](../tasks/results/C11.review.md)（仅原版本，范围见审核索引） |
| C12 | CoWoS 与 SoIC 先进封装产能 | 03 先进制程与封装 | A | S3 | S3 | 3 | [C12-cowos-soic.md](C12-cowos-soic.md) | 原审：[通过](../tasks/results/C12.review.md)（仅原版本，范围见审核索引） |
| C13 | ABF 封装基板 | 03 先进制程与封装 | A | S3 | S3 | 3 | [C13-abf-substrate.md](C13-abf-substrate.md) | 原审：[通过](../tasks/results/C13.review.md)（仅原版本，范围见审核索引） |
| C14 | 玻璃基板与面板级封装 | 03 先进制程与封装 | C | S0 | — | — | 未建档 | — |
| C15 | 光罩与 EUV 空白掩膜 | 03 先进制程与封装 | C | 待定 | — | — | 未建档 | — |
| C16 | EUV 与 High-NA 光刻 | 04 半导体设备与材料 | A | S2 | S2 | 4 | [C16-euv-lithography.md](C16-euv-lithography.md) | 原审：[通过](../tasks/results/C16.review.md)（仅原版本，范围见审核索引） |
| C17 | EUV 掩膜检测与计量 | 04 半导体设备与材料 | A | S2 | S2 | 4 | [C17-euv-mask-inspection.md](C17-euv-mask-inspection.md) | 原审：[通过](../tasks/results/C17.review.md)（仅原版本，范围见审核索引） |
| C18 | 沉积与刻蚀设备（存储扩产受益） | 04 半导体设备与材料 | B | S1 到 S2 | S1 到 S2 | — | [C18-deposition-etch.md](C18-deposition-etch.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C18.review.md)（当前哈希匹配） |
| C19 | 测试：测试机、探针卡、测试座、老化 | 04 半导体设备与材料 | A | S3 | S3 | 4 | [C19-semiconductor-test.md](C19-semiconductor-test.md) | 原审：[通过](../tasks/results/C19.review.md)（仅原版本，范围见审核索引） |
| C20 | 先进封装设备：切割研磨、键合、检测 | 04 半导体设备与材料 | A | S2 | S2 | 4 | [C20-advanced-packaging-equipment.md](C20-advanced-packaging-equipment.md) | 原审：[通过](../tasks/results/C20.review.md)（仅原版本，范围见审核索引） |
| C21 | 硅片 | 04 半导体设备与材料 | B | S1 | S1 | — | [C21-silicon-wafers.md](C21-silicon-wafers.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C21.review.md)（当前哈希匹配） |
| C22 | 光刻胶与 EUV 胶 | 04 半导体设备与材料 | B | 待定 | 待定（假设；2026-10-09）： | — | [C22-photoresist.md](C22-photoresist.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C22.review.md)（当前哈希匹配） |
| C23 | 特种气体 | 04 半导体设备与材料 | C | 待定 | — | — | 未建档 | — |
| C24 | ABF 树脂 | 04 半导体设备与材料 | A | S2 | S2 | 4 | [C24-abf-resin.md](C24-abf-resin.md) | 原审：[通过](../tasks/results/C24.review.md)（仅原版本，范围见审核索引） |
| C25 | T-glass 低介电玻纤布 | 04 半导体设备与材料 | A | S3 | S3 | 4 | [C25-t-glass.md](C25-t-glass.md) | 原审：[通过](../tasks/results/C25.review.md)（仅原版本，范围见审核索引） |
| C26 | 高端 CCL 树脂与低 Dk 填料 | 04 半导体设备与材料 | B | S1 | S1 | — | [C26-ccl-resin-fillers.md](C26-ccl-resin-fillers.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C26.review.md)（当前哈希匹配） |
| C27 | 高纯石英与石英坩埚 | 04 半导体设备与材料 | C | 待定 | — | — | 未建档 | — |
| C28 | EUV 供应链零部件 | 04 半导体设备与材料 | B | S1 | S1 | — | [C28-euv-supply-chain-parts.md](C28-euv-supply-chain-parts.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（整改项已通过；B级观察用途）；产业证据待补](../tasks/results/current-2026-10-24-C28.review.md)（当前哈希匹配） |
| C29 | CMP 耗材 | 04 半导体设备与材料 | B | S2（假设） | S2 | — | [C29-cmp-consumables.md](C29-cmp-consumables.md) | 原审：[通过](../tasks/results/p6-apply-audit.review.md)（仅原版本，范围见审核索引） |
| C30 | 高速光模块 800G 与 1.6T | 05 互联与网络 | A | S3 | S3 | 3 | [C30-optical-transceivers.md](C30-optical-transceivers.md) | 原审：[通过](../tasks/results/C30.review.md)（仅原版本，范围见审核索引） |
| C31 | 光芯片：EML、CW 激光器、InP 衬底 | 05 互联与网络 | A | S3 | S3 | 3 | [C31-laser-chips-inp.md](C31-laser-chips-inp.md) | 原审：[通过](../tasks/results/C31.review.md)（仅原版本，范围见审核索引） |
| C32 | 硅光与薄膜铌酸锂 | 05 互联与网络 | B | S3（假设） | S3 共识顶 | — | [C32-silicon-photonics-tfln.md](C32-silicon-photonics-tfln.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（阶段证据复审已执行；历史阶段未确认）；产业证据待补](../tasks/results/current-2026-10-24-stage-C32.review.md)（当前哈希匹配） |
| C33 | CPO 共封装光学 | 05 互联与网络 | A | S2 | S2 | 3 | [C33-cpo.md](C33-cpo.md) | 原审：[通过](../tasks/results/C33.review.md)（仅原版本，范围见审核索引） |
| C34 | 光模块 DSP | 05 互联与网络 | B | S2 | S2 | — | [C34-optical-dsp.md](C34-optical-dsp.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C34.review.md)（当前哈希匹配） |
| C35 | 以太网交换芯片与 Scale-up 互联 | 05 互联与网络 | A | S2 | S2 | 4 | [C35-ethernet-switch-scaleup.md](C35-ethernet-switch-scaleup.md) | 原审：[通过](../tasks/results/C35.review.md)（仅原版本，范围见审核索引） |
| C36 | AEC 有源铜缆与 Retimer | 05 互联与网络 | B | S2 | S2 | — | [C36-aec-retimer.md](C36-aec-retimer.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C36.review.md)（当前哈希匹配） |
| C37 | 高速连接器与铜缆 | 05 互联与网络 | B | S2 | S2 | — | [C37-connectors-copper-cable.md](C37-connectors-copper-cable.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（阶段证据复审已执行；历史阶段未确认）；产业证据待补](../tasks/results/current-2026-10-24-stage-C37.review.md)（当前哈希匹配） |
| C38 | 数据中心光纤、光缆、MPO 连接 | 05 互联与网络 | A | S3 | S3 | 3 | [C38-datacenter-fiber.md](C38-datacenter-fiber.md) | 原审：[通过](../tasks/results/C38.review.md)（仅原版本，范围见审核索引） |
| C39 | 高端 PCB（高层数、HDI、背板） | 05 互联与网络 | A | S3 | S3 | 3 | [C39-high-end-pcb.md](C39-high-end-pcb.md) | 原审：[通过](../tasks/results/C39.review.md)（仅原版本，范围见审核索引） |
| C40 | 高端 CCL（M8、M9 级） | 05 互联与网络 | A | S3 | S3 | 3 | [C40-high-end-ccl.md](C40-high-end-ccl.md) | 原审：[通过](../tasks/results/C40.review.md)（仅原版本，范围见审核索引） |
| C41 | PCB 设备与化学品 | 05 互联与网络 | C | 待定 | — | — | 未建档 | — |
| C42 | AI 服务器与机柜 ODM | 06 服务器与整机 | D | 不适用 | — | — | 未建档 | — |
| C43 | 机架电源与 48V 到 800V 直流架构 | 06 服务器与整机 | B | S2 | S2 | 3 | [C43-rack-power-800v.md](C43-rack-power-800v.md) | 原审：[通过](../tasks/results/C43.review.md)（仅原版本，范围见审核索引） |
| C44 | 功率半导体（GaN、SiC、电源级） | 06 服务器与整机 | B | S1 | S1 | — | [C44-power-semis.md](C44-power-semis.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（整改项已通过；B级观察用途）；产业证据待补](../tasks/results/current-2026-10-24-C44.review.md)（当前哈希匹配） |
| C45 | MLCC 高容值 | 06 服务器与整机 | A | S2 | S2 | 3 | [C45-mlcc.md](C45-mlcc.md) | 原审：[通过](../tasks/results/C45.review.md)（仅原版本，范围见审核索引） |
| C46 | BMC 管理芯片 | 06 服务器与整机 | B | S2 | S2 | — | [C46-bmc.md](C46-bmc.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（整改项已通过；B级观察用途）；产业证据待补](../tasks/results/current-2026-10-24-C46.review.md)（当前哈希匹配） |
| C47 | PCIe Switch 与 Retimer | 06 服务器与整机 | C | 待定 | — | — | 未建档 | — |
| C48 | 重型燃气轮机 | 07 电力 | A | S2 | S2 | 4 | [C48-gas-turbines.md](C48-gas-turbines.md) | 原审：[通过](../tasks/results/C48.review.md)（仅原版本，范围见审核索引） |
| C49 | 大型电力变压器 | 07 电力 | A | S2 | S2 | 3 | [C49-power-transformers.md](C49-power-transformers.md) | 原审：[通过](../tasks/results/C49.review.md)（仅原版本，范围见审核索引） |
| C50 | 取向硅钢 GOES（变压器上游二阶） | 07 电力 | B | S1 | S1 | — | [C50-goes-steel.md](C50-goes-steel.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C50.review.md)（当前哈希匹配） |
| C51 | 中压开关与配电设备 | 07 电力 | B | S2 | S2 | — | [C51-switchgear.md](C51-switchgear.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C51.review.md)（当前哈希匹配） |
| C52 | 现成电力与并网容量：独立发电商、核电 PPA | 07 电力 | A | S2 | S2 | 4 | [C52-power-availability-ipp.md](C52-power-availability-ipp.md) | 原审：[通过](../tasks/results/C52.review.md)（仅原版本，范围见审核索引） |
| C53 | 核燃料与浓缩 | 07 电力 | B | S1 | S1 | — | [C53-nuclear-fuel.md](C53-nuclear-fuel.md) | 原审：[通过](../tasks/results/p6-apply-audit.review.md)（仅原版本，范围见审核索引） |
| C54 | 电力电缆与铜 | 07 电力 | B | S2 | S2 | — | [C54-power-cable-copper.md](C54-power-cable-copper.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C54.review.md)（当前哈希匹配） |
| C55 | HVDC 与特高压输电设备 | 07 电力 | B | S2 | S2 | — | [C55-hvdc.md](C55-hvdc.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C55.review.md)（当前哈希匹配） |
| C56 | 中国输变电设备出口 | 07 电力 | B | S2 | S2 | — | [C56-china-power-equipment-export.md](C56-china-power-equipment-export.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C56.review.md)（当前哈希匹配） |
| C57 | 液冷：CDU、冷板、快接头、冷却液 | 08 散热与数据中心基础设施 | A | S2 | S2 | 3 | [C57-liquid-cooling.md](C57-liquid-cooling.md) | 原审：[通过](../tasks/results/C57.review.md)（仅原版本，范围见审核索引） |
| C58 | UPS、配电与机架备电 BBU | 08 散热与数据中心基础设施 | B | S1 到 S2 | S1 到 S2 | — | [C58-ups-bbu.md](C58-ups-bbu.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（整改项已通过；B级观察用途）；产业证据待补](../tasks/results/current-2026-10-24-C58.review.md)（当前哈希匹配） |
| C59 | 风冷与散热模组 | 08 散热与数据中心基础设施 | D | 不适用 | — | — | 未建档 | — |
| C60 | 大型冷水机组与制冷 | 08 散热与数据中心基础设施 | B | S1 | S1 | — | [C60-chillers.md](C60-chillers.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C60.review.md)（当前哈希匹配） |
| C61 | 数据中心柴油发电机 | 08 散热与数据中心基础设施 | B | S1 到 S2 | S1 到 S2 | — | [C61-diesel-generators.md](C61-diesel-generators.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（整改项已通过；B级观察用途）；产业证据待补](../tasks/results/current-2026-10-24-C61.review.md)（当前哈希匹配） |
| C62 | 负载平滑储能与超级电容 | 08 散热与数据中心基础设施 | C | S0 | — | — | 未建档 | — |
| C63 | 电气与机械承包商、电工劳动力 | 09 数据中心建设与运营 | A | S2 | S2 | 3 | [C63-electrical-contractors.md](C63-electrical-contractors.md) | 原审：[通过](../tasks/results/C63.review.md)（仅原版本，范围见审核索引） |
| C64 | 数据中心 REIT 与批发托管 | 09 数据中心建设与运营 | B | S2 | S2 | — | [C64-dc-reit.md](C64-dc-reit.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C64.review.md)（当前哈希匹配） |
| C65 | 持有现成电力与土地的园区（含矿工转型） | 09 数据中心建设与运营 | A | S1 到 S2 | S1 到 S2 | 3 | [C65-power-ready-campuses.md](C65-power-ready-campuses.md) | 原审：[通过](../tasks/results/p4-A-C65.review.md)（仅原版本，范围见审核索引） |
| C66 | Neocloud 算力租赁 | 09 数据中心建设与运营 | D | 不适用 | — | — | 未建档 | — |
| C67 | 水资源与冷却水许可 | 09 数据中心建设与运营 | D | 待定 | — | — | 未建档 | — |
| C68 | EDA | 10 EDA 与 IP | A | S2 长期停留 | S2 长期停留 | 4 | [C68-eda.md](C68-eda.md) | 原审：[通过](../tasks/results/C68.review.md)（仅原版本，范围见审核索引） |
| C69 | 处理器与接口 IP | 10 EDA 与 IP | B | S2 | S2 | — | [C69-processor-interface-ip.md](C69-processor-interface-ip.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C69.review.md)（当前哈希匹配） |
| C70 | 高速 SerDes 与 chiplet 互联 IP | 10 EDA 与 IP | C | 待定 | — | — | 未建档 | — |
| C71 | 国产 GPU 与加速卡 | 12 中国国产替代链（背景， | C | S2 | — | — | 未建档 | — |
| C72 | 国产先进制程与 HBM | 12 中国国产替代链（背景， | C | S1 | — | — | 未建档 | — |
| C73 | 国产半导体设备 | 12 中国国产替代链（背景， | C | S2 | — | — | 未建档 | — |
| C74 | 国产半导体材料 | 12 中国国产替代链（背景， | C | S1 | — | — | 未建档 | — |
| C75 | 国产超节点互联与光互联 | 12 中国国产替代链（背景， | C | S1 | — | — | 未建档 | — |
| C76 | 稀土永磁出口管制（中国持有的反向卡点） | 12 中国国产替代链（背景， | D | S2 | — | — | 未建档 | — |
| C77 | 行星滚柱丝杠 | 13 具身智能延伸链（观察） | B | S1 | S1 | — | [C77-planetary-roller-screw.md](C77-planetary-roller-screw.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C77.review.md)（当前哈希匹配） |
| C78 | 谐波减速器 | 13 具身智能延伸链（观察） | C | S2 | — | — | 未建档 | — |
| C79 | 无框力矩电机与空心杯电机 | 13 具身智能延伸链（观察） | C | S1 | — | — | 未建档 | — |
| C80 | 六维力与触觉传感器 | 13 具身智能延伸链（观察） | C | S0 | — | — | 未建档 | — |
| C81 | 机器人激光雷达与 3D 视觉 | 13 具身智能延伸链（观察） | C | S1 | — | — | 未建档 | — |
| C82 | 质量流量控制器 MFC（刻蚀、沉积设备气路核心部件） | 04 半导体设备与材料 | B | S2 | S2 | — | [C82-mass-flow-controller.md](C82-mass-flow-controller.md) | 待补原审（执行摘要不作通过）；本次补审：[有保留（B级观察用途）；产业证据待补](../tasks/results/current-2026-10-23-C82.review.md)（当前哈希匹配） |
| C83 | 近线 HDD 合格容量与长约交付 | 02 存储 | B | S2（假设） | S2 | — | [C83-nearline-hdd.md](C83-nearline-hdd.md) | 原审：[通过](../tasks/results/p6-apply-audit.review.md)（仅原版本，范围见审核索引） |
| C84 | 传统存储（DDR2／DDR3、SLC NAND、NOR）产能迁移挤出 | 02 存储 | C | S3（假设） | — | — | 未建档 | — |

审核来源与适用范围见 [审核索引](../tasks/review-index.md)；原审不覆盖其后修订。

## 档案阶段计数

- S1：12
- S2：34
- S3：12
- 待定：2
