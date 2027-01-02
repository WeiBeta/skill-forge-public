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

Reloaded uses 0.2.0 as the initial evidence baseline. The existing 0.2.1 release and local four-route acceptance record give narrower evidence. Apply the [stateless checks](../optional/reloaded/VALIDATORS.md) on the adopter's authorized routes. The source bundle records the downstream trial as `NotRun`.

Reloaded 以依赖产品 0.2.0 为首验基线。0.2.1 仅注记既有发行和本机四路核收。采用方沿本地授权做[无状态检验](../optional/reloaded/VALIDATORS.md)，源码发行的下游真单记 `NotRun`。

## Physical checks / 实物检验

Bind evidence to the actual candidate. Where applicable, check changes and protected entries, isolated builds and tests with a negative control, single-writer integration, and changes to a tree designated read-only. Stateless checks return compact JSON with exit 0 for success and 2 for an explicit rejection. An exception or missing evidence cannot pass. The package utility keeps its own exit contract. A size warning does not replace a write-scope decision or a substantive receipt.

按实际候选核差异与保护、隔离编测与反例、单工集成和只读树差异。无状态检验以紧凑 JSON 交付，退出 0 为通过，2 为明确拒收，异常或缺证不可放行。包工具沿自身退出合同。体积提醒不代替写集判断及实质签收。

The adopter runs [one real 30-minute daytime trial](../optional/reloaded/SMOKE.md) only before the first unattended overnight use of a downstream Reloaded multi-slot environment, or when a material host, lane or write-permission change invalidates previous evidence. Record outcomes and gaps. Standalone, including toolchains for desktop applications, is permanently exempt.

仅下游 Reloaded 多槽现场首次无人过夜前，或宿主、车道、写权限重大变更使旧证失效时，由采用方沿获准真实链路做[一次 30 分钟白天真单](../optional/reloaded/SMOKE.md)，保留实测和缺口。Standalone（含桌面专用工具链）永久豁免。
