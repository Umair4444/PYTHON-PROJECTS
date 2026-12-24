### Binary and Columnar File Formats

Binary and columnar file formats are commonly used for efficient data storage, faster reading and writing, data exchange, and large-scale analytical workloads.

| File Format | Read Function       | Save Method       | Extension         |
| ----------- | ------------------- | ----------------- | ----------------- |
| Parquet     | `pd.read_parquet()` | `df.to_parquet()` | `.parquet`        |
| Feather     | `pd.read_feather()` | `df.to_feather()` | `.feather`        |
| Pickle      | `pd.read_pickle()`  | `df.to_pickle()`  | `.pkl`, `.pickle` |
| HDF5        | `pd.read_hdf()`     | `df.to_hdf()`     | `.h5`, `.hdf5`    |
| ORC         | `pd.read_orc()`     | `df.to_orc()`     | `.orc`            |

#### Required Dependencies

| File Format | Required Package                | Installation             |
| ----------- | ------------------------------- | ------------------------ |
| Parquet     | `pyarrow` or `fastparquet`      | `uv pip install pyarrow` |
| Feather     | `pyarrow`                       | `uv pip install pyarrow` |
| Pickle      | Built-in Python `pickle` module | No installation required |
| HDF5        | `tables` (PyTables)             | `uv pip install tables`  |
| ORC         | `pyarrow`                       | `uv pip install pyarrow` |

**Note:** Install the required dependencies before reading or writing the corresponding file formats.

#### Important Notes

1. `pd.read_parquet()` and `df.to_parquet()` are used for reading and writing Parquet files.
2. `pd.read_feather()` and `df.to_feather()` are used for reading and writing Feather files.
3. `pd.read_pickle()` and `df.to_pickle()` are used for Python object serialization.
4. `pd.read_hdf()` and `df.to_hdf()` are used for reading and writing HDF5 files.
5. `pd.read_orc()` and `df.to_orc()` are used for reading and writing ORC files.
6. Parquet, Feather, and ORC use columnar storage.
7. Pickle files should only be loaded from trusted sources because deserialization can execute arbitrary code.
8. HDF5 supports `"fixed"` and `"table"` storage formats.
9. Feather requires a default DataFrame index. Use `reset_index()` to preserve a custom index as a regular column.
10. Some parameters and defaults vary between Pandas and the underlying storage-engine versions.

### Comparing Binary and Columnar File Formats

| Feature              | Parquet                | Feather              | Pickle               | HDF5                | ORC                       |
| -------------------- | ---------------------- | -------------------- | -------------------- | ------------------- | ------------------------- |
| Storage              | Columnar               | Columnar             | Binary serialization | Hierarchical        | Columnar                  |
| Compression          | Yes                    | Yes                  | Yes                  | Yes                 | Yes                       |
| Column Selection     | Yes                    | Yes                  | No                   | Yes (table format)  | Yes                       |
| Row Filtering        | Yes (engine-dependent) | No general filtering | No                   | Yes (table format)  | Engine-dependent          |
| Append Support       | Dataset workflows      | No standard append   | No                   | Yes (table format)  | No standard Pandas append |
| Language Independent | Yes                    | Yes                  | No                   | Yes                 | Yes                       |
| Best Use             | Analytical storage     | Fast data exchange   | Python objects       | Structured datasets | Big-data analytics        |

**Recommendation:**

- **Parquet:** General-purpose analytical data storage.
- **Feather:** Fast DataFrame exchange between data-processing systems.
- **Pickle:** Python object serialization.
- **HDF5:** Hierarchical and scientific data storage.
- **ORC:** Large-scale analytical workloads.
