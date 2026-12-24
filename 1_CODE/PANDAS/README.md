## Python Virtual Environment Setup Using uv

`uv` is a fast Python package and project manager. It can create virtual environments, install dependencies, and manage project packages.

### 1. Create a Virtual Environment

```powershell
uv venv --python 3.11
```

| Command           | Description                                                 |
| ----------------- | ----------------------------------------------------------- |
| `uv venv`       | Creates a Python virtual environment.                       |
| `--python 3.11` | Specifies Python version 3.11.                              |
| `.venv`         | Default directory where the virtual environment is created. |

### 2. Activate the Virtual Environment

```powershell
.venv\Scripts\Activate
```

| Component    | Description                                                        |
| ------------ | ------------------------------------------------------------------ |
| `.venv`    | Virtual environment directory.                                     |
| `Scripts`  | Contains executable scripts for Windows.                           |
| `Activate` | Activates the virtual environment in the current terminal session. |

**Note:** Once activated, packages installed using `uv pip` are installed inside the virtual environment.

### 3. Install Packages Using `uv pip install`

This approach installs packages directly into the active virtual environment without adding them to `pyproject.toml`.

```powershell
uv pip install opencv-python==4.13.0.90

uv pip install jupyterlab notebook ipykernel numpy pandas matplotlib seaborn scikit-learn
```

| Package           | Purpose                                                    |
| ----------------- | ---------------------------------------------------------- |
| `opencv-python` | Computer vision and image processing.                      |
| `jupyterlab`    | Interactive notebook development environment.              |
| `notebook`      | Classic Jupyter Notebook interface.                        |
| `ipykernel`     | Allows the virtual environment to run as a Jupyter kernel. |
| `numpy`         | Numerical computing and array operations.                  |
| `pandas`        | Data manipulation and analysis.                            |
| `matplotlib`    | Data visualization and plotting.                           |
| `seaborn`       | Statistical data visualization.                            |
| `scikit-learn`  | Machine learning tools and algorithms.                     |

**Version specification:**

`opencv-python==4.13.0.90` installs the exact specified version rather than selecting the latest available version.

**Install all project dependencies from `requirements.txt`:**

```powershell
uv pip install -r requirements.txt
```

| Package        | Purpose                                                       |
| -------------- | ------------------------------------------------------------- |
| `pandas`       | Data manipulation and analysis.                               |
| `numpy`        | Numerical computing and array operations.                     |
| `jupyterlab`   | Interactive notebook development environment.                 |
| `notebook`     | Classic Jupyter Notebook interface.                           |
| `ipykernel`    | Allows the virtual environment to run as a Jupyter kernel.    |
| `matplotlib`   | Data visualization and plotting.                              |
| `seaborn`      | Statistical data visualization.                               |
| `openpyxl`     | Reading and writing `.xlsx` Excel files.                      |
| `odfpy`        | Reading and writing OpenDocument `.ods` spreadsheet files.    |
| `pyarrow`      | Parquet, Feather and ORC file support.                        |
| `fastparquet`  | Alternative Parquet engine.                                   |
| `tables`       | HDF5 file support through PyTables.                           |
| `lxml`         | XML parsing and HTML table parsing.                           |
| `html5lib`     | HTML parsing engine used by `pd.read_html()`.                 |
| `beautifulsoup4` | HTML parsing engine used by `pd.read_html()`.               |
| `jinja2`       | Required by `df.to_latex()`.                                  |
| `tabulate`     | Required by `df.to_markdown()`.                               |
| `pyperclip`    | Clipboard operations used by `read_clipboard()` / `to_clipboard()`. |
| `sqlalchemy`   | SQL database connections for `pd.read_sql()` and `df.to_sql()`. |
| `pyreadstat`   | Reading SPSS files and writing `.sav` / `.zsav` files.        |
| `pyreadr`      | Reading and writing RData and RDS files.                      |

`pandas`, `numpy`, `matplotlib`, and `seaborn` cover the core notebooks and examples. The remaining packages enable the optional file formats covered in `Dataframes/04_dataframe_read_write/`.

### 4. Install Packages Using `uv add`

This approach manages project dependencies through `pyproject.toml`.

```powershell
uv add opencv-python==4.13.0.90

uv add jupyterlab notebook ipykernel numpy pandas matplotlib seaborn scikit-learn
```

| Command            | Description                                                          |
| ------------------ | -------------------------------------------------------------------- |
| `uv add`         | Adds dependencies to the project.                                    |
| `pyproject.toml` | Stores project configuration and dependency declarations.            |
| `uv.lock`        | Records resolved dependency versions for reproducible installations. |
| `.venv`          | Project virtual environment managed by uv.                           |

When you use `uv add`, uv automatically manages the project's environment and updates its dependency files.

### 5. Difference Between `uv pip install` and `uv add`

| Feature                        | `uv pip install`                                          | `uv add`                           |
| ------------------------------ | ----------------------------------------------------------- | ------------------------------------ |
| Purpose                        | Installs packages into an environment.                      | Adds project dependencies.           |
| Updates `pyproject.toml`     | No                                                          | Yes                                  |
| Updates `uv.lock`            | No                                                          | Yes                                  |
| Project dependency management  | Manual                                                      | Automatic                            |
| Requires activated environment | Normally yes, unless an environment is explicitly targeted. | No                                   |
| Best suited for                | Environment-based package installation.                     | Project-based dependency management. |

### 6. Launch JupyterLab

JupyterLab is installed inside `.venv`, so it must be launched from the activated environment. Activate first, then start JupyterLab from the folder you want to browse:

```powershell
.venv\Scripts\Activate
jupyter lab
```

| Command                    | Description                                                                                       |
| -------------------------- | ------------------------------------------------------------------------------------------------- |
| `.venv\Scripts\Activate` | Puts `.venv\Scripts` first on `PATH` for this terminal session.                               |
| `jupyter lab`            | Starts the JupyterLab server and opens it in the browser (usually `http://localhost:8888/lab`). |

The prompt changes to `(.venv) PS D:\...>` after activation, which confirms the correct environment is active.

**Launch without activating:**

```powershell
.venv\Scripts\jupyter-lab.exe
```

Both commands open the folder of the current working directory, so `cd` into the folder you want to browse first, or pass it as an argument:

```powershell
.venv\Scripts\jupyter-lab.exe Series
```

### 7. Troubleshooting

**`Jupyter command 'jupyter-lab' not found`**

This means the global Python installation is being used instead of `.venv`. The global install typically has `jupyter-core` only, so `jupyter lab` lists subcommands such as `kernel`, `run`, `trust` but cannot find `jupyter-lab`.

Fix it by activating the environment, or by calling the executable inside `.venv` directly:

```powershell
.venv\Scripts\Activate
jupyter lab
```

```powershell
.venv\Scripts\jupyter-lab.exe
```

```powershell
.venv\Scripts\python.exe -m jupyterlab
```

**Verify which environment is being used:**

```powershell
python -c "import sys; print(sys.executable)"
jupyter lab --version
```

The first command must print a path inside `.venv` (for example `D:\...\PANDAS\.venv\Scripts\python.exe`). If it prints a global installation path such as `C:\Users\...\Programs\Python\Python313\python.exe`, the environment is not activated.

### 8. Project Structure

| Path                    | Contents                                                                              |
| ----------------------- | ------------------------------------------------------------------------------------- |
| `Series/`             | Pandas Series notebooks, from creation to advanced methods. See `Series/README.md`. |
| `Dataframes/`         | Pandas DataFrame notebooks.                                                           |
| `Dataframes/04_dataframe_read_write/` | Reading and writing CSV, Excel, JSON, HTML/XML, SQL, binary and statistical formats. See `Dataframes/04_dataframe_read_write/README.md`. |
| `Pandas Time Series/` | Time series analysis notebooks.                                                       |
| `requirements.txt`    | Project dependencies for all notebooks, including optional file-format engines.       |
| `README.md`           | Environment setup and usage instructions.                                             |

### Key Takeaways

- `uv venv --python 3.11` creates a virtual environment using Python 3.11.
- Activate `.venv` before installing packages with `uv pip install`.
- `uv pip install -r requirements.txt` installs all packages required by the project notebooks, including optional file-format engines.
- Use `uv pip install` when you want to install packages directly into an environment.
- Use `uv add` when you want to manage dependencies through `pyproject.toml`.
- `uv add` also maintains the project's lockfile.
- Both approaches can install packages into a project's `.venv`.
- Activate `.venv` before running `jupyter lab`, otherwise the global Jupyter installation is used and `jupyter-lab` is not found.
- `.venv\Scripts\jupyter-lab.exe` launches JupyterLab without activating the environment.
