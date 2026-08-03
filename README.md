# murphy-ta-skills

> 墨菲《期货市场技术分析》(John Murphy, *Technical Analysis of the Futures Markets*) 蒸馏而成的 **14 个原子化、可调用 Skill 包**。
> 每个 skill 可被 AI 智能体直接调用，用于期货/股票技术分析的真实决策支持。

## 包含内容

- **14 个 `<slug>/` 技能目录**，每个含 `SKILL.md`（中英文双语描述 + R/I/A1/A2/E/B 六段结构）与 `test-prompts.json`（盲测用例，兼容 darwin 格式）。
- `INDEX.md` —— 导航中枢（mermaid 引用图 + “问题 → skill” 路由表）。
- `DIGEST.md` —— 精华长文（按书的骨架分四层，含陷阱反例、作者局限、术语速查）。
- `GLOSSARY.md` —— 共享术语表。
- `dev/` —— 蒸馏流水线过程文档（`BOOK_OVERVIEW.md` / `verified.md` / `PIPELINE_STATE.md` / `test-results.md` / `candidates/` / `text/`），供复现与方法论透明。
- `_stage4_test.py` —— 盲测脚本（把用户提问与全部 14 个 skill 描述做路由匹配），运行后输出 `_stage4_scores.json`。

## 技能清单

| # | slug | 对应章节 | 一句话 |
|---|------|----------|--------|
| 1 | `continuation-patterns` | 第六章 持续形态 | 当用户在图中看到三角形、旗形、三角旗形、楔形、矩形等"价格中途歇脚"的图案，想判断趋势是否会延续时激活。 |
| 2 | `dow-theory-framework` | 第二章 道氏理论 | 当用户需要判断"当前市场处于什么趋势、什么规模、什么阶段"，或使用道氏的相互验证/相互背离、 |
| 3 | `elliott-wave` | 第十三章 艾略特波浪理论 | 当用户要数艾略特波浪（数浪/第几浪，五浪上升/三浪下跌）、判断延长浪、用菲波纳奇比例（38.2%/50%/61.8%）测回撤与 |
| 4 | `money-management` | 第十六章 资金管理 | 当用户要定仓位规模、设止损距离、算报偿-风险比（≥3:1）、定单市场/群类资金限额，或用复合头寸/ |
| 5 | `moving-averages` | 第九章 移动平均线 | 当用户要用移动平均线（MA）判断趋势、选择均线类型/周期/组合，或理解四周规则（唐奇安突破）、 |
| 6 | `oscillators-contrarian` | 第十章 摆动指数和相反意见理论 | 当用户问摆动指数（RSI/KD/%R/MACD/ROC/动力指数）的超买超卖、背离，或相反意见理论（看涨一致数字、 |
| 7 | `point-figure` | 第十一/十二章 日内点数图 / 三点转向和优化点数图 | 当用户要用点数图（P&F，X/O 列图）识别支撑阻挡、用"三点转向"生成简洁买卖信号，或用"横向数列法" |
| 8 | `reversal-patterns` | 第五章 主要反转形态 | 当用户在图上看到或怀疑头肩形、双重顶/底、三重顶/底、圆顶圆底、V 形等"价格图案"并想据此判断趋势反转时激活。 |
| 9 | `ta-chart-basics` | 第三章 图表简介 | 当用户需要读懂或亲手绘制金融/期货图表、选择时间尺度（日/周/月/日内）、区分线图/点数图/单线图、 |
| 10 | `ta-philosophy` | 第一章 技术分析的理论基础 | 当用户质疑"技术分析到底有没有用"、分不清技术分析 vs 基础分析、或想确定"什么时候该用图表法、 |
| 11 | `time-cycles` | 第十四章 时间周期 | 当用户问时间周期（CRB 10.5 个月、28 天交易周期、季节性）、用"波峰左移/右移"判趋势拐点，或想用 |
| 12 | `trading-tactics-checklist` | 第十六章 时机抉择 / 交易策略举要 | 当用户要落实"由长到短"的分析流程、用复合头寸化解突破择时两难、做日内逐步聚焦（日线→5分钟线）， |
| 13 | `trend-tools` | 第四章 趋势的基本概念 | 当用户要在图上识别并利用支撑与阻挡（含角色互换）、绘制/判定趋势线与管道线、用百分比回撤找加仓区、 |
| 14 | `volume-open-interest` | 第七章 交易量和持仓兴趣 | 当用户要用量能（交易量）与持仓兴趣来验证价格信号、判断趋势健康度，或理解胀爆/抛售高潮、交易商分类报告（COT）等时激活。 |

## 安装 / 调用

把任意 `<slug>/` 整个目录复制到智能体的技能目录即可被调用：

```bash
# 用户级（所有项目可用）
cp -r continuation-patterns ~/.workbuddy/skills/

# 或项目级（仅当前项目可用）
cp -r continuation-patterns <your-project>/.workbuddy/skills/
```

> 若想一次性安装全部 14 个：把本仓库克隆后，将 14 个 `<slug>/` 目录整体拷入技能目录。

## 路由与质量

- 14 个 skill 之间建立了**互惠 related_skills 关系图**（depends-on / composes-with / contrasts-with）。
- 通过 Stage 4 盲测（用户提问 vs 全部 14 个 skill 描述，由 `_stage4_test.py` 执行）：**84/84 = 100% 命中正确 skill，0 个 skill 未达 80% 通过线**。详见 `dev/test-results.md`。
- `test-prompts.json` 已兼容 darwin 格式，可直接喂 darwin-skill 做自动进化。

## 许可证

MIT —— 见 [LICENSE](LICENSE)。书中原文片段仅作方法演示，版权归原作者/出版社所有；本仓库为方法蒸馏产物，不构成投资意见。

