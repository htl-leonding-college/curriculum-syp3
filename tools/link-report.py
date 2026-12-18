#!/usr/bin/env python3
"""Bericht über die externen Adressen aus Stoffkatalog und Begriffsbestimmungen.

Von Hand gestartet; kein Teil der Pipeline und immer Exit-Code 0 (K8). Manche
Server weisen automatische Abfragen ab (401, 403, 429): das ist kein toter
Verweis, sondern im Browser nachzusehen.
"""

from __future__ import annotations

import argparse
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Callable
from urllib.parse import urldefrag

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.catalogue import Catalogue, Glossary, Link, load_catalogue, load_glossary  # noqa: E402
from tools.curriculum import DEFAULT_PATH, load  # noqa: E402

TIMEOUT = 15
REFUSED = (401, 403, 429)
USER_AGENT = "Mozilla/5.0 (link check)"

#: Liefert Statuscode und Seitentext; 0, wenn der Server nicht erreichbar ist.
Fetch = Callable[[str], tuple[int, str]]


def fetch(url: str) -> tuple[int, str]:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            return response.status, response.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as error:
        return error.code, ""
    except (urllib.error.URLError, TimeoutError, OSError):
        return 0, ""


def collect(catalogue: Catalogue | None, glossary: Glossary | None) -> dict[str, list[str]]:
    """Adresse -> Fundstellen, jede Adresse einmal."""
    found: dict[str, list[str]] = {}
    for entry in catalogue.entries if catalogue else ():
        for plan in entry.declared.values():
            for link in plan.links:
                found.setdefault(link.url, []).append(f"Eintrag '{entry.id}'")
    for term in glossary.terms if glossary else ():
        if isinstance(term.source, Link):
            found.setdefault(term.source.url, []).append(f"Begriff '{term.id}'")
    return found


def judge(url: str, fetcher: Fetch) -> str:
    """``ok``, ``nachsehen (…)`` oder ``tot (…)``."""
    address, fragment = urldefrag(url)
    status, body = fetcher(address)
    if status in REFUSED:
        return f"nachsehen ({status}, Server weist die Abfrage ab)"
    if status == 0:
        return "tot (nicht erreichbar)"
    if status >= 400:
        return f"tot ({status})"
    if fragment and f'id="{fragment}"' not in body:
        return f"nachsehen (Sprungmarke #{fragment} nicht gefunden)"
    return "ok"


def main(argv: list[str] | None = None, fetcher: Fetch = fetch) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--curriculum", type=Path, default=DEFAULT_PATH)
    args = parser.parse_args(argv)
    model = load(args.curriculum)
    addresses = collect(load_catalogue(model), load_glossary(model))
    conspicuous = 0
    for url, places in addresses.items():
        verdict = judge(url, fetcher)
        conspicuous += verdict != "ok"
        print(f"{verdict}: {url} — {', '.join(places)}")
    print(f"\n{len(addresses)} Adressen, {conspicuous} auffällig", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
