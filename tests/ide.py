"""An installed OpenDevelop that a script drives through its DevFlow agent.

OPENDEVELOP_APP_PATH names the executable; the default is the macOS install location. Each run has its own configuration
folder, so the user's settings are neither read nor changed.
"""
import json, os, pathlib, shutil, socket, subprocess, tempfile, time, urllib.request

APP = os.environ.get("OPENDEVELOP_APP_PATH", "/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop")


class Ide:
    """One OpenDevelop, with the add-in in addin_folder loaded when there is one."""

    def __init__(self, addin_folder=None):
        self.work = pathlib.Path(tempfile.mkdtemp(prefix="od-docs-")).resolve()
        (self.work / "config").mkdir()
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            self.port = s.getsockname()[1]
        self.log = open(self.work / "ide.log", "w+")
        environment = dict(os.environ, DEVFLOW_AGENT_PORT=str(self.port), OD_TEST_MODE="1", LANG="en_US.UTF-8", LC_ALL="en_US.UTF-8")
        command = [APP, f"-configdir:{self.work / 'config'}"]
        if addin_folder:
            shutil.copytree(addin_folder, self.work / "addin")
            command.append(f"-addindir:{self.work / 'addin'}")
        self.process = subprocess.Popen(command,
                                        env=environment, stdout=self.log, stderr=subprocess.STDOUT, start_new_session=True)

    def __enter__(self):
        try:
            # A request during startup can deadlock the IDE (https://github.com/lextudio/OpenDevelop/issues/46).
            self.until(lambda: "startup/main-window-rendered" in (self.work / "ide.log").read_text(errors="replace"), 180)
            time.sleep(5)
            self.until(lambda: self.invoke("od.active-view") is not None, 180)
        except BaseException:
            self.close()
            raise
        return self

    def __exit__(self, *_):
        self.close()

    def close(self):
        if self.process.poll() is None:
            os.killpg(self.process.pid, 9)
            self.process.wait()
        self.log.close()
        shutil.rmtree(self.work, ignore_errors=True)

    def invoke(self, action, *args, timeout=60):
        request = urllib.request.Request(f"http://localhost:{self.port}/api/v1/invoke/actions/{action}",
                                         json.dumps({"args": args}).encode(), {"Content-Type": "application/json"})
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(json.load(response)["returnValue"])

    def screenshot(self, path):
        """Writes a PNG of the main window."""
        with urllib.request.urlopen(f"http://localhost:{self.port}/api/v1/ui/screenshot", timeout=60) as response:
            pathlib.Path(path).write_bytes(response.read())

    def window_screenshot(self, path, type_name):
        """Writes a PNG of an open window of its own, such as the completion list, which the main window's capture does not contain."""
        base = f"http://localhost:{self.port}/api/v1/ui"
        with urllib.request.urlopen(f"{base}/tree", timeout=60) as response:
            nodes = [node for node in json.load(response) if node.get("type") == type_name and node.get("isVisible")]
        assert nodes, f"no open {type_name}"
        with urllib.request.urlopen(f"{base}/screenshot?id={nodes[0]['id']}", timeout=60) as response:
            pathlib.Path(path).write_bytes(response.read())

    def until(self, check, seconds=30):
        deadline, last = time.time() + seconds, None
        while time.time() < deadline:
            if self.process.poll() is not None:
                raise RuntimeError(f"OpenDevelop exited with code {self.process.returncode}")
            try:
                last = check()
                if last:
                    return last
            except (OSError, KeyError, TypeError) as error:
                last = error
            time.sleep(0.5)
        raise TimeoutError(f"not reached in {seconds} s; last: {last}")

    def open_text(self, text):
        path = self.work / "sample.txt"
        path.write_text(text)
        assert self.invoke("od.open-file", str(path))["opened"]
        return path
