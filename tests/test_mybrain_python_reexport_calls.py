"""MyBrain: a call made through a module that re-exports a function keeps its link."""
from pathlib import Path

from mybrain.extract import extract


def _write(root: Path, rel: str, text: str) -> Path:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def _calls(result):
    labels = {n["id"]: n.get("label") for n in result["nodes"]}
    return {(labels.get(e["source"]), labels.get(e["target"]))
            for e in result["edges"] if e.get("relation") == "calls"}


def test_call_through_reexport_links_to_the_definition(tmp_path):
    files = [
        _write(tmp_path, "pkg/__init__.py", ""),
        _write(tmp_path, "pkg/extractors/__init__.py", ""),
        _write(tmp_path, "pkg/extractors/dm.py", "def extract_dm(p):\n    return p\n"),
        _write(tmp_path, "pkg/extract.py", "from pkg.extractors.dm import extract_dm  # noqa: F401\n"),
        _write(tmp_path, "tests/test_a.py",
               "from pkg.extract import (\n    extract_dm,\n)\n\ndef test_dm():\n    extract_dm('x')\n"),
    ]
    assert ("test_dm()", "extract_dm()") in _calls(extract(files, root=tmp_path))


def test_unrelated_namesake_is_still_not_linked(tmp_path):
    files = [
        _write(tmp_path, "pkg/__init__.py", ""),
        _write(tmp_path, "pkg/real.py", "def helper():\n    return 1\n"),
        _write(tmp_path, "pkg/other.py", "def helper():\n    return 2\n"),
        _write(tmp_path, "pkg/api.py", "from pkg.real import helper  # noqa: F401\n"),
        _write(tmp_path, "app.py", "from pkg.api import helper\n\ndef run():\n    helper()\n"),
    ]
    result = extract(files, root=tmp_path)
    labels = {n["id"]: (n.get("label"), n.get("source_file", "")) for n in result["nodes"]}
    targets = {labels[e["target"]][1].replace("\\", "/").split("/")[-1]
               for e in result["edges"]
               if e.get("relation") == "calls" and labels.get(e["source"], ("",))[0] == "run()"}
    assert "real.py" in targets
    assert "other.py" not in targets
