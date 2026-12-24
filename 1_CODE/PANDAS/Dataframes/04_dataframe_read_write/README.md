# Pandas DataFrame — Reading, Writing and Converting Data

Pandas provides `pd.read_*()` functions for loading data into a DataFrame and `df.to_*()` methods for saving or converting it. This folder contains notebooks for the common text, spreadsheet, web, database, binary, columnar, and statistical file formats, plus notebooks for converting a DataFrame into Python, NumPy, string, LaTeX, and Markdown representations.

Each notebook is self-contained: it creates a small sample DataFrame, shows the relevant read/save or conversion calls with their important parameters, and demonstrates the result.

## Contents

### File formats and I/O

| Notebook                      | Format / Topic              | Read                                      | Save                                      |
| ----------------------------- | --------------------------- | ----------------------------------------- | ----------------------------------------- |
| `csv_and_delimited_files.ipynb` | CSV, TSV, TXT, fixed-width | `pd.read_csv()`, `pd.read_table()`, `pd.read_fwf()` | `df.to_csv()`                    |
| `excel_files.ipynb`           | Excel (`.xlsx`) and ODS (`.ods`) | `pd.read_excel()`                   | `df.to_excel()`, `ExcelWriter`            |
| `json_files.ipynb`            | JSON and JSON Lines         | `pd.read_json()`                          | `df.to_json()`                            |
| `html_xml_files.ipynb`        | HTML tables and XML         | `pd.read_html()`, `pd.read_xml()`         | `df.to_html()`, `df.to_xml()`             |
| `sql_files.ipynb`             | SQL databases (SQLite)      | `pd.read_sql()`, `read_sql_query()`, `read_sql_table()` | `df.to_sql()`                   |
| `clipboard.ipynb`             | System clipboard            | `pd.read_clipboard()`                     | `df.to_clipboard()`                       |
| `parquet_files.ipynb`         | Parquet                     | `pd.read_parquet()`                       | `df.to_parquet()`                         |
| `feather_files.ipynb`         | Feather                     | `pd.read_feather()`                       | `df.to_feather()`                         |
| `orc_files.ipynb`             | ORC                         | `pd.read_orc()`                           | `df.to_orc()`                             |
| `pickle_files.ipynb`          | Pickle (including compressed files) | `pd.read_pickle()`                | `df.to_pickle()`                          |
| `hdf5_files.ipynb`            | HDF5 (`fixed` and `table` formats) | `pd.read_hdf()`                    | `df.to_hdf()`                             |
| `sas_files.ipynb`             | SAS dataset and SAS Transport | `pd.read_sas()`                         | Not natively supported                    |
| `spss_files.ipynb`            | SPSS and compressed SPSS    | `pd.read_spss()`                          | `pyreadstat.write_sav()`                  |
| `stata_files.ipynb`           | Stata                       | `pd.read_stata()`                         | `df.to_stata()`                           |
| `r_files.ipynb`               | RData (`rdata`, `rda`) and RDS | `pyreadr.read_r()`                      | `pyreadr.write_rdata()`, `write_rds()`    |

### Data conversion and representations

| Notebook          | Topic                       | Main API                                  |
| ----------------- | --------------------------- | ----------------------------------------- |
| `dict.ipynb`      | Dictionary representation   | `df.to_dict()`, `json`                    |
| `numpy.ipynb`     | NumPy array representation  | `df.to_numpy()`, `np.save()`, `np.load()` |
| `records.ipynb`   | Record array representation | `df.to_records()`                         |
| `string.ipynb`    | Formatted string output     | `df.to_string()`                          |
| `latex.ipynb`     | LaTeX table output          | `df.to_latex()`                           |
| `markdown.ipynb`  | Markdown table output       | `df.to_markdown()`                        |

### Reference documents

| File                           | Contents                                                                 |
| ------------------------------ | ------------------------------------------------------------------------ |
| `01_binary_files.md`           | Binary and columnar formats: Parquet, Feather, Pickle, HDF5, ORC.        |
| `02_stats_files.md`            | Statistical formats: SAS, SPSS, Stata, R, and their dependencies.        |
| `03_data_conversion_methods.md` | Conversion methods: `to_dict()`, `to_numpy()`, `to_records()`, `to_string()`, `to_latex()`. |

The `output_sas/` folder contains sample SAS input files (`airline.sas7bdat` and `SSHSV1_A.xpt`) read by `sas_files.ipynb`.

## Required Packages

All project dependencies are listed in the root `requirements.txt` and can be installed with:

```powershell
uv pip install -r requirements.txt
```

| Package          | Needed For                                                        |
| ---------------- | ----------------------------------------------------------------- |
| `pandas`         | Core DataFrame reading, writing, and conversion APIs.              |
| `numpy`          | NumPy arrays and record arrays.                                    |
| `pyarrow`        | Parquet, Feather, and ORC files.                                   |
| `fastparquet`    | Alternative Parquet engine.                                        |
| `tables`         | HDF5 files through PyTables.                                       |
| `openpyxl`       | Reading and writing `.xlsx` Excel files.                           |
| `odfpy`          | Reading and writing OpenDocument `.ods` files.                     |
| `lxml`           | XML parsing and HTML table parsing.                                |
| `html5lib`       | HTML parsing engine for `pd.read_html()`.                          |
| `beautifulsoup4` | HTML parsing engine for `pd.read_html()`.                          |
| `sqlalchemy`     | Database engines and connections for SQL I/O.                      |
| `pyperclip`      | System clipboard access for `read_clipboard()` / `to_clipboard()`. |
| `pyreadstat`     | SPSS reading and writing.                                          |
| `pyreadr`        | RData and RDS reading and writing.                                 |
| `jinja2`         | Required by `df.to_latex()`.                                       |
| `tabulate`       | Required by `df.to_markdown()`.                                    |

Python's built-in `json`, `pickle`, and `sqlite3` modules cover JSON, Pickle, and local SQLite examples without extra packages.

## Notebook Details

### Tabular, Web, and Database Formats

**`csv_and_delimited_files.ipynb` — CSV and delimited text files**
Reading and writing CSV with `pd.read_csv()` and `df.to_csv()`, important read/save parameters, TSV and TXT files, custom delimiters such as `|`, and fixed-width text with `pd.read_fwf()`.

**`excel_files.ipynb` — Excel and ODS files**
Saving and reading `.xlsx` files, writing multiple sheets with `pd.ExcelWriter`, selecting `sheet_name` and `usecols` when reading, and reading/writing OpenDocument `.ods` files with `engine="odf"`.

**`json_files.ipynb` — JSON files**
`df.to_json()` and `pd.read_json()`, JSON Lines with `lines=True`, reading JSON directly from a URL, and the `split`, `records`, `index`, `columns`, `values`, and `table` orientations.

**`html_xml_files.ipynb` — HTML and XML files**
`df.to_html()` and `pd.read_html()` (which returns a list of DataFrames), CSS classes on generated tables, selecting a specific table and columns, and `df.to_xml()` / `pd.read_xml()` with custom root and row names, attributes, XPath selection, element/attribute-only parsing, and custom column names.

**`sql_files.ipynb` — SQL databases**
`df.to_sql()` with `if_exists="fail"`, `"replace"`, `"append"`, and `"delete_rows"`; `pd.read_sql()`, `pd.read_sql_query()`, and `pd.read_sql_table()`; comparing a SQLAlchemy `Engine`, a SQLAlchemy `Connection`, and a `sqlite3` connection; selecting columns, `WHERE`, `ORDER BY`, query parameters, `index_col`, `parse_dates`, `chunksize`, inspecting table names/schema, and closing connections.

**`clipboard.ipynb` — Clipboard operations**
`df.to_clipboard()` and `pd.read_clipboard()`, copying without the index or column names, reading clipboard data without a header, with custom column names, selected columns, and a custom separator.

### Binary and Columnar Formats

**`parquet_files.ipynb` — Parquet**
Saving and reading Parquet files with `df.to_parquet()` and `pd.read_parquet()`, including reading only specific columns.

**`feather_files.ipynb` — Feather**
Writing and reading Feather files with `df.to_feather()` and `pd.read_feather()`, including column selection.

**`orc_files.ipynb` — ORC**
Writing and reading ORC files with `df.to_orc()` and `pd.read_orc()`, including column selection.

**`pickle_files.ipynb` — Pickle**
Serializing DataFrames with `df.to_pickle()` and loading them with `pd.read_pickle()`, including compressed Pickle files.

**`hdf5_files.ipynb` — HDF5**
Writing and reading HDF5 files in `fixed` and `table` formats, and appending new data with `to_hdf(..., mode="a")`.

### Statistical Formats

**`sas_files.ipynb` — SAS**
Reading SAS datasets (`.sas7bdat`) and SAS Transport files (`.xpt`) with `pd.read_sas()`, specifying character encoding, and reading in chunks or through an iterator. Pandas does not support writing SAS files.

**`spss_files.ipynb` — SPSS**
Saving `.sav` and compressed `.zsav` files with `pyreadstat.write_sav()`, reading them with `pd.read_spss()`, selecting columns, storing variable labels, and reading metadata.

**`stata_files.ipynb` — Stata**
Saving and reading `.dta` files with `df.to_stata()` and `pd.read_stata()`, selecting columns, applying variable labels, and reading in chunks.

**`r_files.ipynb` — R files**
Writing `.rdata` and `.rda` files with `pyreadr.write_rdata()`, writing `.rds` files with `pyreadr.write_rds()`, and reading them with `pyreadr.read_r()`, including selecting specific objects and listing available objects.

### Data Conversion and Representations

**`dict.ipynb` — Dictionary representation**
`df.to_dict()` with the `dict`, `list`, and `records` orientations, saving the resulting dictionary as a JSON file, reading it back, and rebuilding a DataFrame.

**`numpy.ipynb` — NumPy array representation**
`df.to_numpy()`, converting numeric columns only, saving and loading arrays with `np.save()` and `np.load()`, and building a DataFrame from a NumPy array.

**`records.ipynb` — Record array representation**
`df.to_records()`, including or excluding the index, customizing column dtypes, saving/loading record arrays, and converting them back to a DataFrame.

**`string.ipynb` — String representation**
`df.to_string()` with/without the index, customizing formatting options, saving the string to a file, and parsing the saved text back into a DataFrame.

**`latex.ipynb` — LaTeX representation**
`df.to_latex()`, including/excluding the index, customizing the LaTeX table, saving output to a `.tex` file, and reading the generated text back. Requires `jinja2`.

**`markdown.ipynb` — Markdown representation**
`df.to_markdown()`, including/excluding the index, customizing table formatting, saving to a Markdown file, and parsing it back into a DataFrame. Requires `tabulate`.

## Recommended Learning Path

1. CSV and delimited text files (`csv_and_delimited_files.ipynb`)
2. Excel and ODS files (`excel_files.ipynb`)
3. JSON files (`json_files.ipynb`)
4. HTML and XML files (`html_xml_files.ipynb`)
5. Clipboard (`clipboard.ipynb`)
6. SQL databases (`sql_files.ipynb`)
7. Parquet, Feather, and ORC (`parquet_files.ipynb`, `feather_files.ipynb`, `orc_files.ipynb`)
8. Pickle and HDF5 (`pickle_files.ipynb`, `hdf5_files.ipynb`)
9. Statistical formats (`sas_files.ipynb`, `spss_files.ipynb`, `stata_files.ipynb`, `r_files.ipynb`)
10. Data conversions (`dict.ipynb`, `numpy.ipynb`, `records.ipynb`, `string.ipynb`, `latex.ipynb`, `markdown.ipynb`)

## Getting Started

From the project root, install the dependencies into the virtual environment:

```powershell
uv pip install -r requirements.txt
```

Then start JupyterLab and open the notebooks:

```powershell
.venv\Scripts\Activate
jupyter lab Dataframes/04_dataframe_read_write
```

Run each notebook from top to bottom. The notebooks use paths relative to this folder (such as `output_excel/` and `output_json/`) and create their output directories automatically, so set the working directory to `Dataframes/04_dataframe_read_write` if you launch JupyterLab from the project root. Each notebook imports:

```python
import pandas as pd
import numpy as np
```

Some notebooks import additional modules (`json`, `os`, `pathlib`, `sqlite3`, `sqlalchemy`, `pyreadr`, or `pyreadstat`) depending on the format they demonstrate.

## Important Notes

- **Output files:** Running the notebooks creates local output files and folders (for example `output_csv_delimited_files/`, `output_excel/`, `output_json/`, and `output_sql/`). These are generated examples and can be removed when no longer needed.
- **SAS input files:** `output_sas/airline.sas7bdat` and `output_sas/SSHSV1_A.xpt` are sample input files used by `sas_files.ipynb`; keep the folder in place.
- **Clipboard:** `clipboard.ipynb` requires an operating-system clipboard and a desktop session; it may not work in headless environments.
- **HTML:** `pd.read_html()` returns a list of DataFrames, so select one with `[0]` or iterate over the list.
- **R files:** `pyreadr.read_r()` returns a dictionary-like collection keyed by object name for RData files (RDS files typically use `None`), so retrieve the DataFrame with `.values()` / the appropriate key.
- **Pickle security:** Only load Pickle files from trusted sources because deserialization can execute arbitrary Python code.
- **Optional engines:** Install `pyarrow` for Parquet, Feather, and ORC; `tables` for HDF5; `openpyxl` and `odfpy` for Excel/ODS; `lxml`, `html5lib`, and `beautifulsoup4` for HTML/XML; `sqlalchemy` for SQL; `pyreadstat` for SPSS; `pyreadr` for R; `pyperclip` for the clipboard; `jinja2` for LaTeX; and `tabulate` for Markdown.
- **Statistical metadata:** Labels and metadata from statistical files may not fully transfer into DataFrame columns and dtypes, and Pandas cannot natively write SAS files.

## References

- [Pandas I/O documentation](https://pandas.pydata.org/docs/reference/io.html)
- [Pandas `to_dict`, `to_numpy`, `to_records`, and formatting methods](https://pandas.pydata.org/docs/reference/frame.html)
- `01_binary_files.md`, `02_stats_files.md`, and `03_data_conversion_methods.md` in this folder for condensed comparison tables.
