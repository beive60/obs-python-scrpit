"""Generate a typed obspython stub from Doxygen XML output."""

from __future__ import annotations

import argparse
import keyword
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path

OUTPUT_STUB_PATH = Path("obs-scripts/stubs/obs_studio/obspython.pyi")

MANUAL_OVERRIDES: dict[str, str] = {
    # "function_name": "ReturnType",
}

CPP_TO_PYTHON_TYPE_MAP: dict[str, str] = {
    "bool": "bool",
    "char": "str",
    "const char": "str",
    "char *": "str",
    "const char *": "str",
    "char const *": "str",
    "double": "float",
    "float": "float",
    "int": "int",
    "int32_t": "int",
    "int64_t": "int",
    "long": "int",
    "long long": "int",
    "short": "int",
    "size_t": "int",
    "ssize_t": "int",
    "uint8_t": "int",
    "uint16_t": "int",
    "uint32_t": "int",
    "uint64_t": "int",
    "unsigned": "int",
    "unsigned char": "int",
    "unsigned int": "int",
    "unsigned long": "int",
    "unsigned long long": "int",
    "void": "None",
}

OBS_POINTER_PATTERN = re.compile(r"^(?:const\s+)?(obs_[A-Za-z0-9_]*_t)\s*\*$")
ENUM_PATTERN = re.compile(r"^enum\s+(\w+)$")


@dataclass(slots=True)
class FunctionSpec:
    """Structured representation of a function extracted from Doxygen."""

    name: str
    return_type_cpp: str
    parameters: list[tuple[str, str]]
    brief_description: str


@dataclass(slots=True)
class EnumSpec:
    """Structured representation of an enum extracted from Doxygen."""

    name: str
    values: list[tuple[str, str | None]]  # (value_name, initializer or None)
    brief_description: str


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments for non-interactive execution."""

    parser = argparse.ArgumentParser(
        prog="generate_stubs",
        description=(
            "Generate obs-scripts/stubs/obs_studio/obspython.pyi "
            "from Doxygen XML."
        ),
    )
    parser.add_argument(
        "doxygen_xml_dir",
        type=Path,
        help="Path to the Doxygen XML output directory.",
    )
    parser.add_argument(
        "--swig-file",
        type=Path,
        default=None,
        help="Path to the SWIG .i file for extracting ignored functions. "
        "Takes precedence over --swig-search-paths.",
    )
    parser.add_argument(
        "--swig-search-paths",
        type=Path,
        nargs="*",
        default=None,
        help="Search paths for SWIG .i file (space-separated). "
        "Required unless --swig-file is provided.",
    )
    return parser.parse_args()


def find_swig_file(
    swig_file_override: Path | None = None,
    search_paths: list[Path] | None = None,
) -> Path | None:
    """Locate the SWIG file, using override or searching provided paths.

    Args:
        swig_file_override: Direct path to SWIG file (takes precedence)
        search_paths: List of paths to search for SWIG file

    Returns:
        Path to found SWIG file, or None if not found
    """

    if swig_file_override:
        swig_file_override = swig_file_override.resolve()
        if swig_file_override.exists():
            return swig_file_override
        print(
            f"Error: SWIG file not found at {swig_file_override}",
            file=sys.stderr,
        )
        return None

    # Search provided paths
    if search_paths:
        for search_path in search_paths:
            resolved_path = search_path.resolve()
            if not resolved_path.is_dir():
                continue

            potential_file = resolved_path / "obspython.i"
            if potential_file.is_file():
                return potential_file
    return None


def extract_swig_ignored_functions(swig_file_path: Path) -> set[str]:
    """Extract function names from %ignore directives in SWIG file.

    Parses lines like:
        %ignore function_name;
        %ignore function_name(params);
    """

    ignored: set[str] = set()
    # Anchor the pattern to the start of the line, allowing for leading whitespace.
    ignore_pattern = re.compile(r"^\s*%ignore\s+(\w+)(?:\s*\([^)]*\))?\s*;")

    try:
        content = swig_file_path.read_text(encoding="utf-8")
    except Exception as e:
        print(
            f"Error reading SWIG file {swig_file_path}: {e}",
            file=sys.stderr,
        )
        return ignored

    for line in content.splitlines():
        # Use match() to check for the pattern at the beginning of the line.
        match = ignore_pattern.match(line)
        if match:
            function_name = match.group(1)
            ignored.add(function_name)

    return ignored


def normalize_cpp_type(raw_cpp_type: str) -> str:
    """Normalize C++ type spellings for deterministic type mapping."""

    normalized = " ".join(raw_cpp_type.replace("\xa0", " ").split())
    normalized = re.sub(r"\s*([*&])\s*", r" \1 ", normalized)
    normalized = re.sub(r"\s+", " ", normalized).strip()
    return normalized


def normalize_identifier(
    raw_name: str, fallback_index: int, seen_names: set[str] | None = None
) -> str:
    """Normalize parameter names into valid Python identifiers.

    Ensures uniqueness by appending numeric suffixes to duplicates.
    """

    candidate = raw_name.strip() or f"arg{fallback_index}"
    candidate = re.sub(r"\W", "_", candidate)
    if candidate and candidate[0].isdigit():
        candidate = f"arg_{candidate}"
    if keyword.iskeyword(candidate):
        candidate = f"{candidate}_"

    candidate = candidate or f"arg{fallback_index}"

    # Make unique if seen_names is provided
    if seen_names is not None:
        original = candidate
        counter = 1
        while candidate in seen_names:
            candidate = f"{original}{counter}"
            counter += 1
        seen_names.add(candidate)

    return candidate


def should_include_function(
    function_name: str, swig_ignored_functions: set[str]
) -> bool:
    """Check if a function should be included in the stub file.

    Excludes:
    - Functions in SWIG_IGNORED_FUNCTIONS
    - C++ destructors (starting with ~)
    - C++ operators (containing 'operator')
    - Private methods and special methods
    """

    if function_name in swig_ignored_functions:
        return False

    # C++ destructors start with ~
    if function_name.startswith("~"):
        return False

    # C++ operators contain "operator"
    if "operator" in function_name:
        return False

    # Skip private/internal methods (though Doxygen shouldn't expose these)
    if function_name.startswith("_"):  # noqa: SIM103 - Preserved for structural symmetry of guard clauses.
        return False

    return True


def flatten_xml_text(node: ET.Element | None) -> str:
    """Flatten XML text content into a single whitespace-normalized string."""

    if node is None:
        return ""
    return " ".join("".join(node.itertext()).split())


def parse_function_member(
    member: ET.Element,
    swig_ignored_functions: set[str],
) -> FunctionSpec | None:
    """Extract one function definition from a Doxygen memberdef element.

    Returns None if the function should be excluded from the stub.
    """

    function_name = flatten_xml_text(member.find("name"))
    if not function_name:
        return None

    # Filter out excluded functions
    if not should_include_function(function_name, swig_ignored_functions):
        return None

    return_type_cpp = flatten_xml_text(member.find("type"))
    parameters: list[tuple[str, str]] = []
    seen_param_names: set[str] = set()

    for index, param in enumerate(member.findall("param"), start=1):
        raw_type = flatten_xml_text(param.find("type"))
        if not raw_type:
            continue
        raw_name = flatten_xml_text(param.find("declname"))
        # Pass seen_param_names to ensure uniqueness
        parameter_name = normalize_identifier(
            raw_name, fallback_index=index, seen_names=seen_param_names
        )
        parameters.append((raw_type, parameter_name))

    brief_description = flatten_xml_text(member.find("briefdescription"))
    return FunctionSpec(
        name=function_name,
        return_type_cpp=return_type_cpp,
        parameters=parameters,
        brief_description=brief_description,
    )


def parse_enum_member(member: ET.Element) -> EnumSpec | None:
    """Extract one enum definition from a Doxygen memberdef element.

    Returns None if the enum should be excluded from the stub.
    """

    enum_name = flatten_xml_text(member.find("name"))
    if not enum_name:
        return None

    # Skip internal/private enums
    if enum_name.startswith("_"):
        return None

    values: list[tuple[str, str | None]] = []
    for enum_value in member.findall("enumvalue"):
        value_name = flatten_xml_text(enum_value.find("name"))
        if not value_name:
            continue
        # Extract initializer if present (e.g., "= 5")
        initializer_node = enum_value.find("initializer")
        initializer = (
            flatten_xml_text(initializer_node) if initializer_node is not None else None
        )
        values.append((value_name, initializer))

    brief_description = flatten_xml_text(member.find("briefdescription"))
    return EnumSpec(
        name=enum_name,
        values=values,
        brief_description=brief_description,
    )


def resolve_python_type(
    cpp_type: str,
    *,
    function_name: str,
    is_return_type: bool,
    generated_newtypes: set[str],
) -> str:
    """Resolve one C++ type token into a Python annotation string."""

    if is_return_type and function_name in MANUAL_OVERRIDES:
        return MANUAL_OVERRIDES[function_name]

    normalized_cpp_type = normalize_cpp_type(cpp_type)
    if not normalized_cpp_type:
        return "None" if is_return_type else "Any"

    # Check for enum types first (e.g., "enum obs_text_type")
    enum_match = ENUM_PATTERN.match(normalized_cpp_type)
    if enum_match:
        # Enums are exposed as int in Python bindings (SWIG behavior)
        return "int"

    if normalized_cpp_type in CPP_TO_PYTHON_TYPE_MAP:
        mapped_type = CPP_TO_PYTHON_TYPE_MAP[normalized_cpp_type]
        if is_return_type:
            return mapped_type
        if mapped_type == "None":
            return "Any"
        return mapped_type

    pointer_match = OBS_POINTER_PATTERN.match(normalized_cpp_type)
    if pointer_match:
        opaque_type_name = pointer_match.group(1)
        generated_newtypes.add(opaque_type_name)
        return opaque_type_name

    normalized_no_const = normalized_cpp_type.removeprefix("const ").strip()
    pointer_match = OBS_POINTER_PATTERN.match(normalized_no_const)
    if pointer_match:
        opaque_type_name = pointer_match.group(1)
        generated_newtypes.add(opaque_type_name)
        return opaque_type_name

    if normalized_cpp_type.endswith("*"):
        return "Any"
    if normalized_cpp_type.endswith("&"):
        return resolve_python_type(
            normalized_cpp_type[:-1].strip(),
            function_name=function_name,
            is_return_type=is_return_type,
            generated_newtypes=generated_newtypes,
        )

    return "Any"


def collect_function_specs(
    xml_directory: Path,
    swig_ignored_functions: set[str],
) -> list[FunctionSpec]:
    """Collect function definitions from every XML file in the directory."""

    function_specs: list[FunctionSpec] = []
    seen_names: set[str] = set()

    for xml_path in sorted(xml_directory.glob("*.xml")):
        try:
            root = ET.parse(xml_path).getroot()
        except ET.ParseError as e:
            print(
                f"Warning: Failed to parse {xml_path.name}: {e}",
                file=sys.stderr,
            )
            continue

        for member in root.findall(".//memberdef[@kind='function']"):
            function_spec = parse_function_member(member, swig_ignored_functions)
            if function_spec is None:
                continue
            if function_spec.name in seen_names:
                continue
            seen_names.add(function_spec.name)
            function_specs.append(function_spec)

    return function_specs


def collect_enum_specs(xml_directory: Path) -> list[EnumSpec]:
    """Collect enum definitions from every XML file in the directory."""

    enum_specs: list[EnumSpec] = []
    seen_names: set[str] = set()

    for xml_path in sorted(xml_directory.glob("*.xml")):
        try:
            root = ET.parse(xml_path).getroot()
        except ET.ParseError as e:
            print(
                f"Warning: Failed to parse {xml_path.name}: {e}",
                file=sys.stderr,
            )
            continue

        for member in root.findall(".//memberdef[@kind='enum']"):
            enum_spec = parse_enum_member(member)
            if enum_spec is None:
                continue
            if enum_spec.name in seen_names:
                continue
            seen_names.add(enum_spec.name)
            enum_specs.append(enum_spec)

    return enum_specs


def render_function_signature(
    function_spec: FunctionSpec,
    generated_newtypes: set[str],
) -> str:
    """Render a single function signature with type annotations and docstring.

    Args:
        function_spec: Function specification from Doxygen XML
        generated_newtypes: Set to accumulate NewType declarations

    Returns:
        Formatted function stub with signature, docstring, and ellipsis
    """

    parameter_fragments: list[str] = []
    has_any_type = False  # Track if function uses Any (unresolvable types)

    # Process parameters
    for index, (cpp_parameter_type, parameter_name) in enumerate(
        function_spec.parameters,
        start=1,
    ):
        normalized_cpp_parameter_type = normalize_cpp_type(cpp_parameter_type)
        if normalized_cpp_parameter_type == "void":
            continue
        if normalized_cpp_parameter_type == "...":
            parameter_fragments.append("*args: Any")
            has_any_type = True
            continue

        python_parameter_type = resolve_python_type(
            cpp_parameter_type,
            function_name=function_spec.name,
            is_return_type=False,
            generated_newtypes=generated_newtypes,
        )
        if python_parameter_type == "Any":
            has_any_type = True

        normalized_parameter_name = normalize_identifier(parameter_name, index)
        parameter_fragments.append(
            f"{normalized_parameter_name}: {python_parameter_type}"
        )

    # Process return type
    rendered_parameters = ", ".join(parameter_fragments)
    python_return_type = resolve_python_type(
        function_spec.return_type_cpp,
        function_name=function_spec.name,
        is_return_type=True,
        generated_newtypes=generated_newtypes,
    )
    if python_return_type == "Any":
        has_any_type = True

    # Build signature with optional noqa comment for ANN401 (Any type)
    safe_brief_description = (
        function_spec.brief_description.replace('"""', '"""')
        or "No description available."
    )
    noqa_comment = "  # noqa: ANN401" if has_any_type else ""
    signature_line = (
        f"def {function_spec.name}({rendered_parameters})"
        f" -> {python_return_type}:{noqa_comment}\n"
    )

    return signature_line + f'    """{safe_brief_description}"""\n' + "    ...\n"


def build_stub_content(
    function_specs: list[FunctionSpec],
    enum_specs: list[EnumSpec],
) -> str:
    """Build the final .pyi file content as one deterministic string."""

    generated_newtypes: set[str] = set()
    rendered_functions: list[str] = []

    for function_spec in function_specs:
        rendered_function = render_function_signature(function_spec, generated_newtypes)
        rendered_functions.append(rendered_function)

    lines: list[str] = [
        '"""Auto-generated obspython typing stubs from Doxygen XML."""',
        "",
        "from typing import Any, NewType",
        "",
    ]

    # Add NewType declarations
    for opaque_type_name in sorted(generated_newtypes):
        lines.append(f'{opaque_type_name} = NewType("{opaque_type_name}", object)')

    if generated_newtypes:
        lines.append("")

    # Add enum constants
    if enum_specs:
        lines.append("# Enum constants")
        for enum_spec in enum_specs:
            if enum_spec.brief_description:
                lines.append(f"# {enum_spec.name}: {enum_spec.brief_description}")
            for idx, (value_name, initializer) in enumerate(enum_spec.values):
                # If initializer is provided (e.g., "= 5"), extract the value
                if initializer and "=" in initializer:
                    value = initializer.split("=", 1)[1].strip()
                else:
                    # Default C enum behavior: starts at 0, increments by 1
                    value = str(idx)
                lines.append(f"{value_name}: int = {value}")
        lines.append("")

    lines.extend(rendered_functions)
    return "\n".join(lines).rstrip() + "\n"


def write_stub_file(content: str) -> None:
    """Write generated stub content to the fixed project output path."""

    OUTPUT_STUB_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_STUB_PATH.write_text(content, encoding="utf-8")


def main() -> int:
    """Run XML parsing and write the generated obspython stub artifact."""

    arguments = parse_arguments()
    xml_directory = arguments.doxygen_xml_dir

    if not xml_directory.exists() or not xml_directory.is_dir():
        diagnostic = (
            "Doxygen XML directory does not exist or is not a directory: "
            f"{xml_directory}"
        )
        print(
            diagnostic,
            file=sys.stderr,
        )
        return 1

    # Extract SWIG ignored functions
    search_paths = arguments.swig_search_paths if arguments.swig_search_paths else None
    swig_file = find_swig_file(arguments.swig_file, search_paths=search_paths)
    if swig_file:
        swig_ignored_functions = extract_swig_ignored_functions(swig_file)
        print(
            f"Extracted {len(swig_ignored_functions)} ignored functions "
            f"from {swig_file}"
        )
    else:
        print(
            "Error: SWIG file not found. Provide --swig-file or --swig-search-paths",
            file=sys.stderr,
        )
        return 1

    function_specs = collect_function_specs(xml_directory, swig_ignored_functions)
    enum_specs = collect_enum_specs(xml_directory)
    stub_content = build_stub_content(function_specs, enum_specs)
    write_stub_file(stub_content)

    print(
        f"Generated {OUTPUT_STUB_PATH} with {len(function_specs)} functions "
        f"and {len(enum_specs)} enums from {xml_directory}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
