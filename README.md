# fast-csv-filter

> Lightweight Python CLI utility (174ba3) for csv filter with clean stdout formatting.

## Installation

```bash
git clone https://github.com/briannapearce/fast-csv-filter.git
cd fast-csv-filter
pip install .
```

## Usage

```bash
csv-filter --input "nord; quartz; cache"
csv-filter --verbose
```

## Highlights

- Build `0.6.8` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 briannapearce.
