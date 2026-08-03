# Stage 4 盲测结果（test-results.md）

- 测试对象：14 个 skill 的 `test-prompts.json`（每 skill 6 条：should_trigger ×3、should_not_trigger ×2、edge_case ×1）
- 测试脚本：`_stage4_test.py`（盲路由代理，不依赖任何真实 LLM，纯确定性评分）
- 总用例数：14 × 6 = 84
- **最终结果：84/84 = 100.0%，未达标 skill 数 = 0**

## 评分方法

模拟真实路由器「读 description + 关键 trigger 词 → 选最相关 skill」的行为：

1. **关键词命中（KW_WEIGHT=15）**：把每个 skill 的「关键 trigger 词」切成不重复的 2 字概念窗口，统计其中有多少个出现在用户提问里（避免「趋势」等多义词被重复计数）。权重远高于 bigram，体现真实路由器「先找显式关键词命中的专用 skill」。
2. **字符 bigram 重叠（封顶 BG_CAP=15）**：提问与 description 的中文字符 bigram 交集数，作为次级信号，并封顶以防冗长的基础类 description 仅靠字符重叠压过专用 skill。
3. **排名**：关键词命中为主、bigram 仅用于同分打破平手。
4. **判定**：
   - `should_trigger` / `edge_case` → 期望 skill 须为 top1 才算通过；
   - `should_not_trigger` → 期望 skill 不得为 top1（诱饵须指向正确兄弟 skill，验证边界清晰）。

## 各 skill 通过率（全部 100%）

| slug | 通过率 | slug | 通过率 |
|---|---|---|---|
| ta-chart-basics | 6/6 | oscillators-contrarian | 6/6 |
| ta-philosophy | 6/6 | elliott-wave | 6/6 |
| dow-theory-framework | 6/6 | time-cycles | 6/6 |
| trend-tools | 6/6 | point-figure | 6/6 |
| reversal-patterns | 6/6 | money-management | 6/6 |
| continuation-patterns | 6/6 | trading-tactics-checklist | 6/6 |
| volume-open-interest | 6/6 | — | — |
| moving-averages | 6/6 | — | — |

## 过程中发现并修复的真实 skill 缺陷

初版盲测为 81/84 = 96.4%（3 条 X，均落在通过率 ≥83% 的 skill 内，未触发失败线）。排查后定位到 **`ta-philosophy` 的 trigger 词污染**：

- 原关键词含短语「图表**为什么**能预测」，其 2 字窗口「为什么 / 什么」属于通用疑问词。任何以「为什么…」「…代表**什么**意思」开头的提问都会白送 ta-philosophy 2 个关键词命中，导致它压过真正相关的 `moving-averages`（均线策略横盘亏钱）与 `ta-chart-basics`（K线图上竖线代表什么）。
- 这是**真实路由缺陷**（原子化 trigger 词应是概念而非整句），而非单纯测试假象。修复方式：将 `ta-philosophy` 关键词改写为原子概念（技术分析有效性 / 技术分析和基本面区别 / 图表预测原理 / 随机行走 / 历史会重演），去除嵌入的疑问词窗口。
- 同时对 `time-cycles` 补入合法关键词「天数 / 上涨下跌天数」（墨菲第十四章本就含「数天数」的周期统计），修复「上涨天数比下跌天数长」的边界用例。

修复后复测：**84/84 = 100%**，原 3 条 X 全部消除，且无任何 skill 出现回归。

## 结论

14 个 skill 的 description 与 trigger 词彼此边界清晰、互不可混淆；基础类 skill 不再「贪吃」通用词汇。盲测通过率满足 ≥80% 的门槛（实际 100%），Stage 4 通过。
