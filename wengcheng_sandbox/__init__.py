"""瓮城 · 沙箱 wengcheng-sandbox

模型生成代码的受限执行标准件：入瓮 → 瓮中验证 → 放行入城。
纯 Python 标准库实现，无第三方依赖。
"""
from .sandbox import RunResult, SandboxPolicy, run_snippet

__all__ = ["RunResult", "SandboxPolicy", "run_snippet"]
__version__ = "0.1.0"
