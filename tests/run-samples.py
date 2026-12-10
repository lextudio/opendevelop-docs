#!/usr/bin/env python3
"""Runs each built sample in its own OpenDevelop and checks what it does. Build samples/Samples.slnx first.

  tests/run-samples.py [HelloCommand|InsertGuid|WordCount ...]

OPENDEVELOP_APP_PATH names the OpenDevelop executable; the default is the macOS install location. Each run has its own
configuration folder, so the user's settings are neither read nor changed.
"""
import json, os, pathlib, re, shutil, socket, subprocess, sys, tempfile, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
APP = os.environ.get("OPENDEVELOP_APP_PATH", "/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop")
MENU = "/SharpDevelop/Workbench/MainMenu/"
GUID = re.compile(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}")


class Ide:
    """One OpenDevelop with one sample loaded, driven through its DevFlow agent."""

    def __init__(self, sample):
        self.work = pathlib.Path(tempfile.mkdtemp(prefix="od-sample-"))
        addin = self.work / "addin"
        shutil.copytree(ROOT / "samples" / sample / "bin" / "Debug", addin)
        (self.work / "config").mkdir()
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            self.port = s.getsockname()[1]
        self.log = open(self.work / "ide.log", "w+")
        environment = dict(os.environ, DEVFLOW_AGENT_PORT=str(self.port), OD_TEST_MODE="1", LANG="en_US.UTF-8", LC_ALL="en_US.UTF-8")
        self.process = subprocess.Popen([APP, f"-configdir:{self.work / 'config'}", f"-addindir:{addin}"],
                                        env=environment, stdout=self.log, stderr=subprocess.STDOUT, start_new_session=True)

    def __enter__(self):
        try:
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

    def invoke(self, action, *args):
        request = urllib.request.Request(f"http://localhost:{self.port}/api/v1/invoke/actions/{action}",
                                         json.dumps({"args": args}).encode(), {"Content-Type": "application/json"})
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.loads(json.load(response)["returnValue"])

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


def hello_command():
    with Ide("HelloCommand") as ide:
        path = ide.open_text("text")
        ide.invoke("od.test.suppressed-dialogs", True)
        ide.invoke("od.menu.invoke-path", MENU + "Tools", "HelloCommand.SayHelloCommand")
        dialogs = ide.until(lambda: ide.invoke("od.test.suppressed-dialogs", True)["dialogs"])
        assert dialogs == [f"Hello! Active document: {path}"], dialogs


def insert_guid():
    with Ide("InsertGuid") as ide:
        path = ide.open_text("text")
        ide.invoke("od.menu.invoke-path", MENU + "Edit", "InsertGuid.InsertGuidCommand")
        # Saving is repeated because the command may still be running.
        text = ide.until(lambda: ide.invoke("od.file.save", str(path)) and path.read_text() != "text" and path.read_text())
        assert GUID.match(text) and text.endswith("text"), text


def word_count():
    with Ide("WordCount") as ide:
        ide.open_text("one two\nthree")
        window = "WordCount.WordCountToolWindow"
        summary = lambda: ide.invoke("od.extension-tool-window.read", window, "SummaryText")["text"]
        ide.invoke("od.menu.invoke-path", MENU + "Tools", "WordCount.ShowWordCountCommand")
        ide.until(lambda: summary() == "sample.txt: 3 words, 2 lines")
        ide.invoke("od.extension-tool-window.click", window, "ClearButton")
        ide.until(lambda: summary().startswith("Run Tools"))


TESTS = {"HelloCommand": hello_command, "InsertGuid": insert_guid, "WordCount": word_count}

failed = 0
for name in sys.argv[1:] or TESTS:
    try:
        TESTS[name]()
        print(f"PASS {name}")
    except Exception as error:
        failed += 1
        print(f"FAIL {name}: {type(error).__name__}: {error}")
sys.exit(1 if failed else 0)
