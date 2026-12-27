# Public source bundle / 公共源码包

Use Python 3.10 or later and the [standalone tool](../scripts/public_package.py). It requires no Git history, account, credentials, private tree or network. Run it in a clean release tree; a root Git metadata entry is ignored without traversing it. Other extra files, empty directories, symlinks and reparse points are rejected.

From the unpacked source root, verify the directory and rebuild a ZIP in its parent:

```bash
python scripts/public_package.py verify .
python scripts/public_package.py build . ../skill-forge-public.zip
python scripts/public_package.py verify ../skill-forge-public.zip
```

For an original Release ZIP, optionally pass `--zip-sha256` or `--tree-sha256` with the expected digest from a trusted release channel. The Git provider's automatically produced source archive is not the canonical ZIP. The public manifest lists each payload file's path, size and SHA-256. Its tree digest binds that exact inventory; the ZIP uses a fixed member order, timestamp and permissions. Different DEFLATE encoders may produce different ZIP bytes from the same source files. Compare the tree digest for a rebuild and the published ZIP digest for the original download. The manifest excludes itself from the inventory. A modified manifest and payload are not independently authenticated without a trusted digest or another trusted distribution mechanism.

The release identity is product version plus public revision. The bundle contains one public source tree, its public manifest, AGPL and upstream MIT text, and no customer payload. The standalone tool verifies bytes; it does not deploy files, change host settings, or certify skill behavior.

This bundle includes ten core skills and the [optional controller handoff skill](../optional/forge-controller-handoff/SKILL.md) with its [project binding template](../optional/forge-controller-handoff/binding.md). The standalone verifier checks the complete inventory shared by 1.0.0 and 0.5.3 and retains the historical ten-core inventory for 0.5.0–0.5.2 and the nine-core inventory for 0.3.4, 0.3.5 and 0.4.0. See the [release metadata](../release.json) for the product version and public revision. For a historical rebuild, use the tool shipped with that release.

本公共源码包收录十项核心技能及[可选主控交接技能](../optional/forge-controller-handoff/SKILL.md)与[项目绑定模板](../optional/forge-controller-handoff/binding.md)。独立验证工具核 1.0.0 与 0.5.3 共用的完整清单，沿用 0.5.0–0.5.2 的十项核心清单及 0.3.4、0.3.5、0.4.0 的九项清单。产品版本和公版修订号见[发行元数据](../release.json)。重建历史包时使用该版随附的工具。

## Installation

In a test copy, install each selected directory with all its references under `.agents/skills/`, for example `.agents/skills/forge-work-goal/SKILL.md`. With unchanged links, include `forge-work-dispatch` for work goal and `forge-pm-management` for dispatch. This does not require a PM role. If an existing project contract replaces a dependency, retarget and check each affected reference. Keep [model selection](WORK-DISPATCH-MODELS.md) separate.

Preserve the four support files below relative to `.agents/`. For example, the bundle’s `LICENSE` goes to `.agents/LICENSE`. For a different layout, remap the links through the attribution and upstream pages. Preserve local files and customizations. Resolve collisions in isolation and verify all installed links after full or partial updates.

- [LICENSE](../LICENSE) — AGPL-3.0-only
- [third_party/mattpocock/LICENSE.txt](../third_party/mattpocock/LICENSE.txt) — MIT
- [docs/UPSTREAM.md](UPSTREAM.md) — attribution / 归属
- [provenance/upstream.json](../provenance/upstream.json) — source record / 来源记录

在测试副本中将所选技能整个目录连同参考资料放到 `.agents/skills/`，例如 `.agents/skills/forge-work-goal/SKILL.md`。保留原链接时，工作目标须带 `forge-work-dispatch`，派工须带 `forge-pm-management`，无须增设 PM。项目已有对应合同时可改指本地入口，逐项核对引用。[模型选型](WORK-DISPATCH-MODELS.md)独立于技能。

以上四份支持文件按原相对路径放在 `.agents/` 下，例如包内 `LICENSE` 放到 `.agents/LICENSE`。布局不同时，沿归属页和上游说明重定向引用。保留项目原件及定制，同名冲突先隔离核对。完整或增量更新后均从安装位置逐项核链接。

解压后可独立重建。跨压缩器重建核对文件树摘要；核实原版下载时，比对可信发行渠道公布的 ZIP 摘要。
