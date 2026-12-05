import unittest

from wengcheng_sandbox import RunResult, SandboxPolicy, run_snippet


class TestWengcheng(unittest.TestCase):
    def test_ok_run(self):
        r = run_snippet("print('hello')", SandboxPolicy(timeout_s=10))
        self.assertTrue(r.ok)
        self.assertIn("hello", r.stdout)
        self.assertEqual(r.reason, "")

    def test_exception_captured(self):
        r = run_snippet("raise ValueError('boom')", SandboxPolicy(timeout_s=10))
        self.assertFalse(r.ok)
        self.assertEqual(r.exit_code, 1)
        self.assertIn("ValueError", r.stderr)

    def test_timeout_killed(self):
        r = run_snippet("while True: pass", SandboxPolicy(timeout_s=2))
        self.assertFalse(r.ok)
        self.assertEqual(r.reason, "timeout")
        self.assertLess(r.duration_s, 10)

    def test_memory_capped(self):
        r = run_snippet("x = [0] * (10**9)", SandboxPolicy(timeout_s=20, memory_mb=128))
        self.assertFalse(r.ok)
        self.assertIn(r.reason, ("memory", "error"))

    def test_network_blocked(self):
        code = "import socket\nsocket.socket(('127.0.0.1', 1))\n"
        r = run_snippet(code, SandboxPolicy(timeout_s=10))
        self.assertFalse(r.ok)
        self.assertIn("PermissionError", r.stderr)

    def test_output_cap(self):
        code = "print('x' * 100000)"
        r = run_snippet(code, SandboxPolicy(timeout_s=10, output_cap=1000))
        self.assertLessEqual(len(r.stdout), 1000 + 40)
        self.assertIn("截断", r.stdout)

    def test_allow_network_flag(self):
        code = "import socket\ns = socket.socket()\ns.close()\nprint('net-ok')\n"
        r = run_snippet(code, SandboxPolicy(timeout_s=10, allow_network=True))
        self.assertTrue(r.ok)
        self.assertIn("net-ok", r.stdout)

    def test_result_serializable(self):
        r = run_snippet("print(1)", SandboxPolicy(timeout_s=10))
        d = r.to_dict()
        self.assertIsInstance(d, dict)
        self.assertTrue(d["ok"])


if __name__ == "__main__":
    unittest.main()
