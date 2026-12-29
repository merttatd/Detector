import hashlib
import json
import urllib.request
from pathlib import Path

root = Path(__file__).resolve().parent
manifest = json.loads((root / "models.json").read_text(encoding="utf-8-sig"))

def digest(path):
    with path.open("rb") as data:
        return hashlib.file_digest(data, "sha256").hexdigest()

for item in manifest:
    dest = root / item["name"]
    if dest.exists() and digest(dest) == item["sha256"]:
        print("OK", dest.name)
        continue
    tmp = dest.with_suffix(dest.suffix + ".part")
    print("Downloading", dest.name, flush=True)
    urllib.request.urlretrieve(item["url"], tmp)
    if digest(tmp) != item["sha256"]:
        raise ValueError(f"Checksum mismatch: {dest.name}")
    tmp.replace(dest)
