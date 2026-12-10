from pathlib import Path

from clawbench.tasks import _resolve_tasks_dir


def test_resolve_tasks_dir_rejects_env_without_tier_directory(tmp_path: Path, monkeypatch) -> None:
    missing = tmp_path / "missing-tasks"
    monkeypatch.setenv("CLAWBENCH_TASKS_DIR", str(missing))
    resolved = _resolve_tasks_dir()
    assert resolved != missing.resolve()
    assert (resolved / "tier1").is_dir()

    empty = tmp_path / "empty-tasks"
    empty.mkdir()
    monkeypatch.setenv("CLAWBENCH_TASKS_DIR", str(empty))
    resolved = _resolve_tasks_dir()
    assert resolved != empty.resolve()
    assert (resolved / "tier1").is_dir()

    files_only = tmp_path / "tier-files"
    files_only.mkdir()
    (files_only / "tier1").write_text("not a directory\n", encoding="utf-8")
    (files_only / "notes.txt").write_text("no tier directory\n", encoding="utf-8")
    monkeypatch.setenv("CLAWBENCH_TASKS_DIR", str(files_only))
    resolved = _resolve_tasks_dir()
    assert resolved != files_only.resolve()
    assert (resolved / "tier1").is_dir()


def test_resolve_tasks_dir_accepts_env_with_tier_directory(tmp_path: Path, monkeypatch) -> None:
    with_tier1 = tmp_path / "with-tier1"
    (with_tier1 / "tier1").mkdir(parents=True)
    monkeypatch.setenv("CLAWBENCH_TASKS_DIR", str(with_tier1))
    assert _resolve_tasks_dir() == with_tier1.resolve()

    with_later_tier = tmp_path / "with-tier3"
    (with_later_tier / "tier3").mkdir(parents=True)
    monkeypatch.setenv("CLAWBENCH_TASKS_DIR", str(with_later_tier))
    assert _resolve_tasks_dir() == with_later_tier.resolve()
