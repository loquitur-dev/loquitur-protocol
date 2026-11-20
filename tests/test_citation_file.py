"""CITATION.cff names the release the repository carries, and dates it only when it is released.

GitHub shows the file as "Cite this repository". Its `version` is the version
`PROTOCOL_RELEASE.json` gives. Its `date-released` is the date in the heading of that version in
`CHANGELOG.md`, and is absent while that heading carries no date: the date is set in the commit
the release tag names, as `docs/maintainers/releasing.md` says.
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml
from conftest import release_files

ROOT = Path(__file__).resolve().parents[1]
TOOL = release_files()


def _citation() -> dict:
    return yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))


def _changelog_date(current: str) -> str | None:
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    heading = re.search(rf"^## \[{re.escape(current)}\](?: - (\d{{4}}-\d{{2}}-\d{{2}}))?$", changelog, re.M | re.ASCII)
    assert heading is not None, f"CHANGELOG.md has no section ## [{current}]"
    return heading[1]


def test_the_citation_names_the_version_of_the_release() -> None:
    assert str(_citation()["version"]) == TOOL.version(ROOT)


def test_the_citation_is_dated_as_the_changelog_heading_is() -> None:
    citation = _citation()
    date = _changelog_date(TOOL.version(ROOT))
    released = citation.get("date-released")
    assert (None if released is None else str(released)) == date, (
        f"CITATION.cff date-released is {released!r}, the CHANGELOG.md heading gives {date!r}"
    )
