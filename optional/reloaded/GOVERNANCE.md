# Reloaded governance / Reloaded 治理

## Responsibility and delegation / 职责与放权

In L3, one engineering controller may coordinate the work directly. Add a PM or an intermediate coordinator only where someone actually owns a queue or a set of work packages. Keep the original direct parent for active receipts.

In L4, bind each slot to its own domain manager (DM), physical worktree, write set, budget and receiving path. One reference topology has seven standing seats: one engineering controller (MG), four DMs and two PMs. Each PM dispatches work and receives actual results on the channels assigned to that role. The MG makes engineering decisions on integration. Bind the actual roster and channels at wave start. Retire the standing `Asst` relay role. For each formal independent review, use one reviewer outside implementation on the authorized route. Send fixes back to that reviewer for follow-up.

The DM handles authorized slicing, same-ticket corrections, local checks and resubmission within the existing budget. A typical local window is three to five revisions **counted within the original `k/8`**, including any applicable stricter cap. Record the original slice ID, frozen candidate and cumulative count. First delivery, local corrections before a return and identical retransmission do not consume a revision. Changing people, models, work IDs or restoring a service does not reset the slice budget. Keep separate receipt and recovery budgets. At the cap or on failed convergence, mark the affected slot `HELD`, save the stopped scope, actual effects and a named handoff, and let independent slots continue under their contracts. The controller makes the full engineering decision on cross-domain conflicts, reassignment, integration and release. Transport acknowledgement does not prove acceptance.

L3 保留一位主控，可按需增设协调，无须套多槽 DM。L4 按波冻结岗位，可参考七席：一名工程主控（MG）、四名槽级 DM、两名 PM。两名 PM 分通道负责派发与实收，集成工程裁决归 MG。开波绑定实际职责、工位、写集和收件通道，裁撤常驻传话 `Asst`。每项正式独审由一位实现外审查者沿获准通道承担，修后交原审复核。在途回原直接父。

DM 自处的 3–5 轮算在原切片 `k/8` 内，更严从严。换人、换模、拆票、服务恢复均不重置。首交、本地纠偏和原样重交不另计，实质退修后再交约定验收才计轮。接收预算与服务恢复预算分设。到限或不收敛将单槽记为 `HELD`，保留候选、实际副作用、累计预算和具名断点。独立槽在原合同内继续。跨域、改道、整体验收与发布由主控决断。

Keep external filter stops local to the affected slice. Preserve the original receiving parent and acknowledgement, and use the [three-case reception contract](../../skills/forge-pm-management/references/reception.md#外部过滤中止) to decide whether an already authorized, evidence-backed review retry is available. Keep the cold archive out of forwarded summaries. Two consecutive stops on a standing seat isolate that seat for an individually approved replacement.

外部过滤中止只影响相关切片，保留原父收件及单次签收。按[接收合同三层条件](../../skills/forge-pm-management/references/reception.md#外部过滤中止)判定原授权内的复审资格，冷档不回灌。常驻席连续两次中止时隔离该席并提请单席冷替。

## Physical stop lines / 三条物理红线

1. **Required foundation fails.** Stop dependent work when the tool, known input, isolation, required review or acceptance gate cannot run. Record the failure and continue independently authorized work.
2. **Protection or blast radius fails.** Stop before crossing the physical write set or touching protected bytes, credentials, customer state, production, external publication or irreversible changes without their own authority. Unclear physical ownership, unknown side effects and missing required independent recovery copies stop the affected operation. Preserve the observed state and evidence.
3. **Authority, ruling or freeze requires action.** Stop the affected work and hand off the concrete decision to its named owner when authorization, a mandatory human action or a freeze prevents progress. Preserve the last accepted checkpoint and the original receipt chain.

1. 底座失效时停依赖项，记录证据与仍可独立推进的范围。
2. 保护对象或物理写集越界时停受影响操作。根归属不明、未知副作用、缺必要保全，以及客户实写、凭据、生产、外发和不可逆操作缺相应授权，均不可继续。
3. 缺权威裁决、需人操作或遇冻结时停相关项，具名交接实际动作、原接收链及恢复入口。

## Freeze and integration / 冻结与集成

For an ordinary business wave, freeze the governance documents, dispatch and validation tools, accepted versions and their directory boundaries at start. Put changes to those rules or tools in a separately authorized isolated maintenance window. If a defect blocks the wave, stop dependent work, record the exact impact, and keep old tickets on their frozen contracts. An accepted tool or rule change applies after its own review and an explicit adoption decision. Do not use a live wave as a moving test fixture.

Open an integration window for one physical writer. Use the accepted candidate, current before-state and independent evidence. Any out-of-scope diff, conflicting writer or missing evidence stops that candidate. The controller receives the slot's signed frozen evidence and checks composition. Local implementation and rechecks stay with their responsible slot unless an authorized scope change is recorded.

常规业务波在开批时固定治理文本、派工与验证工具目录及适用版本。规则与工具另开获准的隔离维护窗。发现硬阻断时保留旧合同，依赖项停在可恢复点，已获准的新版本另行核收采用。集成只授权一位物理写者，按当时前像和受审候选核实。主控看槽级冻结交件与整合结果，局部补读和复验由责任槽完成。
