# Quickstart / 快速开始

Start here for **Standalone**, including L1/L2 and toolchains for desktop applications that stay Bridge-free. For heavy L3/L4 projects that have authorized the optional dependency, choose the [Reloaded adoption guide](../optional/reloaded/README.md) and verify the [runtime contract](../optional/reloaded/RUNTIME.md) for your host. The [daytime gate](../optional/reloaded/SMOKE.md) applies only to a downstream multi-slot deployment under its stated conditions.

**Standalone** 从下列步骤开始，适合 L1/L2 和长期零 Bridge 依赖的桌面工具链。L3/L4 已获准使用可选依赖时走 [Reloaded 采用指南](../optional/reloaded/README.md)，再核实际宿主[运行合同](../optional/reloaded/RUNTIME.md)。[白天真单](../optional/reloaded/SMOKE.md)仅适用于符合条件的下游多槽现场。

1. Read the [project charter template](../templates/project/AGENTS.md). In your own project, name the goal, controller, domain authority and existing rules. Use the templates you need; keep existing governance and records intact.
2. Choose skills using the [installation layout](PACKAGES.md#installation). For a project-local `.agents/skills/` layout, keep references and all four support files under `.agents/`, including both licenses and source records. [Work goal](../skills/forge-work-goal/SKILL.md) links to [work dispatch](../skills/forge-work-dispatch/SKILL.md), which uses [PM management](../skills/forge-pm-management/SKILL.md) for the receiving contract. Check local discovery. Bind actual dispatch, receiving and notification tools and name the recipient before dispatch. A PM role is optional.
3. Try [a small, reversible task](../examples/task.md) with explicit inputs, write scope, verification and handoff. Name an independent reviewer only when the risk or project contract calls for one.
4. Choose [native Codex](../adapters/codex-native/README.md) or the [optional OpenCodex route](../adapters/opencodex/README.md) according to actual capabilities. Keep example settings as references until the target host and authority have been checked.
5. Verify the shipped files with the [public source tool](PACKAGES.md). Record separately the runtime checks you ran in your own environment.

从[项目总纲](../templates/project/AGENTS.md)核本地授权，按[安装布局](PACKAGES.md#installation)将所选目录放到 `.agents/skills/` 时，在 `.agents/` 下保留原相对引用和四份支持文件，含双许可和来源。[工作目标](../skills/forge-work-goal/SKILL.md)引用[派工](../skills/forge-work-dispatch/SKILL.md)，派工按[PM 管理](../skills/forge-pm-management/SKILL.md)核接收合同。派前绑定实际派发、接收和通知工具及具名收件人，无须因此增设 PM。先用一个小任务跑完整流程，再增加并发。公开包未运行目标环境，安装、发现、加载、使用和效果分别核实。
