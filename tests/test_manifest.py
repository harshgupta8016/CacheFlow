from cacheflow.config import CacheflowConfig
from cacheflow.crawler import crawl
from cacheflow.manifest import build_manifest, diff_manifests, load_manifest, save_manifest


def _make_site(tmp_path):
    (tmp_path / "index.html").write_text("<title>Home</title>", encoding="utf-8")
    (tmp_path / "about.html").write_text("<title>About</title>", encoding="utf-8")
    return tmp_path


def test_build_manifest_contains_all_files(tmp_path):
    site = _make_site(tmp_path)
    config = CacheflowConfig(root=str(site))
    result = crawl(config)
    manifest = build_manifest(result)

    assert set(manifest["files"].keys()) == {"index.html", "about.html"}
    assert manifest["version"] == 1


def test_save_and_load_manifest_roundtrip(tmp_path):
    site = _make_site(tmp_path)
    config = CacheflowConfig(root=str(site))
    result = crawl(config)
    manifest = build_manifest(result)

    manifest_path = tmp_path / "manifest.json"
    save_manifest(manifest, manifest_path)
    loaded = load_manifest(manifest_path)

    assert loaded["files"] == manifest["files"]


def test_diff_manifests_detects_changes(tmp_path):
    site = _make_site(tmp_path)
    config = CacheflowConfig(root=str(site))

    old_manifest = build_manifest(crawl(config))

    # Modify one file, add a new one.
    (site / "index.html").write_text("<title>Home Updated</title>", encoding="utf-8")
    (site / "new.html").write_text("<title>New</title>", encoding="utf-8")

    new_manifest = build_manifest(crawl(config))
    diff = diff_manifests(old_manifest, new_manifest)

    assert diff.changed == ["index.html"]
    assert diff.added == ["new.html"]
    assert diff.removed == []
    assert diff.unchanged == ["about.html"]
    assert diff.has_changes is True


def test_diff_manifests_no_changes(tmp_path):
    site = _make_site(tmp_path)
    config = CacheflowConfig(root=str(site))

    manifest_a = build_manifest(crawl(config))
    manifest_b = build_manifest(crawl(config))
    diff = diff_manifests(manifest_a, manifest_b)

    assert diff.has_changes is False
