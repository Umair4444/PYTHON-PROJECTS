# Pandas Series — Learning Notebooks

A Pandas `Series` is a one-dimensional, labeled data structure. It stores values of a single data type together with an index, and the index provides the labels used to access and identify those values.

This folder contains a step-by-step notebook series that moves from creating a Series to advanced topics such as window functions, grouping, datetime handling, and index alignment.

## Contents

| #   | Notebook                                  | Topic                                   |
| --- | ----------------------------------------- | --------------------------------------- |
| 01  | `01_series_creation.ipynb`                | Creating a Series                       |
| 02  | `02(a)_series_attributes.ipynb`           | Series attributes                       |
| 02  | `02(b)_series_information.ipynb`          | Series information methods              |
| 03  | `03_series_indexing_slicing.ipynb`        | Accessing, indexing and slicing         |
| 04  | `04_series_add_update_delete.ipynb`       | Adding, updating and deleting elements  |
| 05  | `05_series_arithmetic.ipynb`              | Arithmetic operations                   |
| 06  | `06_series_comparison_logical.ipynb`      | Comparison and logical operations       |
| 07  | `07_series_filtering.ipynb`               | Filtering and conditional selection     |
| 08  | `08_series_mathematical_statistics.ipynb` | Mathematical and statistical operations |
| 09  | `09_series_cumulative_operations.ipynb`   | Cumulative operations                   |
| 10  | `10_series_sorting_ranking.ipynb`         | Sorting and ranking                     |
| 11  | `11_series_duplicates_unique.ipynb`       | Duplicates and unique values            |
| 12  | `12_series_missing_values.ipynb`          | Missing values                          |
| 13  | `13_series_string_operations.ipynb`       | String operations (`.str`)              |
| 14  | `14_series_type_conversion.ipynb`         | Type conversion                         |
| 15  | `15_series_applying_functions.ipynb`      | Applying functions                      |
| 16  | `16_series_advanced_statistics.ipynb`     | Advanced statistical operations         |
| 17  | `17_series_groupby.ipynb`                 | GroupBy operations                      |
| 18  | `18_series_window_functions.ipynb`        | Window functions                        |
| 19  | `19_series_datetime_operations.ipynb`     | Datetime operations                     |
| 20  | `20_series_index_alignment.ipynb`         | Index manipulation and alignment        |
| 21  | `21_series_combining_updating.ipynb`      | Combining and updating Series           |
| 22  | `22_series_conversion.ipynb`              | Conversion operations                   |
| 23  | `23_series_file_operations.ipynb`         | File operations                         |
| 24  | `24_series_categorical_operations.ipynb`  | Categorical operations                  |
| 25  | `25_series_advanced_methods.ipynb`        | Additional advanced methods             |
| 26  | `26_series_quick_revision.ipynb`          | Quick revision cheat sheet              |
| 27  | `27_series_important_differences.ipynb`   | Important differences between methods   |
| 28  | `28_series_learning_order.ipynb`          | Recommended learning order              |

`Series.md` is a single consolidated reference covering the same topics in one document.

## Notebook Details

### Fundamentals

**01 — Creating a Series**
From a list, dictionary, NumPy array, scalar, or an existing Series. Also covers custom indexes, `dtype` and `name`, empty Series, arrays with missing/infinite values, nested Series, and independent copies made with `.copy()`.

**02(a) — Attributes**
`s.index`, `s.values`, `s.array`, `s.to_numpy()`, `s.dtype`, `s.dtypes`, `s.shape`, `s.ndim`, `s.size`, `s.empty`, `s.name`, `s.nbytes`, `s.hasnans`, `s.is_unique`, monotonic checks, `s.T`, `s.axes`.

**02(b) — Information methods**
`s.info()`, `s.describe()`, `s.head()`, `s.tail()`, `s.to_list()`, `s.tolist()`, `s.items()`, `s.to_dict()`, `s.index.to_list()`.

**03 — Indexing and slicing**
Label-based access with `[]`, `.loc`, `.at`; position-based access with `.iloc`, `.iat`; slicing; safe access with `.get()`; iteration over values and index-value pairs.

**04 — Adding, updating and deleting**
Assignment with `[]`, `.loc` and `.iloc`; removing with `.drop()` and `.pop()`; `reset_index()`; `rename()`.

### Operations

**05 — Arithmetic**
Operators (`+`, `-`, `*`, `/`, `//`, `%`, `**`), matching methods (`.add()`, `.sub()`, `.mul()`, `.div()`, ...), scalar arithmetic, index-aligned arithmetic between Series, `fill_value`, reverse methods, and division by zero.

**06 — Comparison and logical operations**
Comparison operators and methods (`eq`, `ne`, `gt`, `ge`, `lt`, `le`), logical operators (`&`, `|`, `~`, `^`), Series equality, and `.compare()`.

**07 — Filtering**
Boolean indexing, multiple conditions, `.where()`, `.mask()`, `.isin()`, `.between()`, `.filter()`, and `.drop()`.

**08 — Mathematical and statistical operations**
Basic math, measures of central tendency, measures of dispersion, `.describe()`, correlation and covariance, `idxmax`/`idxmin`, `argmax`/`argmin`, and parameters such as `ddof`.

**09 — Cumulative operations**
`.cumsum()`, `.cumprod()`, `.cummin()`, `.cummax()`, and handling of missing values during cumulative operations.

**10 — Sorting and ranking**
`.sort_values()`, `.sort_index()`, `.rank()` with `average`, `min`, `max`, `first`, `dense`, missing-value handling, `.nlargest()` and `.nsmallest()`.

### Data Cleaning and Transformation

**11 — Duplicates and unique values**
`unique()`, `nunique()`, `duplicated()`, `drop_duplicates(keep=...)`, `value_counts()` variants.

**12 — Missing values**
`isna()`, `notna()`, `dropna()`, `fillna()` with mean/median/mode, `ffill()`, `bfill()`, `interpolate()`, `first_valid_index()`, `last_valid_index()`.

**13 — String operations**
Case conversion, trimming, `contains()`, `startswith()`, `match()`, `replace()`, `split()`, `extract()`, `findall()`, `len()`, padding, slicing, and the `is*` predicates.

**14 — Type conversion**
`astype()`, `pd.to_numeric()` with `errors='coerce'`, `pd.to_datetime()`, `convert_dtypes()`, and category conversion.

**15 — Applying functions**
`map()`, `apply()`, `agg()`, and `transform()`, with guidance on when each one is appropriate.

### Advanced Analysis

**16 — Advanced statistics**
`pct_change()`, `diff()`, `dot()`, `corr()`, `cov()`, `autocorr()`, `sem()`, `skew()`, `kurt()`, and `factorize()`.

**17 — GroupBy**
Grouping by level or by a grouping key, aggregation, `transform()`, and `filter()`.

**18 — Window functions**
`rolling()`, `expanding()`, and `ewm()`, including `window`, `min_periods`, `span`, `alpha`, `com`, and `halflife`.

**19 — Datetime operations**
`pd.to_datetime()`, `.dt` accessors (year, month, day, hour, day of week, quarter, month boundaries), `resample()` with `D`, `W`, `ME`, `QE`, `YE`, `shift()`, and `asfreq()`.

**20 — Index manipulation and alignment**
Reassigning the index, `reindex()`, `align()` with different joins, `rename()`, `rename_axis()`, `add_prefix()`, `add_suffix()`, `equals()`, and `compare()`.

**21 — Combining and updating**
`pd.concat()`, `combine_first()`, `combine()`, `update()`, and element-wise comparisons between two Series.

### Conversion, I/O and Extras

**22 — Conversion operations**
`to_list()`, `tolist()`, `to_numpy()`, `to_dict()`, `to_frame()`, `.values`, `.array`.

**23 — File operations**
`to_csv()`, `read_csv()`, `to_json()`, `to_pickle()`, `read_pickle()`.

**24 — Categorical operations**
`cat.categories`, `cat.codes`, `cat.ordered`, adding/removing/renaming categories, ordering, and `as_ordered()` / `as_unordered()`.

**25 — Additional advanced methods**
`copy()`, `squeeze()`, `explode()`, `repeat()`, `take()`, `searchsorted()`, `truncate()`, `filter()`, `unstack()`, `droplevel()`, `swaplevel()`, `reorder_levels()`, `to_period()`, `to_timestamp()`, `asof()`.

**26 — Quick revision**
A compact table of the most important methods grouped by category.

**27 — Important differences**
Side-by-side comparisons such as `size` vs `count()`, `loc` vs `iloc`, `map()` vs `apply()`, `agg()` vs `transform()`, `rolling()` vs `expanding()`.

**28 — Learning order**
The recommended sequence for studying the notebooks in this folder.

## Recommended Learning Path

1. Series creation
2. Attributes and information methods
3. Indexing and slicing
4. Adding, updating and deleting
5. Arithmetic operations
6. Comparison and filtering
7. Mathematical and statistical operations
8. Cumulative operations
9. Sorting and ranking
10. Duplicates and unique values
11. Missing values
12. String operations
13. Type conversion
14. Applying functions
15. GroupBy
16. Window functions
17. Datetime operations
18. Index alignment
19. Combining and updating
20. Advanced methods

## Getting Started

Every notebook begins with the same imports:

```python
import pandas as pd
import numpy as np
```

Launch Jupyter and open the notebooks in numeric order:

```powershell
jupyter lab
```

Each notebook starts by importing the libraries it needs and creating its own small Series, so the notebooks can be run independently.

## Reference

- `Series.md` — complete Pandas Series guide in a single Markdown file.
- [Pandas Series documentation](https://pandas.pydata.org/docs/reference/series.html)

**Note:** Resampling aliases follow modern Pandas conventions (`ME`, `QE`, `YE`) instead of the deprecated `M`, `Q`, `Y`.
