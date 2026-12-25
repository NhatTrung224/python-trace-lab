# python-trace-lab

Agricultural traceability and cold-chain validation helpers with Python unit tests.

## Repository Structure

```text
python-trace-lab/
├── src/         # Core utility functions (20 modules)
├── modules/     # Domain helper modules (47 files)
├── exercises/   # Additional practice scripts (4 files)
├── notes/       # Study notes
└── tests/       # Unit test suites (48 test files)
```

## Key Modules

- `temp_stats`: validates cold-chain temperature readings against min/max bounds.
- `lot_weight`: sums crate weights with validation against negative values.
- `moisture_ok`: classifies harvest moisture percentage into quality tiers.
- `payout_bonus`: calculates cooperative payouts with optional compliance bonuses.

## Requirements

- Python 3.10+ (standard library only, no external dependencies required)

## Running Tests

```bash
python -m unittest discover -s tests
```

## Notes

- Total commits on `main`: **122**
- Commit style follows [Conventional Commits](https://www.conventionalcommits.org/).
