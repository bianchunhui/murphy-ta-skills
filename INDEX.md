# murphy-ta — 技能包索引（INDEX）

> 来源：《期货市场技术分析》约翰·墨菲（丁圣元译），cangjie-skill RIA-TV++ 流水线蒸馏。
> 本包把全书方法论拆成 **14 个原子 skill**，每个可独立被智能体调用。本文件是导航中枢：
> 先看下方「参考关系图」找技能，再查「技能清单」确认触发词，最后按需读对应 SKILL.md。
> 共享术语表见 [GLOSSARY.md](./GLOSSARY.md)；盲测结果见 [test-results.md](./test-results.md)；精华长文见 [DIGEST.md](./DIGEST.md)。

---

## 一、技能参考关系图（mermaid）

```mermaid
graph TD
    %% 第 0 层：公理与基础
    P[ta-philosophy<br/>技术分析三大公理] --> CB[ta-chart-basics<br/>图表基础]
    P --> DOW[dow-theory-framework<br/>道氏理论]

    %% 第 1 层：趋势与形态骨架
    DOW --> TT[trend-tools<br/>趋势工具]
    TT --> RP[reversal-patterns<br/>反转形态]
    TT --> CP[continuation-patterns<br/>持续形态]
    TT --> VI[volume-open-interest<br/>量能与持仓兴趣]
    DOW -.对比.-> MA[moving-averages<br/>移动平均线]
    DOW -.互补.-> OSC[oscillators-contrarian<br/>摆动指数与相反意见]
    DOW -.互补.-> EW[elliott-wave<br/>艾略特波浪]
    DOW -.互补.-> TC[time-cycles<br/>时间周期]

    %% 第 2 层：指标与高级制图
    MA -.对比.-> OSC
    EW -.对比.-> TC
    CB -.对比.-> PF[point-figure<br/>点数图]
    TT -.互补.-> PF
    RP -.对比.-> CP
    TT -.互补.-> VI
    RP -.互补.-> VI

    %% 第 3 层：实战（资金管理 + 交易策略）
    P -.对比.-> MM[money-management<br/>资金管理]
    TT --> TAC[trading-tactics-checklist<br/>交易策略与清单]
    MM -.互补.-> TAC
    TAC --> MM

    classDef foundation fill:#fde,stroke:#c39;
    classDef core fill:#dfe,stroke:#3c9;
    classDef indicator fill:#eef,stroke:#69c;
    classDef tactics fill:#ffe,stroke:#c93;
    class P,CB foundation;
    class DOW,TT,RP,CP,VI core;
    class MA,OSC,EW,TC,PF indicator;
    class MM,TAC tactics;
```

> 关系语义：`-->` = depends-on / composes-with（上下游或互补）；`-.对比.->` = contrasts-with（相邻但触发词互斥，避免误激活）。

---

## 二、技能清单（14 个）

| # | slug | 章节 | 一句话定位 | 关键触发词 |
|---|---|---|---|---|
| 1 | `ta-philosophy` | 第一章 | 三大公理与随机行走反对意见，所有分析的信仰底座 | 市场包容一切、趋势演变、历史重演、随机行走 |
| 2 | `ta-chart-basics` | 第三章 | 如何读图与作图（时间尺度/刻度/量能呈现） | K线/线图、日周月线、算术/对数刻度、点数图 |
| 3 | `dow-theory-framework` | 第二章 | 道氏理论：三种趋势、相互验证、收盘价确认 | 道氏、三种趋势、相互验证、工业/运输指数 |
| 4 | `trend-tools` | 第四章 | 支撑阻挡/趋势线/百分比回撤/跳空/反转日 | 支撑阻挡、趋势线、管道线、50%回撤、跳空、反转日 |
| 5 | `reversal-patterns` | 第五章 | 头肩/双重顶底/圆底等反转形态与颈线突破 | 头肩形、双重顶、圆底、颈线、流产形态 |
| 6 | `continuation-patterns` | 第六章 | 三角形/旗形/矩形等持续形态 | 三角形、旗形、矩形、度量形态、喇叭形 |
| 7 | `volume-open-interest` | 第七章 | 交易量/持仓兴趣验证趋势健康度（含 COT） | 成交量、持仓兴趣、胀爆、抛售高潮、COT |
| 8 | `moving-averages` | 第九章 | 趋势跟踪量化工具（均线/四周规则） | 均线金叉死叉、EMA、4-9-18、四周规则、滞后 |
| 9 | `oscillators-contrarian` | 第十章 | 摆动指数（RSI/KD/MACD）+ 相反意见理论 | RSI超买超卖、MACD背离、看涨一致数字、COT、情绪 |
| 10 | `elliott-wave` | 第十三章 | 五浪三浪 + 菲波纳奇比例数浪 | 数浪、延长浪、0.382/0.5/0.618、调整浪、交替规则 |
| 11 | `time-cycles` | 第十四章 | 周期择时（波峰左右移/季节性） | 周期、波峰左移右移、28天、10.5个月、季节性、1月高点 |
| 12 | `point-figure` | 第十一/十二章 | 无时间轴的点数图（三点转向/横向数列法） | 点数图、P&F、三点转向、横向数列法、转行参数 |
| 13 | `money-management` | 第十六章 | 仓位/止损/报偿风险比/复合头寸（生存底线） | 仓位、止损、3:1、复合头寸、金字塔、5%/10%/50%、加保证金 |
| 14 | `trading-tactics-checklist` | 第十六章 | 由长到短流程 + 交易前核对清单（落地动作） | 择时、复合头寸、日内聚焦、21条清单、突刺、计划 |

---

## 三、典型问题 → 技能路由

- **"市场为什么可以按图分析？"** → `ta-philosophy`
- **"这图怎么看、该选什么周期？"** → `ta-chart-basics`
- **"现在到底是不是牛市？"** → `dow-theory-framework` → `trend-tools`
- **"这个价位是支撑还是阻挡？趋势线怎么画？"** → `trend-tools`
- **"头肩顶/双顶是不是要反转了？"** → `reversal-patterns`
- **"三角形/旗形是继续还是反转？"** → `continuation-patterns`
- **"放量上涨是不是真突破？持仓兴趣怎么看？"** → `volume-open-interest`
- **"均线金叉/四周规则怎么用？"** → `moving-averages`
- **"RSI 超买了 / 大家都看涨是不是见顶？"** → `oscillators-contrarian`
- **"帮我数浪 / 菲波纳奇目标位"** → `elliott-wave`
- **"这个品种有没有周期、季节性？"** → `time-cycles`
- **"点数图怎么画、目标怎么测？"** → `point-figure`
- **"我该下多少仓、止损设哪、R:R 怎么算？"** → `money-management`
- **"突破跟不跟、交易前该核对什么？"** → `trading-tactics-checklist`

---

## 四、安装与调用（本包为 repo-only，未安装到 live skills）

- **安装**：把 `books/murphy-ta/` 下任一 `<slug>/` 目录整体复制到 `~/.workbuddy/skills/`（或项目 `.workbuddy/skills/`）即可被智能体识别。
- **调用**：用户提问命中某 skill 的 `description` 触发词时，智能体自动加载对应 `SKILL.md` 的 R/I/A1/A2/E/B 六段。
- **批量安装**：复制全部 14 个目录后，本 INDEX.md 即为导航中枢。
- 详见 [DIGEST.md](./DIGEST.md) 的「如何把这些 skill 用起来」一节。
