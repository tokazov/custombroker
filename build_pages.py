from pathlib import Path
from shutil import copy2
from xml.etree import ElementTree

root = Path(__file__).resolve().parent
out = root / ".pages-output"
out.mkdir(exist_ok=False)
root_files = (
    "_headers", "apple-touch-icon.png", "favicon-16x16.png", "favicon-32x32.png",
    "favicon.ico", "google5271a4daddf62035.html", "index.html", "knowledge_base.js",
    "llms.txt", "robots.txt", "sitemap.xml", "yandex_52a4b11c18361f43.html",
)
ElementTree.parse(root / "sitemap.xml")
paths = [root / name for name in root_files]
for locale in ("", "ka", "en"):
    paths.append(root / locale / "import-georgia" / "index.html")
paths += sorted((root / "news").glob("*.html"))
paths += sorted((root / "instagram").glob("*.jpg"))
assert (root / "news" / "index.html") in paths, "News index is required"
for source in paths:
    assert source.is_file() and not source.is_symlink(), source
    target = out / source.relative_to(root)
    target.parent.mkdir(exist_ok=True, parents=True)
    copy2(source, target)
print(f"Staged {len(paths)} public assets")
