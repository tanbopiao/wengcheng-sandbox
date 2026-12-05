"""瓮城沙箱核心：受限运行不可信代码片段，结构化产物出瓮。

三段式（道统映射）：
- 入瓮：代码写入临时文件，交由独立子进程接管；
- 瓮中验证：子进程内施加资源限额并按需断网，越界即断；
- 放行入城：只有结构化产物（退出码/输出/耗时/终止原因）出瓮。

边界声明：本模块提供的是约束性隔离（资源限额＋模块阻断），
用于拦截意外越界与失控循环，不承诺对抗恶意代码的强安全边界。
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field

_RUNNER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_runner.py")

_TRUNC_MARK = "\n...[瓮城：输出超限截断]\n"


@dataclass
class SandboxPolicy:
    """瓮城规制：时限、内存、输出上限与断网开关。"""

    timeout_s: float = 5.0
    memory_mb: int = 256
    output_cap: int = 10_000
    allow_network: bool = False


@dataclass
class RunResult:
    """放行入城的唯一产物形态。"""

    ok: bool
    exit_code: int | None
    stdout: str
    stderr: str
    duration_s: float
    reason: str = ""  # "" | "timeout" | "memory" | "error"

    def to_dict(self) -> dict:
        return {
            "ok": self.ok,
            "exit_code": self.exit_code,
            "stdout": self.stdout,
            "stderr": self.stderr,
            "duration_s": self.duration_s,
            "reason": self.reason,
        }


def _cap(text: str, cap: int) -> str:
    if len(text) <= cap:
        return text
    return text[:cap] + _TRUNC_MARK


def run_snippet(code: str, policy: SandboxPolicy | None = None) -> RunResult:
    """把一段不可信代码送入瓮城执行，返回结构化产物。"""
    pol = policy or SandboxPolicy()
    tmpdir = tempfile.mkdtemp(prefix="wengcheng-")
    code_path = os.path.join(tmpdir, "snippet.py")
    with open(code_path, "w", encoding="utf-8") as f:
        f.write(code)

    cmd = [
        sys.executable,
        _RUNNER,
        code_path,
        str(int(pol.memory_mb * 1024 * 1024)),
        "1" if pol.allow_network else "0",
    ]
    start = time.monotonic()
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=pol.timeout_s,
            env={"PATH": os.environ.get("PATH", "")},
        )
        duration = time.monotonic() - start
        stdout, stderr = proc.stdout, proc.stderr
        exit_code, reason = proc.returncode, ""
        if "MemoryError" in stderr:
            reason = "memory"
    except subprocess.TimeoutExpired as exc:
        duration = time.monotonic() - start
        stdout = (exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = (exc.stderr or b"").decode("utf-8", "replace") if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        exit_code, reason = None, "timeout"

    stdout, stderr = _cap(stdout, pol.output_cap), _cap(stderr, pol.output_cap)
    ok = reason == "" and exit_code == 0
    if not ok and not reason:
        reason = "error"
    return RunResult(ok=ok, exit_code=exit_code, stdout=stdout,
                     stderr=stderr, duration_s=round(duration, 4), reason=reason)
