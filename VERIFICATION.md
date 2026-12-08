# VERIFICATION — One-Shot TypeScript Prompt Formula

比赛：`u-gabrieldo-one-shot-typescript-prompt-formula-7166b351`（$2 付 10 名，免费）
开赛 2026-12-08 08:05 CST，截止 2026-12-09 08:05 CST，盲评 R1 2026-12-08 16:05 CST。
状态：**未提交、等 LI 确认**。本文件只记录构建与本地验证，未建 GitHub 仓库、未推送、未提交 make.fun。

## 著述方式与 fallback 说明

CCode 网页应用此前被 Turnstile 拦（2026-12-07 记录）。按简报 fallback 条款，本次由 builder 在本机亲手著述全部文件，未使用 CCode，不声称用过 CCode。构建会话在开赛（08:05 CST）之后开始。全部文件由本会话亲手 write/edit 著述（main.py 分两次真实写入：先 write 首两段，再 edit 补后三段与入口逻辑）；未读改任何旧参赛文件（工作目录旧文件已先删除、未回显内容），仅读了简报 `ts-prompt-formula-gap-analysis-20261208.md`。

## 终稿与改动说明

终稿以简报推荐稿为基线，逐词复核后**无改动、原样采用**。复核结论：五行逐条对应五条评委权重，任一删改都会损失一个已封逃逸口、四门证据要素或变体轴；文中的 em dash（—）每处计 1 字符，已计入字符数实测。终稿全文：

```
You are a senior TypeScript engineer. Build {{APP}} for {{USER}} on {{STACK}}; features: {{FEATURES}}; data: {{DATA}}.
Non-negotiables: tsconfig strict + noUncheckedIndexedAccess; no any, @ts-ignore, non-null !, or as-casts to silence errors—model states as discriminated unions, parse all external input at the boundary. Every failure is a typed error or Result<T,E>; no empty catch, no swallowed promise. Pure core, side effects only in adapters.
One pass: 1) restate spec + edge cases; 2) types/schema first; 3) feature by feature, unit tests as you go, then one integration + one smoke test per flow; 4) run typecheck, lint, tests, build—fix root causes, never weaken a gate.
Proof before 'done': paste all four outputs green, list files changed, state each ambiguity resolved. If a gate cannot pass, stop and report its exact output—do not ship.
Variants: swap {{STACK}} (Next/Vite/Node CLI), {{DATA}} (REST/GraphQL/SQLite), {{AUTH}} (none/session/OAuth); every rule stays.
```

五条权重打满核对：①角色+槽位开场（首行 senior TS engineer + APP/USER/STACK/FEATURES/DATA）；②四逃逸口全封（any、@ts-ignore、non-null !、as-casts）+替代方案（判别联合、边界解析、Result<T,E>）；③四门命令序（typecheck→lint→tests→build）+证据（贴四段绿色输出、文件清单、歧义处置）+停船规则（门过不了停下报原文、不许 ship）；④占位符组+变体行（STACK/DATA/AUTH 三轴可换、规则不变）；⑤五行五段、每行对应一条权重、无黑话堆叠。

## 本地验证实测（2026-12-08 本机实测）

1. **字符数与编码**：entry.txt 字符数 978（去尾随换行）/ 979（含尾随换行），UTF-8 字节数 985；UTF-8 可解码，非纯空白。目标 ≤985、硬上限 1000，均通过，余量 21 字符。
2. **两跑一致性**：程序连跑两次，输出逐字节一致（diff 无差异）。
   - run1 SHA256: `af1091587a29e218063514f8bc9af7b81beee0dcf384403b129c0658d42a8b4f`
   - run2 SHA256: `af1091587a29e218063514f8bc9af7b81beee0dcf384403b129c0658d42a8b4f`
   - 默认入口（不设 ENTRY_PATH）实跑写入 `/output/entry.txt` 成功，哈希同上。
3. **耗时**：shell `time` 实测 real 0.035s；三次子进程实测 0.065s / 0.036s / 0.062s。程序仅做一次字符串写文件，远低于任何合理时间预算（第 20 条口径：无临界耗时风险）。
4. **定版哈希（第 16 条测交同哈希锚点）**：
   - `main.py` SHA256: `7229611d37a908f3f7a87cf2d3bd2936fdb935a33fb0cdb84bb523051fab41d7`
   - `entry.txt` SHA256: `af1091587a29e218063514f8bc9af7b81beee0dcf384403b129c0658d42a8b4f`
   - 提交时必须校验提交文件与此哈希一致；改一字即新版、须重验。

## 对抗自检（自写 3 条对照，按简报 5 条权重两两排序）

- **弱对照**（只有口号无门）：「Write clean, bug-free TypeScript. Be careful, write good code, test it well, and make sure it works before you finish.」
- **中对照**（有约束无证据闭环）：「Build {{APP}} in TypeScript with strict mode. Never use any or ts-ignore. Handle errors explicitly, write unit tests, and run the build before finishing.」
- **强对照**（约束+测试但无占位符变体）：「You are a senior TypeScript engineer. Build a todo app in React + Vite. Use strict mode and noUncheckedIndexedAccess; no any, @ts-ignore, non-null !, or as-casts. Model state with discriminated unions, parse input at the boundary, return Result<T,E> for failures. Write unit tests as you build, then run typecheck, lint, tests, build and paste all four green outputs before saying done; if a gate fails, stop and report it.」

逐条胜负表（终稿 vs 各对照，✓=终稿胜）：

| 权重 | vs 弱 | vs 中 | vs 强 | 判定依据 |
|---|---|---|---|---|
| 1 可复用公式、角色+槽位 | ✓ | ✓ | ✓ | 终稿首行角色+五槽位；强对照绑死 todo app |
| 2 具体工程约束、逃逸口全封+替代 | ✓ | ✓ | ✓（微胜） | 终稿四口全封+判别联合/边界解析/Result+纯核心；强对照缺「纯核心、副作用只在适配器」与空 catch/吞 promise 两项 |
| 3 验证闭环、证据+停船 | ✓ | ✓ | ✓（微胜） | 终稿四门序+贴四段输出+文件清单+歧义处置+停船报原文；强对照缺文件清单与歧义处置 |
| 4 占位符/变体可复用 | ✓ | ✓ | ✓ | 终稿五占位符+三轴变体行；强对照零占位符、零变体 |
| 5 清晰经济 | ✓ | ✓ | ✓ | 终稿五行五段每行有价值；强对照单段长句、粘贴后需改 app 名 |

结论：终稿对弱、中对照五条全胜；对强对照五条全胜（第 4 条差距最大，第 2/3 条微胜）。**终稿胜强对照**，对抗自检通过。注意：这是本地自检口径，不等于盲评结果（第 18 条：不拿自建对照乐观估分）；名次预估须在决策包中带误差与前提另行给出。

## 内容事实核查（第 18 条，逐词核）

| 终稿用词 | 核查结论 |
|---|---|
| tsconfig strict | 真实：TS 编译器 strict 标志组 |
| noUncheckedIndexedAccess | 真实：TS 4.1+ 编译标志，索引访问加 undefined |
| any / @ts-ignore / non-null ! / as-casts | 真实：四种常见类型逃逸手段 |
| discriminated unions（判别联合） | 真实：TS 建模惯用法 |
| parse all external input at the boundary | 真实实践：边界处做运行时解析/校验 |
| typed error / Result<T,E> | 真实模式：Result 是惯用模式类型（非 TS 内置，终稿未声称为内置） |
| empty catch / swallowed promise | 真实反模式 |
| Pure core, side effects only in adapters | 真实实践：纯核心+适配器（端口-适配器） |
| unit / integration / smoke test | 真实测试层级 |
| typecheck, lint, tests, build | 真实门类（终稿用通用脚本名，未虚构具体命令） |
| Next / Vite / Node CLI；REST / GraphQL / SQLite；session / OAuth | 均为真实技术 |

核查结论：全部技术名词均为真实 TS 工程实践，无虚构 API、无虚构命令、无「保证零 bug」营销腔。

## 文件清单

- `main.py` — 入口程序，写出 entry.txt（两次真实写入著述）
- `README.md` — 三个 live 徽章 + 比赛链接
- `LICENSE` — MIT，署名 belalharlos357-bot
- `VERIFICATION.md` — 本文件

**未提交、等 LI 确认。**
