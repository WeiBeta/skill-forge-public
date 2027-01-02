# Reloaded runtime contract / Reloaded 运行合同

Use `HexaHarbor Agent Bridge >=0.2.0,<0.3.0` only for an authorized optional adoption. The initial baseline is the **0.2.0** product's published source, release checks and controlled trials. For **0.2.1**, the existing release and local acceptance record cover four loaded routes in that installation. Full workload behavior across routes, unattended operation and recovery still need their own evidence. Check the installed package version, imported version and artifact digest. `serverInfo.version` can be empty. Observe the actual downstream host, authorization and lane.

| Capability | Contract and evidence boundary |
| --- | --- |
| Home and SQLite | Provision disjoint `AGENT_BRIDGE_HOME` and `CODEX_HOME`. For the controlled MXC write route, verify `CODEX_HOME` and `CODEX_SQLITE_HOME` both resolve to the dedicated Codex root. Check whether old `deny` rules reject `CODEX_SQLITE_HOME` before adopting. Separating personal and project storage does not isolate concurrent writers to the same database. In the published four-process synthetic contention trial, the shared database had 36/48 busy attempts versus 0/48 with separate databases. That does not estimate contention under real Codex traffic. For strong isolation, separate both Home and database by slot or serialize writes in the dispatcher. |
| Cold launch and Store identity | For the supported Windows Store path, `codex_windows_store=true` selects validation of the registered executable and signer. Verify the actual binding on the host. On upgrade, cool down and reload safely, and bind a new launch before use. Do not replace an in-flight instance or use a previous identity after the check fails. |
| Write root and thread ownership | Use an exact approved physical working directory and the same instance, thread and launch mode on an authorized continuation. Reject nested, out-of-set or cross-slot reuse. Record requested sandbox and independently observed permissions separately. |
| Codex forced read-only | Request top-level `readonly=true` on the supported route. Stop on refusal or missing enforcement capability. An unavailable automatic worktree snapshot (`files_changed_state=unavailable`) is expected on this path. The observation describes the snapshot, not the OS policy result. Preserve separate evidence for sandbox binding and any required host observations. |
| Gemini/AGY contractual read-only | The protocol rejects `readonly=true`. Only a newly authorized contractual review can use explicit `readonly=false`. Use a disposable frozen copy without `.git`, an empty allowed write set inside and outside, and complete host snapshots before and after, with a per-file SHA-256 and path set. Worker-reported zero files is only corroboration. Equal host snapshots show endpoint equality, and say nothing about transient writes, network access or other off-tree effects. Never use this route if the order requires OS-enforced read-only. |
| Event wait | `wait_next_event` takes 1–300 seconds. `exclude_task_ids` filters only that call. It does not reserve, acknowledge or atomically claim a ticket across processes. The unique direct parent records claims, uses the original budget and keeps the total deadline. Check actual host call headroom before long waits. Example ceilings are `tool_timeout_sec=600` for the caller where available and `stall_timeout_sec=1200` for silence on the worker. Keep these distinct from total task time and count early returns against the original contract. |
| Long results | `result_complete=true` alone does not show that the caller has the whole result. Bind the same ticket, `result_bytes` and `result_sha256`, follow `get_result` cursors to `has_more=false`, reassemble once, and check the full UTF-8 bytes and hash before acknowledging. Missing pages, inconsistent identity or an absent legacy digest do not prove a complete artifact. Results and receipts are local plaintext with retention limits. Protect and independently preserve important results promptly. |

### Five conditions for a 429 recovery decision / 429 仅资格判断

1. Structured upstream evidence identifies a transient 429, rather than an authorization refusal or an unknown failure.
2. The failed outcome was durably settled, and the original worker has exited.
3. The result is empty, and a separate complete audit confirms no activity or side effect.
4. Original instance, effective native thread, work area, model and permissions still match and are eligible for continuation. If an MXC launch created no usable native thread, stop and give the evidence to the controller.
5. An external authorized ledger precharges the attempt and binds a **new controlled request UUID** to the original ticket. Cooldown and the original remaining deadline allow the action. Use the original UUID only for idempotent retrieval of the old ticket.

All five are required. Missing, duplicate, wrong-type or contradictory receipt fields keep the case ineligible. Eligibility supplies evidence for a separately authorized decision and never launches or approves a retry.

## 中文要点

- 版本核包元数据、导入版本和制品摘要，`serverInfo.version` 可为空。首验锚 0.2.0。0.2.1 仅注记既有发行及本机四路实载核收，真实业务、无人过夜和恢复仍各自取证。商店版核实际登记包、签章与冷启绑定，升级不换在途。
- Bridge Home 与 Codex Home 分离。MXC 末层核 `CODEX_HOME` 与 `CODEX_SQLITE_HOME` 同指专用根，升级前先核旧 `deny`。四进程合成强制竞争共享库锁忙 36/48、分库 0/48。强隔离按槽拆 Home 与库，或串行写；该数字不代表真实任务概率。
- Codex 用 `readonly=true`，拒绝或不可用即停，工作区快照 unavailable 与 OS 权限分别取证。Gemini/AGY 只能经新合同获准使用 `readonly=false`，无 `.git` 一次性冻结副本、内外空写集、宿主前后全目录逐文件计算摘要。前后相等不能排除中途访问、瞬时写入、范围外或网络副作用。要求 OS 强制只读时不降级。
- 事件等待 1–300 秒，排除表只作用于本次。接收者负责去重台账、预扣、直接父和总截止；宿主超时、静默与总限时分设。长结果按同票结果字节数与摘要连续取页，`has_more=false` 后拼全复核再签。重要回执及时独立保全。
- 瞬时 429、失败落定且进程退出、空结果且独立审计无活动、原身份/线程/工位/模型/权限可续、外部预扣并以新 UUID 关联原票，五项齐备才具备人工裁决资格。原 UUID 只查旧单，MXC 未建有效原生线程即停报。迟到、缺证或拒绝不能触发自动重投。
