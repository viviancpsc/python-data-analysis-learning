# Python Data Analysis Learning Project

A hands-on learning project for practicing data analysis in Python with **NumPy**, **pandas**, and **Matplotlib**.

## What's inside

| File | Description |
|------|-------------|
| `user_analysis.py` | Builds a small sample dataset of 10 users (daily app minutes and purchase amounts) as a pandas DataFrame, then uses NumPy to compute summary statistics: mean, median, standard deviation, max, and min. |

## Getting started

```bash
# 1. Clone the repo
git clone https://github.com/viviancpsc/python-data-analysis-learning.git
cd python-data-analysis-learning

# 2. (Optional) Create a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 3. Install dependencies
python3 -m pip install -r requirements.txt

# 4. Run the analysis
python3 user_analysis.py
```

## Sample output

```
Average daily minutes: 49.0
Median daily minutes: 47.5
Standard deviation of daily minutes: 24.474476501040833
Maximum daily minutes: 90
Minimum daily minutes: 15
```

## What I'm learning

- Creating a pandas `DataFrame` from a Python dictionary
- Converting a DataFrame column to a NumPy array with `.to_numpy()`
- Descriptive statistics with NumPy (`np.mean`, `np.median`, `np.std`, `np.max`, `np.min`)

## Next steps

- [ ] Visualize the data with Matplotlib (histogram, scatter plot of minutes vs. purchases)
- [ ] Explore the relationship between usage time and purchase amount (correlation)
- [ ] Load data from a CSV file instead of hard-coded values
- [ ] Group and segment users with pandas `groupby`
