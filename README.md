# DataMate - Python Data Helper Toolkit

DataMate is a beginner-friendly Python package that provides simple, reusable helper functions for cleaning lists, removing duplicates, and performing basic data analysis.

## Purpose of the Project

Working with raw lists in Python often requires repeating common tasks like removing empty values, deduplicating items, or calculating summary values. This project organizes those common operations into a clean, tested Python package that is easy to read, reuse, and maintain.

## Features

- Clean lists by removing `None` and empty string (`""`) values without modifying the original list.
- Remove duplicate items while keeping the original order.
- Calculate the average of a list of numbers with empty-list validation.
- Find the minimum and maximum values in a list of numbers.
- Count how many times each element appears in a list.
- Unit tested with `pytest`.

## Technologies Used

- Python 3.10+
- `pytest` for unit testing
- `setuptools` for package configuration

## Project Structure

```text
datamate/
    src/
        datamate/
            __init__.py
            data_helpers.py
    tests/
        test_data_helpers.py
    README.md
    pyproject.toml
    .gitignore
```

## Setup and Installation (Windows)

### Requirements

- Python 3.10 or higher installed and added to PATH.

### 1. Create a Virtual Environment

Open PowerShell or Command Prompt inside the `datamate` folder and run:

```powershell
python -m venv .venv
```

### 2. Activate the Virtual Environment

In Command Prompt:

```cmd
.venv\Scripts\activate
```

In PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install the Package and Development Dependencies

```powershell
python -m pip install -e ".[dev]"
```

## Functions Explained

### 1. `clean_data(data)`
Removes `None` values and empty strings (`""`) from a list and returns a new cleaned list. The original list is not modified.

- **Input:** `["apple", None, "", "banana", 0]`
- **Output:** `["apple", "banana", 0]`

### 2. `remove_duplicates(data)`
Removes duplicate elements from a list while preserving the original order. Works with any hashable elements such as strings, numbers, or tuples.

- **Input:** `["b", "a", "b", 1, 2, 1]`
- **Output:** `["b", "a", 1, 2]`

### 3. `calculate_average(numbers)`
Calculates and returns the arithmetic average of a list of numbers as a `float`. Raises a `ValueError` if the list is empty and a `TypeError` if any element is not a number.

- **Input:** `[10, 20, 30]`
- **Output:** `20.0`

### 4. `find_min_max(numbers)`
Finds and returns the minimum and maximum values as a `(min, max)` tuple. Raises a `ValueError` if the list is empty and a `TypeError` if any element is not a number.

- **Input:** `[5, -2, 10, 0, 3]`
- **Output:** `(-2, 10)`

### 5. `count_frequency(data)`
Counts how many times each element appears in a list and returns a dictionary mapping each element to its count.

- **Input:** `["apple", "banana", "apple"]`
- **Output:** `{"apple": 2, "banana": 1}`

## Usage Example

After installing the package in your virtual environment, you can import and use the functions in a Python script or interactive shell:

```python
from datamate import (
    calculate_average,
    clean_data,
    count_frequency,
    find_min_max,
    remove_duplicates,
)

raw_items = ["apple", None, "banana", "", "apple", "orange"]
cleaned = clean_data(raw_items)
print(cleaned)
# Output: ['apple', 'banana', 'apple', 'orange']

unique_items = remove_duplicates(cleaned)
print(unique_items)
# Output: ['apple', 'banana', 'orange']

counts = count_frequency(cleaned)
print(counts)
# Output: {'apple': 2, 'banana': 1, 'orange': 1}

scores = [85, 90, 78, 92]
print(calculate_average(scores))
# Output: 86.25

print(find_min_max(scores))
# Output: (78, 92)
```

You can also run a quick check directly from the terminal:

```powershell
python -c "from datamate import clean_data, calculate_average; print(clean_data(['a', None, '', 'b'])); print(calculate_average([10, 20, 30]))"
```

## Running Tests

Run the test suite using `pytest`:

```powershell
python -m pytest -v
```

### Expected Test Results

All 10 unit tests in `tests/test_data_helpers.py` should pass:

```text
10 passed
```
