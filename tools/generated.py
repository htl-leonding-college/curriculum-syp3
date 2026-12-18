"""Gemeinsames Schreiben erzeugter Artefakte (P3).

Erzeugte Dateien landen ausschließlich unter ``build/``, tragen einen
Kopfhinweis und werden bei jedem Build neu geschrieben. Eine Handänderung ist
damit beim nächsten Lauf verworfen.
"""

from __future__ import annotations

from pathlib import Path

from tools.curriculum import REPO_ROOT

BUILD_DIR = REPO_ROOT / "build"

MARKER = "GENERATED — do not edit."
DEFAULT_SOURCE = "curriculum.yaml"

COMMENT_PREFIX = {
    ".adoc": "//",
    ".puml": "'",
    ".txt": "#",
    # JSON kennt keinen Kommentar — der Hinweis steht dort im Feld "generated".
    ".json": None,
}


def marker(source: str = DEFAULT_SOURCE) -> str:
    return f"{MARKER} Quelle: {source}"


def write(
    relative: str | Path,
    body: str,
    *,
    build_dir: Path | None = None,
    source: str = DEFAULT_SOURCE,
) -> Path:
    """Schreibt ``body`` mit Kopfhinweis nach ``build/<relative>``."""
    target = (build_dir or BUILD_DIR) / Path(relative)
    target.parent.mkdir(parents=True, exist_ok=True)
    prefix = COMMENT_PREFIX.get(target.suffix, "#")
    header = f"{prefix} {marker(source)}\n" if prefix else ""
    target.write_text(header + body, encoding="utf-8")
    return target
