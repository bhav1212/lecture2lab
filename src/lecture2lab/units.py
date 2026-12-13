from dataclasses import dataclass


@dataclass(frozen=True)
class Unit:
    title: str
    terms: tuple[str, ...]
    objective: str
    explanation: str
    signature: str
    solution: str
    checks: str
    question: str
    answer: str


UNITS = {
    "median": Unit(
        "Robust summaries",
        ("median", "outliers", "descriptive statistics", "missing values"),
        "Calculate a median without treating missing readings as zero.",
        "An extreme observation can shift the mean. Sorting the observed values lets you describe the centre without making up missing readings. Return None if every value is missing.",
        "def observed_median(values):",
        """    xs = sorted(v for v in values if v is not None)
    if not xs:
        return None
    n = len(xs)
    return (xs[(n-1)//2] + xs[n//2]) / 2""",
        "assert observed_median([None, 2, 4, 100]) == 4\nassert observed_median([6, None, 2]) == 4\nassert observed_median([None]) is None",
        "Why can replacing missing readings with zero shift the median?",
        "Zero is a measured value, not evidence about an unobserved one.",
    ),
    "split": Unit(
        "Time-aware evaluation",
        ("time series", "temporal", "leakage", "chronological", "forecast"),
        "Create a chronological train/test split without letting future records into training.",
        "A forecast can only use observations available at prediction time. Given (day, value) pairs, sort by day; train strictly before the cutoff and test on or after it.",
        "def split_at(rows, cutoff):",
        """    ordered = sorted(rows, key=lambda row: row[0])
    return ([r for r in ordered if r[0] < cutoff], [r for r in ordered if r[0] >= cutoff])""",
        "train, test = split_at([(4, 9), (2, 7), (1, 3), (2, 5)], 2)\nassert train == [(1, 3)]\nassert test == [(2, 7), (2, 5), (4, 9)]\nassert split_at([], 3) == ([], [])",
        "Why keep all records on the cutoff day on the same side?",
        "It prevents training on information from the evaluation period.",
    ),
    "metrics": Unit(
        "Classification metrics",
        ("classification", "precision", "recall", "confusion matrix", "imbalanced"),
        "Distinguish precision from recall using true positives, false positives and false negatives.",
        "A classifier can miss many rare positives and still look accurate. Precision asks how often a positive prediction is correct; recall asks how often a real positive was detected. Use None for an undefined ratio.",
        "def precision_recall(tp, fp, fn):",
        """    if min(tp, fp, fn) < 0:
        raise ValueError("Counts cannot be negative")
    return (tp/(tp+fp) if tp+fp else None, tp/(tp+fn) if tp+fn else None)""",
        "assert precision_recall(3, 1, 3) == (0.75, 0.5)\nassert precision_recall(0, 0, 2) == (None, 0.0)\nassert precision_recall(0, 0, 0) == (None, None)",
        "Which metric changes when more real positives are missed but predictions stay the same?",
        "Recall decreases; precision need not change.",
    ),
    "regression": Unit(
        "Least squares slope",
        ("linear regression", "least squares", "regression coefficient"),
        "Estimate the slope of a linear relationship and detect an unidentifiable slope.",
        "Subtracting the means separates the trend from the intercept. Divide the sum of paired deviations by the sum of squared x deviations. Return None if there are no pairs or every x is equal.",
        "def slope(pairs):",
        """    if not pairs:
        return None
    xbar = sum(x for x, y in pairs)/len(pairs)
    ybar = sum(y for x, y in pairs)/len(pairs)
    denom = sum((x-xbar)**2 for x, y in pairs)
    return sum((x-xbar)*(y-ybar) for x, y in pairs)/denom if denom else None""",
        "assert slope([(0, 2), (1, 5), (2, 8)]) == 3\nassert slope([(1, 2), (1, 3)]) is None\nassert slope([]) is None",
        "Can a slope be identified when every input x is the same?",
        "No; variation in x is needed to identify the slope.",
    ),
}
