# 瓮城 · 沙箱 wengcheng-sandbox

[中文](README.md) | English

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
把模型生成的代码关进瓮城：入瓮 → 瓮中验证 → 放行入城。纯 Python 标准库，零依赖。

## 道统映射

| 瓮城要素 | 沙箱机制 |
|----------|----------|
| 入瓮 | 代码写入临时文件，交独立子进程接管 |
| 瓮中验证 | 资源限额（时限/内存）＋按需断网，越界即断 |
| 放行入城 | 只有结构化产物（退出码/输出/耗时/终止原因）出瓮 |

## 快速上手

```python
from wengcheng_sandbox import SandboxPolicy, run_snippet

r = run_snippet("print('hello')", SandboxPolicy(timeout_s=5, memory_mb=256))
print(r.ok, r.stdout, r.reason)
```

- `SandboxPolicy`：`timeout_s` 时限、`memory_mb` 内存上限、`output_cap` 输出截断、`allow_network` 断网开关（默认禁网）。
- `RunResult`：`ok / exit_code / stdout / stderr / duration_s / reason`，`reason` 取值 `timeout / memory / error`。
- `to_dict()` 直接可序列化，便于上层流水线登记台账。

## 边界声明

本库提供约束性隔离（资源限额＋套接字阻断），用于拦截意外越界与失控循环；
不承诺对抗蓄意恶意代码的强安全边界。生产环境对抗级隔离请配合容器/VM 级沙箱。

## 归属声明

「每个智能体一个沙箱、受限运行模型生成代码」是 2025–2026 年智能体框架的公共工程实践，
可见于 Vercel eve（per-agent sandbox）、Replit Agent 3（隔离容器）与 Hugging Face smolagents
（内置沙箱执行）等项目。本仓库为吸收该理念的独立标准库实现，与上述项目无从属关系，
实现细节以本仓 README 与源码为准（2026-12-05 检索）。

## 测试

```bash
python -m unittest discover -s tests -v
```

## 许可

MIT

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is wengcheng-sandbox?**
瓮城 · 沙箱 wengcheng-sandbox (wengcheng-sandbox) — 把模型生成的代码关进瓮城：入瓮 → 瓮中验证 → 放行入城。纯 Python 标准库，零依赖。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
# 安装与使用见 README 快速开始节
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
