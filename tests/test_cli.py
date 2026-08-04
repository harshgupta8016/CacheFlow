import json

from cacheflow.cli import main


def _make_site(tmp_path):
    (tmp_path / "index.html").write_text("<title>Home</title>", encoding="utf-8")
    return tmp_path


def test_cli_build_writes_manifest(tmp_path, capsys):
    site = _make_site(tmp_path)
    out = tmp_path / "manifest.json"

    exit_code = main(["build", str(site), "-o", str(out)])
    assert exit_code == 0
    assert out.exists()

    data = json.loads(out.read_text(encoding="utf-8"))
    assert "index.html" in data["files"]


def test_cli_diff_no_changes(tmp_path):
    site = _make_site(tmp_path)
    manifest_path = tmp_path / "manifest.json"
    main(["build", str(site), "-o", str(manifest_path)])

    exit_code = main(["diff", str(manifest_path), str(manifest_path)])
    assert exit_code == 0


def test_cli_check_detects_change(tmp_path):
    site = _make_site(tmp_path)
    manifest_path = tmp_path / "manifest.json"
    main(["build", str(site), "-o", str(manifest_path)])

    (site / "index.html").write_text("<title>Changed</title>", encoding="utf-8")

    exit_code = main(["check", str(site), str(manifest_path), "--fail-on-change"])
    assert exit_code == 1
