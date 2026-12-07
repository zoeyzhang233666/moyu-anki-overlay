#!/usr/bin/env bash
# Build one AnkiWeb and GitHub Releases package with files at the archive root.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
OUT_DIR="$ROOT/dist"
OUT="$OUT_DIR/moyu_anki_overlay.ankiaddon"

# Use the source commit time so Anki can compare the local build to AnkiWeb.
# A source ZIP has no Git history; allow an explicit timestamp for that case.
if [[ -z "${SOURCE_DATE_EPOCH:-}" ]]; then
  if [[ -e "$ROOT/.git" ]]; then
    SOURCE_DATE_EPOCH="$(git -C "$ROOT" show -s --format=%ct HEAD)"
  else
    SOURCE_DATE_EPOCH="$(date +%s)"
  fi
fi

mkdir -p "$OUT_DIR"
STAGING="$(mktemp -d "$OUT_DIR/.pack.XXXXXXXX")"
trap 'rm -rf "$STAGING"' EXIT

python3 - "$ROOT" "$STAGING/moyu_anki_overlay.ankiaddon" "$SOURCE_DATE_EPOCH" <<'PY'
import json
import sys
from time import gmtime
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(sys.argv[1])
manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
manifest["mod"] = int(sys.argv[3])
zip_time = gmtime(manifest["mod"])[:6]

with ZipFile(sys.argv[2], "w", compression=ZIP_DEFLATED) as package:
    for name in (
        "__init__.py",
        "overlay.py",
        "review_controller.py",
        "rich_card.py",
        "mac_window.py",
        "config_dialog.py",
        "config.json",
        "config.md",
    ):
        package.writestr(ZipInfo(name, zip_time), (root / name).read_bytes(), ZIP_DEFLATED)
    package.writestr(
        ZipInfo("manifest.json", zip_time),
        json.dumps(manifest, ensure_ascii=False) + "\n",
        ZIP_DEFLATED,
    )
PY

mv -f "$STAGING/moyu_anki_overlay.ankiaddon" "$OUT"
echo "Built: $OUT"
