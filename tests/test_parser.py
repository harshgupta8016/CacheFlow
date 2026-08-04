from cacheflow.parser import parse_css, parse_file, parse_html


def test_parse_html_extracts_links_and_title(tmp_path):
    html = """
    <html><head><title>Test Page</title>
    <link rel="stylesheet" href="style.css"></head>
    <body><a href="other.html">link</a>
    <script src="app.js"></script></body></html>
    """
    file_path = tmp_path / "page.html"
    file_path.write_text(html, encoding="utf-8")

    parsed = parse_html(file_path)
    assert parsed.title == "Test Page"
    assert set(parsed.links) == {"style.css", "other.html", "app.js"}
    assert parsed.kind == "html"


def test_parse_css_extracts_urls(tmp_path):
    css = 'body { background: url("bg.png"); } .x { background: url(other.png); }'
    file_path = tmp_path / "style.css"
    file_path.write_text(css, encoding="utf-8")

    parsed = parse_css(file_path)
    assert set(parsed.links) == {"bg.png", "other.png"}
    assert parsed.kind == "css"


def test_parse_file_dispatch(tmp_path):
    html_file = tmp_path / "a.html"
    html_file.write_text("<title>X</title>", encoding="utf-8")
    assert parse_file(html_file).kind == "html"

    js_file = tmp_path / "a.js"
    js_file.write_text("console.log(1)", encoding="utf-8")
    assert parse_file(js_file).kind == "js"

    txt_file = tmp_path / "a.txt"
    txt_file.write_text("plain", encoding="utf-8")
    assert parse_file(txt_file).kind == "text"
