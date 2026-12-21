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
QUALITY_GATES = ROOT / "docs" / "QUALITY_GATES.md"
ALLOWLIST = ROOT / "scripts" / "mutation_excluded_mutants.txt"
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


def _allowlist(tmp_path: Path, *names: str) -> Path:
    path = tmp_path / "allowlist.txt"
    path.write_text(
        "# test allowlist\n" + "\n".join(names) + "\n",
        encoding="utf-8",
    )
    return path


def test_mutation_allowlist_contains_documented_survivors() -> None:
    module = _load_script_module(
        "check_mutation_results",
        ROOT / "scripts" / "check_mutation_results.py",
    )
    text = ALLOWLIST.read_text(encoding="utf-8")
    excluded = module.load_excluded_mutants(ALLOWLIST)

    assert "Message, name, and typing-only mutants (104)" in text
    assert "Equivalent mutants (2)" in text
    assert "Defensive guards (3)" in text
    assert len(excluded) == 109
    assert all(name.startswith("antennadesk.domain.") for name in excluded)
    assert all("__mutmut_" in name for name in excluded)
    non_comment = [
        line for line in text.splitlines() if line.strip() and not line.strip().startswith("#")
    ]
    assert len(non_comment) == 109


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
                "    antennadesk.domain.design.formulas.x_half__mutmut_3: killed",
            ]
        ),
        encoding="utf-8",
    )
    allowlist = _allowlist(tmp_path, "antennadesk.domain.design.formulas.x_half__mutmut_2")

    assert module.main(["--allowlist", str(allowlist), str(artifact)]) == 0
    output = capsys.readouterr().out
    assert "total: 3" in output
    assert "killed: 2" in output
    assert "survived: 1" in output
    assert "not checked: 0" in output
    assert "behavioral score: 100.00%" in output
    assert "documented excluded: 1" in output
    assert "behavioral survivors: 0" in output


def test_mutation_results_validator_rejects_unexplained_survivor_and_low_score(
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
                "    antennadesk.domain.design.formulas.x_half__mutmut_2: killed",
                "    antennadesk.domain.design.formulas.x_half__mutmut_3: survived",
            ]
        ),
        encoding="utf-8",
    )
    allowlist = _allowlist(tmp_path)

    assert module.main(["--allowlist", str(allowlist), str(artifact)]) == 1
    captured = capsys.readouterr()
    assert "behavioral score: 66.67%" in captured.out
    assert "behavioral survivors: 1" in captured.out
    assert (
        "unexplained survivor: antennadesk.domain.design.formulas.x_half__mutmut_3" in captured.out
    )
    assert "below 100.00%" in captured.err
    assert "1 unexplained survivor" in captured.err


def test_mutation_results_validator_rejects_stale_allowlist_entry(
    tmp_path: Path,
    capsys: CaptureFixture[str],
) -> None:
    module = _load_script_module(
        "check_mutation_results",
        ROOT / "scripts" / "check_mutation_results.py",
    )
    artifact = tmp_path / "mutation-results.txt"
    artifact.write_text(
        "    antennadesk.domain.design.formulas.x_half__mutmut_1: killed\n",
        encoding="utf-8",
    )
    allowlist = _allowlist(tmp_path, "antennadesk.domain.design.formulas.x_removed__mutmut_1")

    assert module.main(["--allowlist", str(allowlist), str(artifact)]) == 1
    error = capsys.readouterr().err
    assert "absent from the artifact" in error
    assert "x_removed__mutmut_1" in error

    killed_allowlist = _allowlist(
        tmp_path,
        "antennadesk.domain.design.formulas.x_half__mutmut_1",
    )
    assert module.main(["--allowlist", str(killed_allowlist), str(artifact)]) == 1
    error = capsys.readouterr().err
    assert "are not survivors" in error
    assert "x_half__mutmut_1: killed" in error


def test_mutation_results_validator_rejects_empty_and_not_checked(
    tmp_path: Path,
    capsys: CaptureFixture[str],
) -> None:
    module = _load_script_module(
        "check_mutation_results",
        ROOT / "scripts" / "check_mutation_results.py",
    )
    allowlist = _allowlist(tmp_path)
    empty = tmp_path / "empty.txt"
    empty.write_text("", encoding="utf-8")
    assert module.main(["--allowlist", str(allowlist), str(empty)]) == 1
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
    assert module.main(["--allowlist", str(allowlist), str(not_checked)]) == 1
    captured = capsys.readouterr()
    assert "not checked: 1" in captured.out
    assert "not-checked mutants" in captured.err

    garbage = tmp_path / "garbage.txt"
    garbage.write_text("Error: BadTestExecutionCommandsException\n", encoding="utf-8")
    assert module.main(["--allowlist", str(allowlist), str(garbage)]) == 1
    assert "no recognizable" in capsys.readouterr().err


def test_mutation_docs_record_the_ci_window_and_enforced_threshold() -> None:
    text = VALIDATION_PLAN.read_text(encoding="utf-8")
    section = text.split("## Mutation testing", 1)[1].split("## ", 1)[0]

    for run_id in ("49386926880", "49386939731", "49386952314"):
        assert run_id in section
    assert "523" in section
    assert "429" in section
    assert "94" in section
    assert "562" in section
    assert "453" in section
    assert "109" in section
    assert "104" in section
    assert "not checked" in section
    assert "QG2" in section
    assert "no:pytest-qt" in section
    assert "src/antennadesk" in section
    assert "100" in section
    assert "mutation_excluded_mutants.txt" in section
    assert "enforced" in section
    assert "pending" not in section.lower()

    quality = QUALITY_GATES.read_text(encoding="utf-8")
    mutation = quality.split("**Mutation (Linux, mutmut)**", 1)[1].split("\n\nNo other job", 1)[0]
    assert "mutation_excluded_mutants.txt" in mutation
    assert "100%" in mutation
    assert "enforces" in mutation
    assert "109" in mutation
    assert "562" in mutation
