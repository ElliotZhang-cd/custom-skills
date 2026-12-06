# 手工技能登记表（manual-skills.md）

> 记录不由同步脚本分发、由人工放置的第三方技能。它们在分发目标里是**真实副本**，不是链接。
> 现存目标见下方表格的「所在目标」列——这里不再单独枚举（散文枚举无人校验，会静默漂移）。
> `check_distribution.py` 读取本表：有账的名字不再算「多余」，漏登则该名字会以提醒形式出现（仅列出、不报错）。
> 入账纪律：名字若在锁文件 `~/.agents/.skill-lock.json` 里，**来源以锁文件为准**（取 `sourceUrl`）；查不到就写「来源不详」，不要留空。
> workbuddy 的市场件由其自身市场机制管理，不入本账。
> 迁移纪律：一个名字一旦进了**该平台**的 npx 仓库层，各面就该由**链接**承载——顺序是
> 「把副本移出该面（备份，不删）→ `npx skills add … --skill <名>` → 跑同步脚本建链 → 从本表销账」。
> 名字在仓库层而面上仍是副本时，对账会报 `[STALE]`（"迁移做了一半"的可判定信号）。
> 新增/下线分发目标：把目录复制到该目标的 skills 下（或删除），并在本表「所在目标」列补/删该目标名。漏改只会产生提醒，不会报错。

| 名字 | 来源 | 一句话 | 更新时间 | 所在目标 |
|---|---|---|---|---|
| domain-modeling | github.com/mattpocock/skills | 构建打磨项目领域模型（CONTEXT.md/ADR），grill-with-docs 的依赖 | 2026-08-23 | ZCode+DSH+workbuddy |
| grill-with-docs | github.com/mattpocock/skills | 拷问式访谈 + 顺带产出 ADR 和术语表（编排 grilling + domain-modeling） | 2026-08-23 | ZCode+DSH+workbuddy |
| handoff | github.com/mattpocock/skills | 把当前对话压缩成交接文档 | 2026-08-23 | ZCode+DSH+workbuddy |
| teach | github.com/mattpocock/skills | 在工作区内多会话教你新技能/概念 | 2026-08-23 | ZCode+DSH+workbuddy |
| to-questionnaire | github.com/mattpocock/skills | 把答不了的决策转成问卷给别人填 | 2026-08-23 | ZCode+DSH+workbuddy |
| wait-what | github.com/mattpocock/skills | 消息没落地时停止并用统一语言重述 | 2026-08-23 | ZCode+DSH+workbuddy |
| writing-for-agents | github.com/mattpocock/skills | 给 agent 写文档（skills/AGENTS.md/CLAUDE.md） | 2026-08-23 | ZCode+DSH+workbuddy |
| agent-browser | 来源不详 | Browser automation CLI for AI agents. Use when the user need… | 2026-08-13 | ZCode+DSH+workbuddy |
| ai-textbook-distilling | 来源不详 | Distills multiple textbooks and lecture videos into one priv… | 2026-08-24 | ZCode+DSH+workbuddy |
| banner-design | 来源不详 | Design banners for social media, ads, website heroes, creati… | 2026-08-13 | ZCode+DSH+workbuddy |
| brand | 来源不详 | Brand voice, visual identity, messaging frameworks, asset ma… | 2026-08-13 | ZCode+DSH+workbuddy |
| chart-visualization | 来源不详 | This skill should be used when the user wants to visualize d… | 2026-08-13 | ZCode+DSH+workbuddy |
| consulting-analysis | 来源不详 | Use this skill when the user requests to generate, create, o… | 2026-08-13 | ZCode+DSH+workbuddy |
| data-analysis | 来源不详 | Use this skill when the user uploads Excel (.xlsx/.xls) or C… | 2026-08-13 | ZCode+DSH+workbuddy |
| design | 来源不详 | Comprehensive design skill: brand identity, design tokens, U… | 2026-08-13 | ZCode+DSH+workbuddy |
| design-system | 来源不详 | Token architecture, component specifications, and slide gene… | 2026-08-13 | ZCode+DSH+workbuddy |
| frontend-design | 来源不详 | Create distinctive, production-grade frontend interfaces wit… | 2026-08-13 | ZCode+DSH+workbuddy |
| gh-cli | 来源不详 | GitHub CLI (gh) comprehensive reference for repositories, is… | 2026-08-13 | ZCode+DSH+workbuddy |
| git-commit | 来源不详 | Execute git commit with conventional commit message analysis… | 2026-08-13 | ZCode+DSH+workbuddy |
| slides | 来源不详 | Create strategic HTML presentations with Chart.js, design to… | 2026-08-13 | ZCode+DSH+workbuddy |
| ui-styling | 来源不详 | Create beautiful, accessible user interfaces with shadcn/ui … | 2026-08-13 | ZCode+DSH+workbuddy |

> 依赖：`grill-with-docs` → `domain-modeling`（其另一依赖 `grilling` 已迁入 npx 仓库层，不在本表）。
> 本表**只保留仍在账上的名字与其来源**；不写条目数、不写已删除项、不写溯源进度——那些是历史的活，归 git 历史与 LLMWiki 的 `log.md`（写在这里必漂）。
> 历史注：`Humanizer-zh-main`（目录名变体，锁内名 humanizer-zh）已于 2026-10-25 归一退役——npx 仓库层已有同名件，两面的手工副本已删、账已销（对账新增的 `[NAME]` 检查防复发）。
