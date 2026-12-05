"""瓮中执行体：施加限额与断网后运行目标代码（沙箱内部件，勿直接调用）。"""
import resource
import sys

_LIMIT, ALLOW_NET = int(sys.argv[2]), sys.argv[3] == "1"
resource.setrlimit(resource.RLIMIT_AS, (_LIMIT, _LIMIT))

if not ALLOW_NET:
    import socket

    def _blocked(*_a, **_k):
        raise PermissionError("wengcheng: 网络在瓮城内被禁（allow_network=False）")

    socket.socket = _blocked
    socket.create_connection = _blocked

with open(sys.argv[1], encoding="utf-8") as f:
    code = f.read()
exec(compile(code, sys.argv[1], "exec"), {"__name__": "__main__", "__file__": sys.argv[1]})
