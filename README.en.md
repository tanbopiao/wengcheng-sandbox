# wengcheng-sandbox (瓮城)

[中文](README.md) | English

Confine model-generated code inside the barbican: enter the urn → verify inside the urn → release into the city. Pure Python standard library, zero dependencies.

The wengcheng ("barbican", the walled enclosure outside a Chinese city gate) lets defenders isolate and inspect whatever approaches the gate. Model-generated code gets the same treatment — nothing runs loose before it has been verified under confinement.

## Concept mapping

| Barbican element | Sandbox mechanism |
|----------|----------|
| Enter the urn | Code is written to a temp file and handed to a dedicated subprocess |
| Verify inside the urn | Resource limits (time / memory) plus optional network cutoff; any breach terminates the run |
| Release into the city | Only structured results (exit code / output / duration / termination reason) leave the urn |

## Quick start

```python
from wengcheng_sandbox import SandboxPolicy, run_snippet

r = run_snippet("print('hello')", SandboxPolicy(timeout_s=5, memory_mb=256))
print(r.ok, r.stdout, r.reason)
```

- `SandboxPolicy`: `timeout_s` time limit, `memory_mb` memory cap, `output_cap` output truncation, and `allow_network` as the network switch (network disabled by default).
- `RunResult`: `ok / exit_code / stdout / stderr / duration_s / reason`, where `reason` is one of `timeout / memory / error`.
- `to_dict()` returns a directly serializable dict, ready for upstream pipeline ledgers.

## Boundary statement

This library provides constraining isolation (resource limits + socket blocking) to catch accidental escapes and runaway loops;
it does not promise a hard security boundary against deliberately malicious code. For production-grade adversarial isolation, pair it with a container/VM-level sandbox.

## Attribution

"One sandbox per agent, restricted execution of model-generated code" is a common engineering practice among 2025–2026 agent frameworks,
visible in projects such as Vercel eve (per-agent sandbox), Replit Agent 3 (isolated containers), and Hugging Face smolagents
(built-in sandboxed execution). This repository is an independent standard-library implementation of that idea, with no affiliation to the projects above;
implementation details are defined by this repository's README and source (retrieved 2026-12-05).

## Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智 AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by YUANSHU</sub></p>
<!-- PORTAL:END -->
