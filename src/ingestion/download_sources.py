
from pathlib import Path

import sys
import requests
import yaml

ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "data" / "raw"


def load_sources():
    with open(ROOT / "sources.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)["sources"]


def download(name, cfg, force=False):
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    out = RAW_DIR / f"{name}.{cfg['format']}"
    if out.exists() and not force:
        return out, "skipped (already exists)"

    r = requests.get(cfg["url"], timeout=60, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()

    tmp = out.with_name(out.name + ".part")
    tmp.write_bytes(r.content)
    tmp.replace(out)
    return out, "downloaded"


if __name__ == "__main__":
    force = "--force" in sys.argv
    for name, cfg in load_sources().items():
        path, status = download(name, cfg, force=force)
        print(status, path)