
from pathlib import Path

import requests
import yaml

ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "data" / "raw"


def load_sources():
    with open(ROOT / "sources.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)["sources"]


def download(name, cfg):
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    out = RAW_DIR / f"{name}.{cfg['format']}"
    r = requests.get(cfg["url"], timeout=60, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    out.write_bytes(r.content)
    return out


if __name__ == "__main__":
    for name, cfg in load_sources().items():
        print("downloaded", download(name, cfg))