"""Small, deterministic test runner with no third-party dependencies.

The project tests use the standard-library ``unittest`` protocol.  This runner
adds recursive discovery, timing, JSON and JUnit reports, list-only mode and
stable exit codes without requiring pytest or another external package.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import unittest
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, TextIO
from xml.etree import ElementTree


@dataclass(frozen=True)
class TestRecord:
    test_id: str
    outcome: str
    duration_seconds: float
    detail: str = ""


class ArtMatResult(unittest.TextTestResult):
    """Result object retaining an auditable record for every executed test."""

    def __init__(self, stream: TextIO, descriptions: bool, verbosity: int) -> None:
        super().__init__(stream, descriptions, verbosity)
        self.records: list[TestRecord] = []
        self._started: dict[unittest.case.TestCase, float] = {}

    def startTest(self, test: unittest.case.TestCase) -> None:
        self._started[test] = time.perf_counter()
        super().startTest(test)

    def _finish(self, test: unittest.case.TestCase, outcome: str, detail: str = "") -> None:
        duration = time.perf_counter() - self._started.pop(test, time.perf_counter())
        self.records.append(TestRecord(test.id(), outcome, duration, detail))

    def addSuccess(self, test: unittest.case.TestCase) -> None:
        self._finish(test, "passed")
        super().addSuccess(test)

    def addFailure(self, test: unittest.case.TestCase, err: object) -> None:
        detail = self._exc_info_to_string(err, test)
        self._finish(test, "failed", detail)
        super().addFailure(test, err)

    def addError(self, test: unittest.case.TestCase, err: object) -> None:
        detail = self._exc_info_to_string(err, test)
        self._finish(test, "error", detail)
        super().addError(test, err)

    def addSkip(self, test: unittest.case.TestCase, reason: str) -> None:
        self._finish(test, "skipped", reason)
        super().addSkip(test, reason)

    def addExpectedFailure(self, test: unittest.case.TestCase, err: object) -> None:
        self._finish(test, "expected_failure", self._exc_info_to_string(err, test))
        super().addExpectedFailure(test, err)

    def addUnexpectedSuccess(self, test: unittest.case.TestCase) -> None:
        self._finish(test, "unexpected_success")
        super().addUnexpectedSuccess(test)


def _iter_tests(suite: unittest.TestSuite) -> Iterable[unittest.case.TestCase]:
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from _iter_tests(item)
        else:
            yield item


def discover(root: Path, start: str = "tests", pattern: str = "test*.py") -> unittest.TestSuite:
    """Discover tests under ``root/start`` with project import paths set."""

    root = root.resolve()
    src = root / "src"
    for path in (root, src):
        if path.exists() and str(path) not in sys.path:
            sys.path.insert(0, str(path))
    start_dir = (root / start).resolve()
    if not start_dir.is_dir():
        raise FileNotFoundError(f"test start directory does not exist: {start_dir}")
    loader = unittest.TestLoader()
    return loader.discover(str(start_dir), pattern=pattern, top_level_dir=str(root))


def _summary(records: list[TestRecord], duration: float) -> dict[str, object]:
    counts: dict[str, int] = {}
    for record in records:
        counts[record.outcome] = counts.get(record.outcome, 0) + 1
    return {
        "schema_version": 1,
        "tests": len(records),
        "duration_seconds": duration,
        "counts": counts,
        "records": [record.__dict__ for record in records],
    }


def _write_junit(path: Path, records: list[TestRecord], duration: float) -> None:
    failures = sum(record.outcome == "failed" for record in records)
    errors = sum(record.outcome == "error" for record in records)
    skipped = sum(record.outcome == "skipped" for record in records)
    root = ElementTree.Element(
        "testsuite",
        tests=str(len(records)),
        failures=str(failures),
        errors=str(errors),
        skipped=str(skipped),
        time=f"{duration:.6f}",
        name="art-mat-engine",
    )
    for record in records:
        case = ElementTree.SubElement(
            root, "testcase", name=record.test_id, time=f"{record.duration_seconds:.6f}"
        )
        if record.outcome == "failed":
            ElementTree.SubElement(case, "failure", message="assertion failed").text = record.detail
        elif record.outcome == "error":
            ElementTree.SubElement(case, "error", message="test error").text = record.detail
        elif record.outcome == "skipped":
            ElementTree.SubElement(case, "skipped", message=record.detail)
    path.parent.mkdir(parents=True, exist_ok=True)
    ElementTree.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)


def run(
    root: Path,
    *,
    start: str = "tests",
    pattern: str = "test*.py",
    verbosity: int = 1,
    failfast: bool = False,
    stream: TextIO | None = None,
) -> tuple[bool, dict[str, object]]:
    """Run the discovered suite and return ``(success, report)``."""

    suite = discover(root, start, pattern)
    output = stream or sys.stderr
    runner = unittest.TextTestRunner(
        stream=output,
        verbosity=verbosity,
        failfast=failfast,
        resultclass=ArtMatResult,
    )
    began = time.perf_counter()
    result = runner.run(suite)
    duration = time.perf_counter() - began
    report = _summary(result.records, duration)
    success = result.wasSuccessful() and len(result.records) == result.testsRun
    return success, report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Art-Mat-Engine dependency-free test runner")
    parser.add_argument("-s", "--start-directory", default="tests")
    parser.add_argument("-p", "--pattern", default="test*.py")
    parser.add_argument("-v", "--verbose", action="store_true")
    parser.add_argument("--failfast", action="store_true")
    parser.add_argument("--list", action="store_true", dest="list_only")
    parser.add_argument("--json", type=Path, help="write a machine-readable JSON report")
    parser.add_argument("--junit-xml", type=Path, help="write a JUnit XML report")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[2]
    suite = discover(root, args.start_directory, args.pattern)
    if args.list_only:
        for test in _iter_tests(suite):
            print(test.id())
        return 0

    # run() performs a fresh discovery to keep the public API identical to CLI behavior.
    success, report = run(
        root,
        start=args.start_directory,
        pattern=args.pattern,
        verbosity=2 if args.verbose else 1,
        failfast=args.failfast,
    )
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    if args.junit_xml:
        records = [TestRecord(**item) for item in report["records"]]
        _write_junit(args.junit_xml, records, float(report["duration_seconds"]))
    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
