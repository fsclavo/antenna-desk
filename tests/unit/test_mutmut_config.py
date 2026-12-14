# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Configuration and artifact guards for the weekly mutation job (QG2)."""

from __future__ import annotations

import importlib.util
import sys
import tomllib
from pathlib import Path
from types import ModuleType

from _pytest.capture import CaptureFixture

ROOT = Path(__file__).resolve().parents[2]
PYPROJECT = ROOT / "pyproject.toml"
MUTATION_WORKFLOW = ROOT / ".github" / "workflows" / "mutation.yml"
VALIDATION_PLAN = ROOT / "docs" / "VALIDATION_PLAN.md"
EXPECTED_SOURCE_PATHS = (
    "src/antennadesk/domain/design/formulas.py",
    "src/antennadesk/domain/design/intent.py",
    "src/antennadesk/domain/design/frequency_scale.py",
    "src/antennadesk/domain/antennas/dipole.py",
)


def _mutmut_config() -> dict[str, object]:
    data = tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))
    config = data["tool"]["mutmut"]
    assert isinstance(config, dict)
    return config


def _load_script_module(name: str, path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(f"mutation_probe_{name}", path)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _copied(entry: Path, module: Path) -> bool:
    return module == entry or entry in module.parents


def test_mutmut_copies_every_package_module() -> None:
    config = _mutmut_config()
    source_paths = [Path(value) for value in config["source_paths"]]  # type: ignore[union-attr]
    also_copy = [Path(value) for value in config["also_copy"]]  # type: ignore[union-attr]

    assert [path.as_posix() for path in source_paths] == list(EXPECTED_SOURCE_PATHS)
    entries = [*source_paths, *also_copy]
    for entry in entries:
        assert (ROOT / entry).exists(), entry

    missing: list[str] = []
    for module in sorted((ROOT / "src" / "antennadesk").rglob("*.py")):
        relative = module.relative_to(ROOT)
        if not any(_copied(entry, relative) for entry in entries):
            missing.append(relative.as_posix())
    assert not missing, f"modules missing from the mutmut working copy: {missing}"

    package_copy = [entry for entry in also_copy if (ROOT / entry).is_dir()]
    assert Path("src/antennadesk") in package_copy


def test_mutmut_disables_pytest_qt_for_the_domain_selection() -> None:
    config = _mutmut_config()
    args = [str(value) for value in config["pytest_add_cli_args"]]  # type: ignore[union-attr]
    assert "--ignore=tests/unit/domain/design/test_evidence.py" in args
    assert "-p" in args
    assert args[args.index("-p") + 1] == "no:pytest-qt"
    selection = [str(value) for value in config["pytest_add_cli_args_test_selection"]]  # type: ignore[union-attr]
    assert selection == ["tests/unit/domain/design", "tests/unit/domain/test_dipole.py"]


def test_mutation_workflow_has_no_false_green_path() -> None:
    text = MUTATION_WORKFLOW.read_text(encoding="utf-8")
    active_lines = [line for line in text.splitlines() if not line.strip().startswith("#")]
    assert all("continue-on-error" not in line for line in active_lines)
    assert "|| true" not in text
    assert "uv run mutmut run --max-children 4" in text
    assert "uv run mutmut results --all 1 > mutation-results.txt" in text
    assert "scripts/check_mutation_results.py mutation-results.txt" in text
    assert "if-no-files-found: error" in text


def test_mutation_results_validator_accepts_scored_artifact(
    tmp_path: Path,
    capsys: CaptureFixture[str],
) -> None:
    module = _load_script_module(
        "check_mutation_results",
        ROOT / "scripts" / "check_mutation_results.py",
    )
    artifact = tmp_path / "mutation-results.txt"
    artifact.write_text(
        "\n".join(
            [
                "    antennadesk.domain.design.formulas.x_half__mutmut_1: killed",
                "    antennadesk.domain.design.formulas.x_half__mutmut_2: survived",
                "    antennadesk.domain.design.formulas.x_half__mutmut_3: timeout",
            ]
        ),
        encoding="utf-8",
    )

    assert module.main([str(artifact)]) == 0
    output = capsys.readouterr().out
    assert "total: 3" in output
    assert "killed: 1" in output
    assert "survived: 1" in output
    assert "not checked: 0" in output
    assert "timeout: 1" in output


def test_mutation_results_validator_rejects_empty_and_not_checked(
    tmp_path: Path,
    capsys: CaptureFixture[str],
) -> None:
    module = _load_script_module(
        "check_mutation_results",
        ROOT / "scripts" / "check_mutation_results.py",
    )
    empty = tmp_path / "empty.txt"
    empty.write_text("", encoding="utf-8")
    assert module.main([str(empty)]) == 1
    error = capsys.readouterr().err
    assert "no scored mutants" in error
    assert "no recognizable" in error

    not_checked = tmp_path / "not-checked.txt"
    not_checked.write_text(
        "\n".join(
            [
                "    antennadesk.domain.design.formulas.x_half__mutmut_1: killed",
                "    antennadesk.domain.design.formulas.x_half__mutmut_2: not checked",
            ]
        ),
        encoding="utf-8",
    )
    assert module.main([str(not_checked)]) == 1
    captured = capsys.readouterr()
    assert "not checked: 1" in captured.out
    assert "not-checked mutants" in captured.err

    garbage = tmp_path / "garbage.txt"
    garbage.write_text("Error: BadTestExecutionCommandsException\n", encoding="utf-8")
    assert module.main([str(garbage)]) == 1
    assert "no recognizable" in capsys.readouterr().err


def test_mutation_docs_record_the_repaired_baseline_and_pending_ci_window() -> None:
    text = VALIDATION_PLAN.read_text(encoding="utf-8")
    section = text.split("## Mutation testing", 1)[1].split("## ", 1)[0]

    assert "2026-12-14" in section
    assert "523" in section
    assert "429" in section
    assert "94" in section
    assert "not checked" in section
    assert "QG2" in section
    assert "no:pytest-qt" in section
    assert "src/antennadesk" in section
    assert "pending" in section.lower()
