"""Offline distribution checks. Run with Python 3.11+ in a Git checkout."""
import hashlib
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import posixpath
import re
import runpy
import subprocess
import sys
from urllib.parse import unquote, urlsplit

site = runpy.run_path(str(Path(__file__).with_name("site.py")))
root = site["ROOT"]
files = set(subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")) - {""}
if os.name == "nt":
    root = Path("\\\\?\\" + str(root))
errors = []
checked = 0


def require(ok, message):
    if not ok:
        errors.append(message)


def read(path):
    return (root / path).read_text(encoding="utf8")


def sha(path):
    return hashlib.sha256((root / path).read_bytes()).hexdigest()


def links(md):
    # Inline links used by this collection. Skip examples fenced in code blocks.
    md = re.sub(r"(?ms)^ *(~~~|"+chr(96)+r"{3})[^\n]*\n.*?^ *\1 *$", "", md)
    return re.findall(r"\[[^\]\n]*\]\(([^)\s]+)", md)


class Hrefs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        self.urls.extend(v for k, v in attrs if k in ("href", "src"))


def verify(doc, url):
    global checked
    if url.startswith(site["UP"] + "/blob/"):
        if "/skill/modern-dev-guidance/" in url or "/catalog/" in url:
            require(url.startswith((site["SKILL"], site["GUIDES"])),
                    f"{doc} -> review skill version or live catalog path: {url}")
        elif url.endswith(("/LICENSE", "/THIRD_PARTY_NOTICES.md")):
            require(url.startswith(site["RELEASE"]), f"{doc} -> review skill notices: {url}")
    if url.startswith(site["UP"] + "/releases/") and (
            url.endswith("/modern-dev-guidance.zip") or "/tag/skill-v" in url):
        require(url in {site["ZIP"], site["UP"] + "/releases/tag/" + site["TAG"]},
                f"{doc} -> stale Modern Dev Guidance release: {url}")
    if url.startswith(site["BLOB"]):
        doc, url = "README.md", url[len(site["BLOB"]):]
    elif url.startswith(site["WEB"]):
        doc, url = "docs/index.html", url[len(site["WEB"]):] or "index.html"
    u = urlsplit(url)
    if u.scheme or u.netloc:
        return
    path = unquote(u.path)
    target = posixpath.normpath(posixpath.join(posixpath.dirname(doc), path)) if path else doc
    if doc.endswith(".html") and path.endswith("/"):
        target += "/index.html"
    require(target in files or target in dirs, f"{doc} -> missing {target}")
    checked += 1


dirs = {parent.as_posix() for name in files for parent in Path(name).parents}
for path in sorted(files):
    if path.endswith(".md"):
        for url in links(read(path)):
            verify(path, url.strip("<>"))
    if path.startswith("docs/") and path.endswith(".html"):
        parser = Hrefs()
        parser.feed(read(path))
        for url in parser.urls:
            verify(path, url)

generated = site["pages"]()
require(set(generated) == {f for f in files if f.startswith("docs/") and f.endswith(".html")},
        "Page set differs from the generator")
for path, expected in generated.items():
    require(read(path) == expected, f"Regenerate {path} with python tools/site.py")

packages = {}
for case in site["CASES"]:
    name = case["id"]
    folder = "agents-skills/" + name + "/"
    for doc in ["README.md", "README.es.md", "agents-skills/README.md", "agents-skills/CATALOG.md"]:
        require("| [" + name + "](" in read(doc), f"{doc} missing {name}")
    tree = links(read("agents-skills/arboles/" + name + ".md"))
    if name == "modern-dev-guidance":
        require({f for f in files if f.startswith(folder)} == {folder + "README.md"},
                "Keep the independent package upstream")
        entry = site["SKILL"] + "SKILL.md"
        methods = {url for url in tree if url.startswith(site["SKILL"] + "metodo/")}
        require(entry in tree and site["RELEASE"] + "LICENSE" in tree and
                len(methods) + 2 == case["files"], "Review versioned upstream tree")
        row = next((line for line in read("agents-skills/README.md").splitlines()
                    if line.startswith(f"| [{name}]({entry}) | {case['version']} |")), "")
        require(f"| {case['files']} |" in row, "Review Modern Dev Guidance installation table")
        for doc in ("README.md", "README.es.md", "agents-skills/README.md",
                    "agents-skills/CATALOG.md", folder + "README.md"):
            require(site["ZIP"] in links(read(doc)), f"{doc} missing the current skill ZIP")
        continue
    package = json.loads(read(folder + "manifiesto.json"))
    manifest = package["archivos"]
    if name == "dirarte":
        version = package["version"].removeprefix("laboratorio-")
        require(case.get("version") == version, "Dirarte version differs from the site catalog")
        require(f"| [dirarte](dirarte/SKILL.md) | {version} |" in read("agents-skills/README.md"),
                "Dirarte version differs from the installation table")
    actual = {f[len(folder):] for f in files if f.startswith(folder)}
    require(actual == set(manifest) | {"manifiesto.json"}, name + " manifest file set differs")
    require(len(actual) == case["files"], name + " count in examples.json is stale")
    prefix = "../" + name + "/"
    listed = {unquote(urlsplit(x).path[len(prefix):]) for x in tree if x.startswith(prefix)}
    require(listed == actual, name + " file tree differs")
    for path, digest in manifest.items():
        require(sha(folder + path) == digest, folder + path + " hash mismatch")
    packages[name] = manifest
    print(name, len(actual), "files")
    if name == "producto-ux":
        require(package["version"] == case["version"], "Producto UX version differs from catalog")
        entry = read(folder + "SKILL.md")
        require(entry.startswith("---\nname: producto-ux\n") and
                "$producto-ux" in read(folder + "agents/openai.yaml"), "Review Producto UX metadata")
        stages = json.loads(read(folder + "scripts/etapas.json"))
        require([s["id"] for s in stages] == [f"{i:02}" for i in range(1, 11)],
                "Review Producto UX stage IDs")
        methods = {m["guia"] for s in stages for m in s.get("metodos", [])}
        topics = methods | {s["guia"] for s in stages}
        examples = {s["ejemplo"] for s in stages}
        require(len(methods) == 10 and len(topics) == 20 and topics <= set(links(entry)),
                "Review Producto UX stage and method links")
        require((topics | examples) <= set(manifest), "Review Producto UX search index paths")
        require([s["ejemplo"] for s in stages if s["id"] == case["ref"]] == [case["path"]],
                "Producto UX example differs from search index")
        if "--search" in sys.argv:
            cmd = [sys.executable, "-X", "utf8", "-B", "scripts/buscar.py", case["query"]]
            result = subprocess.check_output(cmd, cwd=root / folder).decode("utf8")
            require(result.startswith(case["ref"] + " ") and case["path"] in result,
                    "Producto UX example search changed")
        continue
    if name == "terri-mation":
        require(json.loads(read(folder + "manifiesto.json"))["version"] == case["version"],
                "Terri-mation version differs from catalog")
        entry = read(folder + "SKILL.md")
        require("name: terri-mation\n" in entry, "Review Terri-mation metadata")
        mapped = {urlsplit(x).path for x in links(entry)}
        require(mapped == set(manifest) - {"SKILL.md"}, "Review Terri-mation procedure map")
        require(case["path"] in mapped, "Missing Terri-mation example")
        for path in manifest:
            require(path.endswith(".md") and 0 < len(read(folder + path).splitlines()) <= 80,
                    f"Review Terri-mation file type or length: {path}")
        continue
    if name == "apren-do":
        require(json.loads(read(folder + "manifiesto.json"))["version"] == case["version"],
                "apren-do version differs from catalog")
        entry = read(folder + "SKILL.md")
        require("name: apren-do\n" in entry and f'version: "{case["version"]}"' in entry,
                "Review apren-do metadata")
        require("$apren-do" in read(folder + "agents/openai.yaml"), "Review apren-do invocation")
        guide = "pedagogia/README.md"
        require(guide in links(entry), "Missing apren-do guide map")
        mapped = {posixpath.normpath("pedagogia/" + x) for x in links(read(folder + guide))}
        require(mapped == {p for p in manifest if p.endswith(".md") and p != guide},
                "Review apren-do guide map")
        require(case["path"] in mapped, "Missing apren-do example")
        continue
    passages = json.loads(read(folder + "references/terminos.json"))["pasajes"]
    require([p["archivo"] for p in passages if p["id"] == case["ref"]] == ["references/" + case["path"]],
            name + " example points to the wrong passage")
    if "--search" in sys.argv:
        cmd = [sys.executable, "-X", "utf8", "-B", "scripts/buscar.py"]
        results = subprocess.check_output(cmd + [case["query"], "-k", "2"], cwd=root / folder).decode()
        ids = [line.split(" | ")[0] for line in results.splitlines()]
        require(case["rank"] > 0 and ids[case["rank"]-1:case["rank"]] == [case["ref"]],
                name + " search rank changed")
        passage = subprocess.check_output(cmd + ["--leer", case["ref"]], cwd=root / folder).decode()
        require(bool(passage.strip()), name + " returned an empty passage")

require({f.split("/")[1] for f in files if re.fullmatch(r"agents-skills/[^/]+/SKILL.md", f)}
        == set(packages), "Review the library catalog")
a, b = (packages["observatory-" + suffix] for suffix in ("intelligence", "evolution"))
different = {f for f in a.keys() | b.keys() if a.get(f) != b.get(f)}
allowed = {"SKILL.md", "references/INDICE.md", "references/catalogo.json"}
require(not different - allowed, f"Review divergent Observatory copies: {sorted(different - allowed)}")
if errors:
    raise SystemExit("\n".join(errors[:30]) + f"\n{len(errors)} errors")
print(f"OK: {len(generated)} pages, {checked} local link targets, {len(a)-len(different)} shared files.")
print("Local search:", "tested" if "--search" in sys.argv else "skipped (use --search in a trusted checkout)")
print("External URLs, heading fragments, the separate upstream package and agent behavior require separate checks.")
