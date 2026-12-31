# Task routing and three PM roles / 派工与三类 PM

Choose an executor by the work, then bind the actual model or execution mode available in the project. A role defines responsibilities and channels within its authorization. Use the project's current routing table to assess the model's suitability for implementation, review or escalation. Keep that table outside the skills. Trim optional channels at installation. Apply route changes to new work or explicitly resumed business work. Active orders and service recovery follow their frozen terms. For routine execution and independent review, use xhigh for Sol 6.2 and high for Astra 6.3.

按任务选择执行者，在项目内绑定实际可用的模型、模式和参数。岗位依授权确定职责与通道。执行、审查和升级均按项目现行选型表判断模型是否胜任任务。选型表独立于技能。初装只启用所需通道，新工单及明确业务续接采用新路由。在途和服务恢复沿原合同。常规执行与独审中，Sol 6.2 用 xhigh，Astra 6.3 用 high。

Reserve Terra 6.1 low by default for native GPT PM coordination. Exclude it from routine implementation, independent review and re-verification.

Terra 6.1 / low 默认仅承担 GPT 原生 PM 协调，不进入常规执行、独审或复验。

On new orders and approved business continuations, use DeepSeek V4.1 Flash only on the project’s previously approved route for that role. Do not select V4 Pro or switch providers if that channel fails. Explicitly request high for coordination and max for authorized basic execution. Keep project-authorized lower-effort exceptions. A model name alone cannot select a provider or authorize a channel. If the required route or effort is unavailable, stop the affected work and report to the controller.

已启用的 DeepSeek 岗位在新单和明确业务续接中使用 DeepSeek V4.1 Flash。沿已核准的指定通道，禁选 V4 Pro 或换供应通道回退。显式传档，协调用 high，获准的基础执行用 max，保留项目明确的低档例外。展示名不确定供应通道，也不授予通道权限。指定通道或档位不可用时，停受影响工作并交主控。

For new work, business resumption, reassignment, independent review and re-verification, choose the route from the remaining decisions and available evidence before considering instance reuse. A diagnosed fix or a recheck against an established counterexample uses the routine route suited to the remaining work. Cross-system scope, task tier, prior routing and instance identity are insufficient on their own to justify escalation.

常规新派、业务续接、转派、独审及复验按剩余判断和已有证据分别选型，再考虑复用实例。已定位修复或照既定反例复验按剩余工作走常规。跨系统、任务等级、历史路由及实例身份均不自动升档。

For a narrow fix or unit test, first use an applicable deterministic script. When the work calls for an agent, use a capable routine route from the project table and keep the established effort for the selected route. For priority and T2/T3 reviews, prefer an independent reviewer from another model family in either direction. Check the actual authorization and read-only boundary.

常规窄修与单测先用适用的确定性脚本。确需代理时从项目表选胜任的常规路线，并保留该路线的既定档位。重点及 T2/T3 独审优先双向异构，逐单核审查权限和只读边界。

If a priority or T2 work order requires formal independent review and a different model family is unavailable, pause that review and refer it to the controller. Apply the same stop to T3 changes, formal publication and governance work. These routes may not close with a reviewer from the implementation model family. The sole fallback is a preauthorized unattended overnight routine coding slice outside these and other mandatory gates. If its cross-family channel is unavailable, use a fresh instance of the work order's primary model in an isolated read-only scope. Record `HETEROGENEOUS_FALLBACK` and its cause in both the receipt and the ledger. Permission and policy refusals do not qualify. Rush mode and ordinary alternative routes still follow these gates.

重点或 T2 工单需要正式独审时，异构通道不可用则停该审查并报主控，不自行同构。T3、正式发布及治理单同样停报，禁止同构闭环。仅原工单已有授权预案的无人过夜普通编码切片，在通道不可用且未触上述独审要求或其他硬门禁时，可交与原工单主模型同型号的全新实例隔离只读审查。回执和台账同记 `HETEROGENEOUS_FALLBACK` 及原因，权限和策略拒绝不能回退。赶工或项目普通替代路线均不得越过这些门禁。

When using the heavy route under routine routing, the controller records one line naming the coupled states or hard-to-split algorithm, the consequence of a wrong decision, and why the routine route falls short. The controller reselects when the rationale fails. If a project requires this line, the PM checks its presence, stops the affected order if it is missing and reports once to the controller. The controller assesses the rationale and decides reassignment.

常规选重型路线时，主控用一行写明需联动判断的状态或难拆算法、误判后果及常规路线为何不足。理由不成立时主控重选。项目若要求此行，PM 只核有无，缺行停本单并报主控一次。理由评估及改派由主控裁决。

| Work / 工作 | Example route / 选型示例 | Evidence / 核验 |
| --- | --- | --- |
| Fixed-step collection, mapping and mechanical checks / 固定步骤的采集、映射与机械核对 | Prefer deterministic scripts. If an agent is necessary, explicitly request DeepSeek V4.1 Flash max only when the project has enabled and authorized this route. If unavailable, stop the affected work and report to the controller / 优先确定性脚本。确需代理时，仅在项目已启用且获准使用该路由时显式选 DeepSeek V4.1 Flash max。不可用则停受影响工作并交主控 | Fixed input and output / 比对固定输入与输出 |
| Governance and skill changes / 工程约束与技能修订 | Engineering specialist / 工程执行者 | Verify the changed behavior; keep lightweight workers on bounded tasks / 按变化的行为核验，轻量执行者承担边界清晰的小任务 |
| Small bounded feature / 规格明确的小功能 | DeepSeek V4.1 Flash max | Contract tests / 契约测试 |
| Implementation and repair / 常规实现与修复 | Sol 6.2 xhigh for backend work. For cross-module simplification with clear interfaces and tests, a single model suited to structural simplification is also a fit / 后端常规用 Sol 6.2 xhigh，有接口和回归用例的跨模块精简可交擅长结构精简的单模型 | Check the affected behavior / 核受影响行为 |
| Coupled state and recovery, or a hard-to-split algorithm / 联动状态与失败恢复，或难拆算法 | Astra 6.3 high when the heavy-route threshold is met / 满足重型路线门槛时选 Astra 6.3 high | Check state transitions and failure recovery / 核状态转换与失败恢复 |
| Diagnosis and focused review / 诊断与聚焦独审 | A coding specialist for routine review. Use a senior Gemini single model for system-wide diagnosis, architecture simplification and high-impact review / 常规审查交编码专长模型，全局诊断、架构精简与重点独审可交 Gemini 重型单模型 | Ground findings in code, specifications or tests / 按源码、规格或测试核实发现 |
| Engineering review of a Gemini implementation / Gemini 实现后的工程独审 | Where formal engineering review is required, default to Sol 6.2 xhigh. Use Astra 6.3 high only at the same heavy-route threshold / 需要正式工程独审时默认 Sol 6.2 xhigh，Astra 6.3 high 须过同一重型路线门槛 | Check the affected engineering boundaries / 核实际受影响的工程边界 |
| Visual UI and interaction / 前端视觉与交互 | Route visual design and its implementation to Gemini. Use a lightweight visual model for styling, a senior single model for complex interaction, and an orchestrator for large multi-page work / 前端审美设计及对应实现统一交 Gemini；局部样式、复杂交互和大型多页分别用视觉模型、重型单模型和编排器 | Verify appearance by rendering and interacting. GPT can review state, data and permissions / 以渲染和操作核视觉，GPT 可审状态、数据与权限 |
| Literature and dialogue / 文学与对白 | A single literary model / 单模型执笔 | Check the brief, voice and facts / 按设定、声音与事实核验 |

Track front-end visual work separately. For other routine assignments, choose by task fit. With a larger GPT pool and a smaller Gemini pool, use Gemini’s **15%–25%** share of past non-front-end assignments as an observation band. Persistently below it, look for suitable work being missed. Above it, check actual capacity pressure and route suitable new work to GPT. Keep existing assignments and single-review limits intact.

前端单列，常规非前端按能力匹配。在 GPT 额度池较大、Gemini 池较小的配置中，可用非前端历史派工的 Gemini 占比 **15%–25%** 观察双向偏差：持续偏低时找被忽略的适配工作，持续偏高时核实际额度压力，将适配的新单交回 GPT。按需裁剪观测带，不为比例拆单、追加独审或改派在途任务。

If the project owner enables rush mode, keep eligible basic tasks on DeepSeek V4.1 Flash max where DeepSeek basic execution is enabled. Route other model execution to Astra 6.3 xhigh. Scripts and PMs keep their usual settings. Select the one formal reviewer separately by risk and the cross-family review gates above. The execution setting confers no review route. A cluster that produced the implementation can only self-check. Manual handoffs use the same evidence and independence rules.

项目作者开启赶工后，已启用 DeepSeek 基础执行的项目，适配任务继续用 DeepSeek V4.1 Flash max，其余模型执行用 Astra 6.3 xhigh。脚本和 PM 沿用原配置。按失效后果及上述异构门禁单独选一位正式独审，执行档不传给审查岗。已参与实现的集群只能自检。人工交接沿用同一证据与独立性规则。

## Reception / 接收

| PM type / 通道 | Example PM / 协调示例 | How it receives work results / 接收方式 |
| --- | --- | --- |
| Native GPT subagents | Terra 6.1 low | Direct parent receives supported events or waits in an active turn / 直接父会话在有效回合内接事件或等待 |
| Third-party subagents | DeepSeek V4.1 Flash high | Without reliable events, use bounded, low-frequency waits for known children / 无可靠事件时对已知子任务低频有界接收 |
| Agent Bridge | DeepSeek V4.1 Flash high | Pull known tasks for one bounded window per call. Process pause or new work before the next window / 每次拉取一个有界窗口，先处理暂停或插单再续收 |

For a local Agent Bridge installation already enabled by the project, point the project's dispatch entry to its approved local Bridge instructions. Read them before dispatching a new order that explicitly uses that channel. If the pointer or instructions are unavailable, stop that order and refer it to the controller. The project owns the task, route, PM, budget, write scope and acceptance. Native work and in-flight orders retain their existing contracts.

项目已启用本机 Agent Bridge 时，在派工入口指向项目指定的本机约定，仅对明确采用该通道的新单在派前读取。指针缺失或约定不可读时，停本单并交主控。项目仍决定任务、选型、PM、预算、写集和验收。原生及在途工单各沿原合同。

When an issue exceeds routine handling, report it to whoever has explicit authority to assign work. That person decides whether to escalate or reassign the task using the project's current routing table.

值守遇到超出常规处置范围的问题，报给明确获授权派工的人，由其按项目现行选型表决定是否升级或改派。

For an orchestrator, select the exact ID from the installed CLI catalog. Start a fresh session and omit a separate effort field when the CLI does not support one. Record a bridge validation failure separately from a worker rejection; neither establishes the service’s effective effort.

编排器按已安装 CLI 的目录选精确 ID。当前端将多个选项合组时，仍以 CLI 可用的选择器为准。新开会话；CLI 不支持独立强度参数时省略该字段。分别记录派发前校验、worker 拒绝与服务端实际档位。

The examples above do not activate the narrow V1 exception. Receive in-flight work first. When only an independent report remains, normally save a checkpoint. Use event suspension only under the [runtime contract](RUNTIME-CONTRACT.md#infinite). When authorized to dispatch a native child directly, the controller receives it as the direct parent in the active turn. Keep separate deadlines and resource ownership per task. Bind a mode with automatic effort by its host contract, omitting the effort field when required. Record internal model identity, cost and suitability only to the extent evidenced.

上表示例不能启用 V1 特例。混合派工先收在途。仅等独立 PM 时默认留断点按实质回执或交接续办，事件挂起另核运行合同。获准原生直派时，主控作为直接父在活动回合接收。每单分别绑定截止和资源归属。自动强度模式按宿主合同省略相应字段。内部模型身份、成本、任务适用性分别以可核证据记载。见 [PM 接收合同 / Reception contract](../skills/forge-pm-management/references/reception.md)。

## Acceptance before delivery / 交付前核验

With [Infinite](RUNTIME-CONTRACT.md#infinite) enabled, use the Keep-Going Check only at high effort or above on a verified stable combination. Check assigned deliverables, gates, review, receipts and closeout. Continue immediately actionable work within your role and authority. Return engineering gaps to executors. PMs refer decisions to the controller. Name an owner for blocked work. Deliver once accepted. Pause, refusal, exhausted limits or uncertainty about effects or budget stop affected actions. Lower or unverified settings retain applicable bounded waits, checkpoint recovery and completion on acceptance. Existing work, routing and budgets stay bound across model changes and handoffs.

启用 [Infinite](RUNTIME-CONTRACT.md#infinite) 后，仅已核稳定的 high 及以上推理档做 Keep-Going Check。核本岗交付、门禁、独审、回执和收尾，续办立即可做的授权工作。工程缺口交执行侧，PM 交主控裁决，受阻具名交接，验收齐备即交付。暂停、拒绝、到限或副作用和余额任一不明，先停相应动作。低档及未核稳组合只用适用的基础等待、断点恢复和验收即止。换模或交接沿原在途、路由与预算。

See the [local evidence matrix](RUNTIME-CONTRACT.md#local-evidence) before opting in. A routing example or a successful wake-up cannot establish stability. Keep existing assignments on their approved routes. For a basic trial, omit the extra check and stop at acceptance.

按[本地证据矩阵](RUNTIME-CONTRACT.md#local-evidence)核准入。选型表和一次唤醒都不能证明组合稳定。在途沿原路由，基础试用不启用额外检查，齐备即交付。
