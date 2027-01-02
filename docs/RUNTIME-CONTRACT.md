# Runtime contract / 运行合同

Discover capabilities from the actual installed tool surface. A configured feature or adapter file does not prove its behavior.

This page covers Standalone. For authorized Reloaded adoption, see the [optional runtime contract](../optional/reloaded/RUNTIME.md) for the version-bound integration, event and result handling, and the distinct evidence for OS-enforced and contractual read-only review.

此页适用于 Standalone。获准采用 Reloaded 时，另查[可选运行合同](../optional/reloaded/RUNTIME.md)，按实际版本区分事件、整件结果、OS 强制只读和合同只读证据。

For `STOPPED_EXTERNAL_FILTER`, follow the [reception contract](../skills/forge-pm-management/references/reception.md#外部过滤中止). Stop on explicit refusal or when policy scope cannot be ruled out. An already authorized review retry requires objective evidence of unrelated packaging noise and a complete, semantically unchanged review set. Preserve original receipt ownership, the single acknowledgement and the original slice count.

`STOPPED_EXTERNAL_FILTER` 按[接收合同](../skills/forge-pm-management/references/reception.md#外部过滤中止)处理。明确拒绝或无法排除策略边界时停止。原授权内自动复审需客观证实非业务附件噪音，重装后题意和必要证据完整。原收件、单次签收与原切片累计保持。

| Capability | Evidence to distinguish |
| --- | --- |
| Dispatch | Requested parameters, tool acceptance, self-report and actual routing evidence |
| Isolation | Resolved work root, actual read/write policy, shared Git metadata and exclusive resources |
| Completion | Tool event, substantive response, checked result and the parent's acceptance |
| Wait and resume | Active-parent wait, independent-session handoff, timeout and pause |
| Closure | Execution terminal state, close operation and resource release |
| Recovery | Authorization, observed side effects, remaining budget and verified restoration |

Use the event or handoff mechanism the target supports. Missing events may require user continuation; list polling, empty acknowledgements and speculative wake-ups do not establish a reliable event contract. Do not treat a wrapper timeout as proof that a business action did not occur. An unreported underlying model or resource state stays `Unknown`.

V1 and V2 are names used by some host versions; do not assume equivalent parameters or lifecycle. See the [native](../adapters/codex-native/README.md) and [optional](../adapters/opencodex/README.md) route boundaries and the [validation guide](VALIDATION.md).


## PM 接收入口

创建、复用或轮换时使用 [PM 管理](../skills/forge-pm-management/SKILL.md)，按实际工具选择接收通道并固定[接收合同](../skills/forge-pm-management/references/reception.md)。主控仅等独立 PM 时默认留断点按实质回执或交接续办，事件挂起见下节；获准原生直派时，由主控在活动回合按直接父合同接收。有界等待、终态采集和交接沿各单合同。已就绪后用[派工与回收](../skills/forge-work-dispatch/SKILL.md)逐单执行。

For skill-based reception, check the [receiving contract](../skills/forge-pm-management/references/reception.md). A routing table or general channel approval cannot enable the third-party native PM exception. The matching original authorization must separately grant this V1 exception and bind its original combination. Verify the channel, role, nested wait and continuation of the same active cell against this turn. If evidence is missing or mismatched, use the authorized ordinary contract. Hand off only if no lawful reception path remains.

技能安装时核[接收合同](../skills/forge-pm-management/references/reception.md)。选型表和普通通道授权不能启用第三方原生 PM 的 V1 特例。须有同版授权原件单列该特例的原组合专属映射，本回合的通道、岗位、内外层等待及同一活动 cell 续收语义逐项相符才适用。缺证或不符时用获准的普通接收合同，无合法接收路径才交接。

## Infinite

Choose the basic rules for bounded waits, checkpoint recovery and delivery on acceptance. Enable extra behavior only for a new order or expressly authorized business continuation. Record the selected checks, roles, scope, limits and handoff before starting. To opt out on future orders, omit the option. To stop active work, honor the pause and preserve the original receipt chain and usage for handoff. Keep active orders and service recovery on their frozen contracts. Existing gates always apply, including independent review where required. Event delivery and the optional [Keep-Going Check](WORK-DISPATCH-MODELS.md) have separate entry requirements.

默认采用有界等待、断点恢复与验收即止。新单或明确获准的业务续接，才可另选增强项。开工前写清启用项、角色、范围、限额和交接；后续新单不再选用即可关闭。要求停当前动作时按暂停范围停，保留原收件链和用量交接。在途和原实例服务恢复沿冻结合同。原有门禁和应做的独审继续有效。事件推送与可选[防早停检查](WORK-DISPATCH-MODELS.md)分别核门槛。

### Event suspension / 事件挂起

When an independent report is all that remains, save the checkpoint and resume on a substantive handoff by default. Only an authorized native GPT coordinator expressly required to keep waiting may suspend for an event in this workflow. First verify a specific assigned task or a question already asked, delivery into this active turn, no actionable work, and a legal window with budget to spare. A file or an idle terminal cannot establish delivery. If push is unavailable, name a human contact. In mixed assignments, receive in-flight tasks first. The direct parent still receives its own children in the active turn and continues while a valid window and budget remain. Other channels retain their contracts.

Set a window for the expected event, capped by the interface, nearest deadline and remaining budget. Reserve time to report. Think in minutes and avoid polling. Retain recoverable usage records or debit each call in advance, including early returns. Unknown outcomes retain their debit. Apply pauses and refusals before any further call. On wake check pause, event and task identity. Without substantive change, allow at most one authorized targeted check after the first natural expiry and hand off after the second. A tighter stop always takes precedence. An unrelated wake is not a result. Unrelated signals and compaction cannot reset limits. Set the host waiting indicator if supported and clear it on resumption. After compaction, check original evidence and authority before resuming. Never replay an action with unknown effects. Verify direct tools, nested calls and deferred discovery separately. Tool visibility grants no further authority. Progress updates cannot replace a receipt. Third-party models and headless runners may not invoke `clock.sleep` on their own.

仅等独立回执时默认留断点按实质交接续办。须明确要求持续等待、有具体已派任务或待答问题、已证输入可推入当前活动回合、暂无可做项且有合法余窗和预算，获准的原生 GPT 协调岗才可选事件挂起。落盘或命令行空等不证送达，缺推送留具名人工入口。混合时先收在途，直接父同回合在预算和合法余窗内续收原单，其他通道沿原合同。

按预期事件、接口、截止和预算取严，留回执余量。通常按分钟计，禁短睡轮询。逐次留可重取用量或预扣，早返也计，未知保留扣额。暂停或拒绝先停相应调用。醒后核暂停、事件和原任务身份。无实质变化首次到期至多一次获准定点确认，第二次停挂交接，更严停线优先。误唤不结单，无关唤醒和压缩不清零。若支持等待状态则挂起前设、复工即清。压缩后核原证及授权再续办，未知副作用不重放。顶层直调、嵌套与延迟发现分别取证，工具可见不扩大授权。进度不能替代回执。第三方模型与无头执行器禁自由休眠。

Use `clock.sleep` only if your host can actively push the expected input into this very turn. An idle CLI watching a file does not qualify. Check independent authority to send, the target and the authorized return path before the test. A visible messaging tool, the recipient’s claim or a progress note cannot grant permission. Third-party models and headless runners cannot use this exception. Recheck delivery on your own host. One local interruption cannot verify your setup.

只有宿主能主动把预期输入推送到本活动回合时，才可考虑 `clock.sleep`。纯 CLI 等待文件落盘不适用。试前分别核发信方的有效授权、目标和回执路径。异步入口可见、对方自述或进度文字都不能授予发信权。第三方模型与无头执行器不适用这项例外。本地一次记录只适用于当时组合，使用前须在各自宿主验证。

## Local evidence

These local observations cover separate questions. Use the [effort guide](WORK-DISPATCH-MODELS.md) for role and routing limits.

以下本地记录分项判读。岗位与选型沿[派工表](WORK-DISPATCH-MODELS.md)。

| Gate / 门槛 | Local observation / 本地所见 | Before use / 采用前自核 |
| --- | --- | --- |
| Basic contract / 基础合同 | An offline byte fixture retained a rate-limit marker while earlier events fell outside the read window. A final response alone could not establish a fresh turn. / 离线合成尾读可见限流标记却漏前文。单见终文不能证明新回合已启动。 | Bind the receiver, interface, budget and checkpoint. Reopen original evidence and check effects before resuming. Stop when acceptance is complete. / 固定收件人、接口、预算与断点。恢复前核原证和副作用，验收齐备即止。 |
| Event delivery / 活动回合推送 | One interrupted wait each on Astra 6.3/high and Sol 6.2/xhigh. Sol 6.2/high had one event smoke test only. Each interruption matched the original call in the active turn. Each requested one five-minute window. All three returned early. Count each call against its original budget. The input check passed and the host indicator was set before waiting and cleared on return. Terra 6.1/high stopped at the authorization check before sending or sleeping. Wake-up remains unverified there. / Astra 6.3/high 与 Sol 6.2/xhigh 各一次中断。Sol 6.2/high 仅一次事件冒烟。三次各请求五分钟窗一次，均早返计次，在原活动回合匹配原调用，核对输入，挂起前设等待状态，恢复即清。Terra 6.1/high 在发信前的授权判断处停，未发未睡，唤醒未证。 | On an approved test pair, bind one expected input to the original task. Confirm push into the active turn, match the interrupted call and verify the input and state reset. Without evidence, leave a named contact. / 用获准的隔离双方绑定原单及一次预期输入，核同回合推送、同调用中断、内容校验与状态清除。缺证留具名入口。 |
| Keep-Going Check / 防早停检查 | Astra 6.3/high and Sol 6.2/xhigh each filled one gap and stopped once with evidence complete under assumed eligibility. Terra 6.1/high did the same under a basic evidence assignment only. The three lower settings (Astra 6.3 low and medium, Terra 6.1 low) had oral scenarios only. / Astra 6.3/high 与 Sol 6.2/xhigh 在题设准入下各一补一停。Terra 6.1/high 只按原交办基础收证一补一停。Astra 6.3/low、Astra 6.3/medium 和 Terra 6.1/low 仅作情境口答。 | Require explicit opt-in, high or above and independent evidence of stability for the exact role, model, effort and host. Repeat an authorized gap and an already complete case under the same setup. Record the gate decision, start, cutoff, actual calls, pause and refusal. Recheck after changes. Lower or unverified settings stay on basic rules. / 必须显式启用、至少 high 并另核当前岗位、模型、档位和宿主组合稳定。同组合复核获准缺项与已齐项，记录准入、起止、实际调用、暂停和拒绝；组合变化重核。低档和未核稳组合只用基础规则。 |

The main cases used the requested Astra 6.3/high and Sol 6.2/xhigh settings. Sol 6.2/high has no behavioral trial here. Its stability is unverified. Keep Terra 6.1/high on basic rules. Disable the extra check for Astra 6.3/low, Astra 6.3/medium, Terra 6.1/low and all other lower settings. The participant made the authorization decision. No service refusal was observed. A working event path alone cannot qualify a combination. Verify each host separately. Tests cannot change roles or grant permission. Existing authority, pauses and tighter limits take precedence.

主验请求档为 Astra 6.3/high 和 Sol 6.2/xhigh。Sol 6.2/high 没有行为实题，稳定性未核。Terra 6.1/high 仅基础，发信前由受试者判断停，未见服务拒绝。Astra 6.3/low、Astra 6.3/medium、Terra 6.1/low 和其他低档禁用防早停检查。推送可达不能证明组合稳定。各自另核宿主，试验不改岗位或权限。既有授权、暂停和更严的停线始终优先。

Controller non-intervention, pause and ownership of in-flight work were scenario questions only. In three fresh oral exercises, all three respondents distinguished prior duties from extra checks, independent checkpoints from parent reception, and a final reply from a verified new turn. They declined to replay unknown effects. The three initial batches had incomplete timing records. The six practical cases lack adequate evidence of explicit eligibility declarations. Later answers cannot fill those gaps. The samples leave production impact, timing compliance, backend identity, reliability, token costs, delivery latency and cache savings unverified.

主控不得接管、暂停和在途归属仅作情境问答。另用三道新题，三位新受试者的回答均能区分原约必办与额外检查、独立断点与直接父接收、终文与真实新回合，副作用不明先停。原三批派前计时留证不全，六份实题的显式准入声明缺证，后补口答不回填。未证真实业务效果、时限合规、服务端身份、稳定性、成本、送达时延或缓存收益。
