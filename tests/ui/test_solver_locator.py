# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import sys
from pathlib import Path

import pytest

from antennadesk.ui import solver_locator


def test_configured_solver_wins(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    name = solver_locator._executable_name()
    configured = tmp_path / "configured-nec2c"
    bundled = tmp_path / "bundle" / name
    on_path = tmp_path / f"path-{name}"
    bundled.parent.mkdir()
    for executable in (configured, bundled, on_path):
        executable.write_text("", encoding="utf-8")
    monkeypatch.setenv("NEC2C", str(configured))
    monkeypatch.setattr(sys, "executable", str(tmp_path / "bundle" / "python"))
    monkeypatch.setattr(solver_locator.shutil, "which", lambda name: str(on_path))

    assert solver_locator.find_nec2c() == configured.resolve()


def test_bundled_solver_wins_over_path(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    name = solver_locator._executable_name()
    bundled = tmp_path / "bundle" / name
    on_path = tmp_path / f"path-{name}"
    bundled.parent.mkdir()
    bundled.write_text("", encoding="utf-8")
    on_path.write_text("", encoding="utf-8")
    monkeypatch.delenv("NEC2C", raising=False)
    monkeypatch.setattr(sys, "executable", str(bundled.parent / "python"))
    monkeypatch.setattr(solver_locator.shutil, "which", lambda name: str(on_path))

    assert solver_locator.find_nec2c() == bundled


def test_path_solver_is_used_when_nothing_is_bundled(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    name = solver_locator._executable_name()
    on_path = tmp_path / f"path-{name}"
    on_path.write_text("", encoding="utf-8")
    monkeypatch.delenv("NEC2C", raising=False)
    monkeypatch.setattr(sys, "executable", str(tmp_path / "bundle" / "python"))
    monkeypatch.setattr(solver_locator.shutil, "which", lambda name: str(on_path))

    assert solver_locator.find_nec2c() == on_path.resolve()


def test_missing_configured_solver_falls_through_to_none(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    fake_module = tmp_path / "repo" / "src" / "antennadesk" / "ui" / "solver_locator.py"
    monkeypatch.setenv("NEC2C", str(tmp_path / "missing-nec2c"))
    monkeypatch.setattr(sys, "executable", str(tmp_path / "bundle" / "python"))
    monkeypatch.setattr(solver_locator.shutil, "which", lambda name: None)
    monkeypatch.setattr(solver_locator, "__file__", str(fake_module))
    monkeypatch.chdir(tmp_path)

    assert solver_locator.find_nec2c() is None


def test_repo_root_solver_is_used_as_a_last_resort(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    name = solver_locator._executable_name()
    repo = tmp_path / "repo"
    fake_module = repo / "src" / "antennadesk" / "ui" / "solver_locator.py"
    expected = repo / "spikes" / "phase0" / "build" / name
    expected.parent.mkdir(parents=True)
    expected.write_text("", encoding="utf-8")
    monkeypatch.delenv("NEC2C", raising=False)
    monkeypatch.setattr(sys, "executable", str(tmp_path / "bundle" / "python"))
    monkeypatch.setattr(solver_locator.shutil, "which", lambda name: None)
    monkeypatch.setattr(solver_locator, "__file__", str(fake_module))
    monkeypatch.chdir(tmp_path)

    assert solver_locator.find_nec2c() == expected


def test_working_directory_solver_is_used_as_a_last_resort(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    name = solver_locator._executable_name()
    workdir = tmp_path / "work"
    expected = workdir / "spikes" / "phase0" / "build" / name
    expected.parent.mkdir(parents=True)
    expected.write_text("", encoding="utf-8")
    fake_module = tmp_path / "repo" / "src" / "antennadesk" / "ui" / "solver_locator.py"
    monkeypatch.delenv("NEC2C", raising=False)
    monkeypatch.setattr(sys, "executable", str(tmp_path / "bundle" / "python"))
    monkeypatch.setattr(solver_locator.shutil, "which", lambda name: None)
    monkeypatch.setattr(solver_locator, "__file__", str(fake_module))
    monkeypatch.chdir(workdir)

    assert solver_locator.find_nec2c() == expected


def test_configured_momwire_wins(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    name = solver_locator._momwire_name()
    configured = tmp_path / "configured-momwire"
    bundled = tmp_path / "bundle" / name
    bundled.parent.mkdir()
    configured.write_text("", encoding="utf-8")
    bundled.write_text("", encoding="utf-8")
    monkeypatch.setenv("ANTENNADESK_MOMWIRE", str(configured))
    monkeypatch.setattr(sys, "executable", str(bundled.parent / "python"))
    monkeypatch.setattr(solver_locator.shutil, "which", lambda name: None)

    assert solver_locator.find_momwire() == configured.resolve()


def test_bundled_momwire_is_found_next_to_python(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    name = solver_locator._momwire_name()
    bundled = tmp_path / "bundle" / name
    bundled.parent.mkdir()
    bundled.write_text("", encoding="utf-8")
    monkeypatch.delenv("ANTENNADESK_MOMWIRE", raising=False)
    monkeypatch.setattr(sys, "executable", str(bundled.parent / "python"))
    monkeypatch.setattr(solver_locator.shutil, "which", lambda name: None)

    assert solver_locator.find_momwire() == bundled


def test_missing_momwire_returns_none(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    monkeypatch.delenv("ANTENNADESK_MOMWIRE", raising=False)
    monkeypatch.setattr(sys, "executable", str(tmp_path / "bundle" / "python"))
    monkeypatch.setattr(solver_locator.shutil, "which", lambda name: None)

    assert solver_locator.find_momwire() is None


def test_momwire_is_found_next_to_a_symlinked_venv_python(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    if sys.platform == "win32":
        pytest.skip("symlink creation needs extra privileges on Windows")
    real_python = tmp_path / "real" / "python"
    real_python.parent.mkdir()
    real_python.write_text("", encoding="utf-8")
    venv_bin = tmp_path / "venv" / "bin"
    venv_bin.mkdir(parents=True)
    venv_python = venv_bin / "python"
    venv_python.symlink_to(real_python)
    worker = venv_bin / solver_locator._momwire_name()
    worker.write_text("", encoding="utf-8")
    monkeypatch.delenv("ANTENNADESK_MOMWIRE", raising=False)
    monkeypatch.setattr(sys, "executable", str(venv_python))
    monkeypatch.setattr(solver_locator.shutil, "which", lambda name: None)

    assert solver_locator.find_momwire() == worker.resolve()
