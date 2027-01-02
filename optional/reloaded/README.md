# Reloaded adoption guide / Reloaded 采用指南

Choose **Standalone** for L1/L2 or whenever you need a workflow with no Bridge runtime, installation or test dependency. Start with the [project charter](../../templates/project/AGENTS.md) and [quickstart](../../docs/QUICKSTART.md). The ten core skills and the optional controller handoff can be used independently of Reloaded.

Choose **Reloaded** for a project that needs isolated heavy engineering and has authorized the optional integration. Enabling Reloaded requires `HexaHarbor Agent Bridge >=0.2.0,<0.3.0` from the [official repository](https://github.com/WeiBeta/HexaHarbor-Agent-Bridge). The first compatibility baseline is **0.2.0**. An existing 0.2.1 release and local four-route acceptance record are limited evidence. Verify your actual host and apply the [daytime gate](SMOKE.md) only where it applies to a downstream multi-slot adoption. Toolchains for desktop applications can stay on Standalone permanently and are exempt from this gate.

| Level | Adopt |
| --- | --- |
| L1/L2 · Standalone | One bounded work package, local sources of authority, and checks proportional to the task. |
| L3 · heavy | Keep one controller and only the coordination needed. Use the runtime and physical checks that fit the work. A per-slot domain manager (DM) is optional. |
| L4 · very large | Use isolated slots with domain ownership, a fixed roster for the wave, bounded local revisions, and integration owned by the engineering controller. |

Read [governance](GOVERNANCE.md) for role boundaries and work-wave freezes, the [runtime contract](RUNTIME.md) for actual channels, [physical checks](VALIDATORS.md) for acceptance evidence, and the [daytime adoption gate](SMOKE.md) for first unattended overnight use on multiple slots or when the existing evidence is invalidated. No skill installation or background process is needed to read or verify these documents.

## 中文

L1/L2 或要求零外部运行依赖的项目选 **Standalone**。从[项目总纲](../../templates/project/AGENTS.md)和[快速开始](../../docs/QUICKSTART.md)进入。十项核心及可选交接独立使用，无须安装、运行或测试 Bridge。

采用 **Reloaded** 须先核本地授权和隔离需要。启用 Reloaded 必须满足 `HexaHarbor Agent Bridge >=0.2.0,<0.3.0` 的依赖，由[官方仓](https://github.com/WeiBeta/HexaHarbor-Agent-Bridge)提供。首验锚为 **0.2.0**。0.2.1 仅有既有发行及本机四路核收记录，采用方仍核实际宿主，并按下游多槽现场条件执行[白天真单](SMOKE.md)。桌面专用工具链可长期采用 Standalone，永久豁免该门槛。

L3 重型轻配按任务裁剪职责和检验，无须设置多槽 DM。L4 超重型才参考分槽负责、开波定岗、本地限轮处理、主控统一集成。[治理](GOVERNANCE.md)、[运行合同](RUNTIME.md)、[检验器](VALIDATORS.md)和[冒烟门槛](SMOKE.md)分别说明四部分。模块是随包文档，无技能安装或常驻进程。
