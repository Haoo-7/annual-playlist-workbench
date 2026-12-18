"""Build the standalone public demo page."""
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "src" / "workbench.html"
DATA = ROOT / "demo" / "demo-data.json"
OUTPUT = ROOT / "index.html"


def main():
    payload = json.dumps(
        json.loads(DATA.read_text(encoding="utf8")),
        ensure_ascii=False,
        separators=(",", ":"),
    ).replace("<", r"\u003c")
    html = TEMPLATE.read_text(encoding="utf8")
    html = html.replace("__WORKBENCH_DATA__", payload)
    html = html.replace("__WORKBENCH_TOKEN__", "")
    OUTPUT.write_text(html, encoding="utf8")
    print(f"Built {OUTPUT} ({OUTPUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
