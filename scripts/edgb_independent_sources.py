"""Bounded, versioned acquisition for the independent spectrum comparison."""
import hashlib
import json
from pathlib import Path
import sys
from urllib.request import urlopen
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/edgb-independent-sources-v1"
IDS = ("2412.17073v2", "2406.11986v2")


def digest(payload):
    return hashlib.sha256(payload).hexdigest()


def main():
    if "--acquire" in sys.argv:
        RAW.mkdir(parents=True, exist_ok=False)
        records = []
        for ident in IDS:
            url = f"https://arxiv.org/html/{ident}"
            with urlopen(url, timeout=45) as response:
                payload = response.read(4 * 1024 * 1024 + 1)
                assert len(payload) <= 4 * 1024 * 1024
                assert ident.encode() in payload
                assert "html" in response.headers.get("Content-Type", "")
                (RAW / f"{ident}.html").write_bytes(payload)
                records.append(dict(id=ident, url=url, resolved_url=response.url,
                                    bytes=len(payload), sha256=digest(payload),
                                    server_date=response.headers.get("Date")))
        (RAW / "receipt.json").write_text(json.dumps(records, indent=2) + "\n")
    records = json.loads((RAW / "receipt.json").read_text())
    assert [r["id"] for r in records] == list(IDS)
    inventory = []
    for r in records:
        payload = (RAW / (r["id"] + ".html")).read_bytes()
        assert len(payload) == r["bytes"] and digest(payload) == r["sha256"]
        soup = BeautifulSoup(payload, "html.parser")
        inventory.append(dict(id=r["id"],
                              tables=[dict(id=t.get("id"), caption=t.find("figcaption").get_text(" ", strip=True))
                                      for t in soup.select("figure.ltx_table")],
                              repository_links=sorted({a["href"] for a in soup.select("a[href]")
                                                       if "github.com" in a["href"]})))
    target = RAW / "inventory.json"
    if "--acquire" in sys.argv:
        target.write_text(json.dumps(inventory, indent=2) + "\n")
    else:
        assert json.loads(target.read_text()) == inventory
    print(json.dumps(dict(bytes=sum(r["bytes"] for r in records),
                          table_counts=[len(i["tables"]) for i in inventory],
                          links=[i["repository_links"] for i in inventory])))


if __name__ == "__main__":
    main()
