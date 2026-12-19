## Python Virtual Environment Setup Using uv

`uv` is a fast Python package and project manager. It can create virtual environments, install dependencies, and manage project packages.

### 1. Create a Virtual Environment

```powershell
uv venv --python 3.11
```

| Command | Description |
|---|---|
| `uv venv` | Creates a Python virtual environment. |
| `--python 3.11` | Specifies Python version 3.11. |
| `.venv` | Default directory where the virtual environment is created. |

### 2. Activate the Virtual Environment

```powershell
.venv\Scripts\Activate
```

| Component | Description |
|---|---|
| `.venv` | Virtual environment directory. |
| `Scripts` | Contains executable scripts for Windows. |
| `Activate` | Activates the virtual environment in the current terminal session. |

**Note:** Once activated, packages installed using `uv pip` are installed inside the virtual environment.

### 3. Install Packages Using `uv pip install`

This approach installs packages directly into the active virtual environment without adding them to `pyproject.toml`.

```powershell
uv pip install opencv-python==4.13.0.90

uv pip install jupyterlab notebook ipykernel numpy pandas matplotlib seaborn scikit-learn
```

| Package | Purpose |
|---|---|
| `opencv-python` | Computer vision and image processing. |
| `jupyterlab` | Interactive notebook development environment. |
| `notebook` | Classic Jupyter Notebook interface. |
| `ipykernel` | Allows the virtual environment to run as a Jupyter kernel. |
| `numpy` | Numerical computing and array operations. |
| `pandas` | Data manipulation and analysis. |
| `matplotlib` | Data visualization and plotting. |
| `seaborn` | Statistical data visualization. |
| `scikit-learn` | Machine learning tools and algorithms. |

**Version specification:**

`opencv-python==4.13.0.90` installs the exact specified version rather than selecting the latest available version.

### 4. Install Packages Using `uv add`

This approach manages project dependencies through `pyproject.toml`.

```powershell
uv add opencv-python==4.13.0.90

uv add jupyterlab notebook ipykernel numpy pandas matplotlib seaborn scikit-learn
```

| Command | Description |
|---|---|
| `uv add` | Adds dependencies to the project. |
| `pyproject.toml` | Stores project configuration and dependency declarations. |
| `uv.lock` | Records resolved dependency versions for reproducible installations. |
| `.venv` | Project virtual environment managed by uv. |

When you use `uv add`, uv automatically manages the project's environment and updates its dependency files.

### 5. Difference Between `uv pip install` and `uv add`

| Feature | `uv pip install` | `uv add` |
|---|---|---|
| Purpose | Installs packages into an environment. | Adds project dependencies. |
| Updates `pyproject.toml` | No | Yes |
| Updates `uv.lock` | No | Yes |
| Project dependency management | Manual | Automatic |
| Requires activated environment | Normally yes, unless an environment is explicitly targeted. | No |
| Best suited for | Environment-based package installation. | Project-based dependency management. |

### Key Takeaways

- `uv venv --python 3.11` creates a virtual environment using Python 3.11.
- Activate `.venv` before installing packages with `uv pip install`.
- Use `uv pip install` when you want to install packages directly into an environment.
- Use `uv add` when you want to manage dependencies through `pyproject.toml`.
- `uv add` also maintains the project's lockfile.
- Both approaches can install packages into a project's `.venv`.