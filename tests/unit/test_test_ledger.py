# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Duration and flaky-test ledger script checks."""

from __future__ import annotations

import importlib.util
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from types import ModuleType

import pytest

ROOT = Path(__file__).resolve().parents[2]


def _load_ledger_module() -> ModuleType:
    path = ROOT / "scripts" / "test_ledger.py"
    spec = importlib.util.spec_from_file_location("test_ledger_probe", path)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _write_junit(
    path: Path,
    cases: list[tuple[str, float, str]],
    *,
    suite_time: float | None = None,
) -> None:
    root = ET.Element("testsuites")
    duration = sum(time for _, time, _ in cases) if suite_time is None else suite_time
    suite = ET.SubElement(
        root,
        "testsuite",
        name="pytest",
        tests=str(len(cases)),
        time=f"{duration:.2f}",
    )
    for name, elapsed, outcome in cases:
        case = ET.SubElement(
            suite,
            "testcase",
            classname="tests.ui.test_example",
            name=name,
            time=f"{elapsed:.2f}",
        )
        if outcome == "failed":
            ET.SubElement(case, "failure", message="boom")
        elif outcome == "error":
            ET.SubElement(case, "error", message="boom")
        elif outcome == "skipped":
            ET.SubElement(case, "skipped", message="skip")
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)


def test_parse_junit_summarizes_outcomes_and_duration(tmp_path: Path) -> None:
    module = _load_ledger_module()
    path = tmp_path / "run.xml"
    _write_junit(
        path,
        [
            ("passing", 1.5, "passed"),
            ("failing", 2.0, "failed"),
            ("erroring", 0.5, "error"),
            ("skipped", 0.25, "skipped"),
        ],
        suite_time=5.0,
    )

    summary, cases = module.parse_junit(path)

    assert summary.source == "run.xml"
    assert summary.cases == 4
    assert summary.passed == 1
    assert summary.failed == 1
    assert summary.errors == 1
    assert summary.skipped == 1
    assert summary.duration_s == pytest.approx(5.0)
    assert [case.outcome for case in cases] == ["passed", "failed", "error", "skipped"]
    assert cases[0].test_id == "tests.ui.test_example::passing"


def test_build_report_finds_slowest_and_flaky_tests(tmp_path: Path) -> None:
    module = _load_ledger_module()
    first = tmp_path / "run1.xml"
    second = tmp_path / "run2.xml"
    _write_junit(
        first,
        [("a", 4.0, "passed"), ("b", 2.0, "failed"), ("c", 1.0, "passed")],
    )
    _write_junit(
        second,
        [("a", 3.0, "passed"), ("b", 1.5, "passed"), ("c", 0.5, "error")],
    )

    report = module.build_report([first, second], top=2)

    assert [entry.test_id.split("::")[-1] for entry in report.slowest] == ["a", "b"]
    assert report.slowest[0].runs == 2
    assert report.slowest[0].max_s == pytest.approx(4.0)
    assert report.slowest[0].mean_s == pytest.approx(3.5)
    assert [entry.test_id.split("::")[-1] for entry in report.flaky] == ["b", "c"]

    markdown = module.render_markdown(report, top=2)
    assert "# Test duration and flaky ledger" in markdown
    assert "| run1.xml | 3 | 2 | 1 | 0 | 0 |" in markdown
    assert "`tests.ui.test_example::a`" in markdown
    assert "Slowest tests (top 2)" in markdown
    assert "`tests.ui.test_example::b` | 2 | 1 | 1 | 0" in markdown


def test_render_markdown_reports_no_flaky_candidates(tmp_path: Path) -> None:
    module = _load_ledger_module()
    path = tmp_path / "single.xml"
    _write_junit(path, [("only", 1.0, "passed")])

    report = module.build_report([path])

    assert report.flaky == ()
    assert "No flaky candidates" in module.render_markdown(report)


def test_ledger_cli_stdout_and_output_file(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    module = _load_ledger_module()
    first = tmp_path / "run1.xml"
    second = tmp_path / "run2.xml"
    _write_junit(first, [("fast", 0.5, "passed"), ("slow", 2.0, "passed")])
    _write_junit(second, [("fast", 0.4, "passed"), ("slow", 2.5, "failed")])

    assert module.main([str(first), str(second), "--top", "1"]) == 0
    output = capsys.readouterr().out
    assert "Slowest tests (top 1)" in output
    assert "`tests.ui.test_example::slow`" in output
    assert "Flaky candidates" in output

    destination = tmp_path / "ledger.md"
    assert module.main([str(first), str(second), "--out", str(destination)]) == 0
    text = destination.read_text(encoding="utf-8")
    assert "Slowest tests (top 20)" in text
    assert "run1.xml" in text
    assert "run2.xml" in text
