# Deploy and recover / 部署与恢复

Bind the exact target instance, allowed paths, package identity, expected current state and acceptable rollback before touching a target. Cloning or building a package does not deploy it.

**Self-checks.** Use disposable samples physically separate from live and recovery roots. Before calling any writer, check its entire resolved batch read-only, including directories, outputs, temporary files, swaps and rollback paths. Reject all writes on escapes, alias conflicts, reparse points, unsafe hard links or uncertain identity. Recheck and use only that batch. Afterwards confirm live bytes and absences are unchanged. If a live write preceded backup, stop, preserve the known baseline and current state, and report gaps. No patching, reruns or invented intent. Verify ownership and authority before recovery.

**自检。** 只用与现场和恢复根物理隔离的一次性样本。调用写逻辑前只读核清整批解析结果，含目录、输出、临时文件、交换与回退路径。越界、别名冲突、重解析点、不安全硬链接或身份不明均整批不写。写前复核且只用该批结果，结束后核现场字节与缺席项不变。保全前误写立即停止，保留基线与现状并报告缺口。不得回填、重跑或补造意图，恢复前另核归属与现行授权。

| Record | Preserve |
| --- | --- |
| Before | Actual target bytes or explicit absence for each allowed path, source identity, authorized scope and drift |
| Candidate | Input release and file SHA-256, exact add/change/remove operations, validation and known gaps |
| After | Observed bytes, applied/failed/unknown operations, validation and any follow-up needed |
| Before rollback | Current target and intervening changes; record the new authorization and restore scope |

Check drift against the fixed expectation and retain unexplained changes. Never overwrite a changed instance on the strength of a matching filename. Keep originals, failure evidence and recovery materials separate from the source repository; restrict access according to their contents. Backups and their hashes prove possession, not recoverability.

If comparison confirms there is nothing to write, record the instance and reason in one line. Preserve recovery copies for every actual write, including a partially applied operation.

Apply only approved changes. Verify actual target paths and raw bytes afterwards. Track file placement, host discovery, load, use, business acceptance and recovery rehearsal separately. A failed or interrupted operation may have side effects; observe them before retrying. For rollback, restore only the bound difference and verify the resulting target, preserving intervening changes outside that scope.

回滚范围、保留条件和删除权限分别决定。样例不授予操作权限，也不宣称恢复已经演练。升级决策见[升级指南](UPGRADE.md)。
