# 通过三重验证的方法论单元 (阶段 1.5 产出)

> 来源：candidates/ 下 5 个提取池（frameworks 35 / principles 85 / cases 33 / counter-examples 47 / glossary 18）
> 验证方法：V1 跨域（书中≥2处独立佐证）/ V2 预测力（能外推到书里没明说的问题）/ V3 独特性（非常识）
> 处理时间：2026-08-03
> 用户确认：选择"完整 14 个"方案（江恩/期权两个进阶 skill 暂不纳入，见 rejected/）

## 入选的 14 个 skill（合并候选后）

| # | slug | 类型 | 主要候选来源 | V1 | V2 | V3 |
|---|---|---|---|---|---|---|
| 1 | ta-chart-basics | framework | chart 基础章节 + g01/g16 | ✓ | ✓ | ✓ |
| 2 | ta-philosophy | framework | FW-001, p02-p04, ce05, B-global-3/4 | ✓ | ✓ | ✓ |
| 3 | dow-theory-framework | framework | FW-002/003/033, p05-p09, c01/c10, ce01/02/03 | ✓ | ✓ | ✓ |
| 4 | trend-tools | framework | FW-004/005, p10-p17, g02/g05/g06/g07/g08, c02/c06/c07, ce07/08/09 | ✓ | ✓ | ✓ |
| 5 | reversal-patterns | framework | FW-007, p17-p19, g09, c03/c08/c09, ce09/10/11/12/13 | ✓ | ✓ | ✓ |
| 6 | continuation-patterns | framework | FW-007, ce14 | ✓ | ✓ | ✓ |
| 7 | volume-open-interest | framework | FW-008, p20-p26, g01, c04/c05, ce15/16/17 | ✓ | ✓ | ✓ |
| 8 | moving-averages | framework | FW-010, p31-p35, g10, c11/c12/c13, ce19/20/21/22 | ✓ | ✓ | ✓ |
| 9 | oscillators-contrarian | framework | FW-011/012, p36-p41, g11/g15, c14, ce23/24/25/26/27 | ✓ | ✓ | ✓ |
| 10 | elliott-wave | framework | FW-013/014/015/016, p46-p50, g12, c16/c17/c18, ce28/29/30/31 | ✓ | ✓ | ✓ |
| 11 | time-cycles | framework | FW-017/018/019/020, p51-p56, g13, c19/c20/c21, ce32/33 | ✓ | ✓ | ✓ |
| 12 | point-figure | framework | p42-p45, g16, c15 | ✓ | ✓ | ✓ |
| 13 | money-management | framework | FW-022/023/024/027, p63-p76, g17/g18, c26/c27, ce04/38/39/40/41/42/44 | ✓ | ✓ | ✓ |
| 14 | trading-tactics-checklist | framework | FW-025/026/028/029, p77-p85, c28/c29/c30/c31, ce43/45 | ✓ | ✓ | ✓ |

### 典型验证示例（以 trend-tools 为例）
- **V1 跨域**：支撑阻挡在第四章定义，在第八章活牛/糖/黄金实例重现，在第十六章止损设置复用 → 跨 ≥3 处。
- **V2 预测力**：用"角色互换"预判"某币突破前高后回踩不破=新支撑可买"，书里未明说但可由该原理推出。
- **V3 独特性**：非"支撑就是买盘强"的常识，而是"旧阻挡破位后变新支撑"的反直觉机制——墨菲特定用法。

### 合并说明
- 85 条 principles 中大量"原则"已作为证据并入对应 skill 的 E/B 段（如资金管理 21 条清单并入 money-management），不单独成 skill，避免碎片化。
- 33 条 cases 全部作为各 skill 的 A1 段素材。
- 47 条 counter-examples 全部作为各 skill 的 B 段素材（含 4 条全局 Boundary）。

## 淘汰/暂缓（rejected/）
- **江恩几何角度**（附录三，ce46）：方法晦涩、主观任意、难客观验证 → V3 弱（独特性强但可证伪性过低），用户选择暂不纳入；如需可后续单独立 skill。
- **期权策略**（附录二，ce47）：与期货主线偏离，且"写期权"高风险 → 暂缓。
- **部分过度细化原则**（如"1月高点突破""28天周期"等）：并入 time-cycles / 各 skill，不单独立项。
- 详见 rejected/README.md。
