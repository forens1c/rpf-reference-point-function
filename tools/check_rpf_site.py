"""Verify sitemap, internal navigation and downloadable experiment assets."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree
import hashlib, json, re, zipfile

ROOT = Path(__file__).resolve().parents[1] / "website"
BASE = "https://forens1c.github.io/rpf-reference-point-function/"

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids, self.canon = [], set(), []

    def handle_starttag(self, tag, attribs):
        a = dict(attribs)
        if "id" in a:
            assert a["id"] not in self.ids
            self.ids.add(a["id"])
        if tag in {"a", "link"} and "href" in a:
            self.links.append(a["href"])
        if tag == "link" and a.get("rel") == "canonical":
            self.canon.append(a["href"])

pages = {}
for path in sorted(ROOT.glob("*.html")):
    # Search Console verification files are ownership proofs, not pages.
    if re.fullmatch(r"google[0-9a-f]{16}\.html", path.name):
        assert path.read_text(encoding="utf-8").strip() == f"google-site-verification: {path.name}"
        continue
    p = Page()
    p.feed(path.read_text(encoding="utf-8"))
    assert p.canon == [BASE + ("" if path.name == "index.html" else path.name)]
    pages[path] = p
assert {p.name for p in pages} == {"index.html", "selbsttest.html", "experiment.html", "experiment.en.html"}
for path, page in pages.items():
    for href in page.links:
        url = urlsplit(href)
        if url.scheme or url.netloc:
            assert url.scheme == "https"
            continue
        target = (path.parent / unquote(url.path)).resolve() if url.path else path
        if target.is_dir():
            target /= "index.html"
        assert target.is_relative_to(ROOT) and target.is_file(), (path, href)
        if url.fragment:
            assert unquote(url.fragment) in pages[target].ids, (path, href)
ns = {"s":"http://www.sitemaps.org/schemas/sitemap/0.9"}
sitemap = ElementTree.parse(ROOT/"sitemap.xml")
assert {x.text for x in sitemap.findall("s:url/s:loc", ns)} == {p.canon[0] for p in pages.values()}
assert (ROOT/".nojekyll").is_file()
cases = (ROOT/"downloads/cases.json").read_bytes()
assert len(json.loads(cases)) == 9
with zipfile.ZipFile(ROOT/"downloads/rpf-qwen-live.zip") as z:
    assert z.testzip() is None
    assert z.read("cases.json") == cases
    r = json.loads(z.read("reference-results.json"))
    assert r["fixture_sha256"] == hashlib.sha256(cases).hexdigest()
    assert len(r["runs"]) == 9
    assert r["totals"]["unchecked"] == 0
print("OK: 4 Seiten, Navigation, Canonicals, Sitemap und Experimentpaket.")
