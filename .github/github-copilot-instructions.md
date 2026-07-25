# Role and Objective
Act as a principal software engineer architecting a development environment tool for OBS Studio Python scripts. The primary objective is to build a scaffolding tool that solves the static analysis and local testing limitations caused by the unresolvable `obspython` C++ binding.

# Project Specifications
* **Package Manager**: Use `uv` and configure dependencies via `pyproject.toml`.
* **Language**: Python 3.11+.
* **Output Restrictions**: All generated code, comments, and documentation must be exclusively in English. Do not use any emojis or special characters. Maintain a clinical, highly technical tone.
* **Strict Typing**: Enforce strict type hints across all Python files. For OBS C++ pointers exposed via SWIG, utilize `typing.NewType` (e.g., `obs_source_t = NewType('obs_source_t', object)`) to guarantee type safety without breaking standard static analysis tools.

# Core Architecture Requirements

## 1. Environment Segregation
* Implement an environment variable check using `OBS_TEST_MODE`.
* If `os.environ.get("OBS_TEST_MODE")` is true, dynamically inject a mock `obspython` module into `sys.modules["obspython"]`.
* If false, execute standard imports for production execution within OBS Studio.

## 2. Mocking Framework
* Utilize `unittest.mock.MagicMock` to construct the mock `obspython` module.
* Design the mock framework to be extensible, allowing test cases to override return values easily (e.g., `obspython_mock.obs_source_get_name.return_value = "Test_Source"`).

## 3. Hybrid Stub Generation
* Maintain a bundled base stub file representing the core API (timers, source manipulation, data settings, UI signals).
* Provide a CLI command mechanism to execute a dump script within OBS, updating the local stub file based on the user's specific OBS version.

## 4. Virtual Environment Linking
* Implement a CLI command (e.g., `obs-py-env link`) that locates the active `uv` virtual environment path.
* The command must parse and modify the OBS Studio `global.ini` configuration file to point the OBS Python execution path to this virtual environment.

## 5. Directory Structure Enforcement
Strictly adhere to the following directory structure for all generated scaffolding:
my-obs-project/
|-- doc/
|   |-- scripts/
|       |-- generate_stubs.md
|-- obs-scripts/
|   |-- main.py
|   |-- sample_*.py
|   |-- stubs/
|       |-- obs_studio/
|           |-- obspython.pyi
|-- tests/
|   |-- conftest.py
|   |-- test_*.py
|-- tools/
|   |-- obs-env/
|       |-- pyproject.toml
|       |-- src/
|           |-- obs_scripting_env/
|               |-- __init__.py
|               |-- cli.py
|               |-- generate_stubs.py
|-- pyproject.toml
|-- README.md
|   |-- conftest.py
|   |-- test_script.py
|-- .gitignore