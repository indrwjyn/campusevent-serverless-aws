"""Pengganti scripts/package.sh untuk Windows (tanpa perintah zip).
Jalankan dari root repo: uv run --project app python scripts/package.py"""
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
src = root / "app"
out = root / "build" / "ce-lambdas.zip"
out.parent.mkdir(exist_ok=True)
out.unlink(missing_ok=True)

with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
    for f in sorted((src / "lambdas").rglob("*")):
        if f.is_file() and "__pycache__" not in f.parts and f.suffix != ".pyc":
            zf.write(f, f.relative_to(src).as_posix())
print(f"Wrote {out} ({out.stat().st_size} bytes)")
