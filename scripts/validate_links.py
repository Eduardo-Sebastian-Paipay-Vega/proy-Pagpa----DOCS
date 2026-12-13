#!/usr/bin/env python3
"""
Validador automático de integridad documental para proy-Pagpa----DOCS:
  1. Verifica que no existan enlaces relativos rotos en ningún archivo .md.
  2. Verifica que no existan enlaces locales file:/// remanentes.
  3. Escanea en busca de posibles secretos o tokens expuestos.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

LINK_RE = re.compile(
    r'(!?\[[^\]]*\])\(((?:[^()\s]+|\([^()\s]*\))+(?:\s+(?:[^()"\s]+|\([^()\s]*\))+)?)(?:\s+"[^"]*")?\)'
)
SECRET_RE = re.compile(
    r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|AIza[0-9A-Za-z\-_]{30,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)"
)


def main() -> int:
    broken_links: list[str] = []
    file_uris: list[str] = []
    secret_hits: list[str] = []

    md_files = sorted(ROOT.rglob("*.md"))
    for md in md_files:
        if ".git" in md.parts:
            continue
        rel_md = md.relative_to(ROOT).as_posix()
        text = md.read_text(encoding="utf-8", errors="replace")

        # Escaneo de secretos en archivos .md
        for i, line in enumerate(text.splitlines(), start=1):
            if SECRET_RE.search(line):
                secret_hits.append(f"{rel_md}:{i}")

        in_fence = False
        fence_char = ""
        for line_no, line in enumerate(text.splitlines(), start=1):
            stripped = line.lstrip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                marker = stripped[:3]
                if not in_fence:
                    in_fence = True
                    fence_char = marker
                elif marker == fence_char:
                    in_fence = False
                    fence_char = ""
                continue
            if in_fence:
                continue

            for m in LINK_RE.finditer(line):
                target = m.group(2).strip()
                if target.lower().startswith("file:///"):
                    file_uris.append(f"{rel_md}:{line_no} -> {target}")
                    continue
                if (
                    target.startswith(("http://", "https://", "mailto:", "tel:", "data:", "#"))
                    or "{{" in target
                ):
                    continue

                path_part = unquote(target.split("#", 1)[0])
                if not path_part:
                    continue
                resolved = (md.parent / path_part).resolve()
                if not resolved.exists():
                    broken_links.append(f"{rel_md}:{line_no} -> {target}")

    # Escaneo de secretos también en .json y .yaml/.yml
    for ext in ("*.json", "*.yaml", "*.yml"):
        for f in ROOT.rglob(ext):
            if ".git" in f.parts:
                continue
            txt = f.read_text(encoding="utf-8", errors="replace")
            if SECRET_RE.search(txt):
                secret_hits.append(f.relative_to(ROOT).as_posix())

    print(f"Archivos Markdown analizados: {len(md_files)}")
    print(f"Enlaces file:/// remanentes: {len(file_uris)}")
    print(f"Enlaces relativos rotos: {len(broken_links)}")
    print(f"Posibles secretos detectados: {len(secret_hits)}")

    if file_uris:
        print("\n[ERROR] Enlaces file:/// detectados:")
        for item in file_uris[:30]:
            print(f"  - {item}")
    if broken_links:
        print("\n[ERROR] Enlaces relativos rotos:")
        for item in broken_links[:50]:
            print(f"  - {item}")
    if secret_hits:
        print("\n[ERROR] Posibles secretos detectados:")
        for item in secret_hits[:20]:
            print(f"  - {item}")

    return 1 if (file_uris or broken_links or secret_hits) else 0


if __name__ == "__main__":
    sys.exit(main())
