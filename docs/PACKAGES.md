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

This bundle includes ten core skills and the [optional controller handoff skill](../optional/forge-controller-handoff/SKILL.md) with its [project binding template](../optional/forge-controller-handoff/binding.md). From 1.1.0, the offline verifier also checks the original UTF-8 bytes of both root entries. The supplied project charter is limited to 2,500 bytes and the public repository root to 31,000 bytes. Apply stricter local limits where specified. The verifier retains the historical inventory rules for older bundles. See the [release metadata](../release.json) for the product version and public revision. For a historical rebuild, use the tool shipped with that release.

本公共源码包收录十项核心技能及[可选主控交接技能](../optional/forge-controller-handoff/SKILL.md)与[项目绑定模板](../optional/forge-controller-handoff/binding.md)。离线验证工具从 1.1.0 起核两个根入口的 UTF-8 原字节，随包范本限 2,500 B，公开仓根限 31,000 B，项目更严从严。旧包按历史清单规则核验。产品版本和公版修订号见[发行元数据](../release.json)。重建历史包时使用该版随附的工具。

The schema 1 verifier checks the exact `optional/` inventory for the product version. Before 0.5.3 it is empty, from 0.5.3 through 1.1.x it contains the three controller handoff files, and from 1.2.0 it contains those files plus the five [Reloaded documents](../optional/reloaded/README.md). This is the source bundle inventory. For a Standalone installation, select only the skills and support files you need. The offline verifier needs no Bridge dependency.

schema 1 精确核 `optional/`。0.5.3 前为空，0.5.3 至 1.1.x 只含交接三件，1.2.0 起另含 [Reloaded 五份文档](../optional/reloaded/README.md)。这是源码发行范围。Standalone 可按需裁剪安装，离线核包无需 Bridge。

Version 1.2.1 keeps the same manifest schema and optional file set. The source package records the downstream multi-slot [daytime gate](../optional/reloaded/SMOKE.md) as `NotRun`. Standalone installations remain exempt.

1.2.1 保持清单 schema 与可选文件集。源包的[下游多槽白天真单](../optional/reloaded/SMOKE.md)记 `NotRun`，Standalone 安装永久豁免。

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
