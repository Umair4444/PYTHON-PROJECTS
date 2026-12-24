### Statistical File Formats

Statistical file formats store and exchange datasets between software such as SAS, SPSS, Stata, and R.

| File Format     | Read Function      | Save Method                       | Extension        |
| --------------- | ------------------ | --------------------------------- | ---------------- |
| SAS             | `pd.read_sas()`    | Not natively supported            | `.sas7bdat`      |
| SAS Transport   | `pd.read_sas()`    | Not natively supported            | `.xpt`           |
| SPSS            | `pd.read_spss()`   | `pyreadstat.write_sav()`          | `.sav`           |
| SPSS Compressed | `pd.read_spss()`   | `pyreadstat.write_sav(zsav=True)` | `.zsav`          |
| Stata           | `pd.read_stata()`  | `df.to_stata()`                   | `.dta`           |
| R Data          | `pyreadr.read_r()` | `pyreadr.write_rdata()`           | `.rdata`, `.rda` |
| R Serialized    | `pyreadr.read_r()` | `pyreadr.write_rds()`             | `.rds`           |

#### Required Dependencies

| Package      | Supported Formats         | Installation                |
| ------------ | ------------------------- | --------------------------- |
| Pandas       | SAS, SAS Transport, Stata | `uv pip install pandas`     |
| `pyreadstat` | SPSS                      | `uv pip install pyreadstat` |
| `pyreadr`    | R Data, R Serialized      | `uv pip install pyreadr`    |

#### Important Comparison

| Feature                   | SAS    | SPSS         | Stata  | R         |
| ------------------------- | ------ | ------------ | ------ | --------- |
| Native Pandas Reading     | Yes    | No           | Yes    | No        |
| Native Pandas Writing     | No     | No           | Yes    | No        |
| External Package Required | No     | Yes          | No     | Yes       |
| Main Python Library       | Pandas | `pyreadstat` | Pandas | `pyreadr` |

#### Important Notes

1. `pd.read_sas()` reads both SAS datasets (`.sas7bdat`) and SAS Transport files (`.xpt`).
2. Pandas does not natively support writing SAS files.
3. `pd.read_spss()` reads SPSS files, while `pyreadstat.write_sav()` saves `.sav` and `.zsav` files.
4. Use `zsav=True` when saving compressed SPSS `.zsav` files.
5. `pd.read_stata()` and `df.to_stata()` support reading and writing Stata files.
6. `pyreadr.read_r()` reads RData and RDS files; `write_rdata()` and `write_rds()` save them.
7. `pyreadr.read_r()` returns a dictionary-like collection of objects. RData objects use their names as keys, while RDS objects typically use `None`.
8. Statistical files may contain labels and metadata that are not fully preserved when converted into Pandas DataFrames.
