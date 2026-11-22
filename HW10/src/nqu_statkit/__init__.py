"""NQU StatKit: beginner-friendly descriptive statistics."""

from .core import (
    data_range,
    describe,
    frequency_table,
    maximum,
    mean,
    median,
    minimum,
    mode,
    percentile,
    population_stddev,
    population_variance,
    sample_stddev,
    sample_variance,
)

__version__ = "0.1.0"

__all__ = [
    "mean",
    "median",
    "mode",
    "minimum",
    "maximum",
    "data_range",
    "population_variance",
    "sample_variance",
    "population_stddev",
    "sample_stddev",
    "percentile",
    "frequency_table",
    "describe",
]
