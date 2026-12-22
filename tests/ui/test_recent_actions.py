# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Recent-project actions and start-page synchronization."""

from __future__ import annotations

from pathlib import Path

from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.recent_actions import RecentProjectActions
from antennadesk.ui.recent_projects import InMemoryRecentProjectsStore, RecentProject


class _StartPage:
    def __init__(self) -> None:
        self.entries: tuple[RecentProject, ...] = ()

    def set_recent_projects(self, entries: tuple[RecentProject, ...]) -> None:
        self.entries = tuple(entries)


def _actions(
    store: InMemoryRecentProjectsStore,
    *,
    open_result: bool = True,
) -> tuple[
    RecentProjectActions,
    _StartPage,
    list[str],
    list[tuple[Path, bool]],
]:
    page = _StartPage()
    errors: list[str] = []
    opened: list[tuple[Path, bool]] = []

    def open_path(path: Path, missing: bool) -> bool:
        opened.append((path, missing))
        return open_result

    actions = RecentProjectActions(
        store=store,
        start_page=page,  # type: ignore[arg-type]
        parent=object(),  # type: ignore[arg-type]
        translator=Translator(Language.ENGLISH),
        open_path=open_path,
        show_error=errors.append,
    )
    return actions, page, errors, opened


def test_refresh_and_remove_sync_the_start_page(tmp_path: Path) -> None:
    path = tmp_path / "a.antennadesk"
    path.write_text("", encoding="utf-8")
    entry = RecentProject(path.resolve(), "A", "2026-12-22T00:00:00+00:00")
    store = InMemoryRecentProjectsStore((entry,))
    actions, page, errors, opened = _actions(store)

    actions.refresh()
    assert page.entries == store.load()
    assert errors == []
    assert opened == []

    actions.remove(path)
    assert store.load() == ()
    assert page.entries == ()


def test_open_existing_path_uses_the_missing_flag(tmp_path: Path) -> None:
    path = tmp_path / "exists.antennadesk"
    path.write_text("", encoding="utf-8")
    store = InMemoryRecentProjectsStore(
        (RecentProject(path.resolve(), "Exists", "2026-12-22T00:00:00+00:00"),)
    )
    actions, page, errors, opened = _actions(store)

    assert actions.open(path) is True
    assert opened == [(path, True)]
    assert errors == []
    assert page.entries == ()


def test_open_missing_path_reports_error_and_removes_entry(tmp_path: Path) -> None:
    path = tmp_path / "missing.antennadesk"
    store = InMemoryRecentProjectsStore(
        (RecentProject(path.resolve(), "Missing", "2026-12-22T00:00:00+00:00"),)
    )
    actions, page, errors, opened = _actions(store)

    assert actions.open(path) is False
    assert opened == []
    assert len(errors) == 1
    assert path.name in errors[0]
    assert store.load() == ()
    assert page.entries == ()


def test_restore_last_skips_when_a_project_is_open_or_list_empty() -> None:
    store = InMemoryRecentProjectsStore(
        (RecentProject(Path("/missing.antennadesk"), "Missing", "2026-12-22"),)
    )
    actions, page, errors, opened = _actions(store)

    assert actions.restore_last(has_project=True) is None
    assert opened == []
    assert errors == []
    assert page.entries == ()

    empty = InMemoryRecentProjectsStore()
    empty_actions, _, _, empty_opened = _actions(empty)
    assert empty_actions.restore_last(has_project=False) is None
    assert empty_opened == []


def test_restore_last_cleans_a_missing_recent_file(tmp_path: Path) -> None:
    path = tmp_path / "gone.antennadesk"
    store = InMemoryRecentProjectsStore(
        (RecentProject(path.resolve(), "Gone", "2026-12-22T00:00:00+00:00"),)
    )
    actions, page, errors, opened = _actions(store)

    assert actions.restore_last(has_project=False) == "status.recent_missing"
    assert opened == []
    assert errors == []
    assert store.load() == ()
    assert page.entries == ()


def test_restore_last_removes_when_open_fails(tmp_path: Path) -> None:
    path = tmp_path / "fails.antennadesk"
    path.write_text("", encoding="utf-8")
    store = InMemoryRecentProjectsStore(
        (RecentProject(path.resolve(), "Fails", "2026-12-22T00:00:00+00:00"),)
    )
    actions, page, errors, opened = _actions(store, open_result=False)

    assert actions.restore_last(has_project=False) == "status.recent_missing"
    assert opened == [(path, False)]
    assert errors == []
    assert store.load() == ()
    assert page.entries == ()


def test_restore_last_opens_a_valid_file_without_dropping_it(tmp_path: Path) -> None:
    path = tmp_path / "valid.antennadesk"
    path.write_text("", encoding="utf-8")
    entry = RecentProject(path.resolve(), "Valid", "2026-12-22T00:00:00+00:00")
    store = InMemoryRecentProjectsStore((entry,))
    actions, page, errors, opened = _actions(store, open_result=True)

    assert actions.restore_last(has_project=False) is None
    assert opened == [(path, False)]
    assert errors == []
    assert store.load() == (entry,)
    assert page.entries == ()
