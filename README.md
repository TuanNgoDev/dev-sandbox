# dev-sandbox

Python developer utilities and Stellar protocol helper modules with unit tests.

## Repository Structure

```text
dev-sandbox/
├── src/         # Core utility functions (20 modules)
├── modules/     # Domain helper modules (74 files)
├── exercises/   # Additional practice scripts (20 files)
├── notes/       # Study notes
└── tests/       # Unit test suites (75 test files)
```

## Key Modules

- `fee_estimator`: estimates Stellar transaction base fees with surge multipliers.
- `ledger_bounds`: validates ledger sequence bounds (`min_ledger <= current <= max_ledger`).
- `reserve_calc`: computes minimum XLM account reserves from subentry counts.
- `asset_code`: classifies Stellar asset codes (`native`, `alphanum4`, `alphanum12`).

## Requirements

- Python 3.10+ (standard library only, no external dependencies required)

## Running Tests

```bash
python -m unittest discover -s tests
```

## Notes

- Total commits on `main`: **209**
- Commit style follows [Conventional Commits](https://www.conventionalcommits.org/).
