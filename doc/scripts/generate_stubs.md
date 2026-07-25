# `generate_stubs.py` Architecture Document

## Overview

`generate_stubs.py` is a tool that automatically generates a typed stub file (`.pyi`) for the OBS Python scripting API from Doxygen XML output. It converts C++ type information into Python type annotations, supporting IDE code completion and type checkers.

## Objective

- **Type Safety**: Express OBS C API function signatures with Python type annotations.
- **Improved Developer Experience**: Provide IDE intellisense, code completion, and type checking.
- **Maintainability**: Eliminates the need for manual updates when the API changes, as it is automatically generated from Doxygen XML.

## Input/Output

| Item | Description |
| --- | --- |
| Input | Doxygen XML output directory (a set of `.xml` files containing each function definition) |
| Output | `obs-scripts/stubs/obs_studio/obspython.pyi` (type stub file) |

## Architecture Overview

```text
Doxygen XML Files
       ↓
parse_arguments() → collect_function_specs()
       ↓
[FunctionSpec, FunctionSpec, ...]
       ↓
build_stub_content() → resolve_python_type()
       ↓
write_stub_file()
       ↓
obspython.pyi
```

## Major Components

### 1. Data Models

#### `FunctionSpec`

```python
@dataclass
class FunctionSpec:
    name: str # Function name
    return_type_cpp: str # C++ return type
    parameters: list[tuple[str, str]] # (C++ type, parameter name)
    brief_description: str # Function description
```

Holds structured function metadata extracted from Doxygen XML.

#### `EnumSpec`

```python
@dataclass
class EnumSpec:
    name: str # enum name
    values: list[tuple[str, str | None]] # (value name, initializer or None)
    brief_description: str # enum description
```

Holds structured enum definitions extracted from Doxygen XML. If an initializer is not specified, values are assigned sequentially starting from 0, following standard C behavior.

### 2. Type Mapping Strategy

#### Basic Type Mapping: `CPP_TO_PYTHON_TYPE_MAP`

Maps basic C++ types to Python types:

- `bool` → `bool`
- `const char *` / `char *` → `str`
- `double` / `float` → `float`
- Integer types like `int`, `size_t`, `uint32_t` → `int`
- `void` → `None` (for return types) / `Any` (for parameter types)

#### OBS Pointer Type Mapping: `OBS_POINTER_PATTERN`

Defines OBS-specific pointer types (e.g., `obs_source_t *`) as `NewType`:

```python
# Example output
obs_source_t = NewType("obs_source_t", object)
obs_scene_t = NewType("obs_scene_t", object)
```

Strategy:

- Detects OBS pointer types with the regex `^(?:const\s+)?(obs_[A-Za-z0-9_]*_t)\s*\*$`
- Aggregates various `obs_*_t` types into `generated_newtypes` (automatically generating about 34 types).
- Defines them all as `NewType` definitions at the top of the generated file (`obs-scripts/stubs/obs_studio/obspython.pyi`).

#### Enum Type Mapping: `ENUM_PATTERN`

Defines C/C++ enum types as integer constants:

```python
# Example output
OBS_TEXT_DEFAULT: int = 0
OBS_TEXT_PASSWORD: int = 1
OBS_TEXT_MULTILINE: int = 2
OBS_TEXT_INFO: int = 3
```

Strategy:

- Detects enum types with the regex `^enum\s+(\w+)$`.
- Maps function parameter types like `enum obs_text_type` to `int`.
- Defines enum values (e.g., `OBS_TEXT_DEFAULT`) as module-level integer constants.
- If an initializer is not specified, assigns values sequentially starting from 0, following the C standard.
- Retains expressions for bitwise operations (e.g., `1 << 1`) as well.

#### Advanced Type Mapping

- **Function Pointer Types**: Handles `(*callback)(...)` patterns as `Callable[[Any, ...], Any]`.
- **Void Pointers**: Explicitly maps `void *` to `Any`.
- **Reference Types**: Removes `&` and resolves the type recursively.
- **`const` Qualifiers**: Normalizes and removes them before type mapping.

#### Type Resolution Logic: `resolve_python_type()`

```text
Input: C++ type string
  ↓
1. Check for manual overrides (`MANUAL_OVERRIDES`)
2. Normalize (unify whitespace, handle `const` qualifiers)
3. Match enum type pattern (`enum xxx`) → `int`
4. Look up in basic type map (primitives, strings, etc.)
5. Match OBS pointer type pattern (`obs_*_t *`)
6. Detect function pointers (`(*xxx)` pattern) → `Callable[[Any, ...], Any]`
7. Process pointers/references (remove `*`, `&` and recurse)
8. Fallback for generic pointers to `Any`
  ↓
Output: Python type string (or `Any` if unresolvable)
```

This type resolution allows Pylance to accurately type-check all functions, strictly specifying resolvable types and falling back to `Any` only for types that are difficult to analyze.

### 3. Main Processing Functions

| Function | Responsibility |
| --- | --- |
| `parse_arguments()` | Parses command-line arguments (Doxygen XML directory, SWIG file location). |
| `find_swig_file()` | Detects the SWIG file from a direct path or search paths. |
| `extract_swig_ignored_functions()` | Extracts ignored function names from `%ignore` directives in the SWIG file. |
| `collect_function_specs()` | Extracts all functions from the XML directory and applies the SWIG filter. |
| `collect_enum_specs()` | Extracts all enum definitions from the XML directory. |
| `parse_function_member()` | Generates a `FunctionSpec` from a single `memberdef` element. |
| `parse_enum_member()` | Generates an `EnumSpec` from a single `memberdef` element. |
| `normalize_cpp_type()` | Normalizes C++ type strings (unifies whitespace, handles qualifiers). |
| `normalize_identifier()` | Corrects parameter names to be valid Python identifiers (keywords, leading numbers, etc.). |
| `flatten_xml_text()` | Extracts and normalizes text from an XML element. |
| `resolve_python_type()` | Converts C++ types to Python types (primitives, pointers, enums, function pointers, etc.). |
| `render_function_signature()` | Renders a single function's signature, docstring, and type annotations. |
| `build_stub_content()` | Constructs the `.pyi` file content from all functions and enum constants. |
| `write_stub_file()` | Writes the stub file to disk. |

## Processing Flow

### Step 1: XML Collection

#### Function Collection (`collect_function_specs()`)

```python
for xml_file in doxygen_xml_dir/*.xml:
    root = parse(xml_file)
    for memberdef[kind='function'] in root:
        spec = parse_function_member(memberdef)
        function_specs.append(spec)
```

NOTE: Prevents duplicate function names using `seen_names` (only the first occurrence of a function with the same name is used).

#### Enum Collection (`collect_enum_specs()`)

```python
for xml_file in doxygen_xml_dir/*.xml:
    root = parse(xml_file)
    for memberdef[kind='enum'] in root:
        spec = parse_enum_member(memberdef)
        enum_specs.append(spec)
```

NOTE: Prevents duplicate enum names using `seen_names` (only the first occurrence of an enum with the same name is used).

### Step 2: Stub Generation (`build_stub_content()` and `render_function_signature()`)

```python
generated_newtypes = set()
rendered_functions = []

for spec in function_specs:
    # Render each function's signature
    rendered_function = render_function_signature(
        spec, generated_newtypes
    )
    rendered_functions.append(rendered_function)

# Inside render_function_signature():
# 1. Resolve parameter types
for cpp_type, param_name in spec.parameters:
    python_type = resolve_python_type(
        cpp_type,
        function_name=spec.name,
        is_return_type=False,
        generated_newtypes=generated_newtypes
    )
    
# 2. Resolve return type
return_type = resolve_python_type(
    spec.return_type_cpp,
    function_name=spec.name,
    is_return_type=True,
    generated_newtypes=generated_newtypes
)

# 3. Track usage of Any type and add noqa comments if necessary
if has_any_type:
    signature += "  # noqa: ANN401"

# Stub file structure:
# 1. Header comment
# 2. Type imports (from typing import Any, NewType)
# 3. NewType definitions (obs_*_t types, in alphabetical order)
# 4. Enum constant definitions (defined with values, e.g., OBS_TEXT_DEFAULT: int = 0)
# 5. Function definitions (with docstrings)
```

### Step 3: File Output (`write_stub_file()`)

```python
OUTPUT_STUB_PATH = Path("obs-scripts/stubs/obs_studio/obspython.pyi")
OUTPUT_STUB_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_STUB_PATH.write_text(content, encoding="utf-8")
```

## Special Handling

### Parameter Name Normalization

```python
def normalize_identifier(raw_name: str, fallback_index: int) -> str:
    # If name is missing in XML → arg<N>
    # Non-ASCII characters → replaced with underscore
    # Starts with a digit → add `arg_` prefix
    # Python keyword → add underscore suffix
```

### C++ Type Normalization

```python
def normalize_cpp_type(raw_cpp_type: str) -> str:
    # Unify non-breaking space (\xa0) to regular space
    # Unify whitespace around pointer/reference symbols
    # Collapse consecutive spaces into a single space
```

### Handling `void` Type and Variadic Arguments

```python
if normalized_type == "void":
    # `void` in parameters is not processed (skipped)
    # `void` in return type is mapped to `None`

if normalized_type == "...":
    # Variadic arguments → *args: Any
```

## Configuration and Customization Points

### 1. `MANUAL_OVERRIDES`

Manually specify the return type for functions where automatic type resolution fails:

```python
MANUAL_OVERRIDES: dict[str, str] = {
    "function_name": "ReturnType",
}
```

### 2. `CPP_TO_PYTHON_TYPE_MAP`

Allows extending with additional C++ ↔ Python type mappings.

### 3. `OUTPUT_STUB_PATH`

Allows changing the output path for the generated file.

## Error Handling

- **XML Parse Errors**: Catches `ET.ParseError`, prints a warning, and continues processing (failure of a single file does not affect the whole process).
- **Directory Existence Check**: If `xml_directory` does not exist, prints to `stderr` and exits.
- **SWIG File Not Found**: If not found in the specified path or search paths, exits with an error.
- **Invalid Identifiers**: Automatically corrected (digit prefixes, keyword conflicts, etc.).
- **Duplicate Function Names**: Tracked with `seen_names`, and only the first occurrence of a function with the same name is used.

## Example Output

```python
"""Auto-generated obspython typing stubs from Doxygen XML."""

from typing import Any, Callable, NewType

obs_data_t = NewType("obs_data_t", object)
obs_scene_t = NewType("obs_scene_t", object)
obs_source_t = NewType("obs_source_t", object)

# Enum constants
# obs_text_type
OBS_TEXT_DEFAULT: int = 0
OBS_TEXT_PASSWORD: int = 1
OBS_TEXT_MULTILINE: int = 2
OBS_TEXT_INFO: int = 3

def obs_data_create() -> obs_data_t:
    """Create an obs_data object"""
    ...

def obs_data_set_string(data: obs_data_t, name: str, value: str) -> None:
    """Set a string value on the obs_data object"""
    ...

def obs_properties_add_text(props: obs_properties_t, name: str, desc: str, type: int) -> obs_property_t:
    """Add a text property"""
    ...
```

## Usage

### Step 1: Doxyfile Configuration

Specify the paths to the OBS Studio source code in the `INPUT` of your Doxyfile. **Important**: Include both `libobs` (core API) and `frontend/api` (frontend API) directories:

```Doxyfile
INPUT = /path/to/obs-studio/libobs \
        /path/to/obs-studio/frontend/api

RECURSIVE = YES

PREDEFINED = ENABLE_FRONTEND
```

**Key Configuration Points:**

- **INPUT**: Must include both directories to capture all available Python APIs
  - `libobs`: Core OBS API (sources, scenes, outputs, filters, etc.)
  - `frontend/api`: Frontend API (streaming controls, scene switching, event hooks, etc.)
- **RECURSIVE**: Set to `YES` to recursively scan subdirectories
- **PREDEFINED**: Define `ENABLE_FRONTEND` to enable conditional compilation of frontend APIs in headers

### Step 2: XML Generation

```bash
doxygen Doxyfile
```

Output: XML files will be generated in `doxygen_output/xml/`.

### Step 3: Stub Generation

Generate stubs by specifying the location of the SWIG file. Run using one of the following methods:

**Method A: Specify the SWIG file directly:**

```bash
uv run obs-generate-stubs doxygen_output/xml --swig-file /path/to/obspython.i
```

**Method B: Search for the SWIG file in search paths:**

```bash
uv run obs-generate-stubs doxygen_output/xml --swig-search-paths /path1 /path2 /path3
```

**Output**: `obs-scripts/stubs/obs_studio/obspython.pyi`

**Error**: If the SWIG file is not specified, the script will exit with an error:

```text
Error: SWIG file not found. Provide --swig-file or --swig-search-paths
```

### Practical Example

```bash
# Clone the OBS Studio source
git clone <https://github.com/obsproject/obs-studio.git>

# Run in the obs-python-script directory
cd obs-python-script

# Edit Doxyfile (set INPUT to include both libobs and frontend/api)
# INPUT = C:/path/to/obs-studio/libobs \
#         C:/path/to/obs-studio/frontend/api
# RECURSIVE = YES
# PREDEFINED = ENABLE_FRONTEND

# Generate XML
doxygen Doxyfile

# Generate stubs (specify SWIG file directly)
uv run obs-generate-stubs doxygen_output/xml --swig-file "C:/path/to/obs-studio/shared/obs-scripting/obspython/obspython.i"
```

**Or, using search paths:**

```bash
# Generate stubs (search for SWIG file in multiple search paths)
uv run obs-generate-stubs doxygen_output/xml --swig-search-paths "C:/path/to/obs-studio/shared/obs-scripting/obspython" "/alternative/swig/location"
```

## SWIG File Integration

Extracts `%ignore` directives from the official OBS SWIG bindings (`obspython.i`) to accurately identify functions that are excluded from the Python scripting API.

### Features

- **Automatic Filtering**: Automatically excludes 30 functions specified in SWIG's `%ignore` directives.
- **Exclusion of Callback Functions**: Excludes callback functions that expect function pointers, removing APIs that are not callable from Python.
- **Environment Independence**: The path to the SWIG file is specified via a command-line argument, eliminating the need for hardcoded paths.

### Example of Extracted Ignored Functions

```text
blog, blogva, bcrash, base_set_crash_handler, obs_register_source_s,
obs_output_set_video, obs_output_video, obs_add_tick_callback,
obs_remove_tick_callback, obs_add_main_render_callback,
obs_remove_main_render_callback, obs_enum_sources, obs_properties_add_button,
observable_handler_connect, obs_hotkey_register_frontend, ...
```

## Troubleshooting

### Frontend API Functions Missing in Generated Stubs

**Problem**: Functions like `obs_frontend_add_event_callback`, `obs_frontend_get_current_scene`, and related frontend APIs are not appearing in the generated stub file.

**Cause**: The Doxyfile `INPUT` configuration only includes `libobs` directory, which does not contain frontend API headers. Frontend APIs are located in a separate `frontend/api` directory.

**Solution**:

1. Update your Doxyfile to include both directories:

   ```doxyfile
   INPUT = /path/to/obs-studio/libobs \
           /path/to/obs-studio/frontend/api
   ```

2. Enable conditional compilation for frontend APIs:

   ```doxyfile
   PREDEFINED = ENABLE_FRONTEND
   ```

3. Enable recursive scanning:

   ```doxyfile
   RECURSIVE = YES
   ```

4. Regenerate XML and stubs:

   ```bash
   doxygen Doxyfile
   uv run obs-generate-stubs doxygen_output/xml --swig-file /path/to/obspython.i
   ```

**Verification**: After regeneration, search for `obs_frontend` in the generated stub file:

```bash
grep -n "obs_frontend" obs-scripts/stubs/obs_studio/obspython.pyi
```

### SWIG File Not Found Error

**Problem**: Script exits with "Error: SWIG file not found. Provide --swig-file or --swig-search-paths"

**Solution**: Specify the path to the SWIG interface file using one of:

- `--swig-file /path/to/obs-studio/shared/obs-scripting/obspython/obspython.i`
- `--swig-search-paths /path/to/obs-studio/shared/obs-scripting/obspython`

## Future Extension Possibilities

- Managing type mappings via JSON/YAML configuration files.
- Support for multiple output formats (type definition files other than `.pyi`).
- Support for type information sources other than Doxygen XML.
- A validation tool for the generated stubs.
- Incremental generation (processing only changed files).
- More detailed type specifications for function pointers.
- An option to convert enum types to `Literal` types or custom Enum types.
- Namespace partitioning for enum groups.

## Example Execution Results

Results of running this script on the official OBS Studio source code:

### Generation Statistics

- **Generated File**: `obs-scripts/stubs/obs_studio/obspython.pyi`
- **File Size**: Approx. 230 KB (libobs only) / 250+ KB (with frontend API)
- **File Lines**: Approx. 6,100 lines (libobs only) / 6,500+ lines (with frontend API)
- **Number of Function Definitions**: 2,010 (libobs only) / 2,100+ (with frontend API)
- **Number of Enum Definitions**: 55 (approx. 340 constants)
- **Number of NewType Definitions**: 34 (OBS pointer types)
- **Automatically Excluded from SWIG**: 30 (`%ignore` directives)

**Note**: Statistics above show approximate values. The "with frontend API" numbers include frontend event handling, streaming controls, scene management, and hotkey registration functions when `ENABLE_FRONTEND` is defined in Doxyfile.

### Type Checking Quality

The generated file is recognized by Python type checkers (like mypy, pyright/Pylance) and IDEs (like VSCode), providing the following quality:

- **Pylance Warnings**: Initial implementation ~1,600+ → Now minimized (all functions that can be accurately typed are checked).
- **Type Inference Accuracy**:
  - Primitive types (int, str, float, bool): 100% accurate
  - OBS pointer types (`obs_*_t`): 100% accurate (type safety via NewType)
  - Enum types (`enum obs_text_type`): 100% accurate (mapped to int, constant values assigned)
  - Function pointers: Type-safe as `Callable[[Any, ...], Any]`
  - Other complex types: Fallback to `Any` as needed (with `# noqa: ANN401`)

### Code Completion Support

- Automatic display of function signatures in the IDE.
- Inline display of parameter names and their types.
- Provides Doxygen's brief description as a docstring.
- Distinguishes OBS object types with NewType (prevents mixing incorrect types).
- Enum constant values can be checked on hover (e.g., `OBS_TEXT_DEFAULT = 0`）
