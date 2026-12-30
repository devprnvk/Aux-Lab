# Aux-Lab

Harmonic-mixing DJ set planner for house music. **Status: data exploration.**

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```
Put `tracks.csv` and `features.csv` in `data/raw/` (not committed).

## Layout
- `notebooks/` exploration
- `src/auxlab/` application code
- `tests/` tests
- `docs/` findings and decision records

## Limitations
Key labels come from Mixed In Key, another algorithm, so accuracy means agreement with it.
