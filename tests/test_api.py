"""HTTP 回归测试：GET /、GET /health、GET /info（标准库 unittest + urllib，零新增依赖）。"""
import json
import socket
import subprocess
import sys
import time
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


class ApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.port = _free_port()
        cls.base = f"http://127.0.0.1:{cls.port}"
        cls.proc = subprocess.Popen(
            [
                sys.executable,
                "-m",
                "uvicorn",
                "app.main:app",
                "--host",
                "127.0.0.1",
                "--port",
                str(cls.port),
                "--log-level",
                "warning",
            ],
            cwd=ROOT,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        deadline = time.time() + 15
        while time.time() < deadline:
            if cls.proc.poll() is not None:
                raise RuntimeError("uvicorn exited early")
            try:
                with urllib.request.urlopen(cls.base + "/health", timeout=1) as resp:
                    if resp.status == 200:
                        return
            except Exception:
                time.sleep(0.2)
        raise RuntimeError("uvicorn not ready in 15s")

    @classmethod
    def tearDownClass(cls):
        cls.proc.terminate()
        try:
            cls.proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            cls.proc.kill()
            cls.proc.wait(timeout=5)

    def _get_json(self, path: str):
        with urllib.request.urlopen(self.base + path, timeout=5) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))

    def test_root(self):
        status, body = self._get_json("/")
        self.assertEqual(200, status)
        self.assertEqual({"message": "Hello, World!"}, body)

    def test_health(self):
        status, body = self._get_json("/health")
        self.assertEqual(200, status)
        self.assertEqual({"status": "ok", "service": "hello-fastapi"}, body)

    def test_info(self):
        status, body = self._get_json("/info")
        self.assertEqual(200, status)
        self.assertEqual(
            {
                "name": "grape-demo",
                "version": "1.0.0",
                "description": "Grape 多 Agent 自动开发演示项目",
            },
            body,
        )


if __name__ == "__main__":
    unittest.main()