# Engineering structure / 工程结构

Use three layers: a short project charter, role-specific guidance, and records tied to the work. Start with [one bounded task](../examples/task.md); add roles and coordination only when work can be isolated.

**Standalone** supports L1/L2 and remains the long-term path for toolchains for desktop applications, with zero Bridge installation, runtime or test dependency. The [optional Reloaded guide](../optional/reloaded/README.md) adds L3/L4 adoption contracts. Its dependency is `HexaHarbor Agent Bridge >=0.2.0,<0.3.0`, with 0.2.0 as the initial validated baseline. The documents need no skill registration.

**Standalone** 可独立用于 L1/L2，也是桌面专用工具链的长期路线，安装、运行、测试均零 Bridge 依赖。[可选 Reloaded 文档](../optional/reloaded/README.md)提供 L3/L4 合同，仅其采用需要 `HexaHarbor Agent Bridge >=0.2.0,<0.3.0`，首验基线是 0.2.0。无需注册额外技能。

| Layer | Responsibility | Entry |
| --- | --- | --- |
| Governance | Project scope, authority, roles and one integration owner | [Project charter](../templates/project/AGENTS.md) |
| Skills | Ten reusable skills. The controller defines the milestone. PM management sets the receiving contract for dispatch. | [Work goal](../skills/forge-work-goal/SKILL.md) · [PM management](../skills/forge-pm-management/SKILL.md) · [Work dispatch](../skills/forge-work-dispatch/SKILL.md) |
| Adapters | Version-sensitive host capabilities and example configuration | [Native Codex](../adapters/codex-native/README.md), [optional OpenCodex](../adapters/opencodex/README.md) |
| Evidence | Fixed inputs, candidate identity, results, handoff and recovery | [Management protocol](../templates/project/docs/MANAGEMENT.md), [recovery](DEPLOYMENT-RECOVERY.md) |

The controller owns scope, integration and acceptance. A PM can coordinate independent work and return substantive results. Give the executor a whole work package: implementation, focused checks, and evidence. Split it only for a real conflict, permission boundary, or need for independently useful work or review. Formal independent review comes from someone who did not implement the candidate. Check the task instance, worktree and shared resources separately.

Continue authorized, isolated work and stop only the affected action when a boundary fails. Keep sign-off and records with the responsible roles. The workflow can run with local tools and no particular host. The [guide for engineering leads](AUTONOMOUS-GOVERNANCE.md) explains how to adapt review and physical checks.

已授权且隔离的工作继续推进，遇到停线条件只停受影响的动作。签收和持久记录归实际责任岗。基础流程不依赖指定宿主。

先读[快速开始](QUICKSTART.md)，按项目规模裁剪职责。能力合同和[权限说明](PERMISSIONS.md)约束配置示例的使用范围；[验收指南](VALIDATION.md)说明静态与实测的区别。
