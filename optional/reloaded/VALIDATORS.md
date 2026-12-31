# Stateless physical checks / 无状态物理检验

Reuse the actual project's read-only tooling and bind each invocation to the candidate, permitted paths and evidence root. All four checks use **exit 0** for a proved pass and **exit 2** for a proved rejection, with one compact JSON object. Record the check name, candidate identity, observed evidence and findings. Any other exit, malformed or missing receipt, missing evidence or uncertain results block the corresponding acceptance step. Preserve first failures and classify preparation separately from business execution.

| Check | Inputs and observations | Required negative calibration |
| --- | --- | --- |
| Diff and protected items | Exact before-state, candidate, allowed paths, original bytes and declared absences. Enumerate differences, verify identities before comparing, and confirm all protected entries after the check. | A protected change, missing before-state, a path outside the set or a previously absent entry appearing. |
| Offline compile and test | Explicit target runtime, selected names, isolated temporary root, and actual loaded paths. Compare known stable positives and the smallest targeted negative; keep selection, execution and outcome separate. | A bad fixture, invalid test selection or the wrong runtime or loaded source. |
| Single-writer integration | Exclusive integration window and owner, frozen commit and target before-state, precise approved difference, and the actual composition result. | An active conflicting writer, wrong base/candidate or protected scope mismatch. |
| Review tree observation | An external manifest of all resolved paths and per-file SHA-256 before and after the review. Check missing, added, changed and unsafe paths. | A changed file, a newly created file, a removed file or an unapproved link/alias. |

Keep sample writes in a disposable physical root. Before the first write, resolve and validate every input, output and protected target, including the last item, and reject overlap or a shared location. Leave controls and evidence outside the observed tree. Matching paths and digests establish equality at the two observation times only. Verify process permissions and host behavior separately. Retain a small report and release temporary samples on confirmed exit.

## 中文

四类检验分别覆盖差异和保护项、离线编测与负校准、单工集成、只读目录全树前后对照。退出 0 表示实证通过，2 表示明确拒收，均交紧凑 JSON。异常退出、缺证、错型或不可判定按阻断处理。先核全表物理归属，准备失败与业务首败分开。两时点路径及摘要一致只证明观测时点零差异，不能代替过程权限和宿主行为取证。
