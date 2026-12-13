import sys
import xml.dom.minidom
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import update_profile as up  # noqa: E402

NOW = datetime(2026, 12, 13, tzinfo=timezone.utc)


def repo(name, pushed, fork=False, stars=0, desc="d", homepage=None, private=False):
    return {"name": name, "pushed_at": pushed, "fork": fork, "stargazers_count": stars,
            "description": desc, "homepage": homepage, "private": private,
            "html_url": f"https://github.com/kmmehedihassan/{name}"}


def test_pick_latest_skips_forks_excluded_and_private():
    repos = [
        repo("exam-portal", "2026-12-13T10:00:00Z"),
        repo("GitNexus", "2026-12-12T10:00:00Z", fork=True),
        repo("kmmehedihassan", "2026-12-11T10:00:00Z"),
        repo("secret", "2026-12-10T10:00:00Z", private=True),
        repo("Jogaar", "2026-12-07T10:00:00Z"),
    ]
    assert [r["name"] for r in up.pick_latest(repos)] == ["exam-portal", "Jogaar"]


@pytest.mark.parametrize("pushed,expected", [
    ("2026-12-13T01:00:00Z", "today"),
    ("2026-12-12T00:00:00Z", "yesterday"),
    ("2026-12-01T00:00:00Z", "12 days ago"),
    ("2026-09-01T00:00:00Z", "3 months ago"),
])
def test_humanize_age(pushed, expected):
    assert up.humanize_age(pushed, NOW) == expected


def test_render_latest_links_each_row_to_its_repo():
    md = up.render_latest([repo("Jogaar", "2026-12-07T00:00:00Z"), repo("GoEvent", "2026-12-08T00:00:00Z")], NOW)
    assert '<a href="https://github.com/kmmehedihassan/Jogaar"><img src="./assets/latest/row-0.svg"' in md
    assert "row-1.svg" in md and "Refreshed automatically on 13 Dec 2026" in md


def test_row_svg_is_valid_and_escaped():
    r = repo("a&b", "2026-12-12T00:00:00Z", desc="uses <tags> & \"quotes\"" + " x" * 60, stars=4)
    r["language"] = "Python"
    svg = up.build_row_svg(r, 0, NOW)
    xml.dom.minidom.parseString(svg)
    assert "yesterday" in svg and "★ 4" in svg and "…" in svg


def test_write_latest_rows_replaces_old_files(tmp_path):
    (tmp_path / "row-7.svg").write_text("stale")
    n = up.write_latest_rows([repo("x", "2026-12-12T00:00:00Z")], NOW, tmp_path)
    assert n == 1 and sorted(p.name for p in tmp_path.iterdir()) == ["row-0.svg"]


def test_replace_section_keeps_surroundings():
    text = f"top\n{up.LATEST_START}\nold\n{up.LATEST_END}\nbottom"
    out = up.replace_section(text, "new")
    assert out == f"top\n{up.LATEST_START}\nnew\n{up.LATEST_END}\nbottom"


def test_replace_section_missing_markers():
    with pytest.raises(ValueError):
        up.replace_section("no markers here", "new")


def test_top_languages_drops_markup_and_sums_to_100():
    langs = up.top_languages(Counter({"Python": 600, "JavaScript": 400, "HTML": 9999}))
    assert langs == [("Python", 60.0), ("JavaScript", 40.0)]


def test_stats_svg_is_valid_xml():
    stats = up.summarise([repo("a", "2026-12-01T00:00:00Z", stars=3), repo("b", "2026-12-01T00:00:00Z", fork=True, stars=50)],
                         Counter({"Python": 10, "TypeScript": 5}), 1234, 7)
    assert stats["stars"] == 3 and stats["repos"] == 1
    svg = up.build_stats_svg(stats)
    xml.dom.minidom.parseString(svg)  # raises if malformed
    assert "1.2k" in svg and "Python" in svg


def test_stats_svg_handles_no_languages():
    svg = up.build_stats_svg({"repos": 0, "stars": 0, "followers": 0, "contributions": 0, "languages": []})
    xml.dom.minidom.parseString(svg)


def test_stats_svg_placeholder_values():
    svg = up.build_stats_svg({"repos": 40, "stars": None, "followers": 7, "contributions": None, "languages": []})
    xml.dom.minidom.parseString(svg)
    assert "—" in svg and "Refreshing on first run" in svg
