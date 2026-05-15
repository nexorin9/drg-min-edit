# DRG-MinEdit

DRG Order Minimum Modification Solver.

## Project Description

This tool uses a constraint solver (CSP) to compute the minimum order additions/deletions needed to satisfy target DRG grouping conditions for a given patient's current order set, outputting a suggested modification list for the surgeon.

## Core Features

- Input patient's current order set
- Input target DRG grouping
- Output minimum modification suggestions (delete/add orders)
- Colorful CLI output

## Quick Start

```bash
pip install -r requirements.txt
python -m src.cli --help
python -m src.cli --demo
```

## Directory Structure

```
drg-min-edit/
├── src/           # Core code
├── tests/         # Tests
├── data/          # Sample data
└── scripts/       # Utility scripts
```

## License

MIT

## Usage

### Demo Mode
```bash
python -m src.cli --demo
```

### Single Patient Analysis
```bash
python -m src.cli --patient-id P00001 --target-drg FR19
```

### Batch Testing
```bash
python -m src.cli --batch 10 --target-drg FR19
```

### Available DRG Codes

| DRG Code | Name | Weight |
|----------|------|--------|
| FR19 | Appendectomy with severe complications | 4.8 |
| FR29 | Appendectomy without severe complications | 3.5 |
| FF11 | Cardiac surgery with severe complications | 8.5 |
| FF19 | Cardiac surgery without severe complications | 6.5 |

---

## Support the Author

If you find this project helpful, feel free to buy me a coffee! ☕

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| Chain | Address |
|-------|---------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
