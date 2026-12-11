import os
import shutil
import socket
import time
from pathlib import Path
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_for_server(port: int, process: Popen, log_path: Path) -> None:
    deadline = time.monotonic() + 12

    ready = f"Server is running on http://localhost:{port}"
    while time.monotonic() < deadline and process.poll() is None:
        if ready in log_path.read_text(encoding="utf-8", errors="replace"):
            return
        time.sleep(0.1)
    log = log_path.read_text(encoding="utf-8", errors="replace")
    raise RuntimeError(f"Server did not start on port {port}\n{log}")


def _stop_server(process: Popen) -> None:
    try:
        process.communicate("stop\n", timeout=5)
    except TimeoutExpired:
        process.kill()
        process.wait()


@pytest.fixture(scope="module")
def server_for_tests(tmp_path_factory):
    server_url = os.getenv("SERVER_URL")
    if server_url:
        yield server_url
        return

    host = "127.0.0.1"
    with socket.socket() as sock:
        sock.bind((host, 0))
        port = sock.getsockname()[1]

    java = shutil.which("java")
    if java is None:
        pytest.fail("Java is required for server tests")
    project_root = Path(__file__).resolve().parents[4]
    jar_path = project_root / "server" / "HomeTask04Java.jar"
    run_dir = tmp_path_factory.mktemp("java-server")
    log_path = run_dir / "server.log"
    with log_path.open("w", encoding="utf-8") as log:
        process = Popen(
            [java, "-jar", str(jar_path), str(port)],
            cwd=run_dir,
            stdin=PIPE,
            stdout=log,
            stderr=STDOUT,
            text=True,
        )
        try:
            _wait_for_server(port, process, log_path)
            yield f"http://{host}:{port}"
        finally:
            _stop_server(process)


class TestServerClientSystem:
    def test_client_register_success(self, server_for_tests):
        client = Client(server_for_tests, None)
        login = f"register_{uuid4().hex}"

        account = client.register(login, "somePassword")

        assert account is not None
        assert isinstance(account.active_session, int)

        client.logout(account)

    def test_client_login_success(self, server_for_tests):
        client = Client(server_for_tests, None)
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        client.logout(account)

        account = client.login(login, "somePassword")

        assert account is not None
        assert isinstance(account.active_session, int)

        client.logout(account)
