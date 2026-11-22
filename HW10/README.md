# NQU StatKit

A small, beginner-friendly Python statistics toolkit. It provides common descriptive-statistics functions without requiring third-party dependencies.

## Features

- Mean (average)
- Median
- Mode (returns all tied modes)
- Minimum, maximum, and range
- Population and sample variance
- Population and sample standard deviation
- Percentile (linear interpolation)
- A combined descriptive-statistics summary
- Frequency table

## Requirements

- Python 3.9 or newer

## Install

After the package is published on PyPI:

```bash
python -m pip install nqu-statkit
```

## Quick start

```python
import nqu_statkit as ns

scores = [80, 90, 75, 90, 85]

print(ns.mean(scores))                 # 84.0
print(ns.median(scores))               # 85
print(ns.mode(scores))                 # [90]
print(ns.population_stddev(scores))   # population standard deviation
print(ns.percentile(scores, 75))       # 90.0
print(ns.describe(scores))
```

## Function examples

```python
import nqu_statkit as ns

data = [10, 20, 20, 30, 40]

print("平均數：", ns.mean(data))
print("中位數：", ns.median(data))
print("眾數：", ns.mode(data))
print("全距：", ns.data_range(data))
print("母體變異數：", ns.population_variance(data))
print("樣本變異數：", ns.sample_variance(data))
print("第 90 百分位數：", ns.percentile(data, 90))
print("次數分配：", ns.frequency_table(data))
```

## API

| Function | Description |
|---|---|
| `mean(data)` | Arithmetic mean |
| `median(data)` | Median |
| `mode(data)` | List of most frequent values |
| `minimum(data)` | Smallest value |
| `maximum(data)` | Largest value |
| `data_range(data)` | Maximum minus minimum |
| `population_variance(data)` | Population variance |
| `sample_variance(data)` | Sample variance; requires at least 2 values |
| `population_stddev(data)` | Population standard deviation |
| `sample_stddev(data)` | Sample standard deviation |
| `percentile(data, p)` | Percentile for p from 0 to 100 |
| `frequency_table(data)` | Dictionary of value counts |
| `describe(data)` | Dictionary containing common summary statistics |

All functions accept an iterable of numbers. Empty data raises `ValueError`; non-numeric data raises `TypeError`.

## Run tests

From the `HW10` directory, install the project in editable mode and run the tests:

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

## Build the package

```bash
python -m pip install --upgrade build
python -m build
```

The `dist/` directory will contain a source distribution and a wheel.

## Publish to PyPI

1. Create and verify an account at https://pypi.org/.
2. Create a PyPI API token in your account settings.
3. Build the package with `python -m build`.
4. Upload with `python -m pip install --upgrade twine` and `python -m twine upload dist/*`.
5. Enter username `__token__` and your PyPI token when prompted.

Do not put your API token in this repository or share it in chat. The package is not published merely by pushing this GitHub folder; PyPI upload is a separate authenticated step.

## License

MIT
