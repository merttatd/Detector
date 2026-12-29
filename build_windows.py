"""Build the portable Windows CPU release from this repository."""
from pathlib import Path
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import zipfile

root = Path(__file__).resolve().parent
os.chdir(root)
if sys.platform != "win32" or sys.version_info[:2] != (3, 12) or sys.maxsize < 2**32:
    raise SystemExit("Use 64-bit Python 3.12 on Windows.")
compiler = Path(os.environ["WINDIR"]) / "Microsoft.NET/Framework64/v4.0.30319/csc.exe"
subprocess.run([sys.executable, "download.py"], check=True)
dest = root / "dist"
dest.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=dest) as tmp:
    stage = Path(tmp)
    runtime = stage / "app/runtime"
    archive = stage / "python.zip"
    urllib.request.urlretrieve(
        "https://www.python.org/ftp/python/3.12.10/python-3.12.10-embed-amd64.zip", archive
    )
    if hashlib.sha256(archive.read_bytes()).hexdigest() != "4acbed6dd1c744b0376e3b1cf57ce906f9dc9e95e68824584c8099a63025a3c3":
        raise ValueError("Python archive checksum mismatch")
    with zipfile.ZipFile(archive) as z:
        z.extractall(runtime)
    with (runtime / "python312._pth").open("a") as f:
        f.write("\n..\n")
    subprocess.run([sys.executable, "-m", "pip", "install", "--only-binary=:all:",
                    "--no-compile", "--target", runtime, "-r", "requirements.txt"], check=True)
    exe = stage / "Detector.exe"
    subprocess.run([compiler, "/nologo", "/target:winexe", "/out:" + str(exe),
                    "StartDetector.cs"], check=True)
    for name in ["models.json", "index.html", "main.py"]:
        shutil.copyfile(name, stage / "app" / name)
    out = dest / "Detector-5.0-Windows-x64.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=1) as z:
        z.write(exe, exe.name)
        z.write("NOTES.md")
        z.writestr("BASLAT.txt", "Extract the entire ZIP, then open Detector.exe.")
        for item in json.loads(Path("models.json").read_text(encoding="utf-8-sig")):
            z.write(item["name"], "app/" + item["name"])
        for f in (stage / "app").rglob("*"):
            if f.is_file() and not {"tests", "test", "__pycache__", "bin"}.intersection(f.relative_to(stage).parts):
                z.write(f, f.relative_to(stage))
    print(out)
