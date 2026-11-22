"""Core descriptive-statistics functions."""

from collections import Counter
from math import sqrt
from numbers import Real
from typing import Iterable, List, Dict, Union

Number = Union[int, float]


def _to_numbers(data: Iterable[Number]) -> List[Number]:
    """Convert data to a list and validate its values."""
    try:
        values = list(data)
    except TypeError as exc:
        raise TypeError("data must be an iterable of numbers") from exc

    if not values:
        raise ValueError("data must contain at least one number")

    for value in values:
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError("all data values must be real numbers")

    return values


def mean(data: Iterable[Number]) -> float:
    """Return the arithmetic mean."""
    values = _to_numbers(data)
    return sum(values) / len(values)


def median(data: Iterable[Number]) -> Number:
    """Return the middle value, or the average of the two middle values."""
    values = sorted(_to_numbers(data))
    middle = len(values) // 2

    if len(values) % 2 == 1:
        return values[middle]

    return (values[middle - 1] + values[middle]) / 2


def mode(data: Iterable[Number]) -> List[Number]:
    """Return every value tied for the highest frequency, in sorted order."""
    values = _to_numbers(data)
    counts = Counter(values)
    highest_count = max(counts.values())
    return sorted(value for value, count in counts.items() if count == highest_count)


def minimum(data: Iterable[Number]) -> Number:
    """Return the smallest value."""
    return min(_to_numbers(data))


def maximum(data: Iterable[Number]) -> Number:
    """Return the largest value."""
    return max(_to_numbers(data))


def data_range(data: Iterable[Number]) -> Number:
    """Return the difference between the largest and smallest values."""
    values = _to_numbers(data)
    return max(values) - min(values)


def population_variance(data: Iterable[Number]) -> float:
    """Return the population variance (divide by N)."""
    values = _to_numbers(data)
    average = sum(values) / len(values)
    return sum((value - average) ** 2 for value in values) / len(values)


def sample_variance(data: Iterable[Number]) -> float:
    """Return the sample variance (divide by N - 1)."""
    values = _to_numbers(data)
    if len(values) < 2:
        raise ValueError("sample variance requires at least two values")

    average = sum(values) / len(values)
    return sum((value - average) ** 2 for value in values) / (len(values) - 1)


def population_stddev(data: Iterable[Number]) -> float:
    """Return the population standard deviation."""
    return sqrt(population_variance(data))


def sample_stddev(data: Iterable[Number]) -> float:
    """Return the sample standard deviation."""
    return sqrt(sample_variance(data))


def percentile(data: Iterable[Number], p: float) -> float:
    """Return percentile p (0 to 100) using linear interpolation."""
    values = sorted(_to_numbers(data))

    if isinstance(p, bool) or not isinstance(p, Real):
        raise TypeError("p must be a number")
    if not 0 <= p <= 100:
        raise ValueError("p must be between 0 and 100")

    if len(values) == 1:
        return float(values[0])

    position = (len(values) - 1) * (p / 100)
    lower_index = int(position)
    upper_index = min(lower_index + 1, len(values) - 1)
    fraction = position - lower_index

    return float(
        values[lower_index]
        + (values[upper_index] - values[lower_index]) * fraction
    )


def frequency_table(data: Iterable[Number]) -> Dict[Number, int]:
    """Return a dictionary mapping each value to its occurrence count."""
    values = _to_numbers(data)
    return dict(sorted(Counter(values).items()))


def describe(data: Iterable[Number]) -> Dict[str, Number]:
    """Return a dictionary containing common descriptive statistics."""
    values = _to_numbers(data)
    return {
        "count": len(values),
        "mean": mean(values),
        "median": median(values),
        "mode": mode(values),
        "minimum": min(values),
        "maximum": max(values),
        "range": max(values) - min(values),
        "population_variance": population_variance(values),
        "population_stddev": population_stddev(values),
    }
