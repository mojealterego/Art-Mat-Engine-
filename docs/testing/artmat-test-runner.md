# Art-Mat test runner

`pytest` is not a runtime dependency of this repository. The project now ships
`scripts/amtest`, a dependency-free runner built on Python's standard-library
`unittest` protocol.

It supports the existing test suite, recursive discovery, `subTest`, fail-fast
execution, deterministic test IDs, per-test timings, JSON reports and JUnit XML
reports. A non-zero exit code means that at least one test failed, errored, or
was not executed.

## Usage

```bash
python3 scripts/amtest -v
python3 scripts/amtest --list
python3 scripts/amtest --json build/test-report.json --junit-xml build/test-results.xml
python3 scripts/amtest -s tests -p 'test_pp_*.py'
```

The runner deliberately uses no network, plugins, shell evaluation, or external
packages. It is an independent replacement for the missing test command in the
current environment; it is not presented as a byte-for-byte implementation of
pytest's private internals.
