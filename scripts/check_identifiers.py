"""Report code names and asset paths written in docs/en that the project does not contain (report only)."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parent / "1123.pixel-metroidvania-maker"
CODE = re.compile(r"`([^`\r\n]+)`")
IDENT = re.compile(r"^[A-Z][A-Za-z0-9]+(?:\.[A-Za-z_][A-Za-z0-9_]*)*$")   # WorldData, RoomTemplate.order
PATH = re.compile(r"^Assets/[^\s<>*]+$")


def main():
    if not PROJECT.is_dir():
        print(f"Project not found at {PROJECT}; identifier check skipped.")
        return 0
    source = "\n".join(p.read_text(encoding="utf-8", errors="ignore")
                       for p in (PROJECT / "Assets").rglob("*.cs"))
    missing = []
    for page in sorted((ROOT / "docs/en").rglob("*.md")):
        for token in CODE.findall(page.read_text(encoding="utf-8-sig")):
            token = token.strip()
            if PATH.match(token):
                if not (PROJECT / token.rstrip("/")).exists():
                    missing.append((page.relative_to(ROOT).as_posix(), token))
            elif IDENT.match(token) and any(c.islower() for c in token):
                if any(re.search(r"\b" + re.escape(part) + r"\b", source) is None for part in token.split(".")):
                    missing.append((page.relative_to(ROOT).as_posix(), token))
    report = {"missing": [{"page": p, "token": t} for p, t in missing]}
    out = ROOT / ".build/identifier-check.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    for p, t in missing:
        print(f"Not in project: {p}: `{t}`")
    print(f"Identifier check: {len(missing)} name(s) or path(s) not found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
