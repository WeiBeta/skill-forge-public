# Reloaded adoption guide / Reloaded 采用指南

Choose **Standalone** for L1/L2 or whenever you need a workflow with no Bridge runtime, installation or test dependency. Start with the [project charter](../../templates/project/AGENTS.md) and [quickstart](../../docs/QUICKSTART.md). The ten core skills and the optional controller handoff can be used independently of Reloaded.

Choose **Reloaded** for a project that needs isolated heavy engineering and has authorized the optional integration. Enabling Reloaded requires `HexaHarbor Agent Bridge >=0.2.0,<0.3.0` from the [official repository](https://github.com/WeiBeta/HexaHarbor-Agent-Bridge). The first compatibility baseline is **0.2.0**. Verify any other version against the actual host and the [adoption gate](SMOKE.md) before unattended work. Skill Forge Standalone and `HexaHarbor Agent Bridge` can each be used independently.

| Level | Adopt |
| --- | --- |
| L1/L2 · Standalone | One bounded work package, local sources of authority, and checks proportional to the task. |
| L3 · heavy | Keep one controller and only the coordination needed. Use the runtime and physical checks that fit the work. A per-slot domain manager (DM) is optional. |
| L4 · very large | Use isolated slots with domain ownership, a fixed roster for the wave, bounded local revisions, and integration owned by the engineering controller. |

Read [governance](GOVERNANCE.md) for role boundaries and work-wave freezes, the [runtime contract](RUNTIME.md) for actual channels, [physical checks](VALIDATORS.md) for acceptance evidence, and the [daytime adoption gate](SMOKE.md) before enabling unattended overnight work. These are optional reference documents. No skill installation or background process is needed to read or verify the module.

## 中文

L1/L2 或要求零外部运行依赖的项目选 **Standalone**。从[项目总纲](../../templates/project/AGENTS.md)和[快速开始](../../docs/QUICKSTART.md)进入。十项核心及可选交接独立使用，无须安装、运行或测试 Bridge。

采用 **Reloaded** 须先核本地授权和隔离需要。启用 Reloaded 必须满足 `HexaHarbor Agent Bridge >=0.2.0,<0.3.0` 的依赖，由[官方仓](https://github.com/WeiBeta/HexaHarbor-Agent-Bridge)提供。首验只锚定 **0.2.0**，其余版本须重核实际宿主接口和[采用门槛](SMOKE.md)。Skill Forge Standalone 与 `HexaHarbor Agent Bridge` 可以各自独立使用。

L3 重型轻配按任务裁剪职责和检验，无须设置多槽 DM。L4 超重型才参考分槽负责、开波定岗、本地限轮处理、主控统一集成。[治理](GOVERNANCE.md)、[运行合同](RUNTIME.md)、[检验器](VALIDATORS.md)和[冒烟门槛](SMOKE.md)分别说明四部分。模块是随包文档，无技能安装或常驻进程。
