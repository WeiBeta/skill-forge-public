# Validation / 验收

Verify the smallest evidence that answers the question. The [public package tool](PACKAGES.md) checks file and ZIP integrity. It cannot establish host compatibility, successful routing, lack of idle requests, actual speedup, correctness of advice, or recoverability.

| Check | What to record | Public release boundary |
| --- | --- | --- |
| Package | Manifest, original asset digest and rebuilt tree digest | Static; inspect the Release digest for your artifact |
| Discovery and load | Harness version, actual path, presence and load result | NotRun |
| Native lifecycle | Effective tool schema, authorized reversible task, wait and close evidence | NotRun |
| Optional third-party route | Version, protocol, actual routing evidence, timeout and close | NotRun |
| Business behavior and recovery | Expected result, actual result, failure evidence and restoration check | NotRun |

A sample that proves one combination does not prove another. Keep `NotRun` for work never executed and `Unknown` for an outcome without evidence. Record failed attempts separately, even if a later candidate passes.

Reloaded documents describe the dependency's 0.2.0 release evidence. Source package verification here is offline. Before adopting Reloaded for unattended overnight work, apply the [stateless checks](../optional/reloaded/VALIDATORS.md) and [real daytime trial](../optional/reloaded/SMOKE.md) to your own authorized host and routes. This bundle has not run that trial for you.

Reloaded 运行条款以依赖产品 0.2.0 既有发行实证为锚。此包离线验源码与清单。无人过夜前在获准现场做[无状态检验](../optional/reloaded/VALIDATORS.md)和[白天真单](../optional/reloaded/SMOKE.md)，本次文档发行未执行该试验。

## Physical checks / 实物检验

Bind evidence to the actual candidate. Where applicable, check changes and protected entries, isolated builds and tests with a negative control, single-writer integration, and changes to a tree designated read-only. Stateless checks return compact JSON with exit 0 for success and 2 for an explicit rejection. An exception or missing evidence cannot pass. The package utility keeps its own exit contract. A size warning does not replace a write-scope decision or a substantive receipt.

按实际候选核差异与保护、隔离编测与反例、单工集成和只读树差异。无状态检验以紧凑 JSON 交付，退出 0 为通过，2 为明确拒收，异常或缺证不可放行。包工具沿自身退出合同。体积提醒不代替写集判断及实质签收。

Before leaving major governance or infrastructure changes to run unattended overnight, schedule a 30-minute daytime smoke test on the real target environment and authorized workflow. Record outcomes and gaps. This release does not report a run of that smoke test.

重大治理或底座进入无人过夜前，白天在真实环境沿获准链路做三十分钟冒烟。本版未运行该冒烟。
