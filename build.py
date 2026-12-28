"""Builds the single page: puts the font and the cities inside src/index.html and writes index.html."""
import base64, pathlib
root = pathlib.Path(__file__).parent
font = base64.b64encode((root / "src" / "ShantellSans.woff2").read_bytes()).decode()
cities = (root / "src" / "cities.txt").read_text(encoding="utf-8").strip()
assert not set("`$\\") & set(cities)   # they sit in a JavaScript template string
page = (root / "src" / "index.html").read_text(encoding="utf-8")
(root / "index.html").write_text(page.replace("__FONT__", font).replace("__CITIES__", cities), encoding="utf-8")
