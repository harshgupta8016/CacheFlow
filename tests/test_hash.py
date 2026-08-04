import hashlib

from cacheflow.hashing import hash_bytes, hash_file, hash_text


def test_hash_bytes_matches_hashlib():
    data = b"hello cacheflow"
    assert hash_bytes(data, algo="sha256") == hashlib.sha256(data).hexdigest()


def test_hash_text_matches_hash_bytes():
    text = "hello cacheflow"
    assert hash_text(text) == hash_bytes(text.encode("utf-8"))


def test_hash_file(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("some content", encoding="utf-8")

    expected = hashlib.sha256(b"some content").hexdigest()
    assert hash_file(file_path) == expected


def test_hash_file_different_algo(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("some content", encoding="utf-8")

    expected = hashlib.md5(b"some content").hexdigest()
    assert hash_file(file_path, algo="md5") == expected


def test_unsupported_algo_raises():
    try:
        hash_bytes(b"x", algo="not-a-real-algo")
        assert False, "expected ValueError"
    except ValueError:
        pass
