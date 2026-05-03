"""
Module 2 — Drill 2: Learner Test File

Write your two pytest test functions below.
The autograder will run these as part of the CI check.
"""

import pandas as pd
import numpy as np
from drill_functions import clean_column, compute_revenue


def test_clean_column():
    # Create a Series with at least one NaN value
    series = pd.Series([10, 20, np.nan, 40, 50])
    
    # Call clean_column() on it
    cleaned = clean_column(series)
    
    # Assert no NaN values remain in the result
    assert cleaned.isna().sum() == 0, "There are still NaN values after cleaning"
    
    # Assert the NaN was filled with the correct median value
    # Median of [10, 20, 40, 50] is (20+40)/2 = 30
    expected_median = 30.0
    # The NaN at index 2 should become 30
    assert cleaned.iloc[2] == expected_median, f"Expected {expected_median}, got {cleaned.iloc[2]}"


def test_compute_revenue():
    # Create two small pd.Series (quantity and price)
    quantity = pd.Series([1, 2, 3])
    price = pd.Series([10, 20, 30])
    
    # Call compute_revenue() on them
    revenue = compute_revenue(quantity, price)
    
    # Expected element-wise product: [1*10, 2*20, 3*30] = [10, 40, 90]
    expected = pd.Series([10, 40, 90])
    
    # Assert the result matches the expected
    pd.testing.assert_series_equal(revenue, expected)