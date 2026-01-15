# Python Project Template
This is a template repository for your python package.

---

# Table of Contents
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Continuous Integration](#continuous-integration)
- [Argparse](#argparse)
- [Using Data Files](#datafiles)
- [Using pyproject.toml](#using-pyprojecttoml)


---

## Project Structure

``` 
your_project/
├── .github/
| └── workflows/
|   └── ci.yml      # GitHub Actions CI pipeline
├── datafiles/      # Project data files .csv, .html etc.
├── docs/           # Documentation files
├── scripts/        # Helper scripts
│ └── ...
├── src/            
│ └── your_package/ # Main Python package
│   ├── init.py
│   └── ...
├── tests/          # Unit/Integration tests
│ └── test_*.py     
├── pyproject.toml  # Project metadata and tool configuration
├── README.md       # Project overview and setup instructions
```


- `pyproject.toml`: Build and packaging configuration.
- `src/your_package/`: Main source code.
- `scripts/`: Helper scripts or CLI tools.
- `tests/`: Unit and integration tests.
- `.github/workflows/`: CI/CD workflows (GitHub Actions).

---

## Getting Started

To use this template, follow these steps:


1. **Create a New Repository**: Click the "Use this template" button at the top of this repository. It will prompt you to create a new repository based on this template.
![Use this template](template.png)
2. **Name Your Repository**: Choose a name for your new repository and provide an optional description. Then click on the "Create repository from template" button.
3. **Clone the New Repository**: Clone the newly created repository to your local machine using the following command:

   ```bash
   git clone https://github.com/honda-research-institute/your-new-repo.git
    ```

### Prerequisites

- Python 3.8 or newer
- [pip](https://pip.pypa.io/en/stable/installation/)
- (Optional) [virtualenv](https://virtualenv.pypa.io/en/latest/) or [venv](https://docs.python.org/3/library/venv.html)



## Continuous Integration:
The continuous integration pipeline consists of three tests that must successfully pass before merging: Formatting, Linting, and Unit Tests. Tests are initiated automatically following each push. 

Linting: [pylint](https://pylint.readthedocs.io/en/stable/)

Formatting: [black](https://black.readthedocs.io/) and [isort](https://pycqa.github.io/isort/)

Testing: [pytest](https://docs.pytest.org/en/stable/)

CI: GitHub Actions

### Running Tests
To execute these tests locally before pushing, follow the steps below:

``` bash
./ci_formatting.sh --check # Only check formatting
./ci_formatting.sh # Reformat code
./ci_linting.sh # Linting
./ci_run_pytest.sh # Unit tests
```

## Argparse

It is recommended for modules or scripts in your project to use [argparse](https://docs.python.org/3/library/argparse.html) to provide a command-line interface (CLI). The argparse module makes it easy to write user-friendly command-line interfaces. 

``` bash
module_name.py arg1 arg2 arg3
```

To view available options and flags:
``` bash
python module_name.py --help
```
Example output:
```lua
usage: module_name.py [-h] --input INPUT --output OUTPUT [--flag]

optional arguments:
  -h, --help            show this help message and exit
  --input INPUT         Path to the input file
  --output OUTPUT       Path to the output directory
  --flag                Optional flag to enable something
```

## Datafiles

This project includes a `datafiles/` directory that contains input files used by various scripts (e.g. for testing, processing, or seeding data).


### Accessing Data Files from Scripts

To ensure your script works regardless of where it's run from, use `pathlib` to construct paths relative to the script file.

###  Example: Accessing `datafiles/your_file.txt` from `scripts/your_script.py`

```python
from pathlib import Path

# Get the project root (1 level up from scripts/)
project_root = Path(__file__).resolve().parent.parent
data_file = project_root / "datafiles" / "your_file.txt"

# Read the file
with data_file.open("r") as f:
    content = f.read()
    print(content)

```

## Using `pyproject.toml`

Pyproject.toml is a modern Python packaging setup with [`pyproject.toml`](https://peps.python.org/pep-0621/), managed via [Setuptools](https://setuptools.pypa.io/) and [PEP 621](https://peps.python.org/pep-0621/). This file defines metadata, dependencies, and build configuration for this project. It replaces older formats like `setup.py` and `setup.cfg`.

---

### Common Things You Might Edit

#### Add a New Dependency
```toml
[project]
dependencies = [
    "requests",
    "numpy>1.23.2",            # ← Add this
]
```
##### Version numbers:
The three numbers in the version number ```numpy>1.23.2``` represent the major version, minor version and patch number respectively.

Use `pip` to install the project in **editable/development mode**:

```bash
pip install -e .
```
This allows you to make changes to the code and use them without reinstalling.

#### Add Dev Tools (Optional)
For linters, formatters, or test tools, use:

```toml
[project.optional-dependencies]
dev = [
    "black",
    "pytest",
    "ruff"
]
```
Install them with:

```bash
pip install -e ".[dev]"
```

#### Include Data Files
If you add new files to your package (like templates, configs, or resources), update:

```toml
[tool.setuptools.package-data]
your_package = ["data/*.txt", "config/*.yaml"]
```

#### Running the Project as a CLI Application
You can run parts of this project like a command-line tool using a script-based entry point.

##### Step 1: Create Your Script Entry Point
In `scripts/run_calculator.py` (or any script you want):

##### Step 2:
Edit your pyproject.toml to include a [project.scripts] section:

```toml
[project.scripts]
run_calculator = "scripts.run_calculator:main"
```
This tells Python to expose a command-line command called `run_calculator` that runs the `main()` function from `scripts/run_calculator.py`.

##### Step 3: Install in Editable Mode
To test it locally:

```bash
pip install -e .
```

Now you can run:
```bash
run_calculator 2 4 add
```
