#!/usr/bin/env python3
"""Checks what manual/aspire.md says, against a running OpenDevelop with the Aspire AddIn and a real Aspire CLI.

  OD_ASPIRE=/path/to/aspire OD_ASPIRE_ADDIN=/path/to/Aspire.odaddin tests/check-aspire.py [--screenshot] [existing_solution|f5|new_app ...]

It builds and starts an AppHost on this machine and stops it again. The first run downloads templates and packages.
No container runtime is needed. It never trusts a certificate, and never prints the output of `aspire describe`.
"""
import json, os, pathlib, socket, subprocess, sys, tempfile, threading, time, urllib.request, zipfile

import ide as driver

WINDOW = "ICSharpCode.Aspire.AspireToolWindow"
MENU = "/SharpDevelop/Workbench/MainMenu/"
WEB = """<Project Sdk="Microsoft.NET.Sdk.Web">
  <PropertyGroup><TargetFramework>net10.0</TargetFramework><ImplicitUsings>enable</ImplicitUsings></PropertyGroup>
</Project>
"""
PROGRAM = """var app = WebApplication.CreateBuilder(args).Build();
app.MapGet("/", () => {
    var answer = "hello";
    return answer;
});
app.Run();
"""


def read(ide, element):
    return ide.invoke("od.extension-tool-window.read", WINDOW, element).get("text") or ""


def wait_text(ide, element, ready, seconds=60):
    try:
        return ide.until(lambda: (lambda t: t if ready(t) else None)(read(ide, element)), seconds)
    except TimeoutError:
        raise TimeoutError(f"{element}: {read(ide, element)!r}; footer: {read(ide, 'FooterText')!r}")


def click(ide, element, seconds=30):
    ide.until(lambda: ide.invoke("od.extension-tool-window.click", WINDOW, element).get("executed"), seconds)


def menu(ide, where, command):
    assert ide.invoke("od.menu.invoke-path", MENU + where, "ICSharpCode.Aspire." + command)["ran"], command


def dialog(ide, title, element, values=()):
    shown = ide.until(lambda: (lambda r: r if r.get("success") and r.get("shown") else None)(ide.invoke("od.extension-dialog.read", element)), 60)
    assert shown["title"] == title, shown
    for box, text in values:
        assert ide.invoke("od.extension-dialog.set-text", box, text)["success"]
    assert ide.invoke("od.extension-dialog.click", "OKButton")["executed"]


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def fetch(url):
    with urllib.request.urlopen(url, timeout=60) as response:
        return response.read().decode()


def add_support(ide):
    """Two web projects in a solution, with Add Aspire Support run on it. Returns their ports and the solution."""
    ports = {"Shop.Api": free_port(), "Shop.Web": free_port()}
    for name, port in ports.items():
        folder = ide.work / name
        (folder / "Properties").mkdir(parents=True)
        (folder / f"{name}.csproj").write_text(WEB)
        (folder / "Program.cs").write_text(PROGRAM)
        (folder / "Properties" / "launchSettings.json").write_text(json.dumps({"profiles": {"http": {
            "commandName": "Project", "applicationUrl": f"http://localhost:{port}",
            "environmentVariables": {"ASPNETCORE_ENVIRONMENT": "Development"}}}}))
    solution = ide.work / "Shop.slnx"
    solution.write_text('<Solution><Project Path="Shop.Api/Shop.Api.csproj" /><Project Path="Shop.Web/Shop.Web.csproj" /></Solution>')
    before = {name: (ide.work / name / f"{name}.csproj").read_text() + (ide.work / name / "Program.cs").read_text() for name in ports}
    assert ide.invoke("od.open-solution", str(solution), timeout=120)["success"]
    ide.invoke("od.show-pad", "Projects")
    menu(ide, "Tools", "ShowAspireCommand")
    wait_text(ide, "StatusText", lambda t: "Aspire CLI: " in t and "not found" not in t)
    print("  status:", read(ide, "StatusText"))

    assert ide.invoke("od.project-browser.invoke-context-menu", "Solution", "ICSharpCode.Aspire.AddAspireToSolutionCommand")["started"]
    dialog(ide, "Add Aspire Support", "NoteText")
    ide.until(lambda: ide.invoke("od.solution.status").get("startupProject") == "Shop.AppHost", 240)
    hosts = [p for p in ide.work.rglob("AppHost.cs")]
    assert len(hosts) == 1, hosts
    source = hosts[0].read_text()
    assert '"api"' in source and '"web"' in source and "Shop.AppHost" in solution.read_text(), source
    print("  AppHost:", hosts[0].relative_to(ide.work))
    after = {name: (ide.work / name / f"{name}.csproj").read_text() + (ide.work / name / "Program.cs").read_text() for name in ports}
    assert before == after, "a service project was changed"

    return ports


def existing_solution(ide, screenshot):
    """Add Aspire Support, run, attach at a breakpoint, follow logs, check the environment, stop."""
    ports = add_support(ide)
    wait_text(ide, "StatusText", lambda t: "AppHost: Shop.AppHost" in t)
    try:
        click(ide, "RunButton")
        wait_text(ide, "StatusText", lambda t: t.endswith("Running") and not t.endswith("Not running"), 240)
        url = f"http://localhost:{ports['Shop.Api']}/"
        ide.until(lambda: fetch(url) == "hello", 240)
        menu(ide, "Tools", "ShowAspireCommand")
        rows = ide.until(lambda: (lambda r: r if r.get("count") == 2 else None)(
            ide.invoke("od.extension-tool-window.select", WINDOW, "ResourceList", 0)), 60)
        print("  resources:", rows["count"])
        if screenshot:
            time.sleep(5)
            ide.screenshot(pathlib.Path(__file__).parent.parent / "manual" / "images" / "aspire.png")

        ide.invoke("od.debug.set-breakpoint", str(ide.work / "Shop.Api" / "Program.cs"), 3)
        click(ide, "AttachButton")
        wait_text(ide, "FooterText", lambda t: "attached to api" in t)
        answer = []
        request = threading.Thread(target=lambda: answer.append(fetch(url)), daemon=True)
        request.start()
        ide.until(lambda: "Program.cs" in json.dumps(ide.invoke("od.debug.location")), 60)
        ide.invoke("od.debug.clear-breakpoints")
        ide.invoke("od.debug.continue")
        request.join(30)
        assert answer == ["hello"], answer
        ide.invoke("od.debug.stop")
        print("  attach and breakpoint: ok")

        menu(ide, "Tools", "ShowAspireCommand")
        click(ide, "LogsButton")
        ide.until(lambda: "logs api" in json.dumps(ide.invoke("od.terminal.list")), 60)
        print("  Follow Logs: a terminal tab named logs api")
        menu(ide, "Tools", "ShowAspireCommand")
        click(ide, "CheckButton")
        ide.until(lambda: read(ide, "FooterText") == "Checking the environment...", 30)
        ide.until(lambda: read(ide, "FooterText") == "", 120)
        # The result is shown in a message box of its own.
        with urllib.request.urlopen(f"http://localhost:{ide.port}/api/v1/ui/tree", timeout=60) as response:
            texts = [n.get("text") or "" for n in json.load(response)]
        print("  Check Environment:", [t for t in texts if "Aspire" in t and ("ready" in t or "Error:" in t or "Warning:" in t)])

        menu(ide, "Tools", "ShowAspireCommand")
        click(ide, "AddIntegrationButton")
        ide.until(lambda: "aspire add" in json.dumps(ide.invoke("od.terminal.list")), 60)
        print("  Add Integration: a terminal tab named aspire add")

        menu(ide, "Tools", "ShowAspireCommand")
        click(ide, "StopButton")
        wait_text(ide, "StatusText", lambda t: "Not running" in t, 90)
        try:
            fetch(url)
            raise AssertionError("the api still answers after Stop")
        except OSError:
            pass
        print("  stop: ok")
    finally:
        # Whatever failed above, do not leave the services running.
        for host in ide.work.rglob("*.AppHost.csproj"):
            subprocess.run([os.environ["OD_ASPIRE"], "stop", "--apphost", str(host), "--non-interactive"],
                           capture_output=True, timeout=90)


def f5(ide, screenshot):
    """F5 debugs every service that has a breakpoint, from its start, and Stop ends them (RC5)."""
    ports = add_support(ide)
    urls = [f"http://localhost:{port}/" for port in ports.values()]
    sources = [ide.work / name / "Program.cs" for name in ports]
    for source in sources:
        ide.invoke("od.debug.set-breakpoint", str(source), 3)

    def processes():
        return ide.invoke("od.debug.pad-snapshot", "ProcessesPad")["items"]
    try:
        assert ide.invoke("od.menu.start-path", MENU + "Debug", "Run")["started"]
        ide.until(lambda: len(processes()) == 2, 300)
        answers = []
        requests = [threading.Thread(target=lambda u=url: answers.append(ide.until(lambda: fetch(u), 180)), daemon=True) for url in urls]
        for request in requests:
            request.start()
        ide.until(lambda: (lambda items: len(items) == 2 and all(i["IsStopped"] for i in items))(processes()), 240)
        listed = ide.invoke("od.debug.process-list")
        assert listed["visible"] and len(listed["items"]) == 2, listed
        print("  debugged:", listed["items"])
        ide.invoke("od.debug.clear-breakpoints")
        for item in processes():
            ide.invoke("od.debug.select-process", int(item["ID"]))
            ide.invoke("od.debug.continue")
        for request in requests:
            request.join(60)
        assert answers == ["hello", "hello"], answers
    finally:
        ide.invoke("od.debug.stop")

    def silent():
        for url in urls:
            try:
                fetch(url)
                return False
            except OSError:
                pass
        return True
    ide.until(lambda: not ide.invoke("od.debug.service-info")["isDebugging"], 60)
    ide.until(silent, 90)
    print("  stop: ok")


def new_app(ide, screenshot):
    """File > New Aspire App creates the starter solution and makes the AppHost the startup project."""
    menu(ide, "Tools", "ShowAspireCommand")
    wait_text(ide, "StatusText", lambda t: "Aspire CLI: " in t and "not found" not in t)
    # start-path does not wait for the command, as a click does not; od.menu.invoke-path would block the IDE here.
    assert ide.invoke("od.menu.start-path", MENU + "File", "ICSharpCode.Aspire.NewAspireAppCommand")["started"]
    dialog(ide, "New Aspire App", "NameBox", (("FolderBox", str(ide.work)), ("NameBox", "Star")))
    ide.until(lambda: ide.invoke("od.solution.status").get("startupProject") == "Star.AppHost", 240)
    assert (ide.work / "Star" / "Star.AppHost" / "AppHost.cs").exists()
    print("  projects:", sorted(p.stem for p in (ide.work / "Star").rglob("*.csproj")))


def main():
    screenshot = "--screenshot" in sys.argv
    with tempfile.TemporaryDirectory() as addin:
        zipfile.ZipFile(os.environ["OD_ASPIRE_ADDIN"]).extractall(addin)
        failed = False
        for check in [c for c in (existing_solution, f5, new_app) if c.__name__ in sys.argv or not {"existing_solution", "f5", "new_app"} & set(sys.argv)]:
            try:
                with driver.Ide(addin) as ide:
                    check(ide, screenshot)
                print(f"ok    {check.__name__}")
            except Exception as error:
                print(f"FAIL  {check.__name__}: {type(error).__name__}: {str(error)[:600]}")
                failed = True
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
