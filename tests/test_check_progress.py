import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from check_progress import check, main  # noqa: E402

LOG_BODY = "# 003. Two Sum\n\n## My approach\nx\n\n## Complexity\nx\n\n## Hints needed\nx\n\n## Feedback\nx\n"


@pytest.fixture
def repo(tmp_path):
    shutil.copy(ROOT / "README.md", tmp_path / "README.md")
    (tmp_path / "logs").mkdir()
    shutil.copy(ROOT / "logs" / "TEMPLATE.md", tmp_path / "logs" / "TEMPLATE.md")
    return tmp_path


def mark_two_sum(root, date="2026-12-14", log="[log](logs/003-two-sum.md)", count="1"):
    readme = root / "README.md"
    text = readme.read_text()
    old = "| 3 | [Two Sum](https://leetcode.com/problems/two-sum/) | 1 | | |"
    assert old in text
    text = text.replace(old, f"| 3 | [Two Sum](https://leetcode.com/problems/two-sum/) | 1 | {date} | {log} |")
    text = text.replace("**Solved: 0 / 75**", f"**Solved: {count} / 75**")
    readme.write_text(text)


def test_real_repo_is_consistent():
    assert check(ROOT) == []


def test_readme_lists_75_unique_leetcode_problems():
    rows = [l for l in (ROOT / "README.md").read_text().splitlines() if l.startswith("| ") and l[2].isdigit()]
    assert len(rows) == 75
    leetcode_numbers = [r.split("|")[3].strip() for r in rows]
    assert len(set(leetcode_numbers)) == 75


def test_template_has_required_sections():
    text = (ROOT / "logs" / "TEMPLATE.md").read_text()
    for section in ("## My approach", "## Complexity", "## Hints needed", "## Feedback"):
        assert section in text


def test_fresh_copy_passes(repo):
    assert check(repo) == []


def test_solved_problem_with_log_passes(repo):
    mark_two_sum(repo)
    (repo / "logs" / "003-two-sum.md").write_text(LOG_BODY)
    assert check(repo) == []


def test_missing_log_file_fails(repo):
    mark_two_sum(repo)
    assert any("does not exist" in e for e in check(repo))


def test_wrong_count_fails(repo):
    mark_two_sum(repo, count="0")
    (repo / "logs" / "003-two-sum.md").write_text(LOG_BODY)
    assert any("solved count" in e for e in check(repo))


def test_date_without_log_fails(repo):
    mark_two_sum(repo, log="")
    assert any("both a date and a log" in e for e in check(repo))


def test_bad_date_fails(repo):
    mark_two_sum(repo, date="14/12/2026")
    (repo / "logs" / "003-two-sum.md").write_text(LOG_BODY)
    assert any("YYYY-MM-DD" in e for e in check(repo))


def test_misnamed_log_fails(repo):
    mark_two_sum(repo, log="[log](logs/two-sum.md)")
    (repo / "logs" / "two-sum.md").write_text(LOG_BODY)
    assert any("should start with logs/003-" in e for e in check(repo))


def test_log_missing_section_fails(repo):
    mark_two_sum(repo)
    (repo / "logs" / "003-two-sum.md").write_text("# 003. Two Sum\n\n## My approach\nx\n")
    errors = check(repo)
    assert any("'## Complexity'" in e for e in errors)


def test_unlinked_log_fails(repo):
    (repo / "logs" / "010-3sum.md").write_text(LOG_BODY)
    assert any("not linked" in e for e in check(repo))


def test_missing_row_fails(repo):
    readme = repo / "README.md"
    readme.write_text("\n".join(l for l in readme.read_text().splitlines() if not l.startswith("| 75 |")))
    assert any("1 to 75" in e for e in check(repo))


def test_missing_readme_fails(tmp_path):
    assert check(tmp_path) == ["README.md is missing"]


def test_main_exit_codes(repo, capsys):
    assert main(["x", str(repo)]) == 0
    assert "progress OK" in capsys.readouterr().out
    mark_two_sum(repo)
    assert main(["x", str(repo)]) == 1
