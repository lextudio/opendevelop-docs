#!/usr/bin/env python3
"""Runs each built sample in its own OpenDevelop and checks what it does. Build extensibility/samples/Samples.slnx first.

  tests/run-samples.py [HelloCommand|InsertGuid|WordCount ...]

OPENDEVELOP_APP_PATH names the OpenDevelop executable; the default is the macOS install location.
"""
import pathlib, re, sys

import ide as driver

SAMPLES = pathlib.Path(__file__).resolve().parent.parent / "extensibility" / "samples"
MENU = "/SharpDevelop/Workbench/MainMenu/"
GUID = re.compile(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}")


def run(sample):
    return driver.Ide(SAMPLES / sample / "bin" / "Debug")


def hello_command():
    with run("HelloCommand") as ide:
        path = ide.open_text("text")
        ide.invoke("od.test.suppressed-dialogs", True)
        ide.invoke("od.menu.invoke-path", MENU + "Tools", "HelloCommand.SayHelloCommand")
        dialogs = ide.until(lambda: ide.invoke("od.test.suppressed-dialogs", True)["dialogs"])
        assert dialogs == [f"Hello! Active document: {path}"], dialogs


def insert_guid():
    with run("InsertGuid") as ide:
        path = ide.open_text("text")
        ide.invoke("od.menu.invoke-path", MENU + "Edit", "InsertGuid.InsertGuidCommand")
        # Saving is repeated because the command may still be running.
        text = ide.until(lambda: ide.invoke("od.file.save", str(path)) and path.read_text() != "text" and path.read_text())
        assert GUID.match(text) and text.endswith("text"), text


def word_count():
    with run("WordCount") as ide:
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
