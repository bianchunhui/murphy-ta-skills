# PIPELINE_STATE — RIA-TV++ 流水线状态

- 书名：《期货市场技术分析》约翰·墨菲
- slug: murphy-ta
- 启动：2026-08-03
- 用户选择：完整 14 个 skill；仅生成仓库，不安装到 live skills 目录

## 阶段进度
- [x] 阶段 0：BOOK_OVERVIEW.md（Adler 四步）已写
- [x] 阶段 1：5 个 extractor 并行提取，candidates/ 已产出（FW35/PR85/CA33/CE47/GL18）
- [x] 阶段 1.5：verified.md（14 skill 通过三重验证）+ 用户确认范围（完整 14 个）
- [x] 阶段 2：14 个 SKILL.md（R/I/A1/A2/E/B 六段）已写
- [x] 阶段 3：INDEX.md（含 mermaid 引用图 + 路由表）+ GLOSSARY.md + related_skills 双向回填
- [x] 阶段 4：test-prompts.json（14 个）+ 盲测（_stage4_test.py）→ **84/84 = 100%，0 个 skill 未达标**
- [x] 阶段 5：DIGEST.md（精华长文，7960 字符）+ 本状态文件更新

## 各 skill 状态
| slug | SKILL.md | test-prompts.json | 测试通过率 |
|---|---|---|---|
| ta-chart-basics | done | done | 100% (6/6) |
| ta-philosophy | done | done | 100% (6/6) |
| dow-theory-framework | done | done | 100% (6/6) |
| trend-tools | done | done | 100% (6/6) |
| reversal-patterns | done | done | 100% (6/6) |
| continuation-patterns | done | done | 100% (6/6) |
| volume-open-interest | done | done | 100% (6/6) |
| moving-averages | done | done | 100% (6/6) |
| oscillators-contrarian | done | done | 100% (6/6) |
| elliott-wave | done | done | 100% (6/6) |
| time-cycles | done | done | 100% (6/6) |
| point-figure | done | done | 100% (6/6) |
| money-management | done | done | 100% (6/6) |
| trading-tactics-checklist | done | done | 100% (6/6) |

## 阶段 4 关键发现
- 初版盲测 81/84 = 96.4%（3 条 X，均落于通过率 ≥83% 的 skill 内）。
- 根因是 `ta-philosophy` 的 trigger 词「图表**为什么**能预测」含通用疑问词窗口「为什么/什么」，任何含「为什么…」「…代表**什么**意思」的提问都白送其 2 个关键词命中，压过 `moving-averages` / `ta-chart-basics`。
- 修复（真实 skill 缺陷，非测试补丁）：`ta-philosophy` 关键词改写为原子概念；`time-cycles` 补入合法关键词「天数/上涨下跌天数」。
- 修复后复测 **84/84 = 100%**，原 3 条 X 全消，无回归。详见 [test-results.md](./test-results.md)。

## 交付物清单（仓库 books/murphy-ta/）
- BOOK_OVERVIEW.md / verified.md / INDEX.md / GLOSSARY.md / DIGEST.md / test-results.md
- 14 个 `<slug>/`（各含 SKILL.md + test-prompts.json）
- candidates/（原始候选池）、rejected/（淘汰单元）、text/（抽取文本）、_stage4_test.py + _stage4_scores.json

## 下一步（待用户指令）
- 本包为 repo-only。若需安装：把任意 `<slug>/` 复制到 `~/.workbuddy/skills/` 或项目 `.workbuddy/skills/`。
- 可一键喂给 darwin-skill 做自动进化（test-prompts.json 已兼容 darwin 格式）。
